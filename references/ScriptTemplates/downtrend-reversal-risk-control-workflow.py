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

    response.raise_for_status()

    payload = response.json()

    if payload.get("code") not in (200, 211):
        raise RuntimeError(payload)

    return payload["data"]


# --------------------------------------------------
# Step 1
# Smart Stock Scanner
# --------------------------------------------------

def fetch_downtrend_reversal_candidates():
    data = api_request(
        "GET",
        "/smart-stock-scanner/latest-day-all",
        params={
            "category": "SwingAI",
            "include_backtest": "false"
        }
    )

    rows = data.get("scanner_data", [])

    df = pd.DataFrame(rows)

    if df.empty:
        return df

    reversal_signals = [
        "MACDHistGap",
        "RSI",
        "Optix #5"
    ]

    df = df[
        (df["Direction"] == "Long")
        &
        (df["Market"] == "Downtrend")
        &
        (df["_Signal"].isin(reversal_signals))
        &
        (df["WinRate"].astype(float) >= 60)
        &
        (df["Z_Score"].astype(float) >= 3)
    ]

    return df.copy()


# --------------------------------------------------
# Step 2
# Seasonality Clustering
# --------------------------------------------------

def fetch_day_of_year_seasonality(
    ticker,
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


def calculate_cluster_score(ticker):
    seasonality_df = fetch_day_of_year_seasonality(ticker)

    if seasonality_df.empty:
        return {
            "cluster_score": 0,
            "seasonality_summary": "No Data"
        }

    positive_days = seasonality_df[
        (seasonality_df["% POS"] >= 65)
        &
        (seasonality_df["AVG RET"] > 0)
    ]

    cluster_score = len(positive_days)

    if cluster_score >= 5:
        summary = "Strong Seasonal Cluster"
    elif cluster_score >= 3:
        summary = "Moderate Seasonal Cluster"
    else:
        summary = "Weak Seasonal Cluster"

    return {
        "cluster_score": cluster_score,
        "seasonality_summary": summary
    }


# --------------------------------------------------
# Step 3
# Beta Analyzer
# --------------------------------------------------

def fetch_beta(symbols):
    end_date = date.today()
    start_date = end_date - timedelta(days=365)

    data = api_request(
        "POST",
        "/symbol_beta",
        json={
            "benchmark": "SPX",
            "stock_comparison": symbols,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "roll_window": 21
        }
    )

    beta_roll = pd.DataFrame(
        data.get("beta_roll", [])
    )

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

        beta_trend = (
            "Rising"
            if recent_avg > prior_avg
            else "Falling"
        )

        results.append({
            "Symbol": symbol,
            "latest_beta": round(latest_beta, 2),
            "beta_trend": beta_trend
        })

    return pd.DataFrame(results)


# --------------------------------------------------
# Step 4
# Main Workflow
# --------------------------------------------------

def run_downtrend_reversal_risk_control_workflow():

    scanner_df = fetch_downtrend_reversal_candidates()

    if scanner_df.empty:
        print("No reversal candidates found.")
        return

    symbols = (
        scanner_df["Symbol"]
        .dropna()
        .unique()
        .tolist()
    )

    beta_df = fetch_beta(symbols)

    merged = scanner_df.merge(
        beta_df,
        on="Symbol",
        how="left"
    )

    merged = merged[
        (merged["latest_beta"] < 0.8)
        &
        (merged["beta_trend"] != "Rising")
    ]

    if merged.empty:
        print("No candidates passed Beta filter.")
        return

    cluster_scores = {}

    for symbol in merged["Symbol"].unique():

        cluster_scores[symbol] = (
            calculate_cluster_score(symbol)
        )

    merged["cluster_score"] = (
        merged["Symbol"]
        .map(lambda x: cluster_scores[x]["cluster_score"])
    )

    merged["seasonality_summary"] = (
        merged["Symbol"]
        .map(lambda x: cluster_scores[x]["seasonality_summary"])
    )

    merged["final_rank_score"] = (
        merged["WinRate"].astype(float) * 0.4
        +
        merged["Z_Score"].astype(float) * 5
        +
        merged["cluster_score"] * 3
        +
        (1 - merged["latest_beta"]) * 10
    )

    output_columns = [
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
        "cluster_score",
        "seasonality_summary",
        "final_rank_score"
    ]

    final_df = merged[
        [c for c in output_columns if c in merged.columns]
    ]

    final_df = final_df.sort_values(
        by="final_rank_score",
        ascending=False
    )

    final_df.to_csv(
        "downtrend_reversal_candidates.csv",
        index=False
    )

    print(final_df)

    print(
        "\nSaved to downtrend_reversal_candidates.csv"
    )


if __name__ == "__main__":
    run_downtrend_reversal_risk_control_workflow()