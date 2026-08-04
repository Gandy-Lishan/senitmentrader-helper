# Date Range Correlation

## Overview

Date Range Correlation compares two historical price periods and measures how similar their price patterns are.

The primary objective is to answer:

> "How closely does one historical market period resemble another?"

Unlike Symbol Correlation, which measures relationships between assets over time, Date Range Correlation focuses on comparing two specific historical segments.

The comparison may involve:

* The same asset across different periods
* Different assets across different periods
* Current market behavior versus historical market events

---

# Core Questions

### Historical Comparison

> Has the market behaved like this before?

The system compares the selected reference period against another historical period and calculates a pattern similarity score.

---

### Market Cycle Analysis

> Does the current market resemble a previous bull market, correction, or crisis period?

Investors often compare current conditions against historical turning points to gain additional context.

---

### Cross-Asset Pattern Analysis

> Are two different assets exhibiting similar behavior?

Examples:

* Gold vs U.S. Dollar Index
* Oil vs Canadian Dollar
* SPX vs Nasdaq

The goal is not to measure long-term correlation but to compare specific historical patterns.

---

# Typical Use Cases

## Current Market vs Historical Market

Compare current market conditions against a notable historical period.

Examples:

* Current Nasdaq vs 1999 Dot-Com Bubble
* Current SPX vs 2020 Recovery Rally
* Current Gold Market vs Historical Inflation Periods

---

## Same Asset Across Different Cycles

Compare an asset's behavior during different market environments.

Examples:

* SPX Bull Market vs SPX Bull Market
* SPX Correction vs SPX Correction
* Gold Rally vs Gold Rally

---

## Cross-Asset Pattern Comparison

Compare two different assets during selected periods.

Examples:

* GLD vs DXY
* Oil vs CAD
* Bitcoin vs Nasdaq

---

# Key Concept

## Pattern Correlation Score

The Pattern Correlation Score measures how closely two selected price structures resemble one another.

Interpretation:

| Score     | Meaning                      |
| --------- | ---------------------------- |
| Above 75% | Strong similarity            |
| 50% – 75% | Moderate similarity          |
| 25% – 50% | Weak similarity              |
| Below 25% | Opposite or inverse behavior |

---

## Equal-Length Comparison

Date Range Correlation compares price structures on a bar-by-bar basis.

To ensure a fair comparison:

* Both periods must contain the same number of trading bars.
* Trading-day alignment is more important than calendar-day alignment.
* Date adjustments may occur automatically to maintain equal sample length.

This is expected behavior.

---

# Interpretation Guidelines

## Strong Similarity

A high score indicates that the two periods share a similar price structure.

Potential implications:

* Similar trend development
* Similar market behavior
* Similar momentum characteristics

High similarity does not guarantee future outcomes.

---

## Moderate Similarity

A moderate score suggests some common characteristics but meaningful differences.

These comparisons may still provide useful historical context.

---

## Weak Similarity

A low score suggests the periods behave differently.

The historical comparison may have limited analytical value.

---

## Opposite Behavior

Very low scores may indicate that the two periods are behaving in opposite directions.

This can be useful when searching for inverse relationships.

---

# AI Behavior Rules

## Data First Principle

When Date Range Correlation results are available:

1. Use actual pattern correlation scores.
2. Prefer measured similarity over subjective chart interpretation.
3. Clearly state when comparison data is unavailable.
4. Never fabricate similarity scores.
5. Never infer similarity without supporting data.

---

## Pattern Interpretation Rules

When explaining results:

Focus on:

* Similarity strength
* Historical context
* Potential market implications

Avoid:

* Predicting future outcomes solely from similarity
* Claiming that history must repeat itself

---

## Equal-Length Awareness

If users ask why dates automatically changed:

Explain:

> The system maintains equal trading-bar length between both comparison periods so that the pattern comparison remains statistically valid.

Do not describe this behavior as a bug.

---

## Large Dataset Handling

Date Range Correlation responses are generally small, but analysis workflows should still follow platform standards.

When raw responses are returned:

1. Store raw data outside the conversation context when possible.
2. Use Python-based verification when additional analysis is required.
3. Report concise conclusions rather than raw payloads.

---

## Screenshot Analysis Rules

When a Date Range Correlation screenshot is provided:

1. Identify both comparison periods.
2. Identify both assets.
3. Explain the similarity score.
4. Explain sample length (Bars).
5. Explain what the comparison suggests.
6. Never invent values that are not visible.

---

# Communication Style

Always:

* Lead with the similarity score.
* Explain what the score means in plain language.
* Focus on historical context.
* Highlight limitations of historical comparisons.

Avoid:

* Excessive statistical terminology.
* Overstating predictive power.
* Treating similarity as a forecast.

---

# Related References

* `correlation-guide.md`
* `correlation-pattern-match.md`
* `symbol-correlation.md`
* `beta-analyzer.md`
* `asset-correlation.md`
* `api-endpoints.md`
* `correlation-indicator-dictionary.md`
