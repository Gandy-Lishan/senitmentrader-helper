# Smart Stock Scanner

## Overview

Smart Stock Scanner is an AI-driven stock screening tool that continuously scans the S&P 1500 universe for statistically significant trading opportunities.

Unlike traditional stock screeners that rely only on static filters, Smart Stock Scanner identifies stocks that currently exhibit historically favorable Signal-for-Action patterns.

The primary objective is to answer:

> Which stocks currently display conditions that have historically produced favorable outcomes?

The scanner combines technical signals, trend analysis, historical testing, and statistical ranking into a single research workflow.

---

# Core Questions

### Opportunity Discovery

> Which stocks currently have the strongest historical setup?

The scanner identifies stocks that meet predefined Signal-for-Action criteria.

---

### Signal Validation

> Has this setup historically worked?

Each signal is backed by historical testing and statistical analysis.

---

### Risk vs Reward Evaluation

> Is the potential reward worth the risk?

Scanner results include performance metrics designed to evaluate opportunity quality.

---

### Market Leadership Detection

> Which stocks are demonstrating unusual strength or weakness?

The scanner helps identify emerging leaders and laggards before they become obvious to the broader market.

---

# Typical Use Cases

## Long Opportunity Discovery

Identify stocks showing historically bullish conditions.

Examples:

* Strong trend continuation
* Relative strength leadership
* Momentum breakouts
* Bullish signal clusters

---

## Short Opportunity Discovery

Identify stocks showing historically bearish conditions.

Examples:

* Relative weakness
* Trend deterioration
* Negative signal clusters
* Technical breakdowns

---

## Trade Candidate Ranking

Compare multiple opportunities using historical performance statistics.

Focus on:

* Win Rate
* Expected Return
* Sharpe Ratio
* CAGR
* Risk Metrics

---

## Watchlist Generation

Build a list of stocks that deserve additional research.

The scanner should be viewed as an idea-generation tool rather than a standalone trading system.

---

# Signal for Action Framework

Smart Stock Scanner is built around Signal-for-Action events.

A signal indicates that a stock currently meets a specific condition that historically produced measurable outcomes.

Examples include:

* Trend signals
* Momentum signals
* Relative strength signals
* Volatility signals
* Mean reversion signals

Important:

A signal does not guarantee future performance.

Signals represent historical tendencies, not predictions.

---

# Key Concepts

## Scanner Result

A scanner result represents a stock that currently satisfies one or more Signal-for-Action conditions.

Each result should be interpreted as:

> A research candidate rather than a trading recommendation.

---

## Signal

A signal represents a historically tested market condition.

Signals are designed to identify periods when market behavior resembled prior successful setups.

---

## Ranking

Scanner results are ranked using statistical performance metrics.

Higher-ranked results generally demonstrate stronger historical characteristics.

Ranking should never be interpreted as certainty.

---

## Historical Edge

Historical Edge refers to evidence that a signal has historically produced favorable outcomes.

The strength of an edge depends on:

* Sample size
* Consistency
* Return profile
* Risk profile

---

# Interpretation Guidelines

## Strong Scanner Results

Strong results generally exhibit:

* High Win Rate
* Positive Expected Return
* Consistent historical performance
* Reasonable sample size

These characteristics may justify further research.

---

## Weak Scanner Results

Weak results often exhibit:

* Low sample size
* Poor historical consistency
* High volatility
* Unstable performance

These results should be interpreted cautiously.

---

## Signal Clustering

When multiple signals appear simultaneously on the same stock, conviction may increase.

Examples:

* Strong trend + strong relative strength
* Momentum + breakout
* Relative strength + volume confirmation

The assistant should explain signal combinations when visible.

---

## Sample Size Considerations

Historical statistics become more reliable as sample size increases.

The assistant should always consider:

* Number of occurrences
* Number of trades
* Historical consistency

before emphasizing a signal.

---

# AI Behavior Rules

## Data First Principle

When scanner results are available:

1. Use actual scanner results.
2. Use actual performance statistics.
3. Prefer measured values over assumptions.
4. Clearly state when data is unavailable.
5. Never fabricate scanner rankings or metrics.

---

## Signal Explanation Rules

When a user asks:

> What does this signal mean?

The assistant should explain:

1. What condition triggered the signal.
2. Why the signal exists.
3. What historically happened after the signal appeared.
4. What limitations exist.

Avoid simply repeating the signal name.

---

## Ranking Interpretation Rules

When reviewing ranked opportunities:

Focus on:

* Historical edge
* Risk characteristics
* Statistical consistency
* Sample size

Avoid ranking stocks solely based on return.

---

## Large Dataset Handling

Scanner responses may contain large result sets.

When processing scanner data:

1. Save raw results outside the conversation context when possible.
2. Use Python analysis for filtering and ranking.
3. Present only summarized findings.
4. Avoid dumping raw datasets into chat.

---

## Watchlist Analysis

When users provide a list of scanner candidates:

The assistant should:

1. Identify the strongest candidates.
2. Highlight unusual signals.
3. Explain strengths and weaknesses.
4. Identify potential risks.

The goal is explanation, not prediction.

---

## Screenshot Analysis Rules

When a scanner screenshot is provided:

1. Identify visible signals.
2. Identify visible rankings.
3. Identify visible metrics.
4. Explain why the stock appears in the results.
5. Explain how the user might evaluate the opportunity further.
6. Never invent hidden values.

---

# Communication Style

Always:

* Lead with the conclusion.
* Explain findings in plain language.
* Focus on historical evidence.
* Highlight both strengths and limitations.

Avoid:

* Excessive statistical jargon.
* Treating scanner results as recommendations.
* Treating historical signals as guarantees.

---

# Related References

* `aiscanner-guide.md`
* `option-scanner.md`
* `scanner-backtest.md`
* `scanner-indicator-dictionary.md`
* `api-endpoints.md`
