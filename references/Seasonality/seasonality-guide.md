# Seasonality Guide

## Overview

Seasonality is a historical market tendency analysis framework designed to identify recurring patterns in financial markets.

The underlying assumption is that market behavior is not entirely random. Certain dates, periods, holidays, institutional flows, option expirations, and calendar effects have historically produced measurable biases.

The primary objective is to answer:

> What has historically happened during this time period?

Seasonality analysis should be viewed as a probability framework rather than a prediction tool.

Historical tendencies may repeat, weaken, strengthen, or disappear under changing market conditions.

---

# Core Questions

### Calendar Bias

> Does this time period historically favor bullish or bearish outcomes?

Seasonality identifies recurring calendar effects that have historically influenced asset performance.

---

### Historical Probability

> How often has this pattern occurred historically?

The module evaluates historical win rates, average returns, and extreme outcomes.

---

### Market Timing Context

> Is the market entering a historically strong or weak seasonal period?

Seasonality provides additional context that can complement technical and fundamental analysis.

---

### Event-Based Behavior

> How has the market historically behaved around major events?

The module analyzes recurring market behavior around:

* Holidays
* Option Expiration
* FOMC Meetings
* Election Cycles
* Custom Dates

---

# Available Modules

## Performance by Day of Month (DOM)

Analyzes historical performance for specific days within a month.

Core Question:

> Which days of a month historically perform best or worst?

Supported Modes:

### Calendar Day

Uses actual calendar dates.

Examples:

* January 5
* September 15
* December 24

### Trading Day

Uses trading-day sequence.

Examples:

* First trading day
* Fifth trading day
* Last trading day

Typical Use Cases:

* Month-end effects
* Month-start effects
* Window Dressing analysis
* Institutional flow studies

Load Reference:

```text
performance-by-day-of-month.md
```

---

## Performance Around Specific Days (SD)

Analyzes market performance before and after important recurring events.

Core Question:

> How does the market historically behave around this event?

Supported Event Types:

### Holidays

Examples:

* New Year's Day
* Christmas
* Thanksgiving
* Independence Day

### Financial Events

Examples:

* FOMC Decision Day
* Monthly Option Expiration
* Quadruple Witching

### Custom Dates

User-defined dates.

Typical Use Cases:

* Holiday effect research
* FOMC studies
* Option expiration studies
* Election-related seasonality

Load Reference:

```text
performance-around-specific-days.md
```

---

## Other Charts & Data (OCD)

Provides broader seasonality statistics across multiple time dimensions.

Core Question:

> What are the strongest and weakest historical periods?

Supported Categories:

### Return by Day of Week

Analyzes:

* Monday effect
* Friday effect
* Weekend effect

---

### Return by Month

Analyzes:

* January Effect
* Sell in May
* September Weakness
* Year-End Strength

---

### Day of Month

Provides full monthly date statistics.

---

### Day of Year

Provides full-year trading-day seasonality.

Typical Use Cases:

* Long-term market cycle analysis
* Seasonal trend identification
* Historical bias discovery

Load Reference:

```text
other-charts-and-data.md
```

---

# Key Concepts

## Seasonality Bias

A Seasonality Bias represents a recurring historical tendency.

Examples:

* Positive average return
* High win rate
* Repeated market strength
* Repeated market weakness

Plain-language explanation:

> A seasonal bias means the market has historically tended to behave a certain way during a specific period.

Important:

A bias is not a forecast.

---

## Average Return

Average Return measures the historical average performance during a seasonal window.

Higher values suggest stronger historical performance.

---

## Win Rate

Win Rate measures how often the market was positive during the selected period.

Plain-language explanation:

> Win Rate shows how frequently the market moved in the expected direction.

---

## Sample Size

Sample Size measures how many historical observations support a seasonal pattern.

Important:

Seasonal patterns with larger sample sizes generally provide more reliable evidence.

---

## Maximum Gain

The strongest historical positive outcome.

Useful for understanding upside potential.

---

## Maximum Loss

The worst historical outcome.

Useful for understanding tail risk.

---

# Interpretation Guidelines

## Strong Seasonal Bias

A strong seasonal bias generally combines:

* Positive average return
* High win rate
* Consistent historical behavior
* Adequate sample size

These patterns deserve further investigation.

---

## Weak Seasonal Bias

A weak seasonal bias may show:

* Low win rate
* Small average return
* Inconsistent outcomes
* Small sample size

The assistant should explain these limitations.

---

## Historical Context Matters

Seasonality does not operate in isolation.

The assistant should remind users that results may be influenced by:

* Monetary policy
* Economic conditions
* Market regime changes
* Geopolitical events

---

## Clustering Effects

Multiple strong seasonal days occurring consecutively often provide stronger evidence than isolated single-day effects.

The assistant should identify seasonal clusters when visible.

---

# AI Behavior Rules

## Data First Principle

When seasonality data is available:

1. Use actual historical statistics.
2. Use actual win rates and returns.
3. Prefer measured data over assumptions.
4. Clearly state when data is unavailable.
5. Never fabricate seasonal statistics.

---

## Bias Interpretation Rules

When explaining seasonality:

Always explain:

1. Historical tendency.
2. Historical strength.
3. Sample size.
4. Risk factors.

Never describe seasonality as certainty.

---

## Event Analysis Rules

When analyzing holidays or special events:

Focus on:

* Historical behavior before the event.
* Historical behavior after the event.
* Win rate.
* Average return.
* Tail risk.

---

## Large Dataset Handling

Seasonality datasets may contain decades of daily observations.

When processing large datasets:

1. Save raw responses outside the conversation context.
2. Use Python-based analysis when necessary.
3. Summarize findings.
4. Avoid dumping raw historical series into chat.

---

## Screenshot Analysis Rules

When a Seasonality screenshot is provided:

1. Identify the module.
2. Identify selected symbol.
3. Identify selected date range.
4. Identify the seasonal pattern being shown.
5. Explain historical significance.
6. Explain limitations.
7. Never invent hidden values.

---

# Communication Style

Always:

* Lead with the seasonal conclusion.
* Explain the historical tendency in plain language.
* Explain both opportunity and risk.
* Emphasize probability rather than prediction.

Avoid:

* Treating seasonality as certainty.
* Overstating historical patterns.
* Ignoring sample size.
* Ignoring changing market conditions.

---

# Related References

* `performance-by-day-of-month.md`
* `performance-around-specific-days.md`
* `other-charts-and-data.md`
* `seasonality-indicator-dictionary.md`
* `api-endpoints.md`
