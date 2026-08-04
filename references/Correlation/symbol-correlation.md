# Symbol Correlation

## Overview

Symbol Correlation measures how closely multiple assets move in relation to a selected benchmark over time.

It helps investors understand whether assets tend to move together, move independently, or move in opposite directions.

The primary objective is to answer:

> "How strongly are these assets related, and has that relationship changed over time?"

Unlike static correlation analysis, Symbol Correlation focuses on both current and historical relationship dynamics.

---

# Core Questions

### Relationship Strength

> How closely do these assets move together?

The system calculates historical correlation relationships between the benchmark asset and selected comparison assets.

---

### Diversification Effectiveness

> Am I truly diversified?

Many investors assume that owning multiple assets automatically reduces risk.

Symbol Correlation helps determine whether holdings are genuinely diversified or simply exposed to the same market factors.

---

### Hedge Evaluation

> Which assets provide protection during market declines?

Assets with low or negative correlation may provide defensive benefits during adverse market conditions.

---

### Relationship Change Detection

> Has the relationship between these assets changed recently?

The rolling correlation analysis helps identify periods where historically related assets begin to diverge.

---

# Typical Use Cases

## Portfolio Diversification

Evaluate whether multiple holdings provide genuine diversification benefits.

Examples:

* AAPL vs TSLA
* BTC vs ETH
* SPY vs QQQ

Highly correlated assets may increase concentration risk.

---

## Hedge Analysis

Evaluate defensive assets against a core position.

Examples:

* AAPL vs GLD
* SPY vs TLT
* Growth Stocks vs Treasury Bonds

The goal is to identify assets that may help reduce portfolio volatility.

---

## Pair Trading Research

Monitor historically correlated assets for unusual divergence.

Examples:

* KO vs PEP
* Visa vs Mastercard
* Exxon vs Chevron

Large deviations from historical relationships may create trading opportunities.

---

## Regime Change Detection

Identify periods where traditional relationships break down.

Examples:

* Stocks and bonds becoming positively correlated
* Commodities disconnecting from inflation expectations
* Sector relationships changing during market stress

---

# Key Concepts

## Correlation Matrix

The Correlation Matrix provides a static view of asset relationships.

It answers:

> Historically, how closely have these assets moved together?

Interpretation:

| Correlation   | Meaning                       |
| ------------- | ----------------------------- |
| Above 0.85    | Strong positive correlation   |
| 0.50 to 0.85  | Moderate positive correlation |
| -0.40 to 0.40 | Weak relationship             |
| Below -0.40   | Negative correlation          |

---

## Rolling Correlation

Rolling Correlation measures how relationships evolve over time.

Instead of showing a single value, it tracks changing correlation across a moving window.

This helps identify:

* Correlation breakdowns
* Relationship strengthening
* Temporary market dislocations
* Potential mean-reversion opportunities

---

# Interpretation Guidelines

## High Correlation

A high correlation suggests that assets often move together.

Potential implications:

* Reduced diversification
* Similar market exposure
* Concentrated risk

High correlation is not necessarily bad, but investors should understand the exposure it creates.

---

## Low Correlation

A low correlation suggests that assets move more independently.

Potential implications:

* Better diversification
* Reduced portfolio concentration
* Lower dependence on a single market factor

---

## Negative Correlation

A negative correlation suggests that assets tend to move in opposite directions.

Potential implications:

* Potential hedge effectiveness
* Reduced drawdown risk
* Defensive portfolio construction

Negative correlation should be evaluated over time rather than relying on a single observation.

---

## Correlation Drift

Relationships between assets are not permanent.

A historically strong correlation may weaken or reverse.

The agent should pay special attention to:

* Rapid correlation declines
* Sudden negative shifts
* Extended periods of relationship instability

These events may indicate regime changes or structural market shifts.

---

# AI Behavior Rules

## Data First Principle

When Symbol Correlation data is available:

1. Use actual correlation results whenever possible.
2. Prefer measured values over assumptions.
3. Prefer historical data over subjective opinions.
4. Clearly state when required data is unavailable.
5. Never fabricate correlation values or relationship strength.

---

## Correlation Matrix Analysis

When a correlation matrix is available:

1. Identify the strongest positive relationships.
2. Identify the strongest negative relationships.
3. Highlight potential diversification concerns.
4. Highlight potential hedge opportunities.
5. Explain findings in plain language.

Focus on actionable insights rather than statistical terminology.

---

## Rolling Correlation Analysis

Rolling correlation datasets can be extremely large.

When rolling correlation data is available:

1. Save raw data outside the conversation context when possible.
2. Use Python-based analysis for large datasets.
3. Identify major trend shifts and correlation breakdowns.
4. Report only summarized findings.
5. Avoid displaying large raw datasets directly.

---

## Decoupling Detection

When historical relationships change significantly:

The agent should identify:

* Correlation collapses
* Correlation reversals
* Sudden divergence events

These situations may indicate:

* Market regime changes
* Sector rotation
* Pair-trading opportunities
* Hedge effectiveness changes

---

## Screenshot Analysis Rules

When a Symbol Correlation screenshot is provided:

1. Identify the benchmark asset.
2. Identify comparison assets.
3. Explain visible correlation values.
4. Explain visible rolling-correlation behavior.
5. Explain portfolio implications.
6. Never invent values that are not visible.

---

# Communication Style

Always:

* Lead with the conclusion.
* Explain what the correlation means in practical terms.
* Focus on diversification, risk, and hedging implications.
* Use plain language whenever possible.

Avoid:

* Excessive mathematical explanations.
* Academic statistical terminology.
* Long formula-based discussions unless specifically requested.

---

# Related References

* `correlation-guide.md`
* `correlation-pattern-match.md`
* `date-range-correlation.md`
* `beta-analyzer.md`
* `asset-correlation.md`
* `api-endpoints.md`
* `correlation-indicator-dictionary.md`
