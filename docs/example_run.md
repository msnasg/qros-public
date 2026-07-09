# Example Run

A complete, end-to-end research run — from a falsifiable idea to a permanent verdict. This example deliberately shows a **refuted** result, because rejecting ideas honestly is the system's core value.

> **One illustrative example, not the whole story.** This single run shows *how* the engine reaches a verdict.
> For *what the program actually found* across its full research arc — including the one real before-cost edge and
> why it is not deployable — see [Research Summary](../RESEARCH_SUMMARY.md), [Framework Evolution](FRAMEWORK_EVOLUTION.md),
> and [Project History](../PROJECT_HISTORY.md).

## The hypothesis

> **"After a candle with an unusually long upper wick (rejection of higher prices), price falls over the next 1–3 hours."**

Full structure in [`hypothesis_example.md`](hypothesis_example.md).

## Setup

| Parameter | Value |
|---|---|
| Market | BTC/USDT, 1-hour candles |
| Data window | ~2.5 years of real historical candles |
| In-sample / out-of-sample split | 70% / 30%, chronological |
| Trigger threshold | Learned from **in-sample only** (top 10% upper-wick) |
| Transaction cost | Realistic round-trip fee applied to every trade |
| Primary horizon | 3 hours |

The chronological split matters: thresholds are learned on the *earlier* period and judged on the *later, untouched* period. This is what prevents the result from being curve-fit.

## Evidence (out-of-sample)

| Metric | Result |
|---|---|
| Number of out-of-sample triggers | 639 |
| Mean forward return (before fees) | slightly positive, **wrong direction** |
| Fee-adjusted mean return | **−0.12% per trade** |
| Directional t-statistic | **+1.12** |
| Significance bar (\|t\| ≥ 2.0) | ❌ not met |
| Profitable after fees | ❌ no |

## Decision

The pre-declared rule required **both** a significant t-stat (in the short direction) **and** a positive fee-adjusted return. The evidence delivered neither:

- The t-stat (+1.12) was **not significant**, and its sign was **opposite** the expected direction — if anything, price drifted slightly *up* after the trigger.
- After fees, the average trade **lost money**.

### Verdict: ❌ **REFUTED**

## Why this is a good result

The system did exactly what it is designed to do:

1. It took a plausible-sounding idea seriously.
2. It tested it on real data with costs and an honest out-of-sample split.
3. It applied a rule fixed *before* seeing the answer.
4. It **rejected the idea** instead of quietly retuning it until it looked good.
5. It recorded the rejection **permanently**, so the idea won't be naively re-tried as if new.

A trading bot would have been tempted to keep tweaking the threshold until the backtest smiled. This system records a clean *no* — and that negative knowledge is preserved in the research lineage graph alongside everything else.

## What gets recorded

For this run, the system produced an isolated, reproducible record containing:

- the structured hypothesis,
- the experiment definition and parameters,
- the measured evidence (metrics + plots),
- the final verdict,
- an append-only event trail tying it all together,
- a reference to the exact data snapshot used.

Anyone can rebuild this result from those recorded inputs and reach the same verdict — which is the whole point.

> **Takeaway:** in honest quantitative research, most ideas should die. A system you can trust is one that makes those deaths visible, traceable, and permanent.
