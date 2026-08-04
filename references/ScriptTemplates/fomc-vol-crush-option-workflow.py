import os
import requests
import pandas as pd
from datetime import date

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
# FOMC Seasonality
# --------------------------------------------------

def fetch_fomc_seasonality(
    ticker="SPX",
    shift=5,
    start_year="2006",
    end_year=None
):
    if end_year is None:
        end_year = str(date.today().year)

    data = api_request(
        "GET",
        "/seasonality/performance-around-holiday",
        params={
            "ticker": ticker,
            "holiday_name": "FOMC Decision Day",
            "shift": shift,
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data.get("data", []))


def summarize_fomc_window():
    df = fetch_fomc_seasonality()

    if df.empty:
        return {
            "fomc_t_minus_1_return": None,
            "fomc_t_minus_1_positive_pct": None,
            "fomc_t_plus_1_return": None,
            "fomc_t_plus_1_positive_pct": None,
            "fomc_summary": "No FOMC seasonality data"
        }

    def get_offset_value(offset, column):
        row = df[df["DayOffset"] == offset]
        if row.empty:
            return None
        return float(row.iloc[0][column])

    t_minus_1_ret = get_offset_value(-1, "Mean_Return")
    t_minus_1_pos = get_offset_value(-1, "Positive_Pct")
    t_plus_1_ret = get_offset_value(1, "Mean_Return")
    t_plus_1_pos = get_offset_value(1, "Positive_Pct")

    if t_plus_1_ret is not None and t_plus_1_pos is not None:
        if t_plus_1_ret > 0 and t_plus_1_pos >= 55:
            summary = "Supportive post-FOMC seasonal pattern"
        elif t_plus_1_ret < 0:
            summary = "Weak post-FOMC seasonal pattern"
        else:
            summary = "Neutral post-FOMC seasonal pattern"
    else:
        summary = "Insufficient T+1 FOMC data"

    return {
        "fomc_t_minus_1_return": t_minus_1_ret,
        "fomc_t_minus_1_positive_pct": t_minus_1_pos,
        "fomc_t_plus_1_return": t_plus_1_ret,
        "fomc_t_plus_1_positive_pct": t_plus_1_pos,
        "fomc_summary": summary
    }


# --------------------------------------------------
# Step 2
# Smart Option Scanner
# --------------------------------------------------

def fetch_option_candidates(scanner_date=None):
    params = {}

    if scanner_date:
        params["date"] = scanner_date

    data = api_request(
        "GET",
        "/smart-option-scanner/options",
        params=params
    )

    rows = data.get("option_data", [])
    df = pd.DataFrame(rows)

    if df.empty:
        return df

    numeric_cols = [
        "stkpx",
        "DTE",
        "strike",
        "be",
        "POP_est",
        "credit",
        "margin",
        "return_per",
        "cagr",
        "ev_score",
        "IV",
        "Delta",
        "Vega",
        "Volume",
        "OI"
    ]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # FOMC event-driven option-selling filter
    filtered = df[
        (df["POP_est"] >= 98)
        &
        (df["ev_score"] > 10)
        &
        (df["DTE"] >= 30)
        &
        (df["credit"] > 0)
        &
        (df["Volume"] > 0)
        &
        (df["OI"] > 0)
    ].copy()

    # Deep OTM buffer:
    # For short puts, strike should be meaningfully below current stock price.
    filtered["strike_distance_pct"] = (
        (filtered["stkpx"] - filtered["strike"])
        / filtered["stkpx"]
        * 100
    )

    filtered = filtered[
        filtered["strike_distance_pct"] >= 10
    ].copy()

    return filtered


# --------------------------------------------------
# Step 3
# Ranking
# --------------------------------------------------

def rank_option_candidates(option_df, fomc_summary):
    if option_df.empty:
        return option_df

    option_df["fomc_t_minus_1_return"] = fomc_summary["fomc_t_minus_1_return"]
    option_df["fomc_t_minus_1_positive_pct"] = fomc_summary["fomc_t_minus_1_positive_pct"]
    option_df["fomc_t_plus_1_return"] = fomc_summary["fomc_t_plus_1_return"]
    option_df["fomc_t_plus_1_positive_pct"] = fomc_summary["fomc_t_plus_1_positive_pct"]
    option_df["fomc_summary"] = fomc_summary["fomc_summary"]

    option_df["final_rank_score"] = (
        option_df["POP_est"] * 0.25
        +
        option_df["ev_score"] * 2
        +
        option_df["return_per"] * 1.5
        +
        option_df["cagr"] * 0.5
        +
        option_df["strike_distance_pct"] * 0.3
        +
        option_df["Volume"].clip(upper=500) * 0.01
        +
        option_df["OI"].clip(upper=2000) * 0.005
    )

    return option_df.sort_values(
        by="final_rank_score",
        ascending=False
    )


# --------------------------------------------------
# Step 4
# Main Workflow
# --------------------------------------------------

def run_fomc_vol_crush_option_workflow(scanner_date=None):
    fomc_summary = summarize_fomc_window()

    option_df = fetch_option_candidates(
        scanner_date=scanner_date
    )

    if option_df.empty:
        print("No FOMC option candidates found.")
        return pd.DataFrame()

    final_df = rank_option_candidates(
        option_df,
        fomc_summary
    )

    output_columns = [
        "ticker",
        "trade_date",
        "ContractSymbol",
        "expirDate",
        "DTE",
        "stkpx",
        "strike",
        "strike_distance_pct",
        "be",
        "POP_est",
        "credit",
        "margin",
        "return_per",
        "cagr",
        "ev_score",
        "IV",
        "Delta",
        "Vega",
        "Volume",
        "OI",
        "fomc_t_minus_1_return",
        "fomc_t_minus_1_positive_pct",
        "fomc_t_plus_1_return",
        "fomc_t_plus_1_positive_pct",
        "fomc_summary",
        "final_rank_score"
    ]

    final_df = final_df[
        [col for col in output_columns if col in final_df.columns]
    ]

    final_df.to_csv(
        "fomc_vol_crush_option_candidates.csv",
        index=False
    )

    print(final_df)
    print("\nSaved to fomc_vol_crush_option_candidates.csv")

    return final_df


if __name__ == "__main__":
    run_fomc_vol_crush_option_workflow()