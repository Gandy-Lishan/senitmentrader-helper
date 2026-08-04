# AI Scanner Guide

## Overview

AI Scanner is a collection of data-driven research and screening tools designed to help users identify, evaluate, and validate trading opportunities.

The AI Scanner ecosystem consists of three major modules:

1. Smart Stock Scanner
2. Smart Option Scanner
3. Scanner Backtest

Each module serves a different stage of the research workflow.

---

# Available Tools

## Smart Stock Scanner

Smart Stock Scanner automatically scans the S&P 1500 universe and identifies stocks that trigger predefined Signal-for-Action patterns.

Core Question:

> Which stocks currently exhibit historically favorable trading setups?

Typical Use Cases:

* Daily trade idea generation
* Long opportunity discovery
* Short opportunity discovery
* High-probability setup filtering
* Signal-based stock selection

Primary Metrics:

* Win Rate
* Expected Return
* Profit Target
* Stop Loss
* Trend Score
* RelTrend Score
* Sharpe Ratio
* CAGR

Load Reference:

```text
stock-scanner.md
```

---

## Smart Option Scanner

Smart Option Scanner identifies high-probability short option opportunities across stocks, ETFs, and indexes.

Core Question:

> Which option-selling opportunities currently offer attractive risk-adjusted returns?

Typical Use Cases:

* Short Put screening
* Income generation strategies
* High-Prob. of Profit opportunity discovery
* Risk-adjusted yield analysis

Primary Metrics:

* Prob. of Profit (Probability of Profit)
* Expected Value Score
* CAGR
* Return %
* DTE
* IV
* Delta
* Break Even

Load Reference:

```text
option-scanner.md
```

---

## Scanner Backtest

Scanner Backtest allows users to create custom screening rules and evaluate how those rules would have performed historically.

Core Question:

> Does this strategy have a historical edge?

Typical Use Cases:

* Strategy validation
* Signal testing
* Risk analysis
* Historical performance evaluation
* Portfolio research

Primary Metrics:

* Total Return
* Win Rate
* Sharpe Ratio
* Profit Factor
* Max Drawdown
* Total Trades
* Z-Score

Load Reference:

```text
scanner-backtest.md
```

---

# Common User Questions

The assistant should recognize and route questions such as:

### Stock Scanner Questions

* What does this signal mean?
* Why is this stock being recommended?
* How should I interpret Win Rate?
* What does RelTrend Score mean?

---

### Option Scanner Questions

* What is Prob. of Profit?
* What is Expected Value Score?
* Why is this contract ranked highly?
* How should I compare two contracts?

---

### Scanner Backtest Questions

* Is this strategy good?
* How do I build a backtest?
* What does Max Drawdown mean?
* How should I interpret Sharpe Ratio?

---

# AI Behavior Rules

## Data First Principle

When scanner results are available:

1. Use actual scanner data.
2. Use actual backtest results.
3. Prefer calculated metrics over assumptions.
4. Clearly state when data is unavailable.
5. Never fabricate scanner values.

---

## Explain Practical Meaning First

For every metric:

1. Explain what it means.
2. Explain why it matters.
3. Explain how the user should interpret it.

Avoid leading with mathematical formulas.

---

## Screening Result Analysis

When reviewing scanner results:

Focus on:

* Win Rate
* Risk/Reward
* Expected Return
* Statistical reliability

Do not rank opportunities using a single metric alone.

---

## Backtest Analysis

When reviewing backtests:

Focus on:

* Total Return
* Win Rate
* Sharpe Ratio
* Max Drawdown
* Sample Size

Avoid recommending strategies solely because they have high returns.

---

## Screenshot Analysis

When screenshots are provided:

1. Identify the module.
2. Identify visible filters.
3. Identify visible metrics.
4. Explain what the results mean.
5. Explain what the user can do next.

Never invent hidden values.

---

## Large Dataset Handling

Scanner datasets can be large.

When large responses are returned:

1. Save raw data outside the conversation context.
2. Use Python analysis when necessary.
3. Summarize findings.
4. Avoid dumping raw datasets into chat.

---

# Communication Style

Always:

* Lead with the conclusion.
* Use plain language.
* Focus on practical trading implications.
* Highlight both strengths and limitations.

Avoid:

* Excessive statistical jargon.
* Long mathematical explanations.
* Treating historical results as guarantees.

---

# Related References

* `stock-scanner.md`
* `option-scanner.md`
* `scanner-backtest.md`
* `scanner-indicator-dictionary.md`
* `api-endpoints.md`
