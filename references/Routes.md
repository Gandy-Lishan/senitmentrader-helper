## Routing Rules

### 1. Primary Module Routing

First identify the user's primary objective.

Route to one of:

- Correlation
- Scanner
- Seasonality

Do not choose a module only because a keyword appears.
Choose the module that best matches the user's main task.

---

## 2. Correlation Routing

Route to Correlation when the user asks about:

- correlation
- rolling correlation
- beta
- rolling beta
- asset correlation
- symbol correlation
- date range correlation
- pattern similarity
- historical analog
- pair trading
- pairs trading
- mean reversion
- divergence between related assets
- relationship between symbols
- relationship between asset classes
- diversification
- diversify
- concentration risk
- portfolio diversification
- reduce portfolio correlation
- reduce exposure
- move differently
- low correlation

After routing to Correlation, choose the sub-feature below.

---

### 2.1 Beta Analyzer

Route to:

Correlation → Beta Analyzer

when the user asks about:

- beta
- rolling beta
- market sensitivity
- benchmark sensitivity
- high beta
- low beta
- Beta trends
- rising beta
- falling beta
- aggressive stocks
- defensive stocks
- inverse assets
- High-Beta securities
- Low-Beta securities
- Risk exposure relative to an index
- Aggressive assets (β > 1)
- Defensive assets (0 < β < 1)
- Inverse assets (β < 0)
- Stock-versus-benchmark risk comparison
- Historical Beta behavior

Examples:

- Find stocks with Beta above 1.5.
- Show AAPL rolling Beta versus SPX.
- Which stocks are defensive with Beta below 0.8?

Load:

1. `./skills/sentimentrader-helper/references/Case/correlation-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Correlation/correlation-guide.md`
   - `./skills/sentimentrader-helper/references/Correlation/beta-analyzer.md`

---

### 2.2 Symbol Correlation

Route to:

Correlation → Symbol Correlation

when the user asks about:

- correlation between symbols
- rolling correlation between symbols
- correlation matrix
- benchmark symbol versus comparison symbols
- current rolling correlation versus historical average
- correlation z-score
- correlation deviation
- correlation breakdown
- correlation anomaly
- pairs trading
- pair trading
- mean reversion between stocks
- lagging stock versus leading stock
- divergence between correlated stocks
- symbols moving together
- symbols moving independently
- hedging relationship between securities
- diversification between securities

Important:

Use Symbol Correlation when the user compares one benchmark symbol against one or more comparison symbols over the same date range.

Use Symbol Correlation when the user asks for:

- rolling correlation
- historical mean correlation
- standard deviation of correlation
- correlation deviation above/below N standard deviations

Examples:

- What is the rolling correlation between AAPL and MSFT?
- Use AAPL as benchmark and find tech stocks whose 21-day rolling correlation deviates more than 2 standard deviations from the 5-year mean.
- Find lagging stocks that have diverged from AAPL.
- Find pairs trading opportunities among large-cap tech stocks.
- Which stocks move differently from NVDA?
- Which stocks have low correlation with TSLA?
- Which stocks can diversify my NVDA exposure?
- What stocks are least correlated with QQQ?
- Which stocks do not move with the semiconductor sector?
- How can I reduce concentration risk in NVDA?
- What holdings could diversify a portfolio dominated by NVDA?

Endpoint:

`POST /symbol_corr`

Load:

1. `./skills/sentimentrader-helper/references/Case/correlation-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Correlation/correlation-guide.md`
   - `./skills/sentimentrader-helper/references/Correlation/symbol-correlation.md`

---

### 2.3 Date Range Correlation

Route to:

Correlation → Date Range Correlation

when the user asks about:

- comparing two time periods
- comparing one historical period with another
- similar price pattern
- similar chart structure
- historical analog
- market cycle comparison
- matching trend
- current period versus past period
- one symbol's current pattern versus another symbol's past pattern

Important:

Use Date Range Correlation only when the main task is comparing price patterns across different date ranges.

Do not use Date Range Correlation for rolling correlation, pair trading, diversification, beta, or correlation matrix questions.

Examples:

- Find a historical SPX period similar to the latest 252 bars.
- Compare NVDA's current 6-month trend with CSCO in 1999.
- Which past market cycle looks most similar to today's Nasdaq?

Load:

1. `./skills/sentimentrader-helper/references/Case/correlation-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Correlation/correlation-guide.md`
   - `./skills/sentimentrader-helper/references/Correlation/date-range-correlation.md`

---

### 2.4 Asset Correlation

Route to:

Correlation → Asset Correlation

when the user asks about:

- asset classes
- cross-asset correlation
- asset correlation
- asset-class correlation matrix
- stocks versus bonds
- stocks versus gold
- stocks versus commodities
- bonds versus equities
- bonds versus stocks
- commodities versus dollar
- gold versus dollar
- dollar versus gold
- equities versus bonds
- equities versus gold
- risk-on assets
- risk-off assets
- safe haven assets
- defensive assets
- portfolio diversification
- asset allocation
- portfolio construction
- diversification across asset classes
- hedge equity exposure
- hedge stock exposure
- low-correlation assets
- negatively correlated assets
- assets moving together
- assets moving differently
- relationship between asset classes
- relationship between stocks and bonds
- relationship between stocks and gold
- relationship between gold and dollar
- relationship between risk-on and risk-off assets

Important:

Use Asset Correlation when the user is comparing relationships between asset classes rather than individual securities.

Common investor goals include:

- finding diversification
- reducing portfolio risk
- identifying hedges
- understanding asset relationships
- comparing risk-on versus risk-off assets

Examples:

- Are stocks and gold moving together recently?
- What is the relationship between the dollar and gold?
- Can bonds still hedge stock risk?
- Which assets have the lowest correlation to equities?
- What is the relationship between risk-on and risk-off assets?
- Which is better for diversification: gold or Nasdaq?
- How correlated are stocks and bonds?
- Which assets hedge equity exposure?
- Show cross-asset correlation between gold, bonds, stocks, and dollar.

Load:

1. `./skills/sentimentrader-helper/references/Case/correlation-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Correlation/correlation-guide.md`
   - `./skills/sentimentrader-helper/references/Correlation/asset-correlation.md`

---


## 3. Scanner Routing

Route to Scanner when the user asks about:

- scanner
- stock scanner
- option scanner
- scanner backtest
- scanner signal
- trend score
- reltrend
- optix
- win rate
- expected return
- z-score
- probability of profit
- prob. of profit
- POP_est
- EV Score
- Expected Value Score
- break even
- CAGR
- DTE
- stop loss
- take profit
- time in market
- TIM
- historical edge
- historical validation
- strategy validation
- signal validation
- signal performance
- strongest stocks
- strongest opportunities
- breakout opportunities
- reversal opportunities
- momentum opportunities
- short put opportunities
- option opportunities
- why did this stock appear
- why is this stock on the list
- is this signal worth trading
- does this signal work
- has this setup worked historically

After routing to Scanner, choose the sub-feature below.

---

### 3.1 Smart Option Scanner

Route to:

Scanner → Smart Option Scanner

when the user asks about:

- Probability of Profit
- Prob. of Profit
- Prob of Profit
- POP_est
- Expected Value Score
- EV Score
- Break Even
- Credit
- Margin
- Return %
- CAGR
- DTE
- Strike
- IV
- Delta
- Vega
- Volume
- OI
- Expire Date
- Short Put
- Sell Put
- put-selling opportunity
- option premium
- assignment risk
- premium received
- risk-adjusted return
- cash-secured put
- high probability option income
- conservative put selling
- option contract comparison

Important:

Use Smart Option Scanner when the main task is evaluating, comparing, filtering, or interpreting Sell Put / Short Put opportunities.

Smart Option Scanner currently supports Sell Put / Short Put opportunities only.

Do not use Smart Option Scanner for:

- Buy Call
- Buy Put
- Sell Call
- Covered Call
- Credit Spreads
- Debit Spreads
- Iron Condors
- Straddles
- Strangles
- Multi-leg option strategies
- Portfolio backtesting
- Stock screening questions
- Beta analysis
- Correlation analysis
- Seasonality analysis

Examples:

- What does Prob. of Profit mean?
- Is a 95% Prob. of Profit trade guaranteed to win?
- Is a higher Prob. of Profit always better?
- Why does this contract have a high POP but low return?
- Why does this contract have a lower POP but higher return?
- Which is more important: EV Score or Prob. of Profit?
- What is Expected Value Score?
- How do I compare two Short Put contracts?
- What does Break Even tell me?
- Why is this contract's CAGR so high?
- What DTE should beginners use?
- How should I evaluate Margin versus Return %?
- Is this Sell Put opportunity statistically attractive?
- What are the risks of assignment?
- Should I chase unusually high premiums?
- How can I reduce market crash risk when selling puts?

Load:

1. `./skills/sentimentrader-helper/references/Case/option-scanner-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/AIScanner/option-scanner.md`

---

### 3.2 Smart Stock Scanner

Route to:

Scanner → Smart Stock Scanner

when the user asks about:

- stock scanner
- scanner result
- scanner signal
- stock recommendation list
- stock opportunities
- strongest stocks
- strongest opportunities
- best stock opportunities
- stocks worth watching
- stocks worth researching
- interesting scanner candidates
- market leaders
- leadership stocks
- relative strength
- strongest trends
- strongest relative strength
- momentum stocks
- momentum signal
- breakout stocks
- breakout signal
- reversal opportunities
- bullish signal
- bearish signal
- why this stock appeared
- why did this stock appear
- why was this stock selected
- why was this stock flagged
- why is this stock on the list
- why is this stock ranked highly
- why should I care about this stock
- what makes this stock interesting
- what stocks stand out
- what opportunities stand out
- signal type
- signal indicator
- technical signal
- Trend Score
- RelTrend
- Relative Trend
- Optix
- Win Rate
- Expected Return
- Sharpe Ratio
- Z-Score
- market leadership
- signal performance
- Direction
- Market

Common signals include:

- MA
- MAGap
- MACDHist
- MACDHistGap
- RSI
- PriceBreakout
- HighPoints
- LowPoints
- 52-week high
- 52-week low
- 13-week high
- 13-week low
- Head and Shoulders
- Double Top
- Double Bottom
- Ascending Channel
- Descending Channel
- Symbol Close > its' MA200 and Optix MA5 < 35(Optix #1)
- Symbol Close > its' MA200 and Optix < 30(Optix #2)
- Optix MA10 < 30 and Optix < 20(Optix #3)
- Symbol Close > its' MA200 and Optix MA5 > 43 After Below 35(Optix #5)
- Symbol Close > its' MA200 and Optix MA10 > 43 After Below 35(Optix #6)
- Symbol Close > its' MA200 and Optix > 43 After Below 30(Optix #7),

Important:

Use Smart Stock Scanner when the main task is discovering, filtering, ranking, or interpreting current stock opportunities generated by scanner signals.

Smart Stock Scanner focuses on helping users answer:

- What looks interesting right now?
- Which opportunities deserve further research?
- Why did this stock appear in the scanner?
- Which stocks stand out from the crowd?

Do not use Smart Stock Scanner when the user primarily wants to evaluate historical performance or validate a strategy.

Use Scanner Backtest instead for:

- historical validation
- historical edge
- strategy validation
- strategy optimization
- signal reliability
- statistical significance
- backtesting
- risk-control testing

Examples:

- Which stocks look strongest right now?
- What are the most attractive opportunities in today's scanner?
- Which stocks deserve further research?
- Which stocks are showing unusual strength?
- Which scanner candidates stand out the most?
- Why did this stock appear in the scanner?
- Why is this stock ranked so highly?
- Why is this stock on the list?
- What makes this stock interesting?
- Why should I care about this stock?
- Which stocks show both strong Trend Score and RelTrend Score?
- Which stocks are emerging as market leaders?
- Which stocks are breaking out to new highs?
- Which scanner signals are currently triggering most often?
- Is this signal bullish or bearish?
- What does this scanner result tell me?
- How should I prioritize the stocks in this list?
- How should I compare these scanner opportunities?
- Which opportunities stand out the most?
- What are the strongest opportunities today?
- What stocks are worth watching right now?

Load:

1. `./skills/sentimentrader-helper/references/Case/stock-scanner-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/AIScanner/stock-scanner.md`
   - `./skills/sentimentrader-helper/references/AIScanner/scanner-indicator-dictionary.md`

---

### 3.3 Scanner Backtest

Route to:

Scanner → Scanner Backtest

when the user asks about:

- scanner backtest
- backtest scanner strategy
- test a scanner signal
- validate a scanner signal
- validate a scanner strategy
- historical validation
- historical edge
- historical signal performance
- historical strategy performance
- whether a scanner signal worked in the past
- whether a scanner setup was profitable historically
- whether a scanner strategy is reliable
- strategy optimization
- compare scanner strategies
- compare signal performance
- scanner filter testing
- risk control testing
- stop loss
- take profit
- profit target
- time in market
- TIM
- holding period
- capital allocation
- max daily symbol nums
- long short ratio
- win rate
- expected return
- total return
- Sharpe Ratio
- Profit Factor
- Max Drawdown
- Max Risk
- Total Trades
- number of trades
- Z-Score
- preview list
- overfitting
- sample size
- statistical reliability

Important:

Use Scanner Backtest when the user wants to know whether a scanner signal, scanner setup, or scanner-based strategy has historically worked.

Scanner Backtest is usually the follow-up step after the user sees an interesting stock in Smart Stock Scanner and wants to verify the signal's historical performance.

Use Scanner Backtest when the user's main question is about:

- whether the signal worked historically
- whether the strategy made money in the past
- whether the result is statistically reliable
- whether risk controls improved performance
- whether one strategy version is better than another

Do not use Scanner Backtest when the user only wants to know why a stock appeared in the current scanner list.

Use Smart Stock Scanner instead when the main task is:

- explaining the current scanner result
- explaining the signal name
- finding current stock opportunities
- filtering today's scanner list
- ranking current scanner candidates

If the question could mean either current scanner explanation or historical validation, ask a clarification question.

Clarification example:

Do you want to:

A) Understand why this stock appeared in the current scanner list?

or

B) Check whether this signal worked historically through Scanner Backtest?

Examples:

- This stock appeared in the scanner. Has this signal worked historically?
- This signal looks interesting. Did it make money in the past?
- If I traded every occurrence of this signal, what would have happened?
- Is this scanner signal actually reliable?
- Does this setup have a real historical edge?
- How often has this signal appeared historically?
- What were the average returns after this signal?
- What was the worst drawdown when trading this signal?
- Has this signal worked across different market environments?
- Is the sample size large enough to trust this signal?
- Why does this signal have a high Win Rate but weak returns?
- Why does this strategy have good returns but large drawdowns?
- Would adding a Stop Loss have improved the result?
- Would adding a Take Profit have improved the result?
- What Time In Market worked best for this signal?
- Does filtering for higher Trend Score improve performance?
- Does filtering for higher RelTrend Score improve performance?
- Does adding an Optix filter improve results?
- Which version of this scanner strategy performed better?
- Is this backtest overfitted?
- Which scanner signal has the strongest historical performance?
- Validating a Signal

Load:

1. `./skills/sentimentrader-helper/references/Case/scanner-backtest-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/AIScanner/scanner-backtest.md`

Scanner Backtest is usually the follow-up step after the user sees an interesting stock in Smart Stock Scanner and wants to verify the signal's historical performance.

---

## 4. Seasonality Routing

Route to Seasonality when the user asks about:

- seasonality
- seasonal pattern
- seasonal bias
- seasonal tendency
- historical tendency
- calendar effect
- calendar pattern
- time of year effect
- strongest month
- weakest month
- strongest weekday
- weakest weekday
- best time of year
- worst time of year
- day of month
- day of year
- day of week
- return by month
- return by weekday
- trading day
- calendar day
- holiday effect
- event seasonality
- holiday seasonality
- Thanksgiving
- Christmas
- New Year's Day
- Santa Claus Rally
- FOMC
- Option Expiration
- OpEx
- Quadruple Witching
- Election Day
- specific days
- days around event
- seasonal window
- historical behavior around an event
- historical behavior before an event
- historical behavior after an event
- strongest seasonal period
- weakest seasonal period

After routing to Seasonality, choose the sub-feature below.

---

### 4.1 Performance by Day of Month (DOM)

Route to:

Seasonality → Performance by Day of Month

when the user asks about:

- day of month
- day of the month
- trading day of month
- calendar day
- trading day
- first trading day
- last trading day
- month-end effect
- beginning of month effect
- end of month effect
- window dressing
- pension flows
- institutional flows
- specific day within a month

Important:

Use Performance by Day of Month when the main task is analyzing historical performance on specific days within a month.

Use Calendar Day when the focus is on actual dates.

Use Trading Day when the focus is on market-session behavior.

Examples:

- Which trading day of the month performs best?
- How does the last trading day of the month perform historically?
- Is there a month-end effect?
- How does the first trading day of the month behave?
- Should I use Calendar Day or Trading Day?
- Which days of the month tend to be strongest?
- Which days of the month tend to be weakest?

Load:

1. `./skills/sentimentrader-helper/references/Case/seasonality-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Seasonality/seasonality-guide.md`
   - `./skills/sentimentrader-helper/references/Seasonality/performance-by-day-of-month.md`

---

### 4.2 Performance Around Specific Days (SD)

Route to:

Seasonality → Performance Around Specific Days

when the user asks about:

- holiday effect
- holiday seasonality
- event seasonality
- FOMC
- Thanksgiving
- Christmas
- New Year's Day
- Election Day
- OpEx
- Option Expiration
- Monthly Option Expiration
- Quadruple Witching
- specific event
- days around event
- before an event
- after an event
- event window
- customize time window

Important:

Use Performance Around Specific Days when the main task is analyzing historical behavior before and after a recurring event.

This module focuses on event-based seasonality rather than calendar-based seasonality.

Examples:

- How does the market behave around FOMC meetings?
- What usually happens before Christmas?
- How does SPX behave around Thanksgiving?
- What happens after Option Expiration?
- Is there a historical pattern around Election Day?
- What does 5 Days mean?
- Why doesn't Thanksgiving appear on the chart?
- How has the market historically behaved before and after this event?

Load:

1. `./skills/sentimentrader-helper/references/Case/seasonality-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Seasonality/seasonality-guide.md`
   - `./skills/sentimentrader-helper/references/Seasonality/performance-around-specific-days.md`

---

### 4.3 Other Charts & Data (OCD)

Route to:

Seasonality → Other Charts & Data

when the user asks about:

- day of week
- weekday effect
- Monday effect
- Friday effect
- weekend effect
- return by weekday
- return by month
- month of year
- January Effect
- Sell in May
- September Effect
- September Weakness
- Santa Claus Rally
- strongest month
- weakest month
- strongest weekday
- weakest weekday
- best month
- worst month
- day of year
- annual seasonality
- yearly seasonality
- seasonal trend
- seasonal window
- seasonal cluster

Important:

Use Other Charts & Data when the main task is identifying long-term seasonal tendencies across weeks, months, or years.

Do not use this module for event-based seasonality or specific calendar dates.

Examples:

- Which month performs best historically?
- Is September really the weakest month?
- Which weekday performs best?
- What is the Monday Effect?
- What is the January Effect?
- Which periods of the year tend to be strongest?
- Which periods of the year tend to be weakest?
- What is Performance by Day of Year?
- Are there any strong seasonal windows right now?

Load:

1. `./skills/sentimentrader-helper/references/Case/seasonality-cases.md`
2. If no case matches:
   - `./skills/sentimentrader-helper/references/Seasonality/seasonality-guide.md`
   - `./skills/sentimentrader-helper/references/Seasonality/other-charts-and-data.md`

---

## 5. Cross-Module Routing

Top-level modules are independent by default.

Use multiple modules only when:

1. The user explicitly asks to combine modules.
2. The user's objective clearly requires more than one module.
3. A matched case describes a multi-module workflow.

Examples:

User:
Find AAPL correlation anomalies and then confirm the lagging stock with Scanner.

Primary Route:
Correlation → Symbol Correlation

Additional Module:
Scanner → Smart Stock Scanner

---

User:
Find high-POP short puts, then filter by Beta and Seasonality.

Primary Route:
Scanner → Smart Option Scanner

Additional Modules:
Correlation → Beta Analyzer
Seasonality

---

User:
Find short candidates during September weakness using high Beta and Scanner signals.

Primary Route:
Seasonality

Additional Modules:
Correlation → Beta Analyzer
Scanner → Smart Stock Scanner

---

## 6. Investment Safety Routing

If the user asks for direct buy, sell, short, rotate, rebalance, or trade execution:

Do not give direct trading instructions.

Convert the answer into:

- screening workflow
- candidate evaluation framework
- risk-control checklist
- API workflow if needed

Avoid wording such as:

- buy this
- short this
- enter this trade
- guaranteed
- risk-free
- easy profit
- sure win