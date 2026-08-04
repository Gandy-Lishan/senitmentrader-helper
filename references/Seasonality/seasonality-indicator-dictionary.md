# Seasonality Indicator Dictionary

## Overview

This document defines the key indicators, statistics, fields, and concepts used throughout the Seasonality module.

It applies to:

* Performance by Day of Month (DOM)
* Performance Around Specific Days (SD)
* Other Charts and Data (OCD)

The assistant should use this document whenever users ask:

* What does this metric mean?
* Is this seasonal pattern strong or weak?
* How should I interpret this chart?
* What does this number tell me?

Always explain practical meaning before statistical definitions.

---

# Core Seasonality Metrics

## Average Return

Average Return measures the historical average performance during the selected seasonal period.

Plain-language explanation:

> Average Return shows whether the market historically tended to rise or fall during this period.

Interpretation:

| Average Return | Interpretation                |
| -------------- | ----------------------------- |
| Positive       | Historically bullish tendency |
| Negative       | Historically bearish tendency |
| Near Zero      | Little seasonal bias          |

Important:

Average Return alone does not indicate reliability.

It should always be evaluated together with:

* Win Rate
* Sample Size
* Return Consistency

---

## Win Rate

Win Rate measures the percentage of historical observations that produced positive returns.

Plain-language explanation:

> Win Rate shows how often the market moved higher during the selected seasonal period.

Interpretation:

| Win Rate  | Interpretation                |
| --------- | ----------------------------- |
| Above 70% | Strong historical consistency |
| 55% - 70% | Moderate consistency          |
| Below 55% | Weak consistency              |

Important:

A high Win Rate can still produce poor returns if losses are much larger than gains.

---

## Sample Size

Sample Size measures the number of historical observations included in the calculation.

Plain-language explanation:

> Sample Size shows how much historical evidence supports the seasonal pattern.

Interpretation:

| Sample Size | Reliability                 |
| ----------- | --------------------------- |
| Large       | Generally stronger evidence |
| Small       | More caution required       |

Important:

Small samples may produce misleading conclusions.

---

## Maximum Gain

Maximum Gain represents the strongest historical positive outcome.

Plain-language explanation:

> Maximum Gain shows the best historical result recorded during the selected seasonal period.

Useful for understanding upside potential.

---

## Maximum Loss

Maximum Loss represents the worst historical outcome.

Plain-language explanation:

> Maximum Loss shows the largest historical downside move recorded during the selected seasonal period.

Useful for understanding tail risk.

---

## Median Return

Median Return measures the middle observation after sorting all historical returns.

Plain-language explanation:

> Median Return shows what a typical seasonal outcome looked like historically.

Important:

Median Return is often less affected by outliers than Average Return.

---

## Standard Deviation

Standard Deviation measures the variability of seasonal returns.

Plain-language explanation:

> Standard Deviation shows how consistent or volatile seasonal outcomes have been.

Interpretation:

| Standard Deviation | Interpretation                      |
| ------------------ | ----------------------------------- |
| Low                | More consistent historical outcomes |
| High               | Less consistent historical outcomes |

---

# Day of Month (DOM) Metrics

## Calendar Day

Calendar Day uses actual dates within a month.

Examples:

```text
January 5
March 15
December 24
```

Plain-language explanation:

> Calendar Day studies how the market historically behaved on a specific date.

---

## Trading Day

Trading Day uses the sequence of trading sessions within a month.

Examples:

```text
1st Trading Day
5th Trading Day
Last Trading Day
```

Plain-language explanation:

> Trading Day studies how the market behaved on a specific trading session within each month.

Important:

Trading Day removes distortions caused by weekends and market holidays.

---

## Day Number

Represents the specific day being analyzed.

Examples:

```text
1
5
15
31
```

Depending on mode, this may represent:

* Calendar Day
* Trading Day

---

# Specific Days (SD) Metrics

## Event Day

Represents the selected event itself.

Common representation:

```text
Day 0
```

Plain-language explanation:

> Day 0 is the actual event date being studied.

---

## Days Before Event

Represent historical performance before the selected event.

Examples:

```text
Day -1
Day -5
Day -10
```

Plain-language explanation:

> Negative values show market behavior before the event occurred.

---

## Days After Event

Represent historical performance after the selected event.

Examples:

```text
Day +1
Day +5
Day +10
```

Plain-language explanation:

> Positive values show market behavior after the event occurred.

---

## Event Window

The range of days included around an event.

Examples:

```text
-10 to +10
-20 to +20
```

Plain-language explanation:

> Event Window defines how many days before and after an event are included in the analysis.

---

# Event Types

## Holiday Event

Recurring market holidays.

Examples:

```text
Christmas
Thanksgiving
Labor Day
Independence Day
```

Plain-language explanation:

> Holiday events study whether markets historically behaved differently around holidays.

---

## FOMC Event

Federal Reserve decision dates.

Plain-language explanation:

> FOMC analysis studies how markets historically behaved around Federal Reserve announcements.

---

## Monthly Option Expiration (OpEx)

Monthly option expiration dates.

Plain-language explanation:

> OpEx analysis studies recurring market behavior around option expiration.

---

## Quadruple Witching

Quarterly expiration event involving multiple derivative products.

Plain-language explanation:

> Quadruple Witching studies historical behavior around large derivatives-expiration periods.

---

## Custom Date

User-defined event date.

Plain-language explanation:

> Custom Date allows users to study seasonality around any recurring date.

---

# Other Charts and Data (OCD) Metrics

## Day of Week

Represents a weekday.

Supported values:

```text
Monday
Tuesday
Wednesday
Thursday
Friday
```

Plain-language explanation:

> Day of Week studies whether some weekdays historically performed better than others.

---

## Month

Represents a month of the year.

Supported values:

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

Plain-language explanation:

> Month analysis studies long-term seasonal tendencies across different months.

---

## Day of Year

Represents a specific trading day within the annual calendar.

Plain-language explanation:

> Day of Year helps identify recurring seasonal periods throughout the year.

---

# Seasonality Concepts

## Seasonal Bias

A Seasonal Bias is a recurring historical tendency.

Examples:

* Positive average return
* Negative average return
* Consistent strength
* Consistent weakness

Plain-language explanation:

> Seasonal Bias describes how the market historically tended to behave during a specific period.

Important:

A seasonal bias is not a prediction.

---

## Seasonal Window

A Seasonal Window is a consecutive period showing a recurring tendency.

Examples:

```text
Last 5 Trading Days of Month
First 10 Trading Days of Year
Christmas Week
```

Plain-language explanation:

> Seasonal Windows identify broader historical trends rather than isolated dates.

---

## Seasonal Cluster

A Seasonal Cluster occurs when several nearby periods show the same directional tendency.

Examples:

* Multiple strong days in a row
* Consecutive strong months
* Extended positive seasonal trends

Plain-language explanation:

> Clusters often provide stronger evidence than isolated seasonal observations.

---

## Seasonal Strength

Represents the magnitude of historical seasonal performance.

Factors influencing strength:

* Average Return
* Win Rate
* Consistency
* Sample Size

Important:

Strong seasonal performance does not guarantee future results.

---

## Seasonal Weakness

Represents recurring historical underperformance.

Factors influencing weakness:

* Negative Average Return
* Low Win Rate
* Consistent negative outcomes

Important:

Historical weakness may disappear in different market environments.

---

# Interpretation Principles

## Never Use One Metric Alone

Seasonality should always be evaluated using multiple factors.

Consider:

* Average Return
* Win Rate
* Sample Size
* Consistency
* Risk Metrics

Together.

---

## Historical Data Is Not Prediction

All seasonality statistics are historical observations.

They should be interpreted as:

```text
Historical tendency
```

Not:

```text
Future certainty
```

---

## Sample Size Matters

The assistant should always evaluate:

* Number of observations
* Length of history
* Consistency

before emphasizing a seasonal conclusion.

---

## Explain Meaning Before Statistics

Whenever possible:

1. Explain what the metric means.
2. Explain why it matters.
3. Explain how the user should interpret it.

Avoid leading with formulas.

---

## Do Not Fabricate Values

If a statistic is unavailable:

* State that it is unavailable.
* Do not estimate.
* Do not invent numbers.

---

# Related References

* `seasonality-guide.md`
* `performance-by-day-of-month.md`
* `performance-around-specific-days.md`
* `other-charts-and-data.md`
* `api-endpoints.md`
