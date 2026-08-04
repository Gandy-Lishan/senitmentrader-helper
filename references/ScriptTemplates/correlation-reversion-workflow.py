### Python Implementation

When the user asks for Python, automation, API workflow, or batch analysis, use this implementation pattern:

```python
import os
import requests
import pandas as pd
from datetime import date, timedelta

BASE_URL = "https://st-tools.sentimentrader.com"

USERNAME = os.getenv("SENTIMENTRADER_TOOLS_USERNAME")
PASSWORD = os.getenv("SENTIMENTRADER_TOOLS_PASSWORD")

if not USERNAME or not PASSWORD:
    raise RuntimeError(
        "Missing SENTIMENTRADER_TOOLS_USERNAME or SENTIMENTRADER_TOOLS_PASSWORD"
    )

AUTH = (USERNAME, PASSWORD)


def api_request(method, endpoint, **kwargs):
    url = f"{BASE_URL}{endpoint}"
    resp = requests.request(method, url, auth=AUTH, timeout=120, **kwargs)

    if resp.status_code == 403:
        raise RuntimeError("403 Forbidden: account may not have an active subscription")

    resp.raise_for_status()
    payload = resp.json()

    if payload.get("code") not in (200, 211):
        raise RuntimeError(f"API error: {payload}")

    return payload["data"]


# --------------------------------------------------
# 1. Symbol Correlation
# --------------------------------------------------
def fetch_symbol_correlation(
    benchmark,
    comparisons,
    start_date,
    end_date,
    roll_window=21
):
    body = {
        "benchmark": benchmark,
        "stock_comparison": comparisons,
        "start_date": start_date,
        "end_date": end_date,
        "roll_window": roll_window
    }

    data = api_request(
        "POST",
        "/symbol_corr",
        json=body
    )

    corr_matrix = pd.DataFrame(data.get("corr_matrix", []))
    corr_roll = pd.DataFrame(data.get("corr_roll", []))

    return corr_matrix, corr_roll


def detect_correlation_breakdown(corr_roll, benchmark, comparison):
    if corr_roll.empty or comparison not in corr_roll.columns:
        return None

    df = corr_roll[["Date", comparison]].dropna().copy()

    if len(df) < 30:
        return None

    latest_corr = float(df[comparison].iloc[-1])
    avg_corr = float(df[comparison].tail(60).mean())
    min_corr = float(df[comparison].tail(252).min())

    breakdown_score = avg_corr - latest_corr

    return {
        "benchmark_symbol": benchmark,
        "comparison_symbol": comparison,
        "latest_rolling_corr": round(latest_corr, 3),
        "recent_avg_corr": round(avg_corr, 3),
        "one_year_min_corr": round(min_corr, 3),
        "breakdown_score": round(breakdown_score, 3)
    }


# --------------------------------------------------
# 2. Smart Stock Scanner
# --------------------------------------------------
def fetch_scanner_signal(ticker, scanner_date=None):
    params = {
        "category": "SwingAI",
        "include_backtest": "false"
    }

    if scanner_date:
        params["date"] = scanner_date

    data = api_request(
        "GET",
        "/smart-stock-scanner/latest-day-all",
        params=params
    )

    rows = data.get("scanner_data", [])
    df = pd.DataFrame(rows)

    if df.empty:
        return None

    symbol_df = df[df["Symbol"] == ticker].copy()

    if symbol_df.empty:
        return None

    bullish_signals = [
        "MACDHistGap",
        "Optix #5",
        "Trend Score Breakout",
        "RSI"
    ]

    symbol_df = symbol_df[
        (symbol_df["Direction"] == "Long")
        & (symbol_df["_Signal"].isin(bullish_signals))
    ]

    if symbol_df.empty:
        return None

    row = symbol_df.iloc[0]

    return {
        "scanner_signal": row.get("_Signal"),
        "direction": row.get("Direction"),
        "win_rate": float(row.get("WinRate", 0)),
        "expected_return": float(row.get("ExpectedReturn", 0)),
        "trend_score": float(row.get("TrendScore", 0)),
        "reltrend_score": float(row.get("RelTrendScore", 0))
    }


# --------------------------------------------------
# 3. Seasonality
# --------------------------------------------------
def fetch_day_of_month_seasonality(ticker, start_year="2006", end_year=None):
    if end_year is None:
        end_year = str(date.today().year)

    data = api_request(
        "GET",
        "/seasonality/performance-by-day-of-month",
        params={
            "ticker": ticker,
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data)


def summarize_near_term_seasonality(ticker):
    df = fetch_day_of_month_seasonality(ticker)

    if df.empty:
        return {
            "seasonality_avg_return": None,
            "seasonality_positive_pct": None,
            "seasonality_summary": "No seasonality data"
        }

    ret_col = "AVG RET"
    pos_col = "% POS"

    avg_return = float(df[ret_col].mean())
    positive_pct = float(df[pos_col].mean())

    if avg_return > 0 and positive_pct >= 60:
        summary = "Supportive"
    elif avg_return < 0:
        summary = "Weak"
    else:
        summary = "Neutral"

    return {
        "seasonality_avg_return": round(avg_return, 2),
        "seasonality_positive_pct": round(positive_pct, 2),
        "seasonality_summary": summary
    }


# --------------------------------------------------
# 4. Main Workflow
# --------------------------------------------------
def run_correlation_reversion_workflow(
    benchmark_symbol="AAPL",
    comparison_symbols=None,
    roll_window=21
):
    if comparison_symbols is None:
        comparison_symbols = ["AAMI"]

    end_date = date.today()
    start_date = end_date - timedelta(days=365 * 5)

    corr_matrix, corr_roll = fetch_symbol_correlation(
        benchmark=benchmark_symbol,
        comparisons=comparison_symbols,
        start_date=start_date.isoformat(),
        end_date=end_date.isoformat(),
        roll_window=roll_window
    )

    candidates = []

    for comparison in comparison_symbols:
        breakdown = detect_correlation_breakdown(
            corr_roll=corr_roll,
            benchmark=benchmark_symbol,
            comparison=comparison
        )

        if not breakdown:
            continue

        # 过滤相关性异常背离
        if breakdown["latest_rolling_corr"] > 0.2:
            continue

        if breakdown["breakdown_score"] < 0.2:
            continue

        scanner = fetch_scanner_signal(comparison)

        if not scanner:
            continue

        # 技术信号确认
        if scanner["win_rate"] < 60:
            continue

        seasonality = summarize_near_term_seasonality(comparison)

        row = {
            **breakdown,
            **scanner,
            **seasonality
        }

        row["final_rank_score"] = (
            row["breakdown_score"] * 40
            + row["win_rate"] * 0.3
            + max(row["expected_return"], 0) * 10
            + max(row["seasonality_positive_pct"] or 0, 0) * 0.2
        )

        candidates.append(row)

    final_df = pd.DataFrame(candidates)

    if final_df.empty:
        print("No qualified correlation reversion candidates found.")
        return final_df

    final_df = final_df.sort_values(
        by="final_rank_score",
        ascending=False
    )

    final_df.to_csv(
        "correlation_reversion_candidates.csv",
        index=False
    )

    print(final_df)
    print("\nSaved to correlation_reversion_candidates.csv")

    return final_df


if __name__ == "__main__":
    run_correlation_reversion_workflow(
        benchmark_symbol="AAPL",
        comparison_symbols=["AAMI"],
        roll_window=21
    )