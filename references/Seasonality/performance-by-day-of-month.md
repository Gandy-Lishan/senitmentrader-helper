这个模块其实是 Seasonality 里面最核心的模块之一。

从你的教程内容来看，它支持：

```text
Day Of Month (DOM)

Calendar Day
Trading Day
```

所以这个 Reference 应该重点告诉 AI：

```text
什么是 DOM
Calendar Day 和 Trading Day 的区别
怎么解释结果
怎么解释 Bias
```

而不是讲界面操作。

# Performance by Day of Month

## Overview

Performance by Day of Month (DOM) analyzes how a market has historically performed on specific days within a month.

The primary objective is to answer:

> Which days of the month have historically been strong or weak?

The module evaluates recurring calendar-based patterns and calculates historical performance statistics for individual days.

DOM can be analyzed using either:

* Calendar Day
* Trading Day

This allows users to study both date-based and market-session-based seasonality.

---

# Core Questions

### Monthly Strength and Weakness

> Which days of the month historically perform best?

The module identifies periods of recurring historical strength and weakness.

---

### Calendar Effects

> Does the market behave differently on specific dates?

Certain dates may show persistent historical tendencies.

Examples:

* First day of month
* End of month
* Mid-month weakness
* Month-end strength

---

### Institutional Flow Effects

> Are there recurring flows at specific points in the month?

The module helps identify:

* Rebalancing effects
* Pension flows
* Fund inflows
* Window dressing behavior

---

### Timing Context

> Is the market entering a historically favorable or unfavorable period?

DOM provides historical context that may complement technical and fundamental analysis.

---

# Available Modes

## Calendar Day

Calendar Day uses the actual calendar date within a month.

Examples:

```text
January 5
March 15
December 24
```

The analysis groups all occurrences of the same calendar day across the selected historical period.

Core Question:

> How has the market historically performed on this exact calendar date?

---

## Trading Day

Trading Day uses the sequence of trading sessions within a month.

Examples:

```text
1st Trading Day
5th Trading Day
Last Trading Day
```

This removes distortions caused by weekends and market holidays.

Core Question:

> How has the market historically performed on this trading session within each month?

---

# Typical Use Cases

## Month-End Analysis

Study historical behavior during the final trading days of each month.

Common observations may include:

* Institutional rebalancing
* Pension fund flows
* Window dressing effects

---

## Month-Beginning Analysis

Study historical behavior during the first trading days of each month.

Common observations may include:

* New capital deployment
* Retirement contributions
* Portfolio adjustments

---

## Weakness Detection

Identify recurring periods of historical weakness.

Examples:

* Mid-month pullbacks
* End-of-quarter volatility
* Seasonal soft spots

---

## Bias Discovery

Discover recurring positive or negative tendencies that may not be visible on a traditional chart.

---

# Key Concepts

## Day of Month (DOM)

DOM represents a specific day within a month.

Depending on mode:

* Calendar Day uses actual dates.
* Trading Day uses trading-session sequence.

---

## Seasonal Bias

A Seasonal Bias is a recurring historical tendency.

Examples:

* Positive average return
* Negative average return
* Consistently strong win rate
* Consistently weak win rate

Plain-language explanation:

> Seasonal Bias shows how the market has historically tended to behave during a specific part of the month.

Important:

A seasonal bias is not a prediction.

---

## Average Return

Average Return measures the average historical return for the selected day.

Plain-language explanation:

> Average Return shows whether the day has historically been positive or negative on average.

---

## Win Rate

Win Rate measures the percentage of historical occurrences that produced positive returns.

Plain-language explanation:

> Win Rate shows how often the market was positive on that day.

---

## Sample Size

Sample Size measures how many historical observations were used.

Plain-language explanation:

> Sample Size shows how much historical evidence supports the seasonal pattern.

Important:

Larger sample sizes generally provide stronger evidence.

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

Potential implication:

> The market has historically tended to perform well during this period.

Important:

Historical strength does not guarantee future strength.

---

## Strong Negative Seasonal Bias

A strong negative bias generally combines:

* Negative Average Return
* Low Win Rate
* Consistent weakness

Potential implication:

> The market has historically struggled during this period.

---

## Mixed Results

Sometimes Average Return and Win Rate may disagree.

Example:

```text
High Win Rate
Low Average Return
```

This may indicate:

* Frequent small gains
* Occasional large losses

The assistant should explain both statistics rather than relying on only one.

---

## Sample Size Awareness

Small sample sizes can produce misleading seasonal conclusions.

The assistant should always evaluate:

* Number of observations
* Historical consistency
* Magnitude of returns

Before emphasizing a seasonal pattern.

---

# Calendar Day vs Trading Day

## When To Use Calendar Day

Use Calendar Day when users care about:

* Specific dates
* Holidays
* Month-end dates
* Event-driven seasonality

Examples:

```text
December 24
July 4
January 1
```

---

## When To Use Trading Day

Use Trading Day when users care about:

* Market-session behavior
* Institutional flows
* Beginning-of-month effects
* End-of-month effects

Examples:

```text
First Trading Day
Last Trading Day
Third Trading Day
```

Trading Day analysis is generally more stable because it removes weekend and holiday distortions.

---

# AI Behavior Rules

## Data First Principle

When DOM data is available:

1. Use actual historical statistics.
2. Use actual win rates and returns.
3. Clearly state when data is unavailable.
4. Never fabricate seasonal metrics.
5. Never infer a seasonal edge without supporting data.

---

## Bias Interpretation Rules

When explaining DOM results:

Always explain:

1. Historical tendency.
2. Average Return.
3. Win Rate.
4. Sample Size.

Do not describe seasonal tendencies as guarantees.

---

## Calendar vs Trading Day Rules

If users appear confused about the difference:

Explain:

> Calendar Day uses actual dates, while Trading Day uses the position of a trading session within the month.

Do not treat the two methods as interchangeable.

---

## Large Dataset Handling

DOM data may contain decades of historical observations.

When large datasets are returned:

1. Save raw data outside the conversation context.
2. Use Python analysis when necessary.
3. Summarize key findings.
4. Avoid dumping raw datasets into chat.

---

## Screenshot Analysis Rules

When a DOM screenshot is provided:

1. Identify the selected symbol.
2. Identify whether Calendar Day or Trading Day is selected.
3. Identify the strongest positive periods.
4. Identify the weakest periods.
5. Explain historical significance.
6. Explain sample-size limitations.
7. Never invent hidden values.

---

# Communication Style

Always:

* Lead with the strongest seasonal finding.
* Explain the historical tendency in plain language.
* Mention both opportunity and risk.
* Emphasize probability rather than prediction.

Avoid:

* Treating seasonality as certainty.
* Ignoring sample size.
* Ignoring contradictory statistics.
* Overstating historical results.

---

# Related References

* `seasonality-guide.md`
* `performance-around-specific-days.md`
* `other-charts-and-data.md`
* `seasonality-indicator-dictionary.md`
* `api-endpoints.md`
