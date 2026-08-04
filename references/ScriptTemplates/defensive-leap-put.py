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


def get_json(method, endpoint, **kwargs):
    url = f"{BASE_URL}{endpoint}"
    resp = requests.request(method, url, auth=AUTH, timeout=120, **kwargs)

    if resp.status_code == 403:
        raise RuntimeError("403 Forbidden: account may not have an active authorized subscription")

    resp.raise_for_status()
    payload = resp.json()

    if payload.get("code") not in (200, 211):
        raise RuntimeError(f"API error: {payload}")

    return payload["data"]


# -----------------------------
# 1. Smart Option Scanner
# -----------------------------
def fetch_option_candidates(scanner_date=None):
    params = {}
    if scanner_date:
        params["date"] = scanner_date

    data = get_json(
        "GET",
        "/smart-option-scanner/options",
        params=params
    )

    rows = data.get("option_data", [])
    df = pd.DataFrame(rows)

    if df.empty:
        return df

    df = df[
        (df["POP_est"] >= 95)
        & (df["DTE"] >= 180)
    ]

    if "ev_score" in df.columns:
        df = df[df["ev_score"] > 0]

    return df.copy()


# -----------------------------
# 2. Beta Analyzer
# -----------------------------
def fetch_beta(symbols, benchmark="SPX", roll_window=21):
    end_date = date.today()
    start_date = end_date - timedelta(days=220)

    body = {
        "benchmark": benchmark,
        "stock_comparison": symbols,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "roll_window": roll_window
    }

    data = get_json(
        "POST",
        "/symbol_beta",
        json=body
    )

    beta_roll = data.get("beta_roll", [])
    beta_df = pd.DataFrame(beta_roll)

    results = []

    for symbol in symbols:
        if symbol not in beta_df.columns:
            continue

        s = beta_df[["Date", symbol]].dropna()
        if len(s) < 10:
            continue

        latest_beta = float(s[symbol].iloc[-1])
        recent_avg = float(s[symbol].tail(5).mean())
        previous_avg = float(s[symbol].tail(20).head(10).mean())

        if recent_avg > previous_avg:
            beta_trend = "Rising"
        elif recent_avg < previous_avg:
            beta_trend = "Falling"
        else:
            beta_trend = "Flat"

        results.append({
            "ticker": symbol,
            "latest_beta": round(latest_beta, 2),
            "beta_trend": beta_trend
        })

    return pd.DataFrame(results)


# -----------------------------
# 3. Seasonality
# -----------------------------
def fetch_month_seasonality(ticker, start_year="2006", end_year=None):
    if end_year is None:
        end_year = str(date.today().year)

    data = get_json(
        "GET",
        "/seasonality/performance-by-month",
        params={
            "ticker": ticker,
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data)


def fetch_event_seasonality(ticker, holiday_name, shift=5, start_year="2006", end_year=None):
    if end_year is None:
        end_year = str(date.today().year)

    data = get_json(
        "GET",
        "/seasonality/performance-around-holiday",
        params={
            "ticker": ticker,
            "holiday_name": holiday_name,
            "shift": shift,
            "start_year": start_year,
            "end_year": end_year
        }
    )

    return pd.DataFrame(data.get("data", []))


def summarize_seasonality(ticker):
    month_df = fetch_month_seasonality(ticker)

    if month_df.empty:
        return "No seasonality data"

    # 取未来 3 个月的大致强弱
    current_month = date.today().month
    month_names = pd.date_range("2026-01-01", periods=12, freq="MS").strftime("%B").tolist()
    next_months = [
        month_names[(current_month + i - 1) % 12]
        for i in range(3)
    ]

    month_col = "Month" if "Month" in month_df.columns else "MonthName"
    ret_col = "Return" if "Return" in month_df.columns else "Mean_Return"
    pos_col = "Positive" if "Positive" in month_df.columns else "Positive_Pct"

    sub = month_df[month_df[month_col].isin(next_months)]

    if sub.empty:
        return "No upcoming month match"

    avg_ret = sub[ret_col].mean()
    avg_pos = sub[pos_col].mean()

    if avg_ret > 0 and avg_pos >= 55:
        return f"Supportive seasonality: avg return {avg_ret:.2f}, positive {avg_pos:.1f}%"
    elif avg_ret < 0:
        return f"Weak seasonality: avg return {avg_ret:.2f}, positive {avg_pos:.1f}%"
    else:
        return f"Neutral seasonality: avg return {avg_ret:.2f}, positive {avg_pos:.1f}%"


# -----------------------------
# 4. Main Workflow
# -----------------------------
def run_defensive_leap_put_workflow():
    options_df = fetch_option_candidates()

    if options_df.empty:
        print("No option candidates found.")
        return

    symbols = sorted(options_df["ticker"].dropna().unique().tolist())

    beta_df = fetch_beta(
        symbols=symbols,
        benchmark="SPX",
        roll_window=21
    )

    merged = options_df.merge(beta_df, on="ticker", how="left")

    # 防守型过滤：剔除高 Beta 或 Beta 上行
    filtered = merged[
        (merged["latest_beta"].notna())
        & (merged["latest_beta"] <= 1.2)
        & (merged["beta_trend"] != "Rising")
    ].copy()

    if filtered.empty:
        print("No candidates passed Beta filter.")
        return

    seasonality_notes = {}

    for ticker in filtered["ticker"].unique():
        seasonality_notes[ticker] = summarize_seasonality(ticker)

    filtered["seasonality_summary"] = filtered["ticker"].map(seasonality_notes)

    output_cols = [
        "ticker",
        "ContractSymbol",
        "expirDate",
        "DTE",
        "strike",
        "be",
        "POP_est",
        "credit",
        "margin",
        "return_per",
        "cagr",
        "ev_score",
        "latest_beta",
        "beta_trend",
        "seasonality_summary"
    ]

    final_df = filtered[output_cols].sort_values(
        by=["latest_beta", "ev_score", "POP_est"],
        ascending=[True, False, False]
    )

    final_df.to_csv("defensive_leap_put_candidates.csv", index=False)

    print(final_df)
    print("\nSaved to defensive_leap_put_candidates.csv")


if __name__ == "__main__":
    run_defensive_leap_put_workflow()