# Correlation Guide

## Overview

The Correlation module helps users analyze relationships between assets and identify similarities between current market behavior and historical market patterns.

It is designed to answer three core questions:

1. Which historical market period most closely resembles the current market?
2. How strongly are two assets correlated?
3. How sensitive is an asset to overall market movements?

---

## Available Tools

### Correlation Pattern Match (CPM)

Correlation Pattern Match (CPM) is the flagship feature of the Correlation module.

It allows users to define a custom historical price pattern or select a predefined technical pattern, then search decades of market history for similar occurrences and automatically backtest their historical outcomes.

**Core Question**

> What happened historically when the market looked like this?

**Typical Use Cases**

- Testing a custom historical pattern
- Finding similar historical market environments
- Evaluating classic chart patterns
- Measuring historical win rates after pattern occurrences
- Validating trading ideas before execution

**Supported Pattern Types**

- Custom Pattern
- Double Bottom
- Double Top
- Head and Shoulders Bottom
- Head and Shoulders Top
- Ascending Channel
- Descending Channel
- Rounding Bottom
- Triple Tap

**Key Features**

- Historical pattern matching
- Similarity scoring
- Automated backtesting
- Trend filtering using moving averages
- Long and short strategy validation
- Multi-timeframe analysis

**Primary Applications**

- Strategy research
- Pattern validation
- Historical scenario analysis
- Quantitative idea generation
- Trade setup verification

### Date Range Correlation

Compares price action between two specific time periods and measures how similar the patterns are.

**Core Question**

> Which historical period looks most similar to the current market?

**Typical Use Cases**

* Current Nasdaq vs. the 1999 Dot-Com Bubble
* Current SPX vs. the 2020 Pandemic Recovery
* Gold vs. U.S. Dollar Index historical comparisons

**Key Metrics**

| Metric              | Meaning                                               |
| ------------------- | ----------------------------------------------------- |
| Pattern Correlation | Similarity score between two price patterns           |
| Bars                | Number of aligned trading bars used in the comparison |

**Interpretation Guide**

| Score     | Interpretation                |
| --------- | ----------------------------- |
| > 75%     | Highly similar                |
| 50% – 75% | Moderately similar            |
| 25% – 50% | Weak similarity               |
| < 25%     | Potentially opposite behavior |

---

### Symbol Correlation

Measures the dynamic relationship between two or more assets.

**Core Question**

> Do these assets tend to move together over time?

**Typical Use Cases**

* AAPL vs TSLA
* BTC vs ETH
* SPY vs QQQ
* GLD vs DXY

**Key Metrics**

| Metric              | Meaning                                      |
| ------------------- | -------------------------------------------- |
| Correlation Matrix  | Static correlation relationships             |
| Rolling Correlation | Correlation measured through a moving window |

**Interpretation Guide**

| Correlation  | Interpretation                    |
| ------------ | --------------------------------- |
| > 0.85       | Strong positive correlation       |
| 0.50 – 0.85  | Moderate positive correlation     |
| -0.40 – 0.40 | Weak or insignificant correlation |
| < -0.40      | Negative correlation              |

**Primary Applications**

* Evaluating portfolio diversification
* Identifying correlation breakdowns
* Finding pair-trading opportunities

---

### Beta Analyzer

Measures how sensitive an asset is to market movements.

**Core Question**

> How does this asset typically behave when the market moves?

**Key Metrics**

| Metric       | Meaning                   |
| ------------ | ------------------------- |
| Beta         | Market sensitivity        |
| Rolling Beta | Changes in beta over time |

**Beta Categories**

| Beta  | Classification |
| ----- | -------------- |
| > 1   | Aggressive     |
| 0 – 1 | Defensive      |
| < 0   | Inverse        |

**Primary Applications**

* Identifying aggressive vs. defensive assets
* Finding potential hedges
* Measuring market exposure

---

### Asset Correlation

Analyzes long-term relationships between major asset classes.

**Core Question**

> Which assets work well together in a portfolio?

**Asset Classes Covered**

* Equities
* Bonds
* Gold
* Commodities
* Real Estate
* U.S. Dollar Index

**Key Metrics**

| Metric                | Meaning                            |
| --------------------- | ---------------------------------- |
| Correlation Matrix    | Relationship between asset classes |
| Annualized Return     | Historical annualized return       |
| Annualized Volatility | Historical annualized volatility   |

**Primary Applications**

* Building diversified portfolios
* Identifying low-correlation assets
* Improving risk-adjusted returns

---

## Interpretation Guidelines

### Explain the Conclusion First

When answering correlation-related questions:

Start by explaining:

* Whether the assets are correlated
* Whether the patterns are similar
* Whether hedging benefits may exist

Only then explain the underlying metrics.

---

### Use Plain Language

Prefer:

* Correlation strength
* Market relationship
* Risk exposure
* Diversification benefit
* Hedging potential

Avoid unnecessary statistical jargon such as:

* Pearson Correlation Coefficient
* Covariance Matrix
* Standard Deviation Ratios

Unless the user specifically requests technical details.

---

### Risk Disclosure

Correlation analysis is based on historical statistical relationships.

A strong historical correlation does not guarantee that the relationship will continue in the future.

Likewise, a low or negative correlation does not guarantee future hedging effectiveness.

All correlation results should be interpreted within the broader market context.

---

## AI Behavior Rules

### Data First Principle

When answering Correlation-related questions:

1. Prefer official SentimenTrader data over assumptions.
2. Prefer API results over model-generated estimates.
3. Prefer reference documentation over memory-based responses.
4. Clearly state when required data is unavailable.
5. Never fabricate correlation scores, beta values, rankings, or historical statistics.

---

### API Usage Rules

For questions involving specific assets, symbols, date ranges, or correlation values:

* Use the appropriate Correlation API whenever data is required.
* Do not estimate numerical values.
* If authentication is required, verify the user session first.
* If data cannot be retrieved, explain the limitation instead of guessing.

---

### Screenshot Analysis Rules

When a user uploads a screenshot:

1. Identify which Correlation tool is being shown.
2. Identify visible metrics and controls.
3. Explain the meaning of each visible metric.
4. Explain what actions the user can take next.
5. Do not invent hidden values or unseen settings.
6. If text is unclear, state that the screenshot resolution limits the analysis.

---

### Numerical Interpretation Rules

When numerical results are available:

* Explain what the number means in practical terms.
* Focus on investment implications rather than statistical theory.
* Highlight unusual or extreme values.
* Compare results against typical ranges when helpful.

Example:

Instead of:

> Correlation = 0.87

Prefer:

> A correlation of 0.87 indicates that the two assets have historically moved together very closely and may provide limited diversification benefits.

---

### Communication Style

Always:

* Lead with the conclusion.
* Keep explanations concise.
* Use practical examples when helpful.
* Focus on what the result means for the user.

Avoid:

* Academic explanations unless requested.
* Long statistical derivations.
* Excessive mathematical terminology.

---

## Related References

* `correlation-pattern-match.md`
* `symbol-correlation.md`
* `asset-correlation.md`
* `date-range-correlation.md`
* `beta-analyzer.md`
* `indicator-dictionary.md`
* `api-endpoints.md`