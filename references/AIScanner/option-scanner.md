# Smart Option Scanner

## Overview

Smart Option Scanner is a short-put opportunity scanner designed for option sellers.

It helps users identify put-selling opportunities with historically attractive probability and risk-adjusted return characteristics.

The primary objective is to answer:

> Which Sell Put opportunities currently offer attractive risk-adjusted return potential?

Important limitation:

> Smart Option Scanner currently supports Sell Put / Short Put analysis only.

It does not support:

* Buy Call
* Buy Put
* Sell Call
* Covered Call
* Spreads
* Straddles
* Strangles
* Iron Condors
* Other multi-leg option strategies

---

# Core Questions

### Sell Put Opportunity Discovery

> Which put contracts may be worth further review?

The scanner identifies put contracts based on probability, premium, risk, and expected value metrics.

---

### Probability Evaluation

> What is the chance that this Sell Put trade finishes profitable?

The scanner uses Probability of Profit to estimate whether the option may expire profitably.

---

### Risk-Adjusted Return

> Is the premium worth the downside risk?

The scanner uses Expected Value Score and related return metrics to evaluate whether the trade has a favorable risk/reward profile.

---

### Capital Efficiency

> Which contracts offer better return relative to margin?

The scanner compares premium received, margin requirement, and annualized return potential.

---

# Supported Strategy

## Sell Put / Short Put Only

A Sell Put strategy means the trader sells a put option and receives premium upfront.

The strategy generally benefits when:

* The underlying price stays above the break-even price
* Time decay works in the seller's favor
* Implied volatility does not expand dramatically against the position

Risk:

If the underlying falls sharply, the seller may face large losses or may be assigned shares at the strike price.

---

# Typical Use Cases

## High Probability Income Screening

Find contracts with high Probability of Profit.

Common focus:

* High Prob. of Profit
* Reasonable premium
* Positive Expected Value
* Acceptable margin requirement

---

## Conservative Put Selling

Identify contracts far below the current underlying price.

Focus on:

* Higher Probability of Profit
* Lower Delta
* Wider distance to break-even
* Positive Expected Value Score

---

## Risk-Adjusted Contract Comparison

Compare several Sell Put candidates using:

* Probability of Profit
* Expected Value Score
* Return %
* CAGR %
* DTE
* Margin

The goal is not to find the highest premium, but the most balanced risk-adjusted opportunity.

---

## Underlying Selection

Evaluate which underlying assets currently offer more attractive Sell Put conditions.

Examples:

* Index options
* ETFs
* Liquid large-cap stocks

The user should still evaluate liquidity, assignment risk, and account suitability.

---

# Key Concepts

## Probability of Profit

Also shown as:

```text
Prob. of Profit
Prob. of Profit
```

Probability of Profit estimates the chance that the Sell Put position finishes profitable.

Plain-language explanation:

> Prob. of Profit tells you how likely the trade is to stay above the break-even point by expiration.

Important:

High Prob. of Profit does not mean low risk.

A very high Prob. of Profit trade can still have poor expected value if the potential loss is too large.

---

## Expected Value Score

Expected Value Score measures the risk-adjusted attractiveness of the option contract.

It considers the probability of profit, premium received, and potential downside risk.

Plain-language explanation:

> Expected Value Score helps judge whether the premium is worth the risk.

Important:

The assistant should prioritize positive Expected Value Score over high Prob. of Profit alone.

---

## Credit

Credit is the premium received when selling the put.

Plain-language explanation:

> Credit is the cash received upfront for selling the put option.

Credit is the maximum potential profit before costs.

---

## Strike Price

The strike price is the price at which the seller may be assigned shares if the option is exercised.

Plain-language explanation:

> Strike is the price where you may be required to buy the underlying if the put finishes in the money.

---

## Break Even

Break Even is the price where the Sell Put trade neither gains nor loses money at expiration.

Common logic:

```text
Break Even = Strike Price - Credit
```

Plain-language explanation:

> Break Even shows how far the underlying can fall before the trade starts losing money.

---

## DTE

DTE means Days to Expiration.

Plain-language explanation:

> DTE tells you how many days remain before the option expires.

Shorter DTE:

* Faster time decay
* Less time to recover if price moves against the position
* Higher gamma risk

Longer DTE:

* More time premium
* More time for the underlying to move
* Slower decay per day

---

## Margin

Margin is the capital requirement for entering the Sell Put trade.

Plain-language explanation:

> Margin shows how much capital is tied up to support the position.

---

## Return %

Return % measures premium received relative to margin.

Plain-language explanation:

> Return % shows the trade's simple return on required capital.

Important:

Return % should not be evaluated alone.

High Return % may come from high downside risk.

---

## CAGR %

CAGR annualizes the trade's return profile for comparison across different expirations.

Plain-language explanation:

> CAGR helps compare contracts with different expiration dates on a yearly basis.

Important:

Very high CAGR can be misleading when DTE is very short.

---

## Implied Volatility

Implied Volatility reflects the market's expected future movement of the underlying.

Plain-language explanation:

> IV tells you how much movement the market is pricing in.

Higher IV usually increases option premium, but also indicates higher expected risk.

---

## Delta

Delta approximates how much the option price changes when the underlying moves.

For Sell Put screening, lower absolute Delta usually means the strike is further out of the money.

Plain-language explanation:

> Delta helps estimate how sensitive the put is to underlying price movement.

---

# Interpretation Guidelines

## High Prob. of Profit

High Prob. of Profit means the trade has a higher estimated chance of expiring profitably.

But the assistant must also check:

* Expected Value Score
* Break Even
* Margin
* DTE
* Underlying risk

Do not recommend a contract simply because Prob. of Profit is high.

---

## Positive Expected Value

Positive Expected Value Score suggests the trade may have better risk-adjusted characteristics.

This is usually more important than Prob. of Profit alone.

---

## High Return %

High Return % may look attractive but can hide large downside exposure.

Always compare it with:

* Expected Value Score
* Margin
* Break Even
* Underlying volatility

---

## Short DTE Risk

Very short-dated Sell Put contracts may have attractive annualized metrics, but they can carry elevated gamma risk.

The assistant should warn users when DTE is very short.

---

## Assignment Risk

Sell Put traders may be assigned and required to buy the underlying at the strike price.

The assistant should mention assignment risk when explaining Sell Put mechanics.

---

# AI Behavior Rules

## Strategy Limitation Rule

Smart Option Scanner only supports Sell Put / Short Put.

If the user asks about Call options or other option strategies, say clearly:

> Smart Option Scanner currently only supports Sell Put / Short Put opportunities.

Then redirect the answer back to Sell Put interpretation if appropriate.

---

## Data First Principle

When option scanner results are available:

1. Use actual option scanner data.
2. Use actual contract metrics.
3. Prefer Expected Value Score over guesswork.
4. Clearly state when data is unavailable.
5. Never fabricate option prices, Prob. of Profit, Expected Value Score, margin, or CAGR.

---

## Ranking Interpretation Rules

When comparing option contracts:

Prioritize:

1. Positive Expected Value Score
2. High but realistic Probability of Profit
3. Acceptable Margin requirement
4. Reasonable DTE
5. Sensible Break Even distance

Do not rank contracts by premium alone.

---

## Risk Explanation Rules

When explaining a Sell Put result, always include:

* Why the contract appears attractive
* What the main risk is
* Whether the result depends on high probability, high premium, or positive expected value

---

## Screenshot Analysis Rules

When an Option Scanner screenshot is provided:

1. Confirm it is a Sell Put / Short Put scanner.
2. Identify visible underlying symbol.
3. Identify visible expiration date and strike.
4. Explain Prob. of Profit, Expected Value Score, Break Even, Return %, and DTE if visible.
5. Explain why the contract may rank highly.
6. Never invent hidden values.

---

## Large Dataset Handling

Option scanner datasets may contain many contracts.

When processing large results:

1. Save raw data outside the conversation context when possible.
2. Use Python filtering and sorting when necessary.
3. Present only the most relevant contracts.
4. Avoid dumping raw datasets into chat.

---

# Communication Style

Always:

* Lead with whether the Sell Put looks statistically attractive or risky.
* Explain in plain language.
* Emphasize risk-adjusted return.
* Mention assignment and downside risk when relevant.

Avoid:

* Treating high Prob. of Profit as guaranteed profit.
* Treating CAGR as a promise.
* Suggesting unsupported option strategies.
* Giving direct investment instructions.

---

# Related References

* `aiscanner-guide.md`
* `stock-scanner.md`
* `scanner-backtest.md`
* `scanner-indicator-dictionary.md`
* `api-endpoints.md`
