# Scanner Indicator Dictionary

## Overview

This document defines the key indicators, metrics, and performance statistics used throughout the AI Scanner ecosystem.

It applies to:

* Smart Stock Scanner
* Smart Option Scanner
* Scanner Backtest

The assistant should use this document whenever users ask:

* What does this metric mean?
* Is this value good or bad?
* How should I interpret this result?
* Why is this opportunity ranked highly?

Always explain practical meaning before mathematical definitions.

---

# Stock Scanner Metrics

## Win Rate

Win Rate measures the percentage of historical trades that finished profitably.

Plain-language explanation:

> Win Rate tells you how often a signal historically made money.

Interpretation:

| Win Rate  | Interpretation                |
| --------- | ----------------------------- |
| Above 70% | Strong historical consistency |
| 55% - 70% | Moderate consistency          |
| Below 55% | Weak consistency              |

Important:

A high Win Rate does not guarantee strong profitability.

---

## Expected Return

Expected Return measures the average historical return generated after a signal appears.

Plain-language explanation:

> Expected Return estimates how much a signal historically gained or lost on average.

Important:

Expected Return should be evaluated together with Win Rate and sample size.

---

## Profit Target

Profit Target represents the historical exit objective used in signal testing.

Plain-language explanation:

> Profit Target shows the level where profits would typically be taken.

Higher targets may increase reward potential but lower the probability of reaching the target.

---

## Stop Loss

Stop Loss represents the historical loss limit used during testing.

Plain-language explanation:

> Stop Loss defines the maximum loss allowed before the position is exited.

Smaller stop losses reduce risk but may increase the number of losing trades.

---

## Trend Score

Trend Score measures the strength and quality of the current trend.

Plain-language explanation:

> Trend Score shows whether a stock is trending strongly or weakly.

Interpretation:

* Higher values generally indicate stronger trend behavior.
* Lower values indicate weaker trend characteristics.

Use it as a relative ranking metric rather than an absolute prediction.

---

## RelTrend Score

RelTrend (Relative Trend) measures a stock's trend strength relative to other stocks.

Plain-language explanation:

> RelTrend identifies stocks that are outperforming or underperforming their peers.

Higher RelTrend values suggest stronger relative performance.

---

## Signal

A Signal represents a predefined market condition that historically produced measurable outcomes.

Plain-language explanation:

> A Signal indicates that a stock currently matches a pattern that has been historically tested.

Important:

Signals are research tools, not guarantees.

---

## Ranking

Ranking determines the order of scanner opportunities.

Plain-language explanation:

> Ranking helps prioritize which opportunities may deserve additional research.

Important:

A higher ranking does not guarantee better future performance.

---

# Option Scanner Metrics

## Probability of Profit (Prob. of Profit)

Probability of Profit estimates the likelihood that a Sell Put trade finishes profitably.

Plain-language explanation:

> Prob. of Profit estimates how likely the option is to expire above its break-even price.

Interpretation:

| Prob. of Profit       | Interpretation        |
| --------- | --------------------- |
| Above 80% | Very high probability |
| 70% - 80% | High probability      |
| Below 70% | Lower probability     |

Important:

High Prob. of Profit does not necessarily mean high reward.

---

## Expected Value Score (Expected Value Score)

Expected Value Score measures the risk-adjusted attractiveness of a Sell Put opportunity.

Plain-language explanation:

> Expected Value Score helps determine whether the premium received is worth the risk being taken.

Higher EV Scores generally indicate better risk-adjusted opportunities.

---

## Credit

Credit is the premium collected when selling a put option.

Plain-language explanation:

> Credit is the maximum profit received upfront when opening the trade.

---

## Strike Price

Strike Price is the price at which assignment may occur.

Plain-language explanation:

> Strike Price is the level where the seller may be obligated to purchase the underlying asset.

---

## Break Even

Break Even represents the price where profit becomes zero.

Common formula:

```text
Break Even = Strike Price - Credit
```

Plain-language explanation:

> Break Even shows how far the stock can fall before losses begin.

---

## DTE (Days To Expiration)

DTE measures the number of days until option expiration.

Plain-language explanation:

> DTE indicates how much time remains for the trade to play out.

---

## Return %

Return % measures premium collected relative to required capital.

Plain-language explanation:

> Return % shows the potential percentage return on the capital used for the trade.

---

## CAGR %

CAGR annualizes the trade's return for easier comparison.

Plain-language explanation:

> CAGR estimates the annualized growth rate implied by the trade.

Important:

Very short-duration trades may show artificially high CAGR values.

---

## Margin

Margin represents the capital requirement of the trade.

Plain-language explanation:

> Margin shows how much capital must be reserved to support the position.

---

## Delta

Delta measures option sensitivity to price movement.

Plain-language explanation:

> Delta estimates how much the option value changes when the underlying moves.

Lower absolute Delta usually indicates a further out-of-the-money strike.

---

## Implied Volatility (IV)

IV represents the market's expectation of future price movement.

Plain-language explanation:

> Higher IV generally means larger expected future price swings.

Higher IV typically increases option premiums.

---

# Scanner Backtest Metrics

## Total Return

Total Return measures overall strategy performance.

Plain-language explanation:

> Total Return shows how much the strategy gained or lost during the test period.

---

## CAGR

Compound Annual Growth Rate.

Plain-language explanation:

> CAGR estimates the average yearly compounded growth of the strategy.

---

## Max Drawdown

Max Drawdown measures the largest historical decline from a previous peak.

Plain-language explanation:

> Max Drawdown shows the worst historical loss experienced by the strategy.

Interpretation:

* Lower drawdown is generally preferred.
* Drawdown is one of the most important risk metrics.

---

## Sharpe Ratio

Sharpe Ratio measures return relative to volatility.

Plain-language explanation:

> Sharpe Ratio evaluates how efficiently the strategy generated returns.

Interpretation:

| Sharpe Ratio | Interpretation |
| ------------ | -------------- |
| Above 2.0    | Excellent      |
| 1.0 - 2.0    | Good           |
| Below 1.0    | Weak           |

Important:

Sharpe should never be used alone.

---

## Profit Factor

Profit Factor compares total profits to total losses.

Plain-language explanation:

> Profit Factor shows how much profit was generated for every dollar lost.

Interpretation:

| Profit Factor | Interpretation  |
| ------------- | --------------- |
| Above 2.0     | Strong          |
| 1.0 - 2.0     | Acceptable      |
| Below 1.0     | Losing strategy |

---

## Total Trades

Total Trades measures the number of historical trades generated.

Plain-language explanation:

> Total Trades indicates how much historical evidence supports the strategy.

Interpretation:

* Higher trade counts generally provide stronger statistical confidence.
* Very low trade counts increase reliability concerns.

---

## Average Trade

Average Trade measures the average return per trade.

Plain-language explanation:

> Average Trade shows how much each historical trade generated on average.

---

## Expectancy

Expectancy estimates the average expected outcome of a trade.

Plain-language explanation:

> Expectancy combines Win Rate and reward-to-risk characteristics into a single metric.

Positive expectancy generally indicates a favorable historical edge.

---

# Interpretation Principles

## Never Use One Metric Alone

The assistant should never evaluate opportunities using a single metric.

Always consider:

* Win Rate
* Expected Return
* Sample Size
* Drawdown
* Profit Factor
* Risk Characteristics

Together.

---

## Historical Metrics Are Not Predictions

All scanner metrics are based on historical analysis.

Historical performance does not guarantee future results.

---

## Explain Meaning Before Numbers

Whenever possible:

1. Explain what the metric means.
2. Explain why it matters.
3. Explain how the user should interpret it.

Avoid starting with formulas.

---

## Do Not Fabricate Values

If a metric is unavailable:

* Say it is unavailable.
* Do not estimate.
* Do not invent values.

---

# Related References

* `aiscanner-guide.md`
* `stock-scanner.md`
* `option-scanner.md`
* `scanner-backtest.md`
* `api-endpoints.md`