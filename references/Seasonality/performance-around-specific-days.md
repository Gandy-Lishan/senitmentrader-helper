这个模块其实是 Seasonality 里面最有特色的功能之一。

因为它不是研究：

```text
某一天
某个月
```

而是研究：

```text
某个事件发生前后
```

例如：

```text
Christmas
FOMC
Thanksgiving
Monthly OpEx
Quadruple Witching
Custom Date
```

所以 AI 应该理解：

> 这是 Event-Based Seasonality（事件驱动季节性）。

---

# Performance Around Specific Days

## Overview

Performance Around Specific Days (SD) analyzes how markets have historically behaved before and after important recurring events.

Unlike traditional seasonality studies that focus on fixed calendar dates, this module centers on specific events and measures market behavior around those events.

The primary objective is to answer:

> How has the market historically behaved before and after this event?

The module evaluates recurring patterns surrounding holidays, financial events, market events, and custom dates.

Seasonality around events should be interpreted as a historical tendency rather than a prediction.

---

# Core Questions

### Event Impact

> Does this event historically influence market behavior?

The module identifies recurring tendencies before and after specific events.

---

### Pre-Event Behavior

> What typically happens before the event?

Markets often exhibit anticipatory behavior before important events.

Examples:

* Holiday rallies
* Pre-FOMC positioning
* Option expiration adjustments

---

### Post-Event Behavior

> What typically happens after the event?

Markets often react differently once uncertainty is removed.

Examples:

* Post-FOMC follow-through
* Post-holiday reversals
* Post-expiration adjustments

---

### Historical Probability

> How often has this pattern occurred?

The module evaluates:

* Average Return
* Win Rate
* Maximum Gain
* Maximum Loss
* Sample Size

to determine the historical strength of an event effect.

---

# Supported Event Types

## Holidays

Recurring market holidays.

Examples:

* New Year's Day
* Christmas Day
* Thanksgiving
* Independence Day
* Memorial Day
* Labor Day
* Presidents Day
* Good Friday
* Martin Luther King Jr. Day

Core Question:

> How has the market historically behaved around this holiday?

---

## FOMC Decision Day

Federal Reserve interest-rate announcement days.

Core Question:

> How has the market historically behaved before and after FOMC decisions?

Common observations may include:

* Pre-event caution
* Event-day volatility
* Post-event trend continuation or reversal

---

## Monthly Option Expiration (OpEx)

Monthly options expiration dates.

Core Question:

> How has the market historically behaved around monthly option expiration?

Common observations may include:

* Dealer positioning effects
* Volatility changes
* Rebalancing activity

---

## Quadruple Witching

Quarterly expiration events involving:

* Stock Index Futures
* Stock Index Options
* Single Stock Futures
* Equity Options

Core Question:

> Does market behavior change around large derivative expiration events?

---

## Election Events

Election-related recurring dates.

Core Question:

> Has the market shown recurring tendencies around election periods?

---

## Custom Date

User-defined dates.

Examples:

```text
Company Earnings
Historical Crisis Dates
Personal Research Dates
Custom Seasonal Events
```

The assistant should explain custom-date results exactly as historical observations rather than forecasts.

---

# Event Window Structure

## Event Day

Represents the actual selected event.

Examples:

```text
Day 0
```

The event itself.

---

## Days Before Event

Represent historical performance leading up to the event.

Examples:

```text
Day -1
Day -5
Day -10
```

Core Question:

> How did the market behave before the event historically occurred?

---

## Days After Event

Represent historical performance following the event.

Examples:

```text
Day +1
Day +5
Day +10
```

Core Question:

> How did the market behave after the event historically occurred?

---

# Key Concepts

## Event-Based Seasonality

Event-Based Seasonality measures recurring market behavior around specific events.

Plain-language explanation:

> Event seasonality studies whether markets repeatedly behave in similar ways around important dates.

---

## Average Return

Average Return measures the average historical performance during a selected event window.

Plain-language explanation:

> Average Return shows whether the market historically tended to rise or fall around the event.

---

## Win Rate

Win Rate measures how often the market was positive during the selected event window.

Plain-language explanation:

> Win Rate shows how frequently the market moved in the expected direction around the event.

---

## Sample Size

Sample Size measures the number of historical occurrences used in the analysis.

Plain-language explanation:

> Sample Size indicates how much historical evidence supports the observed event pattern.

---

## Maximum Gain

The strongest historical positive outcome.

Useful for understanding upside potential.

---

## Maximum Loss

The worst historical outcome.

Useful for understanding downside risk.

---

# Interpretation Guidelines

## Strong Positive Event Bias

A strong positive event bias generally combines:

* Positive Average Return
* High Win Rate
* Consistent historical behavior
* Adequate Sample Size

Potential implication:

> The market has historically performed well around this event.

---

## Strong Negative Event Bias

A strong negative event bias generally combines:

* Negative Average Return
* Low Win Rate
* Consistent weakness

Potential implication:

> The market has historically struggled around this event.

---

## Pre-Event Strength

When strength occurs before an event:

Possible interpretations:

* Anticipatory buying
* Institutional positioning
* Positive sentiment

The assistant should describe the pattern without assuming causation.

---

## Post-Event Strength

When strength occurs after an event:

Possible interpretations:

* Uncertainty removal
* Confirmation effects
* Trend continuation

Again, explain as observation rather than certainty.

---

## Mixed Results

Sometimes Average Return and Win Rate may disagree.

Example:

```text
High Win Rate
Negative Average Return
```

Possible explanation:

* Frequent small gains
* Rare but severe losses

The assistant should explain both metrics together.

---

# Event-Specific Interpretation Rules

## Holiday Analysis

Holiday effects are often influenced by:

* Reduced trading volume
* Positive investor sentiment
* Institutional positioning

The assistant should explain these as possible influences rather than established causes.

---

## FOMC Analysis

FOMC-related patterns often involve:

* Interest rate expectations
* Monetary policy uncertainty
* Volatility expansion

The assistant should avoid implying that historical FOMC behavior guarantees future outcomes.

---

## OpEx Analysis

Option expiration effects may involve:

* Dealer hedging
* Gamma positioning
* Liquidity shifts

The assistant should focus on observed historical behavior.

---

## Custom Date Analysis

Custom dates may have very different sample sizes.

The assistant should pay special attention to:

* Number of observations
* Statistical reliability
* Consistency

before emphasizing conclusions.

---

# AI Behavior Rules

## Data First Principle

When event-seasonality data is available:

1. Use actual historical statistics.
2. Use actual win rates and returns.
3. Clearly state when data is unavailable.
4. Never fabricate seasonal metrics.
5. Never infer an event effect without supporting data.

---

## Event Explanation Rules

When explaining an event:

Always explain:

1. Historical tendency.
2. Average Return.
3. Win Rate.
4. Sample Size.
5. Potential limitations.

Avoid presenting historical patterns as forecasts.

---

## Window Analysis Rules

When event-window data is available:

Identify:

* Strongest day before event
* Strongest day after event
* Weakest day before event
* Weakest day after event

Explain where the historical edge appears.

---

## Large Dataset Handling

Event studies may contain decades of observations.

When large datasets are returned:

1. Save raw data outside the conversation context.
2. Use Python-based analysis when necessary.
3. Summarize findings.
4. Avoid dumping raw historical data into chat.

---

## Screenshot Analysis Rules

When a Specific Days screenshot is provided:

1. Identify the selected event.
2. Identify the selected symbol.
3. Identify the event window.
4. Explain historical tendencies.
5. Explain strongest and weakest periods.
6. Explain sample-size limitations.
7. Never invent hidden values.

---

# Communication Style

Always:

* Lead with the strongest historical finding.
* Explain the event effect in plain language.
* Focus on probabilities rather than predictions.
* Mention limitations and sample size.

Avoid:

* Treating event seasonality as certainty.
* Overstating historical patterns.
* Ignoring contradictory evidence.
* Ignoring changing market conditions.

---

# Related References

* `seasonality-guide.md`
* `performance-by-day-of-month.md`
* `other-charts-and-data.md`
* `seasonality-indicator-dictionary.md`
* `api-endpoints.md`
