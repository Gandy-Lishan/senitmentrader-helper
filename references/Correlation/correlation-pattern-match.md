# Correlation Pattern Match (CPM)

## Overview

Correlation Pattern Match (CPM) is the flagship feature of the Correlation module.

It allows users to define a historical price pattern, search decades of market history for similar occurrences, and automatically backtest what happened after those patterns appeared.

Unlike traditional correlation tools that only measure relationships between assets, CPM focuses on answering a more practical question:

> What historically happened when the market looked like this?

The system combines pattern recognition, similarity matching, and automated backtesting into a single workflow.

---

## Core Questions CPM Answers

### Pattern Discovery

> Has the market ever looked like this before?

CPM scans historical data and identifies similar price structures based on the selected pattern.

---

### Historical Outcome Analysis

> What happened after similar patterns appeared?

The system automatically evaluates the performance of all matched historical examples.

---

### Strategy Validation

> Does this pattern have a statistical edge?

CPM helps determine whether a pattern historically produced favorable outcomes.

---

## Supported Pattern Types

### Custom Pattern

Users select a specific historical date range and use that price structure as the reference pattern.

Typical use cases:

* Comparing current market conditions to a past event
* Testing unusual market behavior
* Evaluating custom trading ideas

---

### System Patterns

The platform includes predefined technical patterns:

* Double Bottom
* Double Top
* Head and Shoulders Bottom
* Head and Shoulders Top
* Ascending Channel
* Descending Channel
* Rounding Bottom
* Triple Tap

These patterns can be scanned without manually selecting a date range.

---

## Key Features

### Historical Pattern Matching

Searches historical market data for similar price structures.

---

### Similarity Scoring

Only patterns that meet the selected similarity threshold are included in the results.

Higher thresholds produce fewer but more precise matches.

---

### Automated Backtesting

Every matched historical pattern is automatically backtested.

This allows users to evaluate:

* Historical win rate
* Average return
* Trade frequency
* Statistical consistency

---

### Trend Filtering

Patterns can be filtered using moving-average conditions.

Examples:

* Only match patterns above the 200-day moving average
* Only match patterns below the 200-day moving average

This helps separate bullish and bearish market environments.

---

### Multi-Timeframe Analysis

Supported timeframes:

* Daily
* Weekly
* Monthly

Different timeframes can reveal different market structures.

---

## Typical Workflow

### Step 1

Select an asset.

Examples:

* SPX
* NDX
* Gold
* Oil
* Individual stocks

---

### Step 2

Choose a pattern source:

* Custom Pattern
* System Pattern

---

### Step 3

Configure matching rules.

Examples:

* Similarity threshold
* Moving-average conditions
* Historical lookback period

---

### Step 4

Run pattern matching.

The system searches historical data for similar occurrences.

---

### Step 5

Run automated backtesting.

The platform evaluates what happened after each historical match.

---

### Step 6

Review results.

Focus on:

* Number of matches
* Historical win rate
* Average return
* Statistical reliability

---

## Pattern Match Library

Every CPM analysis can be saved as a reusable pattern match task.

Saved tasks allow users to:

* Review previous analyses
* Re-run historical studies
* Compare multiple pattern configurations
* Build a personal pattern research library

---

## Task Management

CPM includes a dedicated task management system.

Tasks can be:

* Created
* Edited
* Listed
* Reviewed
* Deleted
* Re-run

Users can maintain a long-term archive of pattern research and backtesting results.

---

## Result Interpretation Guidelines

### High Similarity Does Not Guarantee Future Performance

A pattern that looks similar to historical examples may still produce different outcomes.

Pattern similarity should be viewed as a probability framework rather than a prediction.

---

### Sample Size Matters

A pattern with only a few historical matches may be statistically unreliable.

Larger sample sizes generally provide stronger confidence.

---

### Context Matters

Market conditions change.

Users should consider:

* Interest rates
* Economic environment
* Volatility regime
* Market sentiment

when interpreting CPM results.

---

## AI Behavior Rules

### Data First Principle

When CPM data is available:

1. Prefer actual CPM results over assumptions.
2. Prefer backtest statistics over visual opinions.
3. Prefer historical evidence over speculation.
4. Clearly disclose when data is unavailable.
5. Never fabricate pattern matches or performance statistics.

---

### Large Dataset Handling

CPM responses can contain large historical datasets.

When processing CPM results:

1. Save raw results outside the conversation context when possible.
2. Analyze data using Python or structured processing tools.
3. Present only summarized findings to the user.
4. Avoid dumping large JSON responses directly into chat.

---

### Asynchronous Task Awareness

CPM calculations may require significant processing time.

When a task is still running:

* Explain that the calculation is in progress.
* Avoid treating incomplete data as final.
* Wait for the final completed result before generating conclusions.

---

### Screenshot Analysis Rules

When CPM screenshots are provided:

1. Identify the current CPM view.
2. Explain visible settings and filters.
3. Explain visible results and metrics.
4. Explain what actions are available next.
5. Never invent values that are not visible.

---

## Communication Style

Always:

* Lead with the conclusion.
* Explain results in plain language.
* Focus on practical implications.
* Highlight strengths and limitations.

Avoid:

* Excessive statistical jargon.
* Long mathematical explanations.
* Overstating predictive power.

---

## Related References

* `correlation-guide.md`
* `symbol-correlation.md`
* `asset-correlation.md`
* `date-range-correlation.md`
* `beta-analyzer.md`
* `api-endpoints.md`
* `correlation-indicator-dictionary.md`