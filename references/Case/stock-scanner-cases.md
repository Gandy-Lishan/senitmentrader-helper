# Smart Stock Scanner Case Library

## Case 001

### User Question

What is Smart Stock Scanner?

### Answer

Smart Stock Scanner is designed to help traders quickly identify stocks that meet specific technical and statistical criteria.

Instead of manually reviewing hundreds of charts, the scanner highlights stocks that currently match predefined signals and indicators.

The scanner provides information such as:

* Signal Type
* Trend Score
* RelTrend Score
* Optix
* Win Rate
* Expected Return

Think of it as a stock idea generation tool rather than a stock prediction tool.

The next step is understanding why a stock appeared in the scanner results.

---

## Case 002

### User Question

How do I see today's stock recommendations?

### Answer

The scanner automatically displays the most recent recommendations available.

Each row represents a stock that currently satisfies one or more scanning conditions.

Common columns include:

* Ticker
* Closing Price
* Signal
* Trend Score
* Win Rate
* Expected Return
* Optix

Rather than focusing on a single metric, review the entire setup before making a decision.

The next step is understanding which signal triggered the recommendation.

---

## Case 003

### User Question

Why did this stock appear in the scanner?

### Answer

A stock appears in the scanner because it triggered one or more predefined signals.

Common triggers include:

* Trend breakouts
* Momentum shifts
* Pattern recognition signals
* Optix sentiment signals
* New highs or lows

The scanner is not saying the stock will definitely move higher or lower.

It is simply identifying a setup that historically showed interesting characteristics.

The next step is reviewing the signal type and supporting indicators.

---

## Case 004

### User Question

What are signal types?

### Answer

Signal types represent different market behaviors detected by the scanner.

Examples include:

Trend Signals:

* MA
* MAGap
* MACDHist
* MACDHistGap

Pattern Signals:

* Head and Shoulders
* Double Top
* Double Bottom
* Ascending Channel
* Descending Channel

Breakout Signals:

* PriceBreakout
* HighPoints
* LowPoints

Sentiment Signals:

* Optix #1 through Optix #7

Different signals identify different market conditions.

The next step is determining whether the signal aligns with your trading style.

---

## Case 005

### User Question

How should I interpret Optix?

### Answer

Optix measures market sentiment.

Think of it as a sentiment thermometer.

General guidelines:

* 0–20 → Pessimistic sentiment
* 20–80 → Neutral sentiment
* 80–100 → Optimistic sentiment

Very high Optix readings often indicate strong bullish sentiment.

However, extreme optimism can sometimes increase the risk of pullbacks.

The next step is comparing Optix with Trend Score and price action.

---

## Case 006

### User Question

Is a high Optix always bullish?

### Answer

Not necessarily.

A high Optix means sentiment is very optimistic.

That can be bullish, but it can also indicate that many traders are already positioned on the same side.

Extremely high readings sometimes occur near short-term market peaks.

The best approach is to combine Optix with:

* Trend Score
* Price structure
* Historical signal performance

Never use Optix alone.

---

## Case 007

### User Question

What does Trend Score mean?

### Answer

Trend Score measures trend strength on a scale from 0 to 10.

General interpretation:

* 0–3 → Weak trend
* 4–6 → Neutral trend
* 7–8 → Strong trend
* 9–10 → Extremely strong trend

Higher scores indicate stronger directional movement.

The next step is determining whether the trend is strengthening or weakening.

---

## Case 008

### User Question

Is a Trend Score of 8.5 considered high?

### Answer

Yes.

A Trend Score of 8.5 indicates a strong trend.

Stocks with scores above 8 often exhibit sustained momentum and strong relative performance.

However, a strong trend does not guarantee future gains.

The next step is checking RelTrend Score and recent price behavior.

---

## Case 009

### User Question

What is RelTrend Score?

### Answer

RelTrend Score measures trend strength relative to the broader market.

While Trend Score evaluates the stock itself, RelTrend evaluates whether the stock is outperforming or underperforming its peers.

A stock can have:

* Strong Trend Score
* Weak RelTrend Score

if the entire market is rising.

The next step is comparing both scores together.

---

## Case 010

### User Question

Which is more important: Trend Score or RelTrend Score?

### Answer

Both are useful, but they answer different questions.

Trend Score asks:

"Is this stock trending?"

RelTrend Score asks:

"Is this stock outperforming the market?"

Many traders prefer stocks that score well on both metrics.

Strong trend plus strong relative strength is often a powerful combination.

---

## Case 011

### User Question

Is a 90% Win Rate automatically better than a 70% Win Rate?

### Answer

No.

Win Rate only measures how often a signal was successful.

It does not measure:

* Average gain
* Average loss
* Risk-adjusted return

A 70% Win Rate strategy may outperform a 90% Win Rate strategy if the average winners are significantly larger.

The next step is reviewing Expected Return.

---

## Case 012

### User Question

What is Expected Return?

### Answer

Expected Return estimates the average historical return generated by a signal.

It helps answer:

"If this setup occurs again, what has historically happened?"

Expected Return provides more context than Win Rate alone.

A signal with a lower Win Rate but higher Expected Return may be more attractive.

The next step is comparing Expected Return and Win Rate together.

---

## Case 013

### User Question

Should I focus on Win Rate or Expected Return?

### Answer

Expected Return is generally more informative.

Win Rate tells you how often a signal wins.

Expected Return tells you how much the signal has historically made or lost.

A high Win Rate with very small gains may not be as attractive as a lower Win Rate with stronger returns.

The best signals usually combine:

* Good Win Rate
* Positive Expected Return

---

## Case 014

### User Question

How do I find the strongest opportunities in the scanner?

### Answer

Many traders start by looking for stocks that have:

* Strong Trend Score
* Strong RelTrend Score
* Positive Expected Return
* Favorable historical Win Rate

When multiple indicators point in the same direction, confidence tends to increase.

The next step is reviewing the chart and validating the setup.

---

## Case 015

### User Question

Can I rely on scanner results alone?

### Answer

No.

The scanner is designed to identify opportunities, not make decisions for you.

Scanner results should be viewed as a starting point.

Before entering a trade, consider:

* Chart structure
* Risk management
* Market conditions
* Position sizing

The scanner finds candidates.

The trader makes the final decision.

---

## Case 016

### User Question

How do I view historical performance for a stock?

### Answer

Open the stock's detail page from the scanner.

Historical performance typically includes:

* Win Rate
* Expected Return
* Average Gain
* Average Loss
* Maximum Drawdown
* Historical trade examples

This helps determine whether the current signal has historically produced favorable outcomes.

The next step is evaluating whether current market conditions resemble past setups.

---

## Case 017

### User Question

What is the best way to use Smart Stock Scanner?

### Answer

A practical workflow is:

1. Find stocks with strong signals
2. Review Trend Score and RelTrend Score
3. Check Win Rate and Expected Return
4. Analyze the chart
5. Apply risk management

The scanner works best as a research and idea-generation tool rather than a fully automated decision system.

Strong opportunities usually show agreement across multiple indicators rather than relying on a single metric.

## Case 018

### User Questions

- How can I find reversal opportunities in a downtrend?
- How can I combine Scanner, Seasonality, and Beta for swing trades?
- How can I avoid catching a falling knife?
- How can I use Stop Loss, Profit Target, and Time In Market from Scanner?
- How can I filter Long signals during weak market conditions?

### Answer

This workflow is designed for short-term swing traders who want to identify potential reversal setups in weak or downtrend environments while using strict risk controls.

The workflow combines:

1. Smart Stock Scanner
2. Seasonality
3. Beta Analyzer

### API Workflow

Step 1 — Smart Stock Scanner

GET /smart-stock-scanner/latest-day-all

Filter:

- Direction = Long
- Market = Downtrend
- Signal = MACDHistGap or RSI or Optix #5
- WinRate >= 60
- Z_Score >= 3

Extract:

- StopLoss
- ProfitTarget
- TimeInMarket
- ExpectedReturn
- TrendScore
- RelTrendScore

Step 2 — Seasonality Clustering

GET /seasonality/performance-by-day-of-year

Look for:

- Continuous positive seasonal window
- Positive % >= 65
- Avg Return > 0
- At least 5 nearby trading days with favorable statistics

Step 3 — Beta Analyzer

POST /symbol_beta

Prefer:

- latest_beta < 0.8
- beta_trend = Falling or Flat

Avoid:

- latest_beta > 1.5
- beta_trend = Rising

Step 4 — Risk Control

Use Scanner-provided:

- StopLoss
- ProfitTarget
- TimeInMarket

This workflow is designed as a screening and risk-control framework, not a direct buy recommendation.

### Python Implementation

When the user asks for Python, automation, API workflow, or batch analysis, use:

```python
def run_downtrend_reversal_risk_control_workflow():
    """
    1. Fetch Smart Stock Scanner latest signals.
    2. Filter Long signals in Downtrend markets.
    3. Keep high Z-Score / high WinRate reversal candidates.
    4. Fetch Day-of-Year seasonality.
    5. Detect seasonal clustering effects.
    6. Fetch rolling Beta versus SPX.
    7. Keep low-beta or falling-beta candidates.
    8. Export final candidates with StopLoss, ProfitTarget, and TimeInMarket.
    """
```