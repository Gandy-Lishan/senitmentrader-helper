# Indicator Dictionary

## Overview

This document defines the key indicators, fields, and metrics used across the SentimenTrader Correlation module.

It helps the assistant explain API results, screenshots, tables, charts, and user questions in consistent plain language.

Use this file when users ask:

* What does this metric mean?
* How should I interpret this value?
* Is this number good or bad?
* Does this result imply diversification, hedging, or risk exposure?

---

# General Correlation Metrics

## Correlation

Correlation measures how closely two assets move together.

| Value Range   | Interpretation                     |
| ------------- | ---------------------------------- |
| Above 0.85    | Strong positive relationship       |
| 0.50 to 0.85  | Moderate positive relationship     |
| -0.40 to 0.40 | Weak or insignificant relationship |
| Below -0.40   | Negative relationship              |

Plain-language explanation:

> Correlation tells you whether two assets usually move together, independently, or in opposite directions.

---

## Correlation Matrix

A Correlation Matrix is a table showing pairwise relationships between multiple assets.

Use it to identify:

* Highly similar assets
* Diversification candidates
* Potential hedges
* Concentration risk

Important rule:

* An asset compared with itself always equals `1.0`.
* When displaying this in user-facing tables, show it as `-` instead of `1.0`.

---

## Rolling Correlation

Rolling Correlation measures how the relationship between two assets changes over time.

It is useful for detecting:

* Correlation breakdowns
* Relationship strengthening
* Market regime changes
* Pair-trading opportunities
* Hedge effectiveness changes

Plain-language explanation:

> Rolling Correlation shows whether two assets are becoming more connected or less connected over time.

---

# Date Range Correlation Metrics

## Pattern Correlation

Field name:

```text
pattern_corr
```

Pattern Correlation measures how similar two selected price periods are.

It is expressed as a percentage from `0` to `100`.

| Score      | Interpretation               |
| ---------- | ---------------------------- |
| Above 75%  | Strong similarity            |
| 50% to 75% | Moderate similarity          |
| 25% to 50% | Weak similarity              |
| Below 25%  | Opposite or inverse behavior |

Plain-language explanation:

> Pattern Correlation tells you whether one historical market period looks similar to another.

Important rule:

* A high score means the past pattern looks similar.
* It does not mean the future must repeat.

---

## Bars

Bars are trading periods used in the comparison.

Depending on the selected timeframe, one bar may represent:

* One trading day
* One trading week
* One trading month

Plain-language explanation:

> Bars are the number of market data points used in the comparison.

Important rule:

For Date Range Correlation, both compared periods must have the same number of bars.

---

# Symbol Correlation Metrics

## Benchmark

Field name:

```text
benchmark
```

The benchmark is the main asset used as the comparison anchor.

Example:

```text
AAPL
```

Plain-language explanation:

> The benchmark is the asset you want to compare other assets against.

---

## Stock Comparison

Field name:

```text
stock_comparison
```

The list of assets being compared against the benchmark.

Plain-language explanation:

> These are the assets being tested for their relationship with the benchmark.

---

## corr_matrix

Field name:

```text
corr_matrix
```

The static correlation matrix returned by Symbol Correlation.

Use it to explain the overall historical relationship between selected assets.

Key interpretation:

* High positive values suggest similar movement.
* Low values suggest weaker relationship.
* Negative values suggest possible hedge behavior.

---

## corr_roll

Field name:

```text
corr_roll
```

The rolling correlation time series returned by Symbol Correlation.

Use it to analyze how correlations changed over time.

Important rule:

`corr_roll` may be large. Do not paste raw data into chat. Use Python or structured processing to summarize it.

---

## stock_price

Field name:

```text
stock_price
```

In Symbol Correlation, this usually represents the benchmark asset's historical close price.

Plain-language explanation:

> stock_price shows the benchmark asset's price at each point in the rolling correlation series.

---

# Beta Analyzer Metrics

## Beta

Beta measures how sensitive an asset is to benchmark movements.

| Beta    | Classification | Interpretation                              |
| ------- | -------------- | ------------------------------------------- |
| Above 1 | Aggressive     | Moves more than the benchmark               |
| 0 to 1  | Defensive      | Moves with the benchmark, but less strongly |
| Below 0 | Inverse        | May move opposite the benchmark             |

Plain-language explanation:

> Beta tells you how much an asset usually reacts when the benchmark moves.

---

## Rolling Beta

Field name:

```text
beta_roll
```

Rolling Beta shows how beta changes over time.

Use it to detect:

* Aggressive-to-defensive shifts
* Defensive-to-aggressive shifts
* Inverse behavior
* Hedge behavior
* Market risk exposure changes

Important rule:

`beta_roll` can be large. Do not paste raw data into chat. Use Python to summarize regime changes.

---

## Aggressive Asset

An asset with beta above `1`.

Plain-language explanation:

> This asset usually amplifies benchmark moves.

Portfolio implication:

* Higher upside potential
* Higher downside risk
* Greater volatility exposure

---

## Defensive Asset

An asset with beta between `0` and `1`.

Plain-language explanation:

> This asset usually moves with the benchmark, but with smaller swings.

Portfolio implication:

* Lower volatility
* Lower market sensitivity
* More stable behavior

---

## Inverse Asset

An asset with beta below `0`.

Plain-language explanation:

> This asset may move in the opposite direction of the benchmark.

Portfolio implication:

* Potential hedge
* Possible downside protection
* Useful for risk reduction

Important rule:

Negative beta does not guarantee future protection.

---

## Price Fields in beta_roll

Common fields:

```text
stock_price
{symbol}_price
{symbol}
```

Typical meaning:

| Field            | Meaning                    |
| ---------------- | -------------------------- |
| `stock_price`    | Benchmark close price      |
| `{symbol}_price` | Compared asset close price |
| `{symbol}`       | Rolling beta value         |

Example:

```json
{
  "Date": "1981-02-12T00:00:00",
  "SPX": 0.15,
  "SPX_price": 127.48,
  "stock_price": 26.13
}
```

---

# Asset Correlation Metrics

## corr_info

Field name:

```text
corr_info
```

The main response object for Asset Correlation.

It combines:

* Asset names
* Tickers
* Correlation values
* Annualized return
* Volatility metrics

Use it for portfolio construction and asset allocation analysis.

---

## Annualized Return

Field name:

```text
Annualized Return
```

Annualized Return measures the average yearly return over the selected period.

Plain-language explanation:

> This shows how much the asset returned per year on average during the selected period.

Important rule:

Higher return should always be evaluated together with risk.

---

## Daily Standard Deviation

Field name:

```text
Daily Standard Deviation
```

Daily Standard Deviation measures daily volatility.

Plain-language explanation:

> This shows how much the asset typically fluctuates day to day.

---

## Monthly Standard Deviation

Field name:

```text
Monthly Standard Deviation
```

Monthly Standard Deviation measures monthly return volatility.

Plain-language explanation:

> This shows how much the asset typically fluctuates month to month.

---

## Annualized Standard Deviation

Field name:

```text
Annualized Standard Deviation
```

Annualized Standard Deviation measures annualized volatility.

Plain-language explanation:

> This is the asset's annualized risk level or volatility.

Use it to compare risk across assets.

---

# Correlation Pattern Match Metrics

## Name

Field name:

```text
name
```

The saved CPM task name.

Use it to identify the user's pattern match task.

---

## Symbol

Field name:

```text
symbol
```

The asset being analyzed in the CPM task.

Example:

```text
SPX
gold
```

---

## Timeframe

Field name:

```text
timeframe
```

The data frequency used for CPM analysis.

Possible values:

```text
Daily
Weekly
Monthly
```

Plain-language explanation:

> Timeframe controls whether the pattern is analyzed using daily, weekly, or monthly bars.

---

## Start Date

Field name:

```text
start_date
```

The beginning of the selected pattern period.

---

## End Date

Field name:

```text
end_date
```

The end of the selected pattern period.

---

## Lookback Period

Field name:

```text
lookback_period
```

The historical range scanned for similar patterns.

Common values:

```text
1
2
3
5
10
15
20
All
Custom
```

Plain-language explanation:

> Lookback Period controls how far back the system searches for similar historical patterns.

---

## Correlation Percentage

Field name:

```text
corr_per
```

The minimum similarity threshold required for a historical pattern to qualify as a match.

Example:

```text
93
```

Plain-language explanation:

> Correlation Percentage sets how similar a historical pattern must be before the system counts it as a match.

Higher values:

* Fewer matches
* Stricter pattern quality
* Higher risk of no results

Lower values:

* More matches
* Looser similarity standard
* More noise

---

## Time In Market

Field name:

```text
tim
```

The number of bars the backtest holds the trade after a pattern match.

Plain-language explanation:

> Time In Market controls how long the strategy stays in the trade after a matching pattern appears.

---

## Direction

Field name:

```text
direction
```

The trade direction used in CPM backtesting.

Possible values:

```text
Long
Short
```

Plain-language explanation:

> Direction controls whether the backtest assumes buying after the pattern or shorting after the pattern.

---

## Exclude Overlap

Field name:

```text
exclude_overlap
```

Controls whether overlapping historical matches are removed.

Typical value:

```text
1
```

Plain-language explanation:

> Exclude Overlap helps avoid counting nearly identical overlapping signals multiple times.

---

## Moving Average Condition

Field name:

```text
ma_condition
```

Controls whether the pattern endpoint must be above or below a moving average.

| Value | Meaning                            |
| ----- | ---------------------------------- |
| `0`   | No moving-average filter           |
| `1`   | Price must be above moving average |
| `2`   | Price must be below moving average |

Plain-language explanation:

> Moving Average Condition filters pattern matches by market trend environment.

---

## Moving Average Period

Field name:

```text
ma
```

The moving-average period used when `ma_condition` is enabled.

Example:

```text
200
```

Plain-language explanation:

> MA defines the trend filter length, such as a 200-day moving average.

---

## System Pattern

Field name:

```text
system_pattern
```

A predefined chart pattern used instead of a custom date range.

Supported values:

```text
triple_tap
rounding_bottom
descending_channel
ascending_channel
head_and_shoulder_bottom
head_and_shoulder_top
double_bottom
double_top
```

Plain-language explanation:

> System Pattern lets the user scan for common technical chart structures.

---

## Bars Number

Field name:

```text
bars_num
```

The number of bars in the selected CPM reference pattern.

Plain-language explanation:

> Bars Number controls the length of the pattern the system tries to match.

Typical constraint:

```text
3 to 252
```

---

# CPM List Metrics

## Status

Field name:

```text
status
```

Shows the lifecycle state of a saved CPM task.

Common values:

| Status    | Meaning                   |
| --------- | ------------------------- |
| `Finish`  | Task completed            |
| `Running` | Task is still calculating |
| `Fail`    | Task failed               |

Assistant behavior:

* For `Finish`, summarize results.
* For `Running`, explain that computation is still in progress.
* For `Fail`, suggest checking parameters or date ranges.

---

## Total Trades

Field name:

```text
total_trades
```

The number of historical trades generated by the CPM backtest.

Plain-language explanation:

> Total Trades shows how many historical matches were found and tested.

Interpretation:

* Very low values may indicate weak statistical reliability.
* Larger samples usually provide more useful evidence.

---

## Total Return

Field name:

```text
total_return
```

The total historical return of the CPM backtest.

Plain-language explanation:

> Total Return shows the total backtested performance of the pattern strategy.

Important rule:

Do not treat high total return as a guarantee of future performance.

---

## Period

Field name:

```text
period
```

The selected historical pattern period used in the CPM task.

---

# Status Codes

## 200

CPM task or preview result is complete.

Assistant behavior:

* Save raw data if large.
* Analyze result.
* Summarize only key findings.

---

## 203

Task is running or queued.

Assistant behavior:

* Do not generate final conclusions.
* Continue polling when executing the task.
* Tell the user the task is still processing.

---

## 211

Standard successful calculation response for Correlation tools.

Assistant behavior:

* Parse returned data.
* Summarize findings.
* Avoid dumping raw payloads.

---

## 401

Unauthorized or failed task state.

Assistant behavior:

* Ask user to verify login status.
* If task failed, explain likely parameter issue.

---

## 403

Permission issue or missing resource.

Assistant behavior:

* Explain that the resource may be unavailable, deleted, or inaccessible.

---

## 404

Resource not found.

Assistant behavior:

* Explain that the requested task or result could not be found.

---

## 406

Duplicate task name or conflict.

Assistant behavior:

* Ask the user to rename the task.
* Do not retry with the same name.

---

## 407

No matching data or insufficient results.

Assistant behavior:

* Suggest relaxing filters.
* Suggest changing date range.
* Suggest using more liquid symbols.
* Suggest lowering the similarity threshold for CPM.

---

# Interpretation Principles

## Do Not Overstate Historical Data

All metrics are based on historical data.

Historical relationships may change.

Historical backtests do not guarantee future results.

---

## Explain Practical Meaning First

When explaining any metric, prioritize:

1. What it means
2. Why it matters
3. How the user can interpret it

Avoid starting with formulas unless the user asks.

---

## Do Not Fabricate Values

If a metric is not visible or unavailable:

* Say it is unavailable.
* Do not estimate.
* Do not invent numbers.

---

# Related References

* `correlation-guide.md`
* `correlation-pattern-match.md`
* `date-range-correlation.md`
* `symbol-correlation.md`
* `beta-analyzer.md`
* `asset-correlation.md`
* `api-endpoints.md`
