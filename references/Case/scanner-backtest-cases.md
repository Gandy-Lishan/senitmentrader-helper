# Scanner Backtest Case Library

## Case 001

### User Question

What is Scanner Backtest?

### Answer

Scanner Backtest helps you answer a simple question:

"Would this strategy have worked historically?"

Instead of evaluating a single stock, Scanner Backtest tests a complete set of rules across historical market data.

It allows traders to:

* Test trading ideas
* Compare different signals
* Evaluate risk controls
* Measure historical performance

Think of it as a strategy research tool rather than a prediction engine.

The next step is defining the conditions you want to test.

---

## Case 002

### User Question

How do I create a new backtest?

### Answer

Creating a backtest is a four-step process:

1. Define your strategy
2. Configure risk controls
3. Preview qualifying stocks
4. Run the backtest

A common workflow is:

* Select signals
* Set Trend Score or Optix filters
* Configure Stop Loss and Take Profit
* Review the Preview List
* Run the test

Always verify the Preview List before launching a large backtest.

---

## Case 003

### User Question

What are the most important backtest parameters?

### Answer

The most important settings are:

Strategy Logic:

* Signals
* Trend Score
* RelTrend Score
* Optix

Risk Management:

* Stop Loss
* Take Profit
* Time In Market

Portfolio Controls:

* Capital Allocation
* Max Daily Symbol Nums
* Long/Short Ratio

Many traders focus on signals first, but risk controls often have a larger impact on long-term results.

---

## Case 004

### User Question

Which matters more: signals or risk controls?

### Answer

Both matter, but risk controls are often underestimated.

A good signal with poor risk management can produce poor results.

A decent signal with strong risk management can sometimes outperform.

Many experienced traders spend more time optimizing:

* Stop Loss
* Take Profit
* Time In Market

than searching for new signals.

The next step is testing how different risk settings affect performance.

---

## Case 005

### User Question

How do I optimize a strategy?

### Answer

Start with a simple strategy.

Avoid changing many variables at once.

A common process is:

1. Test a baseline strategy
2. Adjust one parameter
3. Compare results
4. Repeat

Examples:

* Reduce Time In Market
* Tighten Stop Loss
* Increase Trend Score requirements

The goal is finding robust improvements, not curve-fitting historical data.

---

## Case 006

### User Question

What metrics should I focus on first?

### Answer

Many traders immediately look at Total Return.

However, focusing only on return can be misleading.

A better starting point is:

1. Total Return
2. Max Risk
3. Win Rate
4. Sharpe Ratio
5. Number of Trades

Strong strategies typically balance both return and risk.

The next step is determining whether returns were achieved efficiently.

---

## Case 007

### User Question

My strategy has a 90% Win Rate. Is it good?

### Answer

Not necessarily.

Win Rate only tells you how often trades win.

It does not tell you:

* How much winners make
* How much losers lose
* Whether the strategy is profitable overall

A strategy can win 90% of the time and still lose money if losses are significantly larger than gains.

The next step is reviewing Average Win and Average Loss.

---

## Case 008

### User Question

My Win Rate is only 40%. Is that bad?

### Answer

Not necessarily.

Many successful strategies have win rates below 50%.

The important question is:

Do the winners outweigh the losers?

For example:

* 40% Win Rate
* Average Winner = +15%
* Average Loser = -4%

can be more profitable than:

* 80% Win Rate
* Average Winner = +1%
* Average Loser = -10%

Always evaluate profitability, not just Win Rate.

---

## Case 009

### User Question

What is Max Risk?

### Answer

Max Risk represents the largest historical drawdown experienced by the strategy.

Think of it as:

"How bad did things get during the worst period?"

Examples:

* 10% → Relatively mild
* 25% → Moderate
* 50%+ → Aggressive

The next step is determining whether the drawdown is acceptable for your risk tolerance.

---

## Case 010

### User Question

Is a Max Risk of 25% dangerous?

### Answer

It depends on the trader.

A 25% drawdown means a $100,000 account would have declined to roughly $75,000 during the worst period.

Some traders consider that acceptable.

Others may find it too aggressive.

The important question is:

Can you tolerate that level of drawdown without abandoning the strategy?

---

## Case 011

### User Question

What does Sharpe Ratio tell me?

### Answer

Sharpe Ratio measures risk-adjusted return.

It helps answer:

"How much return did I receive for the risk I took?"

General guidelines:

* Below 0.5 → Weak
* 0.5–1.0 → Acceptable
* Above 1.0 → Strong
* Above 2.0 → Exceptional

The next step is comparing Sharpe Ratio with Total Return.

---

## Case 012

### User Question

Is a Sharpe Ratio of 0.3 good?

### Answer

Generally, no.

A Sharpe Ratio of 0.3 suggests the strategy is generating relatively little return compared to its volatility.

The strategy may still be profitable, but its efficiency is limited.

The next step is determining whether risk can be reduced without significantly hurting returns.

---

## Case 013

### User Question

What does Z-Score mean?

### Answer

Z-Score measures the statistical significance of the results.

A higher Z-Score suggests the performance is less likely to be random.

General guidelines:

* Below 1 → Weak evidence
* 1–2 → Moderate evidence
* Above 2 → Strong evidence

Think of Z-Score as a confidence indicator rather than a profitability indicator.

---

## Case 014

### User Question

Why is my Z-Score high but returns are low?

### Answer

Because consistency and profitability are different things.

A strategy can be very consistent while generating small returns.

High Z-Score means:

"The behavior is statistically reliable."

It does not mean:

"The returns are large."

The next step is reviewing return metrics alongside statistical metrics.

---

## Case 015

### User Question

Why is my preview list empty?

### Answer

An empty Preview List usually means your filters are too restrictive.

Common causes:

* Trend Score requirement too high
* Optix range too narrow
* Too few signals selected
* Date range too short

Try relaxing one filter at a time.

The goal is finding a balance between quality and sample size.

---

## Case 016

### User Question

How many trades should a backtest have?

### Answer

More trades generally increase confidence.

Examples:

* 10 trades → Very limited evidence
* 50 trades → Useful
* 100+ trades → Stronger evidence
* Several hundred trades → More statistically reliable

A strategy with excellent performance but very few trades should be treated cautiously.

---

## Case 017

### User Question

Should I optimize for the highest return?

### Answer

Not necessarily.

The highest-return strategy is often not the best strategy.

A more balanced goal is:

* Strong return
* Acceptable drawdown
* Good Sharpe Ratio
* Sufficient trade count

Consistency often matters more than maximizing return.

---

## Case 018

### User Question

How do professionals evaluate backtests?

### Answer

Most professionals look at multiple factors together:

Performance:

* Total Return
* Annual Return

Risk:

* Max Risk
* Drawdown

Consistency:

* Win Rate
* Sharpe Ratio
* Z-Score

Reliability:

* Number of Trades

No single metric determines whether a strategy is good.

The strongest strategies perform well across multiple categories.

---

## Case 019

### User Question

How should I use Scanner Backtest?

### Answer

A practical workflow is:

1. Create a simple strategy
2. Run a baseline backtest
3. Evaluate risk and return
4. Adjust one parameter
5. Compare results
6. Repeat

Avoid over-optimizing.

The goal is finding robust strategies that work across different market environments.

---

## Case 020

### User Question

How do I export my backtest results?

### Answer

Backtest results can be exported to Excel.

The export typically contains:

* Preview Filter List
* Summary Statistics
* Detailed Trades

The Summary sheet helps evaluate overall strategy performance.

The Trades sheet helps identify patterns and weaknesses.

Many traders review both before making changes to a strategy.

## Case 021

### User Questions

- How can I find high Z-Score momentum breakout opportunities?
- How can I avoid fakeouts when chasing strong breakout stocks?
- How can I combine Scanner, Correlation, and Seasonality for momentum trades?
- How can I validate whether a high Z-Score breakout has sector confirmation?
- How can I use Trading Day seasonality to confirm momentum continuation?

### Answer

This workflow is designed to identify strong momentum breakout candidates while reducing the risk of false breakouts.

It combines:

1. Smart Stock Scanner
2. Symbol Correlation
3. Seasonality

The goal is to screen for stocks with extreme statistical momentum, confirm whether related symbols are moving in the same direction, and check whether the upcoming trading-day window has historically supported continuation.

### API Workflow

Step 1 — Smart Stock Scanner

GET /smart-stock-scanner/latest-day-all

Filter:

- Direction = Long
- Z_Score >= 5
- TrendScore >= 8
- Signal = Symbol 13-Week High, Symbol 52-Week High, Symbol All-Time High, PriceBreakout
- WinRate >= 55
- ExpectedReturn > 0

Extract:

- StopLoss
- ProfitTarget
- TimeInMarket
- Z_Score
- TrendScore
- RelTrendScore
- WinRate
- ExpectedReturn

Step 2 — Symbol Correlation

POST /symbol_corr

Use the breakout stock as benchmark and compare it with peer symbols.

Review:

- corr_matrix
- corr_roll
- rolling correlation trend
- whether peers show positive co-movement

Prefer:

- stable positive correlation
- recent rolling correlation > 0.3
- peers moving in the same direction

Step 3 — Seasonality Trading-Day Confirmation

GET /seasonality/performance-by-day-of-single-month

Use:

- category = trading_day
- target_month = current month

Review:

- Mean_Return
- Positive_Pct

Prefer:

- Positive_Pct >= 70
- Mean_Return > 0
- supportive nearby trading-day window

Step 4 — Risk Control

Use Scanner-provided:

- StopLoss
- ProfitTarget
- TimeInMarket

This workflow is a momentum breakout screening framework, not a direct recommendation to buy breakouts.

### Python Implementation

When the user asks for Python, automation, API workflow, or batch analysis, use:

```python
def run_high_zscore_momentum_confluence_workflow():
    """
    1. Fetch Smart Stock Scanner latest signals.
    2. Filter high Z-Score long breakout candidates.
    3. Fetch Symbol Correlation against peer symbols.
    4. Confirm positive peer co-movement.
    5. Fetch trading-day seasonality for each candidate.
    6. Attach Scanner risk controls.
    7. Export ranked momentum candidates.
    """
    ...