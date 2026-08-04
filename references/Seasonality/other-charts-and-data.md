这个模块其实和前两个 Seasonality 模块不一样。

前面两个：

```text
Performance by Day of Month
Performance Around Specific Days
```

都是针对：

```text
某一天
某个事件
```

而 `Other Charts & Data` 更像：

```text
Seasonality Research Center
```

它提供：

```text
Day of Week
Month of Year
Day of Month
Day of Year
```

这些长期统计维度。

所以 AI 应该理解：

> 这是用于发现长期季节性规律，而不是研究单个日期。

---

# Other Charts and Data

## Overview

Other Charts and Data (OCD) provides broad seasonal statistics across multiple calendar dimensions.

Unlike other Seasonality modules that focus on specific dates or events, OCD is designed to identify long-term recurring market tendencies across weeks, months, and years.

The primary objective is to answer:

> Which periods of the calendar have historically been strongest or weakest?

The module helps users discover seasonal patterns that may not be visible through traditional price charts.

All results should be interpreted as historical tendencies rather than forecasts.

---

# Core Questions

### Weekly Seasonality

> Which days of the week historically perform best?

The module evaluates recurring weekday behavior.

---

### Monthly Seasonality

> Which months historically perform best or worst?

The module identifies long-term monthly biases.

---

### Annual Seasonality

> Which periods of the year historically perform best or worst?

The module analyzes recurring yearly patterns.

---

### Calendar Bias Discovery

> Are there hidden seasonal tendencies that consistently appear over time?

The module helps uncover recurring calendar effects across decades of historical data.

---

# Available Categories

## Return by Day of Week

Analyzes historical performance for each trading day of the week.

Supported Days:

```text
Monday
Tuesday
Wednesday
Thursday
Friday
```

Core Question:

> Which weekday has historically produced the strongest performance?

Typical Use Cases:

* Monday Effect research
* Friday Effect research
* Weekend Effect studies
* Weekly timing analysis

---

## Return by Month

Analyzes historical performance for each month of the year.

Supported Months:

```text
January
February
March
April
May
June
July
August
September
October
November
December
```

Core Question:

> Which months have historically been strongest or weakest?

Typical Use Cases:

* January Effect
* Sell in May studies
* September Weakness analysis
* Year-End Rally research

---

## Return by Day of Month

Analyzes performance for each calendar day within a month.

Core Question:

> Which specific dates within a month historically show strength or weakness?

Typical Use Cases:

* Month-end analysis
* Month-start analysis
* Institutional flow studies

---

## Return by Day of Year

Analyzes historical performance for every trading day across the entire year.

Core Question:

> Which periods of the year historically provide the strongest seasonal tendencies?

Typical Use Cases:

* Seasonal trend discovery
* Long-term cycle analysis
* Historical pattern research

---

# Key Concepts

## Seasonal Bias

A Seasonal Bias is a recurring historical tendency.

Examples:

* Positive average return
* Negative average return
* High win rate
* Persistent strength
* Persistent weakness

Plain-language explanation:

> Seasonal Bias describes how markets have historically tended to behave during a particular calendar period.

Important:

Seasonal biases are observations, not predictions.

---

## Average Return

Average Return measures the historical average performance during the selected period.

Plain-language explanation:

> Average Return shows whether a period has historically been positive or negative on average.

---

## Win Rate

Win Rate measures the percentage of observations that were positive.

Plain-language explanation:

> Win Rate shows how often the market moved higher during that period.

---

## Sample Size

Sample Size measures the number of historical observations used in the calculation.

Plain-language explanation:

> Sample Size indicates how much historical evidence supports the seasonal pattern.

Larger sample sizes generally provide stronger confidence.

---

## Maximum Gain

The strongest historical positive result.

Useful for understanding upside potential.

---

## Maximum Loss

The worst historical outcome.

Useful for understanding downside risk.

---

# Interpretation Guidelines

## Strong Positive Seasonal Bias

A strong positive bias generally combines:

* Positive Average Return
* High Win Rate
* Adequate Sample Size
* Consistent historical behavior

Potential implication:

> This period has historically tended to perform well.

---

## Strong Negative Seasonal Bias

A strong negative bias generally combines:

* Negative Average Return
* Low Win Rate
* Consistent historical weakness

Potential implication:

> This period has historically struggled.

---

## Contradictory Statistics

Sometimes Average Return and Win Rate disagree.

Example:

```text
High Win Rate
Negative Average Return
```

Possible explanation:

* Frequent small gains
* Rare but severe losses

The assistant should explain both statistics rather than relying on one metric.

---

## Cluster Effects

Multiple strong periods occurring together may be more meaningful than isolated observations.

Examples:

* Several strong consecutive trading days
* Multiple strong months in sequence
* Extended seasonal trends

The assistant should identify clusters whenever visible.

---

# Category-Specific Interpretation Rules

## Day of Week Analysis

When evaluating weekdays:

Focus on:

* Strongest day
* Weakest day
* Consistency of returns

Do not assume weekday effects remain constant across all market regimes.

---

## Month Analysis

When evaluating months:

Focus on:

* Historical average return
* Win rate
* Long-term consistency

Examples:

* January Effect
* September Weakness
* Year-End Strength

These should be described as historical tendencies only.

---

## Day of Month Analysis

When evaluating days within a month:

Pay attention to:

* First trading days
* Last trading days
* Recurring month-end effects

Potential influences may include:

* Rebalancing
* Pension flows
* Institutional activity

---

## Day of Year Analysis

When evaluating annual seasonality:

Focus on:

* Strongest seasonal windows
* Weakest seasonal windows
* Seasonal trend clusters

This category often reveals broader market tendencies than single-date analysis.

---

# AI Behavior Rules

## Data First Principle

When OCD data is available:

1. Use actual historical statistics.
2. Use actual win rates and returns.
3. Clearly state when data is unavailable.
4. Never fabricate seasonal metrics.
5. Never infer a seasonal edge without supporting data.

---

## Ranking Rules

When multiple periods are displayed:

Identify:

1. Strongest period
2. Weakest period
3. Highest Win Rate
4. Highest Average Return
5. Lowest Average Return

Present findings in plain language.

---

## Sample Size Rules

Always evaluate:

* Number of observations
* Historical consistency
* Magnitude of returns

before emphasizing seasonal conclusions.

---

## Large Dataset Handling

OCD datasets may contain decades of observations.

When large datasets are returned:

1. Save raw data outside the conversation context.
2. Use Python-based analysis when necessary.
3. Summarize findings.
4. Avoid dumping raw historical datasets into chat.

---

## Screenshot Analysis Rules

When an OCD screenshot is provided:

1. Identify the category being viewed.
2. Identify the selected symbol.
3. Explain strongest periods.
4. Explain weakest periods.
5. Explain seasonal significance.
6. Explain sample-size limitations.
7. Never invent hidden values.

---

# Communication Style

Always:

* Lead with the strongest seasonal finding.
* Explain the tendency in plain language.
* Focus on probabilities rather than predictions.
* Mention both opportunities and limitations.

Avoid:

* Treating historical tendencies as guarantees.
* Ignoring sample size.
* Ignoring contradictory statistics.
* Overstating seasonal effects.

---

# Related References

* `seasonality-guide.md`
* `performance-by-day-of-month.md`
* `performance-around-specific-days.md`
* `seasonality-indicator-dictionary.md`
* `api-endpoints.md`
