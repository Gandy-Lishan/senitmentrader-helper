# Correlation Case Library

## Case 001

### User Question

What is Correlation Pattern Match (CPM)?

### Answer

Correlation Pattern Match (CPM) helps answer a simple question:

"Has the market behaved like this before?"

CPM scans historical market data and searches for periods that closely resemble the price pattern you selected.

Traders commonly use CPM to:

* Compare current market conditions to historical periods
* Validate chart patterns
* Research historical analogs
* Backtest recurring setups

CPM is best viewed as a research tool rather than a prediction tool.

The next step is usually to examine what happened after the historical matches occurred.

---

## Case 002

### User Question

What's the difference between Preview Pattern and Backtest Pattern?

### Answer

Use Preview Pattern when you want to quickly find similar historical price patterns.

Use Backtest Pattern when you want to test whether those patterns historically produced profitable trading opportunities.

Preview answers:

"Has this pattern happened before?"

Backtest answers:

"What happened when it happened before?"

If you're exploring ideas, start with Preview.

If you're evaluating a strategy, use Backtest.

---

## Case 003

### User Question

Why did my CPM task fail?

### Answer

Most CPM failures are caused by restrictive settings or insufficient data.

Common reasons include:

* Correlation threshold set too high
* Pattern length outside supported ranges
* Insufficient historical data
* Duplicate task names

If a task fails, try lowering the Correlation Percentage or shortening the pattern length.

The next step is to determine whether the failure was caused by data availability or overly strict matching criteria.

---

## Case 004

### User Question

What Correlation Percentage should I use?

### Answer

90% is usually a good starting point.

General guidelines:

* 95%+ → Very strict matching
* 90% → Balanced approach
* 75%–85% → Broader search

Higher thresholds produce more precise matches but fewer results.

Lower thresholds produce more matches but with weaker similarity.

If you're getting no results, reduce the threshold before changing other parameters.

---

## Case 005

### User Question

What's the difference between Symbol Correlation and Asset Correlation?

### Answer

Symbol Correlation focuses on individual securities.

Examples:

* SPY vs QQQ
* AAPL vs MSFT

Asset Correlation focuses on broader asset classes.

Examples:

* Stocks vs Bonds
* Stocks vs Gold
* Stocks vs Commodities

If you're evaluating trades, Symbol Correlation is usually more useful.

If you're building a diversified portfolio, Asset Correlation is usually more important.

---

## Case 006

### User Question

What Rolling Window should I use?

### Answer

The best Rolling Window depends on your investment horizon.

21 Bars:

* Short-term focus
* More sensitive
* More noise

63 Bars:

* Balanced approach
* Most commonly used

252 Bars:

* Long-term focus
* Smoother results
* Less sensitive to short-term fluctuations

Smaller windows react faster.

Larger windows provide more stable readings.

The next step is choosing a window that matches your holding period.

---

## Case 007

### User Question

My two stocks have a correlation of 0.9. Is that good?

### Answer

A correlation of 0.9 is very high.

In practice, it means the two assets tend to move together most of the time.

Many investors assume holding both stocks provides diversification, but a 0.9 correlation suggests the diversification benefit is limited.

If your goal is reducing portfolio risk, consider assets with:

* Correlation below 0.3
* Negative correlation

The next step is determining whether both positions are exposing you to the same market risk.

---

## Case 008

### User Question

Why does Asset Correlation only start from 2008?

### Answer

Asset Correlation relies on a fixed dataset that includes several benchmark asset classes.

The historical starting point is determined by the earliest reliable data available for those assets.

This ensures that all assets in the correlation matrix are evaluated using consistent historical periods.

The next step is focusing on the relationships between assets rather than extending the historical window.

---

## Case 009

### User Question

How can I use Asset Correlation to improve my portfolio?

### Answer

Asset Correlation helps identify diversification opportunities.

A common mistake is owning multiple assets that all move together.

For example:

* SPY and QQQ often have high correlation
* SPY and Treasury Bonds may have lower correlation

A diversified portfolio usually combines assets with different return drivers.

The next step is comparing both correlation and expected return rather than focusing on either metric alone.

---

## Case 010

### User Question

What is Date Range Correlation?

### Answer

Date Range Correlation compares two historical periods and measures how similar their price behavior was.

It helps answer questions such as:

* Does today's market resemble 2020?
* Is the current trend similar to the dot-com bubble?
* Has this setup occurred before?

The tool is often used for historical analog research.

The next step is studying what happened after the historical comparison period ended.

---

## Case 011

### User Question

Why does changing one date range automatically change the other?

### Answer

Date Range Correlation requires both periods to contain the same number of bars.

The system automatically adjusts the second range to maintain equal length.

Without equal-length periods, pattern similarity calculations would become unreliable.

This behavior is expected and helps ensure meaningful comparisons.

---

## Case 012

### User Question

Is an 81% Pattern Match considered strong?

### Answer

Yes.

An 81% Pattern Match indicates a strong historical similarity.

General guidelines:

* Above 75% → Strong similarity
* Around 50% → Little meaningful relationship
* Below 25% → Strong inverse similarity

An 81% match suggests the historical comparison is worth studying.

However, it should not be treated as a prediction.

The next step is reviewing how the historical pattern developed afterward.

---

## Case 013

### User Question

What is Beta Analyzer?

### Answer

Beta Analyzer measures how sensitive an asset is to movements in a benchmark market.

It helps answer:

* Is this stock more aggressive than the market?
* Is this stock defensive?
* Does this asset help diversify my portfolio?

Beta is one of the simplest ways to understand how a position may behave during market moves.

The next step is evaluating whether the current Beta aligns with your risk tolerance.

---

## Case 014

### User Question

Is a Beta of 1.5 considered high?

### Answer

Yes.

A Beta of 1.5 indicates the asset is more volatile than the benchmark.

In practical terms:

* Market +10% → Asset may gain about 15%
* Market -10% → Asset may lose about 15%

Higher Beta assets often perform well during strong bull markets but can experience larger drawdowns during market declines.

The next step is determining whether the additional volatility fits your investment goals.

---

## Case 015

### User Question

My Beta turned negative. Should I be concerned?

### Answer

Not necessarily.

A negative Beta means the asset is currently moving opposite to the benchmark.

This can occur during:

* Market stress
* Flight-to-safety periods
* Major sentiment shifts
* Fundamental changes in the asset

A negative Beta can sometimes improve diversification by offsetting losses elsewhere in a portfolio.

The important question is whether the negative Beta is temporary or persistent.

The next step is reviewing the rolling Beta trend over time.

---

## Case 016

### User Question

Why am I getting "No Results Found" in Beta Analyzer?

### Answer

This usually means the system does not have enough data to perform a reliable calculation.

Common causes include:

* Date range too short
* Rolling Window too large
* Asset not trading during the selected period
* Insufficient historical observations

Try expanding the date range or reducing the Rolling Window size.

The next step is verifying that enough historical data exists for the selected asset.

---

## Case 017

### User Question

How long should correlation analysis take?

### Answer

Most correlation studies finish within seconds.

More advanced tasks such as CPM Backtests may require several minutes because the system must:

* Search historical databases
* Compare patterns
* Run performance analysis

Longer processing times are normal for more complex pattern-matching studies.

---

## Case 018

### User Question

How should I think about correlation when investing?

### Answer

Correlation is not about finding the best asset.

It's about understanding how assets behave together.

Many investors focus entirely on return potential and ignore correlation.

However, two assets with similar returns can produce very different portfolio outcomes depending on how strongly they move together.

The best use of correlation is improving diversification while maintaining attractive expected returns.

Always evaluate correlation alongside return, volatility, and risk.

## Case 019

### User Questions

- How can I find correlation breakdown opportunities?
- How can I identify mean reversion candidates using Symbol Correlation?
- How can I combine Correlation, Scanner, and Seasonality?
- How can I detect mispricing between highly correlated stocks?
- How can I build a pairs-trading workflow?
- How can I find lagging stocks that may catch up?

### Answer

This workflow is designed to identify potential mean-reversion opportunities when two historically correlated symbols temporarily diverge.

The goal is to combine:

1. Symbol Correlation
2. Smart Stock Scanner
3. Seasonality

to validate whether the lagging symbol has a reasonable probability of reverting toward its historical relationship.

### API Workflow

Step 1 — Symbol Correlation

POST /symbol_corr

Identify:

- Historically correlated symbols
- Stable long-term relationships
- Positive rolling correlations

Prefer:

- Correlation > 0.30
- Stable rolling correlation history

Step 2 — Correlation Breakdown Detection

POST /symbol_corr

Review:

- 21 Bar rolling correlation
- Correlation trend

Look for:

- Sudden correlation collapse
- Rolling correlation near historical lows
- Large performance gap between symbols

Example:

- Symbol A making new highs
- Symbol B significantly lagging

Step 3 — Smart Stock Scanner Confirmation

GET /smart-stock-scanner/latest-day-all

Look for:

- MACDHistGap
- Optix #5
- Trend Score Breakout
- RSI

Prefer:

- Long signals
- Positive Expected Return
- Win Rate > 60%
- Trend Score > 7

Step 4 — Seasonality Confirmation

GET /seasonality/performance-by-day-of-month

Review:

- Avg Return
- Positive %
- Trading Day statistics

Prefer:

- Positive Avg Return
- Positive % > 60

### Final Evaluation

Compare:

- Correlation Breakdown Severity
- Scanner Signal Strength
- Win Rate
- Expected Return
- Trend Score
- Seasonality

The workflow is designed to identify potential mean-reversion opportunities rather than provide investment recommendations.

### Python Implementation

When the user asks for:

- Python
- Automation
- API Workflow
- Batch Analysis

Use the following implementation pattern:

```python
def run_correlation_reversion_workflow():
    """
    1. Fetch symbol correlation data.
    2. Find historically correlated pairs.
    3. Detect rolling correlation breakdowns.
    4. Identify lagging symbols.
    5. Fetch scanner signals.
    6. Filter for bullish confirmation.
    7. Fetch seasonality data.
    8. Rank candidates.
    """
```

## Case 020

### User Questions

- How can I find short candidates during weak seasonal windows?
- How can I combine Seasonality, Beta Analyzer, and Scanner for short setups?
- How can I screen high-beta stocks for downside risk?
- How can I use September weakness with Beta and Scanner signals?
- How can I build a seasonal short-side risk workflow?

### Answer

This workflow is designed to identify potential short-side candidates during historically weak market windows.

It combines:

1. Seasonality
2. Beta Analyzer
3. Smart Stock Scanner

The goal is not to predict a crash, but to screen for names where weak seasonal timing, high market sensitivity, and bearish scanner signals align.

### API Workflow

Step 1 — Seasonality Weak Window

GET /seasonality/performance-by-month

Use SPX as the market benchmark.

Look for:

- Negative Avg Return
- Low Positive %
- Historically weak month

Step 2 — Day-of-Year Weakness

GET /seasonality/performance-by-day-of-year

Look for:

- Weak trading-day cluster
- AVG RET < 0
- % POS < 45
- Nearby trading days with repeated weakness

Step 3 — Beta Analyzer

POST /symbol_beta

Filter:

- latest_beta >= 1.5
- beta_trend = Rising or Flat

Avoid:

- low-beta defensive names
- falling-beta names

Step 4 — Smart Stock Scanner

GET /smart-stock-scanner/latest-day-all

Filter:

- Direction = Short
- Signal = Descending Channel, MACDHist, MACDHistGap, LowPoints
- TrendScore < 3
- WinRate >= 60

Step 5 — Risk Control

Use Scanner-provided:

- StopLoss
- ProfitTarget
- TimeInMarket

This workflow is a short-side screening framework, not a direct short recommendation.

### Python Implementation

When the user asks for Python, automation, API workflow, or batch analysis, use:

```python
def run_seasonal_high_beta_short_workflow():
    """
    1. Check whether SPX is in a historically weak seasonal window.
    2. Fetch rolling Beta for candidate symbols versus SPX.
    3. Keep high-beta names with beta >= 1.5.
    4. Fetch Smart Stock Scanner latest signals.
    5. Keep bearish Short signals with weak TrendScore.
    6. Attach Scanner risk controls.
    7. Export ranked short-side candidates.
    """
    ...