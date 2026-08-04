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
    response = requests.request(method, url, auth=AUTH, timeout=120, **kwargs)

    if response.status_code == 403:
        raise RuntimeError("403 Forbidden: account may not have an active subscription")

    response.raise_for_status()
    payload = response.json()

    if payload.get("code") not in (200, 211):
        raise RuntimeError(f"API error: {payload}")

    return payload["data"]


# --------------------------------------------------
# Step 1
# Smart Stock Scanner — High Z-Score Momentum
# --------------------------------------------------

def fetch_high_zscore_momentum_candidates(scanner_date=None):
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

    df = pd.DataFrame(data.get("scanner_data", []))

    if df.empty:
        return df

    breakout_signals = [
        "Symbol 13-Week High",
        "Symbol 52-Week High",
        "Symbol All-Time High",
        "PriceBreakout"
    ]

    numeric_cols = [
        "Z_Score",
        "TrendScore",
        "RelTrendScore",
        "WinRate",
        "ExpectedReturn"
    ]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    filtered = df[
        (df["Direction"] == "Long")
        &
        (df["_Signal"].isin(breakout_signals))
        &
        (df["Z_Score"] >= 5)
        &
        (df["TrendScore"] >= 8)
        &
        (df["WinRate"] >= 55)
        &
        (df["ExpectedReturn"] > 0)
    ].copy()

    return filtered


# --------------------------------------------------
# Step 2
# Symbol Correlation — Peer Confirmation
# --------------------------------------------------

def fetch_symbol_correlation(
    benchmark,
    peer_symbols,
    roll_window=21
):
    end_date = date.today()
    start_date = end_date - timedelta(days=365)

    data = api_request(
        "POST",
        "/symbol_corr",
        json={
            "benchmark": benchmark,
            "stock_comparison": peer_symbols,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "roll_window": roll_window
        }
    )

    corr_matrix = pd.DataFrame(data.get("corr_matrix", []))
    corr_roll = pd.DataFrame(data.get("corr_roll", []))

    return corr_matrix, corr_roll


def summarize_peer_correlation(symbol, peer_symbols):
    if not peer_symbols:
        return {
            "latest_peer_corr": None,
            "peer_correlation_score": 0,
            "sector_confirmation": "No peer symbols provided"
        }

    corr_matrix, corr_roll = fetch_symbol_correlation(
        benchmark=symbol,
        peer_symbols=peer_symbols
    )

    if corr_roll.empty:
        return {
            "latest_peer_corr": None,
            "peer_correlation_score": 0,
            "sector_confirmation": "No correlation data"
        }

    latest_values = []

    for peer in peer_symbols:
        if peer in corr_roll.columns:
            series = corr_roll[peer].dropna()
            if not series.empty:
                latest_values.append(float(series.iloc[-1]))

    if not latest_values:
        return {
            "latest_peer_corr": None,
            "peer_correlation_score": 0,
            "sector_confirmation": "No valid peer correlation"
        }

    latest_peer_corr = sum(latest_values) / len(latest_values)
    peer_correlation_score = max(latest_peer_corr, 0) * 100

    if latest_peer_corr >= 0.5:
        summary = "Strong peer confirmation"
    elif latest_peer_corr >= 0.3:
        summary = "Moderate peer confirmation"
    else:
        summary = "Weak peer confirmation"

    return {
        "latest_peer_corr": round(latest_peer_corr, 3),
        "peer_correlation_score": round(peer_correlation_score, 2),
        "sector_confirmation": summary
    }


# --------------------------------------------------
# Step 3
# Seasonality — Trading Day Continuation
# --------------------------------------------------

def fetch_trading_day_seasonality(
    ticker,
    target_month=None,
    start_year="2006",
    end_year=None
):
    if end_year is None:
        end_year = str(date.today().year)

    if target_month is None:
        target_month = date.today().strftime("%B")

    data = api_request(
        "GET",
        "/seasonality/performance-by-day-of-single-month",
        params={
            "ticker": ticker,
            "target_month": target_month,
            "category": "trading_day",
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data.get("data", []))


def summarize_trading_day_seasonality(ticker):
    df = fetch_trading_day_seasonality(ticker)

    if df.empty:
        return {
            "seasonality_mean_return": None,
            "seasonality_positive_pct": None,
            "seasonality_summary": "No seasonality data"
        }

    ret_col = "Mean_Return"
    pos_col = "Positive_Pct"

    df[ret_col] = pd.to_numeric(df[ret_col], errors="coerce")
    df[pos_col] = pd.to_numeric(df[pos_col], errors="coerce")

    supportive = df[
        (df[ret_col] > 0)
        &
        (df[pos_col] >= 70)
    ]

    mean_return = float(df[ret_col].mean())
    positive_pct = float(df[pos_col].mean())

    if len(supportive) >= 5:
        summary = "Strong trading-day continuation window"
    elif len(supportive) >= 3:
        summary = "Moderate trading-day continuation window"
    else:
        summary = "Weak or neutral trading-day confirmation"

    return {
        "seasonality_mean_return": round(mean_return, 2),
        "seasonality_positive_pct": round(positive_pct, 2),
        "seasonality_summary": summary
    }


# --------------------------------------------------
# Step 4
# Main Workflow
# --------------------------------------------------

def run_high_zscore_momentum_confluence_workflow(
    peer_map=None,
    scanner_date=None
):
    """
    peer_map example:
    {
        "AMG": ["BEN", "TROW"],
        "NVDA": ["AMD", "AVGO"]
    }
    """

    if peer_map is None:
        peer_map = {}

    scanner_df = fetch_high_zscore_momentum_candidates(
        scanner_date=scanner_date
    )

    if scanner_df.empty:
        print("No high Z-Score momentum candidates found.")
        return pd.DataFrame()

    rows = []

    for _, row in scanner_df.iterrows():
        symbol = row["Symbol"]
        peers = peer_map.get(symbol, [])

        peer_summary = summarize_peer_correlation(symbol, peers)
        seasonality_summary = summarize_trading_day_seasonality(symbol)

        output = row.to_dict()
        output.update(peer_summary)
        output.update(seasonality_summary)

        output["final_rank_score"] = (
            float(output.get("Z_Score", 0)) * 8
            +
            float(output.get("TrendScore", 0)) * 5
            +
            float(output.get("RelTrendScore", 0)) * 3
            +
            float(output.get("WinRate", 0)) * 0.25
            +
            float(output.get("ExpectedReturn", 0)) * 10
            +
            float(output.get("peer_correlation_score", 0)) * 0.2
            +
            max(float(output.get("seasonality_positive_pct") or 0), 0) * 0.2
        )

        rows.append(output)

    final_df = pd.DataFrame(rows)

    output_columns = [
        "Date",
        "Symbol",
        "_Signal",
        "Market",
        "Direction",
        "Z_Score",
        "TrendScore",
        "RelTrendScore",
        "WinRate",
        "ExpectedReturn",
        "StopLoss",
        "ProfitTarget",
        "TimeInMarket",
        "latest_peer_corr",
        "peer_correlation_score",
        "sector_confirmation",
        "seasonality_mean_return",
        "seasonality_positive_pct",
        "seasonality_summary",
        "final_rank_score"
    ]

    final_df = final_df[
        [col for col in output_columns if col in final_df.columns]
    ].sort_values(
        by="final_rank_score",
        ascending=False
    )

    final_df.to_csv(
        "high_zscore_momentum_confluence_candidates.csv",
        index=False
    )

    print(final_df)
    print("\nSaved to high_zscore_momentum_confluence_candidates.csv")

    return final_df


if __name__ == "__main__":
    run_high_zscore_momentum_confluence_workflow(
        peer_map={
            "AMG": ["BEN", "TROW"]
        }
    )