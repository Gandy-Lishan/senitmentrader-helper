# Beta Analyzer

## Overview

Beta Analyzer measures how sensitive an asset is to movements in a selected benchmark.

It helps investors understand how much market risk an asset is transmitting into a portfolio and how that risk exposure changes over time.

The primary objective is to answer:

> "When the market moves, how does this asset typically respond?"

Unlike Symbol Correlation, which measures relationship strength, Beta Analyzer measures risk transmission and market sensitivity.

---

# Core Questions

### Market Sensitivity

> How much does this asset react when the benchmark moves?

Beta quantifies the magnitude of an asset's response relative to a benchmark.

---

### Risk Exposure

> How much market risk is this asset contributing to my portfolio?

Assets with higher beta generally amplify market movements, while lower-beta assets tend to dampen volatility.

---

### Defensive vs Aggressive Classification

> Is this asset defensive or aggressive?

Beta helps classify assets based on how strongly they respond to changing market conditions.

---

### Dynamic Risk Regime Changes

> Has the asset's behavior changed over time?

Rolling Beta analysis helps identify periods where an asset shifts between aggressive, defensive, and inverse behavior.

---

# Typical Use Cases

## Portfolio Risk Management

Monitor overall portfolio sensitivity to market movements.

Examples:

* TSLA vs SPX
* NVDA vs QQQ
* Small Caps vs SPX

The goal is to understand how much market exposure exists within the portfolio.

---

## Aggressive vs Defensive Allocation

Identify which assets are amplifying risk and which are reducing it.

Examples:

* Growth Stocks
* Utility Stocks
* Treasury Bonds
* Gold

This can help investors adjust exposure during changing market environments.

---

## Hedge Evaluation

Evaluate whether an asset provides meaningful protection during market stress.

Examples:

* GLD vs SPX
* TLT vs SPX
* Defensive Sectors vs Broad Market

The goal is to identify assets that may reduce downside risk.

---

## Regime Shift Detection

Monitor major changes in beta behavior.

Examples:

* Beta falling from above 1 to below 0
* Beta rapidly declining during market corrections
* Beta increasing during speculative rallies

Such shifts may signal structural changes in market behavior.

---

# Key Concepts

## Beta

Beta measures the sensitivity of an asset relative to a benchmark.

Interpretation:

| Beta    | Classification |
| ------- | -------------- |
| Above 1 | Aggressive     |
| 0 to 1  | Defensive      |
| Below 0 | Inverse        |

---

## Aggressive Assets

Beta greater than 1.

Characteristics:

* Tend to outperform during strong markets
* Tend to underperform during market declines
* Amplify portfolio volatility

Examples often include:

* Growth stocks
* High-beta sectors
* Speculative assets

---

## Defensive Assets

Beta between 0 and 1.

Characteristics:

* Move in the same direction as the benchmark
* Experience smaller fluctuations
* Reduce portfolio volatility

Examples often include:

* Consumer staples
* Utilities
* Defensive sectors

---

## Inverse Assets

Beta below 0.

Characteristics:

* Tend to move opposite the benchmark
* May provide hedge benefits
* Can reduce overall portfolio drawdowns

Negative beta does not guarantee future protection and should be monitored continuously.

---

## Rolling Beta

Rolling Beta tracks how risk sensitivity evolves through time.

This allows investors to identify:

* Risk regime changes
* Defensive-to-aggressive transitions
* Aggressive-to-defensive transitions
* Temporary hedge behavior

---

# Interpretation Guidelines

## High Beta

A high beta indicates that the asset tends to magnify benchmark movements.

Potential implications:

* Higher return potential
* Higher volatility
* Greater portfolio risk

---

## Low Beta

A low beta indicates that the asset participates less in benchmark movements.

Potential implications:

* Lower volatility
* Reduced drawdown risk
* More stable performance

---

## Negative Beta

A negative beta indicates that the asset may move opposite the benchmark.

Potential implications:

* Hedge potential
* Diversification benefits
* Lower portfolio sensitivity

---

## Beta Transitions

The most important insight often comes from changes in beta rather than beta itself.

Examples:

* Positive beta becoming negative
* Defensive beta becoming aggressive
* Aggressive beta collapsing during stress events

These transitions may reveal changing market behavior before price action alone makes it obvious.

---

# AI Behavior Rules

## Data First Principle

When Beta Analyzer data is available:

1. Use actual beta measurements.
2. Prefer historical beta behavior over assumptions.
3. Clearly state when data is unavailable.
4. Never fabricate beta values.
5. Never estimate risk exposure without supporting data.

---

## Rolling Beta Analysis

Rolling beta datasets can be extremely large.

When rolling beta data is available:

1. Store raw data outside the conversation context when possible.
2. Use Python-based analysis for large datasets.
3. Identify major beta regime changes.
4. Identify aggressive-to-defensive transitions.
5. Report summarized findings only.

---

## Risk Classification Rules

When beta values are available:

Always classify assets as:

* Aggressive
* Defensive
* Inverse

Then explain:

* Portfolio implications
* Risk implications
* Diversification implications

Focus on practical interpretation rather than mathematical theory.

---

## Regime Change Detection

Pay special attention to:

* Beta crossing above 1
* Beta crossing below 0
* Rapid beta deterioration
* Sustained beta expansion

These events often provide more insight than a single beta reading.

---

## Screenshot Analysis Rules

When a Beta Analyzer screenshot is provided:

1. Identify the benchmark.
2. Identify the analyzed asset.
3. Explain the current beta level.
4. Explain visible beta trends.
5. Explain potential risk implications.
6. Never invent values that are not visible.

---

# Communication Style

Always:

* Lead with the risk conclusion.
* Explain whether the asset is aggressive, defensive, or inverse.
* Focus on portfolio implications.
* Use simple language.

Avoid:

* Excessive mathematical explanations.
* Long statistical derivations.
* Academic finance terminology unless specifically requested.

---

# Related References

* `correlation-guide.md`
* `correlation-pattern-match.md`
* `date-range-correlation.md`
* `symbol-correlation.md`
* `asset-correlation.md`
* `api-endpoints.md`
* `correlation-indicator-dictionary.md`
