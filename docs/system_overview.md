# System Overview

## What it is

Quant Research OS is a **scientific discovery engine for markets**. It generates falsifiable hypotheses about market behavior, tests them against real historical data under strict rules, and produces a permanent, auditable verdict for each one.

It is built around a single conviction: **most market ideas are wrong, and a good research system makes it easy to find that out and impossible to hide it.**

## The mental model

Think of it as a laboratory, not a trading desk.

- A **trading bot** asks *"how do I act on this signal?"*
- This system asks *"does this signal actually exist?"*

Only ideas that survive honest testing earn the label of validated knowledge. Everything else is recorded as a rejection — and rejections are kept, because knowing what *doesn't* work is the bulk of real research.

## The pipeline

```
Hypothesis  →  Experiment  →  Evidence  →  Decision  →  Knowledge
```

### 1. Hypothesis
A falsifiable claim about market behavior, derived from the data itself rather than intuition. Each hypothesis must declare, up front:
- a **trigger** (an observable market condition),
- an **expected direction** (what should happen next),
- a **measurable outcome** (e.g. forward 1–3 hour return),
- a **null hypothesis** (the "nothing is happening" baseline),
- a **pass/fail rule** fixed *before* the test runs.

### 2. Experiment
A deterministic test against real, version-pinned market data. The experiment:
- learns any thresholds from **in-sample data only**,
- evaluates on an untouched **out-of-sample** segment,
- includes realistic **transaction costs**,
- produces the same result every time it is run on the same inputs.

### 3. Evidence
The measured outcomes — return, statistical significance (t-stat), fee-adjusted performance, out-of-sample behavior, and supporting plots. Evidence is recorded immutably and tied to the exact dataset snapshot that produced it.

### 4. Decision
A strict, pre-declared rule converts evidence into a verdict:

| Verdict | Meaning |
|---|---|
| **SUPPORTED** | The pattern cleared the significance bar *and* was profitable after costs, out-of-sample. |
| **REFUTED** | It did not. (The common, expected outcome.) |

There is no manual override and no "let me retune it and try again." The rule decides.

### 5. Knowledge
The verdict becomes permanent. It is linked into a **research lineage graph** that connects every idea to the experiments that tested it, the data that fed it, and the evidence that decided it.

## What makes results trustworthy

| Guarantee | How it's achieved |
|---|---|
| **Reproducible** | Every run is isolated and can be rebuilt from its recorded inputs and code version. |
| **Auditable** | An append-only, event-driven tracking system records every step in order. |
| **Honest** | Decision rules and the null hypothesis are fixed before testing — no fitting to the answer. |
| **Cost-aware** | Fees are included; a result that only works "before costs" is treated as a failure. |
| **Out-of-sample** | Thresholds learned on one period are judged on a different, untouched period. |

## What it deliberately does *not* do

- It does not execute trades or manage positions.
- It does not optimize parameters toward a target return.
- It does not delete or hide ideas that failed.
- It does not let a human nudge a borderline result over the line.

## The research validation rules

Underneath the simple pipeline sits a set of **research validation rules** that enforce the guarantees above — immutability, reproducibility, falsifiability, dataset pinning, and isolation between runs. This public overview keeps those rules at the conceptual level; the point to take away is that they are *mechanical*, not optional, and the system fails a run that violates any of them.

## Outcome

A traceable knowledge base where every entry can be rebuilt from the exact data and test that produced it. In
practice, the **large majority of that knowledge is rejections** — most market ideas are wrong, and the system's
value is in establishing that honestly. Across its full life the program confirmed **real, causally-anchored
information** (event intensity, order flow, volatility magnitude, higher-timeframe trend) but found **no single
scalable robust alpha** in directional perpetual price data — a conclusion reached independently on an 8h grid, in
the microstructure, across a 360-million-bar intraday lake, and by a genetic search. Its durable outputs are
**infrastructure and knowledge**, plus one thin, survivable production book. No scalable profitable strategy is
claimed — the outcome is *understanding*, not a signal. See [Research Summary](../RESEARCH_SUMMARY.md),
[Project History](../PROJECT_HISTORY.md), and [Negative Results](../NEGATIVE_RESULTS.md).
