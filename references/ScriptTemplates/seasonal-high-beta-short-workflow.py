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

    response = requests.request(
        method,
        url,
        auth=AUTH,
        timeout=120,
        **kwargs
    )

    if response.status_code == 403:
        raise RuntimeError(
            "403 Forbidden: account may not have an active authorized subscription"
        )

    response.raise_for_status()
    payload = response.json()

    if payload.get("code") not in (200, 211):
        raise RuntimeError(f"API error: {payload}")

    return payload["data"]


# --------------------------------------------------
# Step 1
# Seasonality — weak month
# --------------------------------------------------

def fetch_month_seasonality(
    ticker="SPX",
    start_year="2006",
    end_year=None
):
    if end_year is None:
        end_year = str(date.today().year)

    data = api_request(
        "GET",
        "/seasonality/performance-by-month",
        params={
            "ticker": ticker,
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data)


def get_current_month_seasonality(ticker="SPX"):
    df = fetch_month_seasonality(ticker)

    if df.empty:
        return {
            "seasonal_month_return": None,
            "seasonal_month_positive_pct": None,
            "seasonal_month_summary": "No seasonality data"
        }

    current_month_name = date.today().strftime("%B")

    month_col = "Month" if "Month" in df.columns else "MonthName"
    ret_col = "Return" if "Return" in df.columns else "Mean_Return"
    pos_col = "Positive" if "Positive" in df.columns else "Positive_Pct"

    row = df[df[month_col] == current_month_name]

    if row.empty:
        return {
            "seasonal_month_return": None,
            "seasonal_month_positive_pct": None,
            "seasonal_month_summary": "No current month match"
        }

    row = row.iloc[0]

    avg_ret = float(row[ret_col])
    pos_pct = float(row[pos_col])

    if avg_ret < 0 and pos_pct < 50:
        summary = "Weak seasonal month"
    elif avg_ret < 0:
        summary = "Negative average return month"
    else:
        summary = "Not a weak seasonal month"

    return {
        "seasonal_month_return": round(avg_ret, 2),
        "seasonal_month_positive_pct": round(pos_pct, 2),
        "seasonal_month_summary": summary
    }


# --------------------------------------------------
# Step 2
# Seasonality — Day of Year weakness cluster
# --------------------------------------------------

def fetch_day_of_year_seasonality(
    ticker="SPX",
    start_year="2006",
    end_year=None
):
    if end_year is None:
        end_year = str(date.today().year)

    data = api_request(
        "GET",
        "/seasonality/performance-by-day-of-year",
        params={
            "ticker": ticker,
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data)


def detect_day_of_year_weakness_cluster(
    ticker="SPX",
    lookback_days=3,
    forward_days=7
):
    df = fetch_day_of_year_seasonality(ticker)

    if df.empty:
        return {
            "day_of_year_weakness_score": 0,
            "day_of_year_summary": "No day-of-year data"
        }

    # Approximate current trading day position.
    # If you want exact trading-day mapping, replace this with market calendar logic.
    current_day = min(date.today().timetuple().tm_yday, 252)

    window_start = max(1, current_day - lookback_days)
    window_end = min(252, current_day + forward_days)

    window = df[
        (df["Day"] >= window_start)
        &
        (df["Day"] <= window_end)
    ].copy()

    if window.empty:
        return {
            "day_of_year_weakness_score": 0,
            "day_of_year_summary": "No nearby trading-day window"
        }

    weak_days = window[
        (window["AVG RET"] < 0)
        &
        (window["% POS"] < 45)
    ]

    weakness_score = len(weak_days)

    if weakness_score >= 5:
        summary = "Strong weak-seasonality cluster"
    elif weakness_score >= 3:
        summary = "Moderate weak-seasonality cluster"
    else:
        summary = "Weak or no seasonal downside cluster"

    return {
        "day_of_year_weakness_score": weakness_score,
        "day_of_year_summary": summary
    }


# --------------------------------------------------
# Step 3
# Beta Analyzer
# --------------------------------------------------

def fetch_beta(
    symbols,
    benchmark="SPX",
    roll_window=21
):
    end_date = date.today()
    start_date = end_date - timedelta(days=365)

    data = api_request(
        "POST",
        "/symbol_beta",
        json={
            "benchmark": benchmark,
            "stock_comparison": symbols,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "roll_window": roll_window
        }
    )

    beta_roll = pd.DataFrame(data.get("beta_roll", []))
    results = []

    for symbol in symbols:
        if symbol not in beta_roll.columns:
            continue

        s = beta_roll[symbol].dropna()

        if len(s) < 20:
            continue

        latest_beta = float(s.iloc[-1])
        recent_avg = float(s.tail(5).mean())
        prior_avg = float(s.tail(20).head(10).mean())

        if recent_avg > prior_avg:
            beta_trend = "Rising"
        elif recent_avg < prior_avg:
            beta_trend = "Falling"
        else:
            beta_trend = "Flat"

        results.append({
            "Symbol": symbol,
            "latest_beta": round(latest_beta, 2),
            "beta_trend": beta_trend
        })

    return pd.DataFrame(results)


# --------------------------------------------------
# Step 4
# Smart Stock Scanner — Short signals
# --------------------------------------------------

def fetch_short_scanner_candidates(scanner_date=None):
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
        return df

    bearish_signals = [
        "Descending Channel",
        "MACDHist",
        "MACDHistGap",
        "LowPoints",
        "Symbol 52-Week Low",
        "Symbol 13-Week Low",
        "Symbol 4-Week Low"
    ]

    df = df[
        (df["Direction"] == "Short")
        &
        (df["_Signal"].isin(bearish_signals))
        &
        (df["TrendScore"].astype(float) < 3)
        &
        (df["WinRate"].astype(float) >= 60)
    ]

    return df.copy()


# --------------------------------------------------
# Step 5
# Main Workflow
# --------------------------------------------------

def run_seasonal_high_beta_short_workflow():
    month_seasonality = get_current_month_seasonality("SPX")
    doy_weakness = detect_day_of_year_weakness_cluster("SPX")

    scanner_df = fetch_short_scanner_candidates()

    if scanner_df.empty:
        print("No short-side scanner candidates found.")
        return pd.DataFrame()

    symbols = (
        scanner_df["Symbol"]
        .dropna()
        .unique()
        .tolist()
    )

    beta_df = fetch_beta(
        symbols=symbols,
        benchmark="SPX",
        roll_window=21
    )

    merged = scanner_df.merge(
        beta_df,
        on="Symbol",
        how="left"
    )

    merged = merged[
        (merged["latest_beta"] >= 1.5)
        &
        (merged["beta_trend"] != "Falling")
    ].copy()

    if merged.empty:
        print("No candidates passed high-beta filter.")
        return pd.DataFrame()

    merged["seasonal_month_return"] = month_seasonality["seasonal_month_return"]
    merged["seasonal_month_positive_pct"] = month_seasonality["seasonal_month_positive_pct"]
    merged["seasonal_month_summary"] = month_seasonality["seasonal_month_summary"]

    merged["day_of_year_weakness_score"] = doy_weakness["day_of_year_weakness_score"]
    merged["day_of_year_summary"] = doy_weakness["day_of_year_summary"]

    merged["final_rank_score"] = (
        merged["latest_beta"].astype(float) * 20
        +
        (3 - merged["TrendScore"].astype(float)) * 10
        +
        merged["WinRate"].astype(float) * 0.3
        +
        merged["day_of_year_weakness_score"].astype(float) * 5
    )

    output_columns = [
        "Date",
        "Symbol",
        "_Signal",
        "Market",
        "Direction",
        "WinRate",
        "ExpectedReturn",
        "Z_Score",
        "TrendScore",
        "RelTrendScore",
        "StopLoss",
        "ProfitTarget",
        "TimeInMarket",
        "latest_beta",
        "beta_trend",
        "seasonal_month_return",
        "seasonal_month_positive_pct",
        "seasonal_month_summary",
        "day_of_year_weakness_score",
        "day_of_year_summary",
        "final_rank_score"
    ]

    final_df = merged[
        [col for col in output_columns if col in merged.columns]
    ].sort_values(
        by="final_rank_score",
        ascending=False
    )

    final_df.to_csv(
        "seasonal_high_beta_short_candidates.csv",
        index=False
    )

    print(final_df)
    print("\nSaved to seasonal_high_beta_short_candidates.csv")

    return final_df


if __name__ == "__main__":
    run_seasonal_high_beta_short_workflow()