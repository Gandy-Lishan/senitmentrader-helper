# API Endpoints Reference — Sentimentrader Tools API V1.0

> Use this file as the authoritative API endpoint reference for the Sentimentrader helper skill.
> When answering API questions, prefer this file over older endpoint notes.
> Do not invent endpoints, parameters, auth rules, response fields, or defaults that are not documented here.
> Base URL: `https://st-tools.sentimentrader.com/`
> Authentication: HTTP Basic Auth is required for all endpoints except `/health`.

---

## Base URL

```
https://st-tools.sentimentrader.com/
```

## Authentication

All API endpoints require **HTTP Basic Auth** (username + password).

### How It Works

Include an `Authorization` header with every request:

```
Authorization: Basic <base64(username:password)>
```

**cURL example:**

```bash
curl -u your_username:your_password \
  "https://st-tools.sentimentrader.com/seasonality/performance-by-week?ticker=SPY"
```

**Python example (requests):**

```python
import requests

response = requests.get(
    "https://st-tools.sentimentrader.com/seasonality/performance-by-week",
    params={"ticker": "SPY"},
    auth=("your_username", "your_password")
)
```

### Subscription Validation

In addition to username/password verification, the server also checks that the account has an **active subscription** with an authorized plan code. Unauthorized accounts will receive a `403` response.

### Public Endpoints (No Auth Required)

The following endpoints do **not** require authentication:


| Endpoint  | Description  |
| --------- | ------------ |
| `/health` | Health check |


> For certain endpoints, such as cpm and smart-scanner-backtest, response times may be slower due to extended backtesting periods or large data volumes. Please adjust your settings accordingly.

---

## Common Response Format

Endpoints return one of these formats:

```json
// Standard (scanner_trader, cpm, smart_scanner) - includes "msg"
{"code": 200, "msg": "Finish ...!", "data": {}}

// Minimal (seasonality, symbol_corr, asset_corr, pattern_corr, symbol_beta) - no "msg"
{"code": 200, "data": {}}
```

### Response Codes


| Code | Meaning                   | Used By                                                  |
| ---- | ------------------------- | -------------------------------------------------------- |
| 200  | Success                   | All endpoints                                            |
| 211  | Success (variant, no msg) | symbol_corr, asset_corr, pattern_corr, symbol_beta       |
| 400  | Invalid parameter         | All endpoints                                            |
| 404  | Data not found            | seasonality, smart_scanner                               |
| 407  | No results found          | scanner_trader (empty results), cpm (no pattern matches) |
| 411  | Insufficient data / Error | symbol_corr, asset_corr, pattern_corr, symbol_beta       |
| 500  | Server error              | All endpoints                                            |


---

## Table of Contents

- [Seasonality Analysis](#1-seasonality-analysis)
- [Symbol Correlation](#2-symbol-correlation)
- [Asset Correlation](#3-asset-correlation)
- [Pattern Correlation](#4-pattern-correlation)
- [Symbol Beta](#5-symbol-beta)
- [CPM (Correlation Pattern Match)](#6-cpm-correlation-pattern-match)
- [Smart Stock Scanner](#7-smart-stock-scanner)
  - [Get Predefined Signals](#71-get-predefined-signals)
  - [Signal Descriptions](#72-signal-descriptions)
  - [Single Ticker Scanner](#73-single-ticker-scanner)
  - [All Tickers Latest Day Scanner](#74-all-tickers-latest-day-scanner)
- [Smart Scanner Backtest](#8-smart-scanner-backtest)
- [Smart Option Scanner](#9-smart-option-scanner)
- [Health Check](#10-health-check)

---

## 1. Seasonality Analysis

Just as moon phases impact tidal activity, there are consistent forces at work in the equities markets. Not all of them are understood, but they include mutual fund flows, options activity, weekend exposure effects, etc. To view it on our website, please click [here](https://btv2.sentimentrader.com/seasonality).

All individual endpoints share these common query parameters:


| Name       | Type   | Required | Description                             | Example |
| ---------- | ------ | -------- | --------------------------------------- | ------- |
| ticker     | string | Yes      | Stock/index symbol                      | "SPY"   |
| start_year | string | No       | Start year (default: current year - 20) | "2020"  |
| end_year   | string | No       | End year (default: current year)        | "2026"  |


### 1.1 Get Predefined Holidays

```
GET /seasonality/get-predefined-holidays
```

Returns a list of all available holiday names for use with `performance-around-holiday`.

**Response Example:**

```json
{
    "code": 200,
    "data": {
        "holidays": [
            "Christmas Day",
            "December Quad Option Expiration",
            "Election Day(US)",
            "FOMC Decision Day",
            "Good Friday",
            "Independence Day",
            "June Quad Option Expiration",
            "Labor Day",
            "MLK Jr. Day",
            "March Quad Option Expiration",
            "Memorial Day",
            "Monthly Option Expiration",
            "New Year's Day",
            "President's Day",
            "September Quad Option Expiration",
            "Thanksgiving Day"
        ]
    }
}
```

### 1.2 Return by Day of Week

```
GET /seasonality/performance-by-week
```

Average return and positive percentage by day of week (Mon-Fri).

performance-by-week

**Request:**

```
GET /seasonality/performance-by-week?ticker=SPY&start_year=2006&end_year=2026
```

> All requests require HTTP Basic Auth header.

**Response:**

```json
{
    "code": 200,
    "data": [
        {
            "Weekday": "Monday",
            "Return": 0.04,
            "Positive": 55.42
        },
        {
            "Weekday": "Tuesday",
            "Return": 0.09,
            "Positive": 53.33
        },
        {
            "Weekday": "Wednesday",
            "Return": 0.08,
            "Positive": 57.41
        }
        ...
    ]
}
```

### 1.3 Return by Month

```
GET /seasonality/performance-by-month
```

Average return and positive percentage for each month (Jan-Dec).

performance-by-month

**Request:**

```
GET /seasonality/performance-by-month?ticker=SPY&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": [
        {
            "Month": "January",
            "Return": 0.37,
            "Positive": 57.14
        },
        {
            "Month": "February",
            "Return": 0.17,
            "Positive": 52.38
        },
        {
            "Month": "March",
            "Return": 0.56,
            "Positive": 61.9
        }
        ...
  ]
}
```

### 1.4 Performance by Day of Month

```
GET /seasonality/performance-by-day-of-month
```

Stats (avg return, max, min, % positive) for every calendar day (1-31) across all months.

performance-by-day-of-month

**Request:**

```
GET /seasonality/performance-by-day-of-month?ticker=SPY&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": [
        {
            "Month": "01",
            "Day": "02",
            "AVG RET": 0.44,
            "MAX": 3.01,
            "MIN": -0.96,
            "% POS": 54.55
        },
        {
            "Month": "01",
            "Day": "03",
            "AVG RET": 0.18,
            "MAX": 1.76,
            "MIN": -2.39,
            "% POS": 46.67
        },
        {
            "Month": "01",
            "Day": "04",
            "AVG RET": 0.17,
            "MAX": 3.35,
            "MIN": -2.45,
            "% POS": 60.0
        }
        ...
  ]
}
```

### 1.5 Performance by Day of Year

```
GET /seasonality/performance-by-day-of-year
```

Stats for every trading day of the year (day 1-252).

performance-by-day-of-year

**Request:**

```
GET /seasonality/performance-by-day-of-year?ticker=SPY&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": [
        {
            "Day": 1,
            "AVG RET": 0.42,
            "MAX": 3.01,
            "MIN": -1.4,
            "% POS": 57.14
        },
        {
            "Day": 2,
            "AVG RET": 0.4,
            "MAX": 2.89,
            "MIN": -2.28,
            "% POS": 66.67
        },
        {
            "Day": 3,
            "AVG RET": 0.35,
            "MAX": 3.58,
            "MIN": -3.35,
            "% POS": 57.14
        }
        ...
  ]
}
```

### 1.6 Performance Around Holiday

```
GET /seasonality/performance-around-holiday
```

Performance around a specific holiday. Returns data for days before/after the holiday.

performance-around-holiday

**Extra Parameters:**


| Name         | Type    | Default                  | Description                                                                        |
| ------------ | ------- | ------------------------ | ---------------------------------------------------------------------------------- |
| holiday_name | string  | nearest upcoming holiday | Holiday name (use `GET /seasonality/get-predefined-holidays` to get the full list) |
| shift        | integer | 5                        | Days window around the holiday                                                     |


**Request:**

```
GET /seasonality/performance-around-holiday?ticker=SPY&holiday_name=New Year's Day&shift=5&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": {
        "holiday_name": "New Year's Day",
        "shift": 5,
        "data": [
            {
                "DayOffset": -5,
                "Mean_Return": 0.17,
                "Positive_Pct": 75.0
            },
            {
                "DayOffset": -4,
                "Mean_Return": 0.43,
                "Positive_Pct": 70.0
            },
            {
                "DayOffset": -3,
                "Mean_Return": -0.19,
                "Positive_Pct": 40.0
            }
            ...
    ]
  }
}
```

### 1.7 Performance Around Specific Days

```
GET /seasonality/performance-around-specific-days
```

Performance around a custom date (month + day) each year.

performance-around-specific-days

**Extra Parameters:**


| Name  | Type    | Default       | Description                 |
| ----- | ------- | ------------- | --------------------------- |
| month | string  | current month | Month number (1-12)         |
| day   | string  | current day   | Day number (1-31)           |
| shift | integer | 5             | Days window around the date |


**Request:**

```
GET /seasonality/performance-around-specific-days?ticker=SPY&month=7&day=4&shift=5&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": {
        "target_date": "07-04",
        "shift": 5,
        "data": [
            {
                "DayOffset": -5,
                "Mean_Return": -0.09,
                "Positive_Pct": 50.0
            },
            {
                "DayOffset": -4,
                "Mean_Return": 0.04,
                "Positive_Pct": 60.0
            },
            {
                "DayOffset": -3,
                "Mean_Return": 0.46,
                "Positive_Pct": 75.0
            }
            ...
    ]
  }
}
```

### 1.8 Performance by Day of Single Month

```
GET /seasonality/performance-by-day-of-single-month
```

Daily performance breakdown within a specific month.

performance-by-day-of-single-month

**Extra Parameters:**


| Name         | Type   | Default       | Description                     |
| ------------ | ------ | ------------- | ------------------------------- |
| target_month | string | current month | Month name, e.g. "January"      |
| category     | string | calendar_day  | `calendar_day` or `trading_day` |


**Request:**

```
GET /seasonality/performance-by-day-of-single-month?ticker=SPY&target_month=January&category=calendar_day&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": {
        "month_name": "January",
        "category": "calendar_day",
        "data": [
            {
                "Day": "02",
                "Mean_Return": 0.44,
                "Positive_Pct": 54.55
            },
            {
                "Day": "03",
                "Mean_Return": 0.18,
                "Positive_Pct": 46.67
            },
            {
                "Day": "04",
                "Mean_Return": 0.17,
                "Positive_Pct": 60.0
            }
            ...
    ]
  }
}
```

### 1.9 One Dollar Curve

```
GET /seasonality/one-dollar-curve
```

Growth of $1 invested from a specific trading day each year.

**Extra Parameters:**


| Name         | Type    | Default                    | Description                                      |
| ------------ | ------- | -------------------------- | ------------------------------------------------ |
| entry_day    | integer | current year's trading day | Entry trading day of year (1-252)                |
| holding_days | integer | 63                         | Number of trading days to hold                   |
| exit_day     | integer | entry + holding            | Exit trading day (overrides holding_days if set) |


**Request:**

```
GET /seasonality/one-dollar-curve?ticker=SPY&holding_days=63&start_year=2006&end_year=2026
```

**Response:**

```json
{
    "code": 200,
    "data": {
        "entry_trading_day": 91,
        "exit_trading_day": 154,
        "holding_days": 63,
        "data": [
            {
                "Date": "2006-01-03",
                "Equity": 1.0
            },
            {
                "Date": "2006-01-04",
                "Equity": 1.0
            },
            {
                "Date": "2006-01-05",
                "Equity": 1.0
            }
            ...
    ]
  }
}
```

### 1.10 All-in-One Endpoint

```
GET /seasonality
```

Returns all (or selected) features in a single response. Use `features` param to specify which to include (comma-separated, default: all).

**Extra Parameters:**


| Name         | Type    | Default            | Description                                     |
| ------------ | ------- | ------------------ | ----------------------------------------------- |
| features     | string  | all                | Comma-separated feature names (see table below) |
| holiday_name | string  | nearest holiday    | Holiday name                                    |
| shift        | integer | 5                  | Days offset                                     |
| target_month | string  | current month      | Target month name                               |
| category     | string  | calendar_day       | calendar_day / trading_day                      |
| month        | string  | current month      | Custom month number                             |
| day          | string  | current day        | Custom day number                               |
| entry_day    | integer | current year's day | $1 curve entry trading day                      |
| holding_days | integer | 63                 | $1 curve holding days                           |
| exit_day     | integer | entry + holding    | $1 curve exit trading day                       |


**Available Features** (feature name matches standalone endpoint path):


| Feature                              | Endpoint                                              |
| ------------------------------------ | ----------------------------------------------------- |
| `performance-by-week`                | `GET /seasonality/performance-by-week`                |
| `performance-by-month`               | `GET /seasonality/performance-by-month`               |
| `performance-around-holiday`         | `GET /seasonality/performance-around-holiday`         |
| `performance-by-day-of-single-month` | `GET /seasonality/performance-by-day-of-single-month` |
| `performance-around-specific-days`   | `GET /seasonality/performance-around-specific-days`   |
| `performance-by-day-of-month`        | `GET /seasonality/performance-by-day-of-month`        |
| `performance-by-day-of-year`         | `GET /seasonality/performance-by-day-of-year`         |
| `one-dollar-curve`                   | `GET /seasonality/one-dollar-curve`                   |


**Request:**

```
GET /seasonality?ticker=SPY&features=performance-by-week,performance-by-month
```

**Response:**

```json
{
    "code": 200,
    "data": {
        "performance-by-week": {
            "meta": {
                "description": "Performance by day of the week"
            },
            "data": [
                {
                    "Weekday": "Monday",
                    "Mean_Return": 0.03,
                    "Positive_Pct": 55.35
                },
                {
                    "Weekday": "Tuesday",
                    "Mean_Return": 0.09,
                    "Positive_Pct": 53.41
                },
                {
                    "Weekday": "Wednesday",
                    "Mean_Return": 0.08,
                    "Positive_Pct": 57.48
                }
                ...
            ]
        },
        "performance-by-month": {
            "meta": {
                "description": "Average performance per month"
            },
            "data": [
                {
                    "MonthName": "January",
                    "Mean_Return": 0.02,
                    "Positive_Pct": 55.42
                },
                {
                    "MonthName": "February",
                    "Mean_Return": 0.01,
                    "Positive_Pct": 56.33
                },
                {
                    "MonthName": "March",
                    "Mean_Return": 0.03,
                    "Positive_Pct": 50.33
                }
                ...
            ]
        }
    }
}
```

## 2. Symbol Correlation

Calculate correlation matrix and rolling correlation between multiple symbols. To view it on our website, please click [here](https://btv2.sentimentrader.com/cpm/symbol).

### Endpoint

```
POST /symbol_corr
```

> Supports both **JSON** (`application/json`) and **Form Data** (`x-www-form-urlencoded` / `multipart/form-data`).

symbol_corr

### Request Body (JSON)

```json
{
  "benchmark": "SPX",
  "stock_comparison": ["AAPL", "MSFT"],
  "start_date": "2022-01-01",
  "end_date": "2023-01-01",
  "roll_window": 21
}
```

### Parameters


| Name             | Type    | Required | Description                                              | Example          |
| ---------------- | ------- | -------- | -------------------------------------------------------- | ---------------- |
| benchmark        | string  | Yes      | Benchmark symbol                                         | "SPX"            |
| stock_comparison | array   | Yes      | Comparison symbols (JSON array)                          | ["AAPL", "MSFT"] |
| start_date       | string  | Yes      | Start date (YYYY-MM-DD)                                  | "2022-01-01"     |
| end_date         | string  | Yes      | End date (YYYY-MM-DD)                                    | "2023-01-01"     |
| roll_window      | integer | No       | Rolling window (trading days, ≥21 and ≤252, default: 21) | 21               |


### Form Data (Postman Bulk Edit)

```
benchmark:SPX
stock_comparison:["AAPL","MSFT"]
start_date:2022-01-01
end_date:2023-01-01
roll_window:21
```

#### Response Example

```json
{
    "code": 211,
    "data": {
        "corr_matrix": [
            {
                "index": "SPX",
                "SPX": 1.0,
                "AAPL": 0.89,
                "MSFT": 0.88
            },
            {
                "index": "AAPL",
                "SPX": 0.89,
                "AAPL": 1.0,
                "MSFT": 0.82
            },
            {
                "index": "MSFT",
                "SPX": 0.88,
                "AAPL": 0.82,
                "MSFT": 1.0
            }
        ],
        "corr_roll": [
            {
                "Date": "2022-02-02T00:00:00",
                "AAPL": 0.86,
                "MSFT": 0.72,
                "stock_price": 4589.38
            },
            {
                "Date": "2022-02-03T00:00:00",
                "AAPL": 0.86,
                "MSFT": 0.77,
                "stock_price": 4477.44
            },
            {
                "Date": "2022-02-04T00:00:00",
                "AAPL": 0.83,
                "MSFT": 0.75,
                "stock_price": 4500.53
            }
            ...
    ]
  }
}
```

---

## 3. Asset Correlation

Calculate correlation between broad assets. To view it on our website, please click [here](https://btv2.sentimentrader.com/cpm/asset).

asset_corr


| Symbol | Name                                                |
| ------ | --------------------------------------------------- |
| `IVV`  | iShares Core S&P 500 ETF                            |
| `IJH`  | iShares Core S&P Mid-Cap ETF                        |
| `IJR`  | iShares Core S&P Small-Cap ETF                      |
| `EFA`  | iShares MSCI EAFE ETF                               |
| `SCZ`  | iShares MSCI EAFE Small-Cap ETF                     |
| `EEM`  | iShares MSCI Emerging Markets ETF                   |
| `AGG`  | iShares Core US Aggregate Bond ETF                  |
| `SHY`  | iShares 1-3 Year Treasury Bond ETF                  |
| `IEF`  | iShares 7-10 Year Treasury Bond ETF                 |
| `TLT`  | iShares 20+ Year Treasury Bond ETF                  |
| `TIP`  | iShares TIPS Bond ETF                               |
| `LQD`  | iShares iBoxx $ Investment Grade Corporate Bond ETF |
| `VNQ`  | Vanguard Real Estate Index Fund ETF                 |
| `GLD`  | SPDR Gold Shares                                    |
| `DBC`  | Invesco DB Commodity Index Tracking Fund            |
| `HYG`  | iShares iBoxx $ High Yield Corporate Bond ETF       |
| `USO`  | United States Oil Fund                              |
| `DXY`  | US Dollar Index                                     |


### Endpoint

```
POST /asset_corr
```

> Supports both **JSON** (`application/json`) and **Form Data** (`x-www-form-urlencoded` / `multipart/form-data`).

### Request Body (JSON)

```json
{
  "start_date": "2020-01-01",
  "end_date": "2021-01-01"
}
```

### Parameters


| Name       | Type   | Required | Description             | Example      |
| ---------- | ------ | -------- | ----------------------- | ------------ |
| start_date | string | Yes      | Start date (YYYY-MM-DD) | "2020-01-01" |
| end_date   | string | Yes      | End date (YYYY-MM-DD)   | "2021-01-01" |


### Form Data (Postman Bulk Edit)

```
start_date:2020-01-01
end_date:2021-01-01
```

#### Response Example

```json
{
    "code": 211,
    "data": {
        "start_date": "2020-01-01",
        "end_date": "2021-01-01",
        "corr_info": [...]
  }
}
```

---

## 4. Pattern Correlation

Calculate correlation (0-100) between two historical price patterns. To view it on our website, please click [here](https://btv2.sentimentrader.com/cpm/pattern).

### Endpoint

```
POST /pattern_corr
```

> Supports both **JSON** (`application/json`) and **Form Data** (`x-www-form-urlencoded` / `multipart/form-data`).

pattern_corr

### Request Body (JSON)

```json
{
  "referenceSymbol": "SPX",
  "referenceStartDate": "2024-01-01",
  "referenceEndDate": "2024-12-31",
  "comparisonSymbol": "AAPL",
  "comparisonStartDate": "2025-01-01",
  "comparisonEndDate": "2025-12-31"
}
```

### Parameters


| Name                | Type   | Required | Description                                | Example      |
| ------------------- | ------ | -------- | ------------------------------------------ | ------------ |
| referenceSymbol     | string | Yes      | Reference symbol                           | "SPX"        |
| referenceStartDate  | string | Yes      | Reference pattern start date (YYYY-MM-DD)  | "2024-01-01" |
| referenceEndDate    | string | Yes      | Reference pattern end date (YYYY-MM-DD)    | "2024-12-31" |
| comparisonSymbol    | string | Yes      | Comparison symbol                          | "AAPL"       |
| comparisonStartDate | string | Yes      | Comparison pattern start date (YYYY-MM-DD) | "2025-01-01" |
| comparisonEndDate   | string | Yes      | Comparison pattern end date (YYYY-MM-DD)   | "2025-12-31" |


### Form Data (Postman Bulk Edit)

```
referenceSymbol:SPX
referenceStartDate:2024-01-01
referenceEndDate:2024-12-31
comparisonSymbol:AAPL
comparisonStartDate:2025-01-01
comparisonEndDate:2025-12-31
```

#### Response Example

```json
{
    "code": 211,
    "data": {
        "pattern_corr": 80
    }
}
```

---

## 5. Symbol Beta

Calculate rolling Beta values of symbols vs benchmark.

Deconstruct risk transmission through correlation and rolling volatility data. Gain quantitative perspectives on asset-level risk exposure and strategic hedging. To view it on our website, please click [here](https://btv2.sentimentrader.com/cpm/transmission).

#### Calculation Methodology

The rolling Beta is computed using its fundamental mathematical components: the rolling Pearson correlation (ρ) multiplied by the ratio of the asset's rolling volatility (σ) to the benchmark's volatility:

Track historical Beta to dynamically classify an asset's behavior as Aggressive (β > 1), Defensive (0 < β < 1), or Inverse (β < 0).

### Endpoint

```
POST /symbol_beta
```

> Supports both **JSON** (`application/json`) and **Form Data** (`x-www-form-urlencoded` / `multipart/form-data`).

symbol_beta

### Request Body (JSON)

```json
{
  "benchmark": "SPX",
  "stock_comparison": ["AAPL"],
  "start_date": "2022-01-01",
  "end_date": "2023-01-01",
  "roll_window": 21
}
```

### Parameters


| Name             | Type    | Required | Description                                | Example      |
| ---------------- | ------- | -------- | ------------------------------------------ | ------------ |
| benchmark        | string  | Yes      | Benchmark symbol                           | "SPX"        |
| stock_comparison | array   | Yes      | Comparison symbols (JSON array)            | ["AAPL"]     |
| start_date       | string  | Yes      | Start date (YYYY-MM-DD)                    | "2022-01-01" |
| end_date         | string  | Yes      | End date (YYYY-MM-DD)                      | "2023-01-01" |
| roll_window      | integer | No       | Rolling window (trading days, default: 21) | 21           |


### Form Data (Postman Bulk Edit)

```
benchmark:SPX
stock_comparison:["AAPL"]
start_date:2022-01-01
end_date:2023-01-01
roll_window:21
```

#### Response Example

```json
{
    "code": 211,
    "data": {
        "beta_roll": [
            {
                "Date": "2022-02-02T00:00:00",
                "AAPL": 1.48,
                "AAPL_price": 175.84,
                "stock_price": 4589.38
            },
            {
                "Date": "2022-02-03T00:00:00",
                "AAPL": 1.37,
                "AAPL_price": 172.9,
                "stock_price": 4477.44
            },
            {
                "Date": "2022-02-04T00:00:00",
                "AAPL": 1.33,
                "AAPL_price": 172.39,
                "stock_price": 4500.53
            }
            ...
    ]
  }
}
```

---

## 6. CPM (Correlation Pattern Match)

Correlation Pattern Match. Uses pre-defined pattern templates or custom price patterns to find similar historical patterns. Two endpoints available: **scan-only** (returns matching dates) and **full backtest** (returns trading results). To view it on our website, please click [here](https://btv2.sentimentrader.com/cpm/results).

cpm

### Common Parameters

Shared between `/cpm/scan` and `/cpm/scan_with_backtest`:


| Name            | Type    | Required | Description                                                                                                                       | Example                                                      |
| --------------- | ------- | -------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| symbol          | string  | Yes      | Target ticker symbol                                                                                                              | "SPX"                                                        |
| corr_per        | integer | Yes      | Minimum correlation percentage (0-100). Effective range: 75-100.                                                                  | 90                                                           |
| time_in_market  | integer | Yes      | Holding bars (days) after pattern match. Range: 3-252.                                                                            | 21                                                           |
| start_date      | string  | No       | Pattern template start (YYYY-MM-DD). **Required in Customize mode.** In Common Pattern mode, defaults to `2026-01-01` if omitted. | "2024-12-16"                                                 |
| end_date        | string  | No       | Pattern template end (YYYY-MM-DD). **Required in Customize mode.** In Common Pattern mode, defaults to `2026-12-31` if omitted.   | "2025-01-17"                                                 |
| timeframe       | string  | No       | Data frequency                                                                                                                    | `Daily`, `Weekly`, `Monthly` (default: `Daily`)              |
| lookback_period | string  | No       | Historical lookback range (years). `All` for entire history.                                                                      | `20`, `10`, `All` (default: `20`)                            |
| ma              | integer | No       | Moving average period. Only effective when `ma_condition != 0`. Range: 1-252.                                                     | 200                                                          |
| ma_condition    | integer | No       | Moving average filter                                                                                                             | `0` (None), `1` (Close > MA), `2` (Close < MA). Default: `0` |
| direction       | string  | No       | Trade direction                                                                                                                   | `Long` (default), `Short`                                    |
| system_pattern  | string  | No       | Pre-defined pattern template. When set, `start_date` and `end_date` are ignored.                                                  | `head_and_shoulder_bottom`                                   |
| exclude_overlap | integer | No       | Exclude overlapping signals                                                                                                       | `1` (exclude, default), `0` (keep)                           |
| name            | string  | No       | Backtest identifier name (only used in full backtest)                                                                             | `""`                                                         |


### Two Pattern Modes

**Customize Mode (default)**

- Do **not** set `system_pattern`
- Must provide `start_date` and `end_date` - the engine extracts the price pattern from this date range and scans for similar patterns

**Common Pattern (system preset)**

- Set `system_pattern` to one of the pre-defined patterns below
- `start_date` and `end_date` are ignored

### Predefined Patterns


| Pattern                    | Name                      |
| -------------------------- | ------------------------- |
| `head_and_shoulder_top`    | Head and Shoulders Top    |
| `head_and_shoulder_bottom` | Head and Shoulders Bottom |
| `double_top`               | Double Top                |
| `double_bottom`            | Double Bottom             |
| `triple_tap`               | Triple Tap                |
| `rounding_bottom`          | Rounding Bottom           |
| `ascending_channel`        | Ascending Channel         |
| `descending_channel`       | Descending Channel        |


### Get Predefined Patterns

```
GET /cpm/get-predefined-patterns
```

**Request:**

```json
{
    "patterns": [
        "head_and_shoulder_top",
        "head_and_shoulder_bottom",
        "double_top",
        "double_bottom",
        "triple_tap",
        "rounding_bottom",
        "ascending_channel",
        "descending_channel"
    ]
}
```

---

### 6.1 Scan Only (No Backtest)

```
POST /cpm/scan
```

Find matching pattern dates only - **no backtest**. Faster response, use this to check what matches before running a full backtest.

> Supports both **JSON** and **Form Data**.

**Request:**

```json
{
  "symbol": "SPX",
  "corr_per": 90,
  "time_in_market": 21,
  "system_pattern": "head_and_shoulder_bottom",
  "timeframe": "Daily",
  "lookback_period": "20",
  "ma": 200,
  "ma_condition": 0,
  "direction": "Long",
  "exclude_overlap": 1
}
```

**Response:**

```json
{
    "code": 200,
    "msg": "Found matching patterns!",
    "data": {
        "count": 24,
        "patterns": [
            {
                "StartDate": "2009-02-24",
                "EndDate": "2009-03-18",
                "Corr": 0.8349,
                "Close": 794.35,
                "BarsNum": 17
            },
            {
                "StartDate": "2009-09-22",
                "EndDate": "2009-10-14",
                "Corr": 0.8365,
                "Close": 1092.02,
                "BarsNum": 17
            },
            {
                "StartDate": "2010-06-21",
                "EndDate": "2010-07-14",
                "Corr": 0.9116,
                "Close": 1095.17,
                "BarsNum": 17
            }
            ...
    ]
  }
}
```

### 6.2 Full Backtest

```
POST /cpm/scan_with_backtest
```

Full correlation pattern match with backtesting. Finds similar historical patterns and returns detailed trading performance.

> Supports both **JSON** and **Form Data**.

**Request (Common Pattern mode):**

```json
{
  "symbol": "SPX",
  "corr_per": 90,
  "time_in_market": 21,
  "system_pattern": "head_and_shoulder_bottom",
  "timeframe": "Daily",
  "lookback_period": "20",
  "ma": 200,
  "ma_condition": 0,
  "direction": "Long",
  "exclude_overlap": 1,
  "name": ""
}
```

**Request (Customize Pattern mode):**

```json
{
  "symbol": "SPX",
  "start_date": "2024-12-16",
  "end_date": "2025-01-17",
  "corr_per": 90,
  "time_in_market": 21,
  "timeframe": "Daily",
  "lookback_period": "20",
  "ma": 200,
  "ma_condition": 0,
  "direction": "Long",
  "exclude_overlap": 1,
  "name": ""
}
```

**Response:**

```json
{
    "code": 200,
    "msg": "Finish CPM!",
    "data": {
        "count": 24,
        "patterns": [
            {
                "StartDate": "2009-02-24",
                "EndDate": "2009-03-18",
                "Corr": 0.8349,
                "Close": 794.35,
                "BarsNum": 17
            },
            ...
        ],
        "backtest_info": {
            "TOTAL RETURN": 34.41,
            "MEDIAN RETURN": 1.56,
            "AVERAGE RETURN": 1.43,
            "WIN RATE": 66.67,
            "AVERAGE WIN": 3.62,
            "AVERAGE LOSS": -2.95,
            "TOTAL TRADES": 24,
            "TOTAL POSITIVE": 16,
            "TOTAL NEGATIVE": 8,
            "BUY & HOLD": 486.72,
            "TIME IN MARKET": 9.84,
            "trades": [
                {
                    "StartDate": "2009-02-24",
                    "EndDate": "2009-03-18",
                    "Corr": 0.8349,
                    "Close": 794.35,
                    "BarsNum": 17,
                    "EachReturn": 9.47,
                    "ExitDate": "2009-04-17",
                    "ExitPrice": 869.6,
                    "MaxGain": 9.47,
                    "MaxLoss": -3.25,
                    "MarketCondition": ["Bull", "Rec"]
                },
                ...
            ]
        }
    }
}
```

## 7. Smart Stock Scanner

Get latest AI Scanner picks, signals, and backtest information. To view it on our website, please click [here](https://btv2.sentimentrader.com/scannerai).

Our Smart Stock Scanner is updated nightly by 11:40 PM Eastern Time. This system is designed to provide you with a list of stocks that have triggered a "Signal-for-Action", worthy of consideration for trading at the opening of the next market day. Currently, our system can scan the 1500 S&P stocks. We will announce when additional stocks from other market indices are included. 

scanner

### 7.1 Get Predefined Signals

```
GET /smart-stock-scanner/get-predefined-signals
```

Returns all available scanner signals with names, descriptions, and categories.

#### Response Example

```json
{
    "code": 200,
    "data": {
        "signals": [
            {"name": "MA", "category": "Technical Indicator", "description": "..."},
            {"name": "RSI", "category": "Technical Indicator", "description": "..."},
            ...
        ],
        "categories": {
            "Technical Indicator": [{"name": "MA", "description": "..."}, ...],
            "Candlestick Pattern": [...],
            "Optix Signal": [...],
            "CPM Pattern": [...],
            "High/Low Signal": [...],
            "Trend Score": [...]
        }
    }
}
```

### 7.2 Signal Descriptions

**Technical Indicators (8):**

- `MA` - This strategy utilizes the crossover of Symbol Closes and moving averages as trading signals. It can further specify the direction of trades and operating rules, such as determining long signals after a golden cross.
- `MAGap` - This strategy determines trading signals by comparing the difference between the moving average of the current day and the previous day. It can further specify the direction of trades and operating rules, such as determining long signals after a golden cross.
- `MACDHist` - This strategy uses the crossover signals of the MACD histogram as trading signals. It can further specify the direction of trades and operating rules, such as determining long signals after a golden cross.
- `MACDHistGap` - This strategy determines trading signals by comparing the difference between the MACDHist and the previous day's value. It can further specify the direction of trades and operating rules, such as determining long signals after a golden cross and short signals after a death cross.
- `RSI` - When the RSI indicator forms a golden cross above 35, it suggests that the indicator is about to recover from an oversold state to the midpoint, indicating a potential long signal. RSI can reflect whether a stock is in an overbought or oversold condition but should be used in conjunction with the trend analysis.
- `PriceBreakout` - When the Symbol Close of a stock ranks above 0 in relation to the Symbol Closes of the past 21 trading days, a golden cross occurs, indicating an upward breakout and generating a long signal. This suggests that the stock's price has entered a breakout phase and is likely to continue rising.
- `HighPoints` - When the highest price of a stock ranks above 100 in relation to the highest prices of the past 13 trading days (higher stock prices correspond to higher rankings), it forms a 13-day new high and generates a long signal. This indicates that the stock is experiencing a positive breakthrough and is in an upward trend.
- `LowPoints` - When the lowest price of a stock ranks below 0 in relation to the lowest prices of the past 13 trading days, it forms a 13-day new low and generates a short signal. This indicates that the stock is in a downtrend and can be shorted.

**Candlestick Patterns (4):**

- `Hammer followed by a rise` - If the previous day's candlestick shows a long lower shadow, indicating support at the bottom, a long signal is generated when the price rises above a certain threshold after the opening.
- `Shooting Star followed by a fall` - If the previous day's candlestick shows a long upper shadow, indicating resistance at the top, a short signal is generated when the price falls below a certain threshold after the opening.
- `UpTrend Pattern` -
- `DownTrend Pattern` -

**Optix Signals (7):**

- `Optix #1` - Symbol Close > its' MA200 and Optix MA5 < 35
- `Optix #2` - Symbol Close > its' MA200 and Optix < 30
- `Optix #3` - Optix MA10 < 30 and Optix < 20
- `Optix #4` - Optix CrossBelow 0.5
- `Optix #5` - Symbol Close > MA200 and Optix MA5 > 43 After Below 35
- `Optix #6` - Symbol Close > MA200 and Optix MA10 > 43 After Below 35
- `Optix #7` - Symbol Close > MA200 and Optix > 43 After Below 30

**CPM Patterns (8):**

- `Head and Shoulders Top` - The stock price rises from the left shoulder to a peak, falls back to the support level, then rises higher to form a head, and then falls back to the support level again. Afterwards, the price rises to the height of the left shoulder to form the right shoulder, followed by a significant decline, breaking through the bottom of the pattern and continuing to decline. Head and shoulders tops are typical bear market signals.
- `Head and Shoulders Bottom` - Usually formed after a sharp market decline, indicating a market reversal. The pattern consists of the left shoulder, head, right shoulder, and neckline. The middle valley (head) is the deepest, while the front and back valleys (left and right shoulders) are shallower and almost symmetrical, forming a head and shoulders bottom shape.
- `Double Top` - Composed of two similar high points, shaped like the letter 'M'. The formation of a double top pattern is a reversal signal, indicating that prices will fall.
- `Double Bottom` - Also known as a W bottom, formed when the low points of a stock price's two consecutive declines are roughly the same. It is a bullish reversal pattern.
- `Triple Tap` - Triple Tap refers to a scenario where stocks or other assets exhibit repeated bounces off the support line (the lower boundary of the price range). This pattern is often seen as a positive signal that stock prices are experiencing strong buying support near the support line. By observing this pattern, investors may perceive the support line as an important price level that may have a positive impact on prices and may be a suitable buying opportunity.
- `Rounding Bottom` - Rounding bottom is a chart pattern that's used in technical analysis. It's identified by a series of price movements that graphically form the shape of a 'U'. Rounding bottoms are found at the end of extended downward trends and signify a reversal in long-term price movements.
- `Ascending Channel` - Ascending channel is the price action contained between upward sloping parallel lines. Higher highs and higher lows characterize this price pattern. Before traders take a short position when price breaks below the lower channel line of an ascending channel, they should look for other signs that show weakness in the pattern.
- `Descending Channel` - Descending channel is a chart pattern that indicates a downward trend in a security's price. Visually, a descending channel angles downward, from a high point to a lower point. The idea behind the descending channel is that once established, it may signify a continuation of lower high and low prices. Once the trendlines are solid and extended, traders can get a sense of points of price support and resistance.

**High/Low Signals (8):**

- `Symbol All-Time High` - Symbol All-Time High is the highest Symbol Close a symbol has reached in its trading history. Symbols that hit all-time high are often viewed as positive indicators, as it shows that investor confidence and demand for the symbol is continuing to grow.
- `Symbol All-Time Low` - Symbol All-Time Low refers to the lowest Symbol Close the symbol has ever traded at over its entire history. It indicates the symbol has lost significant value compared to its past performance. Investors view all-time low as a sign of deep trouble.
- `Symbol 52-Week High` - Symbol 52-Week High is the highest Symbol Close at which a symbol has traded in the last 52-Week (1 year). A symbol hitting a new 52-week high is often seen as a positive technical indicator that the symbol is gaining momentum and is in an uptrend.
- `Symbol 52-Week Low` - Symbol 52-Week Low is the lowest Symbol Close at which a symbol has traded in the past 52-Week (1 year). Symbols trading at or near 52-week lows are generally considered to be in a downtrend or under significant selling pressure. 52-week lows can trigger technical sell signals and further downward momentum as investors try to cut their losses.
- `Symbol 4-Week High` - Symbol 4-Week High refers to the highest Symbol Close at which a symbol has traded in the last 4-Week (1 month). It is a shorter-term technical indicator that gives an idea of a symbol's recent price performance. Symbols that make new four-week highs are often seen as having positive short-term momentum because they are trading at the highest price levels of the past month.
- `Symbol 4-Week Low` - Symbol 4-Week Low is the lowest Symbol Close at which a symbol has traded in the past 4-Week (1 month). Tracking whether a symbol is near its 4-week low gives an idea of how weak the symbol's recent price has been compared to the past month. Symbols trading at or near 4-week lows are usually considered to be under short-term selling pressure or in a recent downtrend.
- `Symbol 13-Week High` - Symbol 13-Week High is the highest Symbol Close at which a symbol has traded in the past 13-Week (3 months). Symbols that make new 13-week high are often seen as having positive medium-term momentum because they are trading at their highest levels of the past quarter. A new 13-week high can be a bullish signal that a symbol is in an uptrend.
- `Symbol 13-Week Low` - Symbol 13-Week Low refers to the lowest Symbol Close a symbol has traded at over the past 13-Week (3 months). Symbols trading at or near their 13-week lows are often seen as being in a medium-term downtrend or under selling pressure. The 13-week low gives a longer-term view on a symbol's recent price weakness. Hitting a new 13-week low can be a bearish signal, suggesting the symbol is in a downward trend.

**Trend Score (2):**

- `Trend Score Breakout` - Signal triggers when the Score rises above 7, indicating a high-conviction bullish trend.
- `Trend Score Breakdown` - Signal triggers when the Score falls below 3, indicating a high-conviction bearish trend.

---

### 7.3 Single Ticker Scanner

```
GET /smart-stock-scanner/single/{ticker}
```

Get AI Scanner picks for a single ticker. Backtest info is optional.

#### Path Parameters


| Name   | Type   | Required | Description  | Example |
| ------ | ------ | -------- | ------------ | ------- |
| ticker | string | Yes      | Stock symbol | AAPL    |


#### Query Parameters


| Name             | Type    | Required | Description                                                              | Example      |
| ---------------- | ------- | -------- | ------------------------------------------------------------------------ | ------------ |
| start_date       | string  | No       | Filter start date (optional, default: most recent US market trading day) | "2025-01-01" |
| end_date         | string  | No       | Filter end date (optional)                                               | "2025-06-01" |
| include_backtest | boolean | No       | Include backtest info (default: false)                                   | false        |


## Important: Scanner Signal Statistics vs Scanner Backtest

The `include_backtest=true` parameter does NOT run a Scanner Backtest.

It only attaches historical statistics for the individual scanner signal.

Example:

GET /smart-stock-scanner/single/AAPL?include_backtest=true

returns:

```json
{
  "backtest_info": {
    "AnnualReturn": 2.86,
    "TradeNumber": 72,
    ...
  }
}
```

#### Response Example (with backtest)

```json
{
    "code": 200,
    "data": {
        "as_of_date": "2026-05-15",
        "ticker": "AAPL",
        "scanner_data": [
            {
                "id": 383435,
                "Date": "2026-05-15",
                "Symbol": "AAPL",
                "Category": "SwingAI",
                "Close": 300.23,
                "Market": "Uptrend",
                "Direction": "Long",
                "TimingToEntry": null,
                "RV": null,
                "Corr": null,
                "_Signal": "Symbol All-Time High",
                "TimeInMarket": "8",
                "ProfitTarget": "4",
                "StopLoss": "5",
                "Alloc": "0.29",
                "WinRate": "58",
                "SignalStrength": null,
                "AvgWin": 4.13,
                "AvgLoss": 2.84,
                "TradeNumber": 72,
                "Z_Score": 0.82,
                "ExpectedReturn": 0.22,
                "AnnualReturn": 2.86,
                "MedianReturn": 0.81,
                "AvgReturn": 0.45,
                "StdDev": 3.63,
                "MaxRisk": 17.51,
                "Type": "Stock",
                "SharpeRatio": 0.25,
                "TrendScore": 10,
                "RelTrendScore": 10,
                "Optix": 72.0952,
                "PctChange": 0.68,
                "backtest_info": {
                    "id": 113542,
                    "date": "2026-05-15",
                    "Direction": "Long",
                    "Symbol": "AAPL",
                    "_Signal": "Symbol All-Time High",
                    "Market": "Uptrend",
                    "capital_alloc": null,
                    "TotalReturn": null,
                    "AnnualReturn": 2.86,
                    "DrawDown": null,
                    "TradeNumber": 72
                    ...
                }
            }
        ]
    }
}
```

> With `include_backtest=true`, each item also includes a `backtest_info` field.

---

### 7.4 All Tickers Latest Day Scanner

```
GET /smart-stock-scanner/latest-day-all
```

Get AI Scanner picks for all tickers on the latest trading day. Backtest info is optional.

#### Query Parameters


| Name             | Type    | Required | Description                                                          | Example      |
| ---------------- | ------- | -------- | -------------------------------------------------------------------- | ------------ |
| ticker           | string  | No       | Filter by single ticker (optional, returns all if omitted)           | "SPY"        |
| date             | string  | No       | Specific date (optional, default: most recent US market trading day) | "2025-05-12" |
| category         | string  | No       | AI category: SwingAI / MidTermAI (default: SwingAI)                  | "SwingAI"    |
| include_backtest | boolean | No       | Include backtest info (default: false)                               | false        |


#### Response Example (default: no backtest)

```json
{
    "code": 200,
    "data": {
        "as_of_date": "2026-05-13",
        "tickers": [
            "AAPL",
            "AIR",
            "ALGN"
            ...
        ],
        "count": 62,
        "scanner_data": [
            {
                "id": 383246,
                "Date": "2026-05-13",
                "Symbol": "AAPL",
                "Category": "SwingAI",
                "Close": 298.87,
                "Market": "Uptrend",
                "Direction": "Long",
                "TimingToEntry": null,
                "RV": null,
                "Corr": null,
                "_Signal": "MACDHistGap",
                "TimeInMarket": "19",
                "ProfitTarget": "6",
                "StopLoss": "4",
                "Alloc": "0.21",
                "WinRate": "56",
                "SignalStrength": null,
                "AvgWin": 6.24,
                "AvgLoss": 4.92,
                "TradeNumber": 142,
                "Z_Score": 2.28,
                "ExpectedReturn": 1.6,
                "AnnualReturn": 7.32,
                "MedianReturn": 1.7,
                "AvgReturn": 0.83,
                "StdDev": 5.28,
                "MaxRisk": 30.34,
                "Type": "Stock",
                "SharpeRatio": 0.44,
                "TrendScore": 9,
                "RelTrendScore": 8,
                "Optix": 80.0549,
                "PctChange": 1.38
            }
            ...
        ]
    }
}
```

> With `include_backtest=true`, each item also includes a `backtest_info` field.

---

---

## 8. Smart Scanner Backtest

AI Scanner signal backtest engine. Scans for trading signals, filters candidates, and runs backtests on matched trades. To view it on our website, please click [here](https://btv2.sentimentrader.com/scannerai/backtest).

> See [Smart Stock Scanner](#7-smart-stock-scanner) for available signals and descriptions.

scanner-backtest

### Backtest Endpoint

```
POST /smart-scanner-backtest
```

> Supports both **JSON** (`application/json`) and **Form Data** (`x-www-form-urlencoded` / `multipart/form-data`).

### Request Body (JSON)

```json
{
  "name": "test_backtest",
  "total_capital": 1000000,
  "commission": 0.0,
  "rank_condition": "StdDev",
  "start_date": "2026-03-23",
  "end_date": "2026-04-23",
  "find_type": "stock/etf",
  "signals": ["All"],
  "long_short_ratio": "1.0/0.0",
  "profit_target_range": "8-30",
  "stop_loss_range": "6-15",
  "time_in_market_range": "5-34",
  "trend_range": "0-10",
  "reltrend_range": "0-10",
  "optix_range": "0-100",
  "daily_limit": 3,
  "capital_allocate": "Kelly"
}
```

### Form Data (Postman Bulk Edit)

```
name:test_backtest
total_capital:1000000
commission:0
rank_condition:StdDev
start_date:2025-10-23
end_date:2026-04-23
find_type:stock/etf
signals:["All"]
long_short_ratio:1.0/0.0
profit_target_range:8-30
stop_loss_range:6-15
time_in_market_range:5-34
trend_range:0-10
reltrend_range:0-10
optix_range:0-100
daily_limit:3
capital_allocate:Kelly
```

### Parameters


| Name                 | Type         | Required | Description                                                                                                                  | Example        |
| -------------------- | ------------ | -------- | ---------------------------------------------------------------------------------------------------------------------------- | -------------- |
| start_date           | string       | Yes      | Backtest start date (YYYY-MM-DD)                                                                                             | `"2025-10-23"` |
| end_date             | string       | Yes      | Backtest end date (YYYY-MM-DD)                                                                                               | `"2026-04-23"` |
| find_type            | string       | Yes      | Security type to scan. Use "/" to combine multiple.                                                                          | `stock/etf`    |
| signals              | array        | Yes      | Signal filters. `["All"]` enables all signals, or specify individual signal names.                                           | `["All"]`      |
| total_capital        | float        | Yes      | Total portfolio capital                                                                                                      | `1000000`      |
| long_short_ratio     | string       | Yes      | Long/short allocation ratio, format: `long/short`                                                                            | `1.0/0.0`      |
| commission           | float        | No       | Commission percentage (default: 0)                                                                                           | `0.0`          |
| name                 | string       | No       | Backtest name                                                                                                                | `"test"`       |
| profit_target_range  | string       | No       | Take profit range, format: `min-max` percentages. If user provides a single value, treat it as `0-value`, not `value-value`. | `"0-10"`       |
| stop_loss_range      | string       | No       | Stop loss range, format: `min-max` percentages. If user provides a single value, treat it as `0-value`, not `value-value`.   | `"0-5"`        |
| time_in_market_range | string       | No       | Holding period range, format: `min-max` days. If user provides a single value, treat it as `0-value`, not `value-value`.     | `"0-19"`       |
| trend_range          | string       | No       | TrendScore filter range, format: `min-max`                                                                                   | `0-10`         |
| reltrend_range       | string       | No       | RelTrendScore filter range, format: `min-max`                                                                                | `0-10`         |
| optix_range          | string       | No       | Optix indicator filter range, format: `min-max`                                                                              | `0-100`        |
| capital_allocate     | string/float | No       | Capital allocation strategy: `Kelly` or a fixed ratio                                                                        | `Kelly`        |
| daily_limit          | integer      | No       | Maximum trades per day (default: 3)                                                                                          | `3`            |
| rank_condition       | string       | No       | Daily candidate sorting metric (default: `StdDev`)                                                                           | `StdDev`       |


> **Note:** `start_date`, `end_date`, `find_type`, `signals`, `total_capital`, and `long_short_ratio` are required. All other parameters are optional with sensible defaults.

### Parameter Details

#### Rank Condition (`rank_condition`)


| Value             | Description                |
| ----------------- | -------------------------- |
| `WinRate`         | Sort by win rate           |
| `Z_Score`         | Sort by Z-Score            |
| `StdDev`          | Sort by standard deviation |
| `Expected Return` | Sort by expected return    |
| `SharpeRatio`     | Sort by Sharpe ratio       |


#### Type (`find_type`)


| Value       | Description                |
| ----------- | -------------------------- |
| `stock`     | Stocks only                |
| `etf`       | ETFs only                  |
| `stock/etf` | Both (use "/" to separate) |


#### Signals (`signals`)

JSON array of signal names. `["All"]` means all signals enabled.
See [Smart Stock Scanner → Signal Descriptions](#72-signal-descriptions) for the full list.

#### Risk Control


| Field                  | Format    | Example  | Description              |
| ---------------------- | --------- | -------- | ------------------------ |
| `profit_target_range`  | `min-max` | `"8-30"` | Take profit 8%-30%       |
| `stop_loss_range`      | `min-max` | `"6-15"` | Stop loss 6%-15%         |
| `time_in_market_range` | `min-max` | `"5-34"` | Holding period 5-34 days |


#### Risk Control Single-Value Interpretation

When the user provides only one value for Take Profit, Stop Loss, or Time In Market, interpret it as the maximum value of the range.

Do not convert a single value into an exact range.

Correct:

- "10% take profit" → `profit_target_range: "0-10"`
- "5% stop loss" → `stop_loss_range: "0-5"`
- "19 bars time in market" → `time_in_market_range: "0-19"`

Incorrect:

- "10% take profit" → `profit_target_range: "10-10"`
- "5% stop loss" → `stop_loss_range: "5-5"`
- "19 bars time in market" → `time_in_market_range: "19-19"`

Only use `value-value` when the user explicitly asks for an exact fixed value.

#### Long/Short Ratio (`long_short_ratio`)

Format: `"long_ratio/short_ratio"`, e.g. `"1.0/0.0"` means 100% long positions, 0% short.

#### Capital Allocate (`capital_allocate`)


| Value   | Description                                |
| ------- | ------------------------------------------ |
| `Kelly` | Kelly Criterion formula (default)          |
| Float   | Fixed allocation ratio, e.g. `0.6` for 60% |


### Example: Single-Value Risk Control

User request:

"Please run a Scanner Backtest for the past 2 years. Use win rate > 70%, long signals, 10% take profit, and 5% stop loss."

Correct request body:

```json
{
  "name": "scanner_backtest",
  "total_capital": 1000000,
  "commission": 0.0,
  "rank_condition": "WinRate",
  "start_date": "2024-06-16",
  "end_date": "2026-06-16",
  "find_type": "stock/etf",
  "signals": ["All"],
  "long_short_ratio": "1.0/0.0",
  "profit_target_range": "0-10",
  "stop_loss_range": "0-5",
  "time_in_market_range": "5-34",
  "trend_range": "0-10",
  "reltrend_range": "0-10",
  "optix_range": "0-100",
  "daily_limit": 3,
  "capital_allocate": "Kelly"
}


#### Response Example
```json
{
    "code": 200,
    "msg": "Finish Scanner trader!",
    "data": {
        "TOTAL RETURN": 5.83,
        "MEDIAN RETURN": 8.03,
        "AVERAGE RETURN": 0.09,
        "WIN RATE": 62.69,
        "AVERAGE WIN": 10.78,
        "AVERAGE LOSS": -2.02,
        "MAX RISK": -1.8,
        "TOTAL TRADES": 67,
        "TOTAL POSITIVE": 42,
        "TOTAL NEGATIVE": 25,
        "TIME IN MARKET": 100.0,
        "STD.DEV": 9.67,
        "Z-SCORE": 3.43,
        "BUY and HOLD": 13.12,
        "AVERAGE POSITION": 479604.09405405406,
        "TRADE LIST": [...]
  }
}
```

---

---

## 9. Smart Option Scanner

Designed exclusively for Option Sellers, this tool scans over 4,200 assets (S&P 500, Indices, ETFs) to identify premium Short Put opportunities.

We target the statistical "sweet spot"-contracts with 95%-99% Probability of Profit (Prob. of Profit) that maintain a positive Expected Value (EV). Filter by Risk-Adjusted CAGR and Expected Value Score to find the optimal balance between safety and yield, powered by real-time Black-Scholes analytics.

Currently, the table covers option contracts for over 4,200 underlying assets, including S&P 500 components, major indices (e.g., SPX, NDX), and core ETFs. We'll announce updates when additional underlying assets (from other market indices) are added. Helping traders target the "sweet spot" of high win rates (typically 95%-99%). To view it on our website, please click [here](https://btv2.sentimentrader.com/scannerai/option).

```
GET /smart-option-scanner/options
```

![option scanner](images/option scanner.png)

#### Query Parameters


| Name | Type   | Required | Description                                                          | Example      |
| ---- | ------ | -------- | -------------------------------------------------------------------- | ------------ |
| date | string | No       | Specific date (optional, default: most recent US market trading day) | "2025-05-12" |


#### Response Example

```json
{
    "code": 200,
    "data": {
        "as_of_date": "2026-05-13",
        "option_type": "put",
        "tickers": [
            "AAOI",
            "AEHR",
            "AGI"
            ...
        ],
        "count": 101,
        "option_data": [
            {
                "ticker": "AAOI",
                "trade_date": "2026-05-13",
                "stkpx": 223.1,
                "expirDate": "2026-06-18",
                "DTE": 36,
                "strike": 90.0,
                "be": 89.03,
                "POP_est": 98.16,
                "credit": 0.97,
                "margin": 9000.0,
                "return_per": 1.08,
                "ContractSymbol": "AAOI260618P00090000",
                "cagr": 4.32,
                "ev_score": 0.62,
                "Volume": 16.0,
                "OI": 744.0,
                "IV": 1.5781,
                "Delta": 0.0325,
                "Vega": 0.0603
            }
            ...
    ]
  }
}
```

---

## 10. Health Check

Check API service status

### Endpoint

```
GET /health
```

#### Response

```json
{
  "status": "ok"
}
```

---

## Appendix: Holiday List

Common holiday names available in Seasonality endpoint:

- New Year's Day
- MLK Jr. Day
- President's Day
- Good Friday
- Memorial Day
- Independence Day
- Labor Day
- Thanksgiving Day
- Christmas Day
- Election Day (US)
- FOMC Decision Day
- Monthly Option Expiration
- March Quad Option Expiration
- June Quad Option Expiration
- September Quad Option Expiration
- December Quad Option Expiration