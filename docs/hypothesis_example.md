# Hypothesis Example

This page shows how a single, falsifiable hypothesis is structured before it is ever tested. The example is a realistic market-microstructure idea, simplified for clarity.

## The idea

> **"A candle with an unusually long upper wick signals rejection of higher prices, so price should fall over the next 1–3 hours."**

A long upper wick means buyers pushed price up during the hour but sellers forced it back down by the close. A natural intuition is that this "rejection" predicts a short-term decline. It's plausible — which is exactly the kind of idea that deserves a strict test rather than belief.

## Structured hypothesis

| Field | Specification |
|---|---|
| **Category** | Market microstructure |
| **Market** | BTC/USDT, 1-hour candles |
| **Trigger** | Upper-wick length (relative to recent volatility) in the **top 10%** of the in-sample distribution |
| **Expected direction** | **Short** — price falls after the trigger |
| **Measured outcome** | Forward return over the next 1, 2, and 3 hours (3h is the primary horizon) |
| **Null hypothesis** | The average forward return after the trigger is **zero** — the wick carries no information |
| **Pass/fail rule** | Declared **before** testing (see below) |

## The pass/fail rule (fixed in advance)

A hypothesis is only **SUPPORTED** if it clears *both* bars on the out-of-sample data:

1. **Statistical significance** — directional t-statistic with magnitude **≥ 2.0**, in the expected direction.
2. **Economic significance** — mean return is **positive after transaction costs**.

If either bar is missed, the verdict is **REFUTED**. There is no retuning and no manual override.

## Why this is falsifiable

The hypothesis can clearly fail, and the conditions for failure are written down before any data is seen:

- The trigger is **objective** (a percentile threshold learned from in-sample data only).
- The outcome is **measurable** (forward return).
- The null hypothesis is **explicit** (zero average forward return).
- The decision is **mechanical** (a fixed t-stat and fee-adjusted-return rule).

This is the difference between a research hypothesis and a hopeful narrative: it commits to what would prove it wrong.

## What happens next

The hypothesis is handed to the Experiment Runner, which tests it against real, version-pinned data, splits in-sample from out-of-sample, includes fees, and applies the rule above to reach a verdict.

➡️ See the full result in [`example_run.md`](example_run.md). *(Spoiler: this idea was refuted — and that is a perfectly good outcome.)*
