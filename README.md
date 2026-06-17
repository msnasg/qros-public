# Quant Research OS

> A research-grade quantitative **hypothesis-testing engine** — a scientific discovery system for markets, not a trading bot.

[![Status](https://img.shields.io/badge/status-active%20research-blue)](#)
[![Architecture](https://img.shields.io/badge/architecture-event--driven-success)](#)
[![Philosophy](https://img.shields.io/badge/philosophy-falsification--first-critical)](#)
[![Reproducible](https://img.shields.io/badge/runs-fully%20reproducible-informational)](#)

---

## What this is

**Quant Research OS** is an engine for testing market ideas the way a laboratory tests hypotheses: state a falsifiable claim, run it against real historical data, measure it honestly, and **let most ideas die.**

It does not place trades. It does not optimize a portfolio. It answers one question, repeatably and without self-deception:

> *"Is there real, statistically defensible evidence for this market pattern — or not?"*

Every idea that enters the system is either **promoted** to validated knowledge or **rejected** with a permanent, traceable record of *why*. Rejected ideas are first-class results: knowing what does **not** work is the majority of real research.

---

## The problem it solves

Most quantitative "research" quietly fails the same way:

| Common failure | How this system prevents it |
|---|---|
| Curve-fitting until a backtest looks good | Decision thresholds are derived from **in-sample data only**, then judged on untouched out-of-sample data |
| Cherry-picking the best result after the fact | Every hypothesis declares its **null hypothesis and pass/fail rule before** it is tested |
| Forgetting which data/version produced a result | Every run is **reproducible** — same inputs, same code version, same outputs |
| "Trust me, it worked" | Every step is recorded in an **event-driven tracking system**; results are independently verifiable |
| Survivorship bias in the idea pipeline | **Rejected ideas are kept**, not deleted — the system remembers its failures |

---

## Why it is *not* a trading bot

| Trading bot | Quant Research OS |
|---|---|
| Executes orders, manages positions | Executes **experiments**, manages **evidence** |
| Goal: make money now | Goal: discover whether an edge *exists at all* |
| Optimizes parameters to maximize return | **Refuses** parameter tuning toward a desired outcome |
| Keeps strategies that "look profitable" | Keeps **knowledge** — including proof that an idea failed |
| Success = profit | Success = a **truthful verdict**, supported or refuted |

This is a **falsification-first** research instrument. Its job is to be hard to fool — including hard for its own author to fool.

---

## Core idea: an event-driven research pipeline

```
Hypothesis  →  Experiment  →  Evidence  →  Decision  →  Knowledge
```

1. **Hypothesis** — a falsifiable, data-driven claim about market behavior.
2. **Experiment** — a deterministic test against real, version-pinned market data.
3. **Evidence** — measured outcomes: returns, statistical significance, fee-adjusted performance, out-of-sample behavior.
4. **Decision** — a strict, pre-declared rule decides **SUPPORTED** or **REFUTED**.
5. **Knowledge** — the verdict is recorded permanently and linked into a **research lineage graph** connecting ideas, tests, data, and outcomes.

Every stage emits immutable records, so any result can be traced end-to-end and rebuilt from scratch.

---

## Key capabilities

- 🔁 **Reproducible research runs** — every run is isolated and replayable from its recorded inputs.
- 🧾 **Event-driven tracking** — an append-only record of everything that happened, in order.
- 📦 **Dataset versioning** — each experiment is pinned to an exact, content-addressed snapshot of the data it used.
- ⚖️ **Falsification-first evaluation** — pass/fail rules and the null hypothesis are fixed *before* testing.
- 🧪 **Out-of-sample by default** — thresholds learned in-sample, judged out-of-sample, costs included.
- 🚫 **No subjective strategy tuning** — no knob-twisting toward a flattering result.
- 🕸️ **Research lineage graph** — a connected map of hypotheses, experiments, evidence, and verdicts.

---

## Architecture at a glance

```mermaid
flowchart LR
    A[Market Data Sources] --> B[Hypothesis Generator]
    B --> C[Experiment Runner]
    C --> D[(Event-Driven<br/>Tracking System)]
    D --> E[Projections]
    E --> F[Research Lineage Graph]
    E --> G[Reports]
    E --> H[Dashboard]

    classDef core fill:#1f2937,stroke:#60a5fa,color:#e5e7eb;
    classDef io fill:#0f172a,stroke:#34d399,color:#e5e7eb;
    class B,C,D,E core;
    class A,F,G,H io;
```

> Data flows one way. Nothing downstream can rewrite what happened upstream — that is what makes results trustworthy.

See [`docs/architecture.md`](docs/architecture.md) for the full walkthrough.

---

## A real example (a *refuted* idea)

The system's most common — and most valuable — output is a clean rejection.

**Hypothesis:** *After a candle with an unusually long upper wick (a rejection of higher prices), price tends to fall over the next 1–3 hours.*

| Field | Value |
|---|---|
| Market | BTC/USDT, 1-hour candles |
| Trigger | Upper-wick size in the top 10% of the in-sample distribution |
| Expected direction | Short (price falls) |
| Out-of-sample t-stat | **+1.12** (wrong sign, not significant) |
| Fee-adjusted mean return | **−0.12%** per trade |
| **Verdict** | ❌ **REFUTED** |

The pattern not only failed the significance bar — it pointed the *opposite* way. The system recorded a permanent rejection rather than quietly discarding the idea.

Full write-up: [`docs/hypothesis_example.md`](docs/hypothesis_example.md) · [`docs/example_run.md`](docs/example_run.md)

---

## Documentation

| Document | What's inside |
|---|---|
| [System Overview](docs/system_overview.md) | The philosophy and how the pieces fit together |
| [Architecture](docs/architecture.md) | The pipeline, component by component |
| [Hypothesis Example](docs/hypothesis_example.md) | How one falsifiable claim is structured |
| [Example Run](docs/example_run.md) | A complete run, from idea to verdict |
| [Project Structure](docs/project_structure.md) | How the repository is organized |
| [System Flow Diagram](docs/diagrams/system_flow.mmd) | The end-to-end Mermaid diagram |

---

## Design principles

- **Append-only, never overwrite.** History is immutable; results can always be audited.
- **Reproducibility over convenience.** If a result can't be rebuilt, it doesn't count.
- **The null hypothesis wins ties.** An idea is rejected unless the evidence clearly says otherwise.
- **Failure is data.** Rejected ideas are preserved as permanent negative knowledge.

---

*This repository is a public, sanitized portfolio overview of a larger private research system. It communicates the design and philosophy without exposing internal implementation, raw data, or execution internals.*
