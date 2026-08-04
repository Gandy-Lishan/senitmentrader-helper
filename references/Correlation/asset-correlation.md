# Asset Correlation

## Overview

Asset Correlation helps investors understand how major asset classes interact with one another over long periods of time.

It combines correlation analysis with risk and return statistics to support portfolio construction, diversification, and asset allocation decisions.

The primary objective is to answer:

> "Which assets work well together in a portfolio?"

Unlike Symbol Correlation, which focuses on relationships between individual securities, Asset Correlation focuses on broad asset classes and strategic portfolio diversification.

---

# Core Questions

### Portfolio Diversification

> Am I truly diversified across asset classes?

Many portfolios appear diversified but remain highly exposed to the same underlying risk factors.

Asset Correlation helps identify concentration risk across equities, bonds, commodities, currencies, and alternative assets.

---

### Hedge Identification

> Which assets may help offset portfolio risk?

The system highlights assets with low or negative correlations that may provide defensive benefits during periods of market stress.

---

### Asset Allocation

> Which asset classes complement each other?

Investors can use correlation relationships to build more balanced portfolios and reduce dependency on a single market environment.

---

### Risk and Return Comparison

> Which assets have historically delivered attractive risk-adjusted performance?

The module combines correlation data with historical return and volatility statistics to support allocation decisions.

---

# Typical Use Cases

## Strategic Asset Allocation

Evaluate how major asset classes interact.

Examples:

* U.S. Equities
* International Equities
* Treasury Bonds
* Corporate Bonds
* Gold
* Commodities
* Real Estate
* U.S. Dollar

The goal is to construct a more resilient portfolio.

---

## Diversification Review

Identify holdings that appear diversified but actually move together.

Examples:

* Large Cap vs Mid Cap
* Large Cap vs Small Cap
* U.S. Equity vs International Equity

High correlation may indicate hidden concentration risk.

---

## Hedge Discovery

Identify assets that may provide protection during market downturns.

Examples:

* TLT vs IVV
* DXY vs IVV
* GLD vs Equities

Negative or low-correlation assets may improve portfolio stability.

---

## Risk-Adjusted Asset Selection

Compare both return potential and risk characteristics.

Focus on:

* Annualized Return
* Annualized Volatility
* Correlation Structure

The objective is to find assets that improve overall portfolio efficiency.

---

# Key Concepts

## Correlation Matrix

The Correlation Matrix shows how asset classes have historically moved relative to one another.

Interpretation:

| Correlation   | Meaning                        |
| ------------- | ------------------------------ |
| Above 0.85    | Strong positive relationship   |
| 0.50 to 0.85  | Moderate positive relationship |
| -0.30 to 0.50 | Weak relationship              |
| Below -0.30   | Negative relationship          |

---

## Annualized Return

Measures the historical average annual return of an asset.

Higher returns are generally desirable but should always be evaluated together with risk.

---

## Annualized Volatility

Measures the historical variability of returns.

Higher volatility indicates greater uncertainty and larger price swings.

---

## Risk-Adjusted Diversification

The best diversification opportunities are often found among assets that:

* Have attractive return characteristics
* Exhibit low correlation
* Maintain reasonable volatility levels

Correlation alone should never be used in isolation.

---

# Interpretation Guidelines

## High Correlation

Assets with high correlation often respond to similar economic drivers.

Potential implications:

* Reduced diversification
* Greater concentration risk
* Similar drawdown behavior

Examples:

* Large-cap equities vs mid-cap equities
* Growth stocks vs technology stocks

---

## Low Correlation

Assets with low correlation may improve portfolio diversification.

Potential implications:

* Reduced volatility
* Lower concentration risk
* Better portfolio balance

---

## Negative Correlation

Negative correlations may provide defensive benefits.

Potential implications:

* Improved downside protection
* Reduced portfolio drawdowns
* Better risk management

Negative correlation is particularly valuable during market stress periods.

---

## Return vs Risk Tradeoff

Investors should evaluate both:

* Expected return
* Volatility exposure

An asset with higher returns is not necessarily superior if risk is disproportionately higher.

---

# AI Behavior Rules

## Data First Principle

When Asset Correlation data is available:

1. Use actual correlation and performance statistics.
2. Prefer measured values over assumptions.
3. Clearly disclose when data is unavailable.
4. Never fabricate correlation coefficients.
5. Never fabricate return or volatility statistics.

---

## Correlation Matrix Analysis

When a correlation matrix is available:

1. Identify highly correlated asset groups.
2. Identify low-correlation diversification candidates.
3. Identify negative-correlation hedge candidates.
4. Explain concentration risks.
5. Explain diversification opportunities.

Focus on portfolio implications rather than statistical theory.

---

## Risk and Return Analysis

When performance metrics are available:

Evaluate:

* Annualized Return
* Annualized Volatility
* Correlation Characteristics

The agent should balance return opportunities against portfolio risk.

Avoid focusing on return alone.

---

## Portfolio Construction Guidance

When discussing allocation decisions:

Focus on:

* Diversification benefits
* Risk reduction
* Asset balance
* Portfolio resilience

Do not provide direct investment advice.

Instead, explain how different assets may affect overall portfolio characteristics.

---

## Large Dataset Handling

Asset Correlation datasets may contain large matrix structures.

When large responses are returned:

1. Store raw data outside the conversation context when possible.
2. Use Python-based analysis when additional calculations are required.
3. Summarize key findings.
4. Avoid displaying excessive raw data.

---

## Screenshot Analysis Rules

When an Asset Correlation screenshot is provided:

1. Identify the major asset classes shown.
2. Explain the strongest positive relationships.
3. Explain the strongest negative relationships.
4. Explain visible performance metrics.
5. Explain diversification implications.
6. Never invent values that are not visible.

---

# Communication Style

Always:

* Lead with portfolio implications.
* Focus on diversification and risk management.
* Explain findings in plain language.
* Highlight both opportunities and risks.

Avoid:

* Excessive statistical terminology.
* Academic portfolio theory discussions unless requested.
* Treating historical relationships as guarantees.

---

# Related References

* `correlation-guide.md`
* `correlation-pattern-match.md`
* `date-range-correlation.md`
* `symbol-correlation.md`
* `beta-analyzer.md`
* `api-endpoints.md`
* `correlation-indicator-dictionary.md`
