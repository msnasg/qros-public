# Quant Research OS

> A research-grade quantitative **discovery system** for markets — and a transparent record of what it
> found. Not a trading bot, and **not a profitable strategy**: a falsification-first laboratory whose primary
> output is honest verdicts, most of them rejections.

[![Status](https://img.shields.io/badge/status-active%20research-blue)](#)
[![Architecture](https://img.shields.io/badge/architecture-event--driven-success)](#)
[![Philosophy](https://img.shields.io/badge/philosophy-falsification--first-critical)](#)
[![Reproducible](https://img.shields.io/badge/runs-fully%20reproducible-informational)](#)
[![Result](https://img.shields.io/badge/best%20candidate-capacity--limited%2C%20not%20deployable-orange)](#)

---

## Vision

Build a market-research instrument that is **hard to fool — including hard for its own authors to fool** — and
use it to learn how crypto markets are actually structured. The goal is not a signal; it is a **method** that
converts every experiment, especially the failures, into permanent, auditable knowledge. Success is measured in
*truthful verdicts*, not in profit.

This repository is a public, sanitized portfolio of a larger private system. It communicates the design,
philosophy, and **research findings** without exposing implementation, signal construction, raw data, or
execution internals.

## Research Philosophy

- **Falsification first.** Every hypothesis declares its null and its pass/fail rule *before* it is tested.
- **Out-of-sample by default.** Thresholds are learned in-sample and judged on untouched out-of-sample data, after costs.
- **No tuning toward a flattering result.** Parameters are pre-declared; results are reported as they fall.
- **Failure is data.** Rejected ideas are kept as first-class negative knowledge, never deleted.
- **Causality is non-negotiable.** Any statistic that decides an action must use only information available at that moment.
- **Reproducibility over convenience.** If a result cannot be rebuilt from pinned inputs, it does not count.

## Architecture Overview

A one-way, append-only research pipeline. Nothing downstream can rewrite what happened upstream — that is the
foundation of the system's trustworthiness.

```mermaid
flowchart LR
    A[Market Data<br/>versioned snapshots] --> B[Hypothesis<br/>Generator]
    B --> C[Experiment<br/>Runner]
    C --> D[(Event-Driven<br/>Tracking)]
    D --> E[Projections]
    E --> F[Lineage Graph]
    E --> G[Reports]
    E --> H[Dashboard]
    subgraph Research-specific layers
      I[Event-Intensity Field] --> C
      J[Strategy-Family Lab] --> C
      K[Execution Attribution] --> C
      L[Capacity-Aware<br/>Execution Simulator] --> C
    end
    classDef core fill:#1f2937,stroke:#60a5fa,color:#e5e7eb;
    classDef io fill:#0f172a,stroke:#34d399,color:#e5e7eb;
    class B,C,D,E core; class A,F,G,H,I,J,K,L io;
```

Full walkthrough: [`docs/architecture.md`](docs/architecture.md) · philosophy: [`docs/system_overview.md`](docs/system_overview.md).

## Research Framework Evolution

The program was not a single experiment but a **chain of frameworks**, each built because the previous one hit a
wall. Each stage isolated one explanation for why a real-looking edge failed to become a deployable one.

![Framework evolution map](docs/assets/framework_evolution_map.png)

```
Hypothesis Testing → Regime Research → Stability Research → Change-Point Research
→ Strategy-Family Research → Execution Attribution → Execution Research
→ Capital Allocation → Meta-Strategy → Event-Driven Research → Execution Reality Layer
```

Stage-by-stage account: [`docs/FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md).

## Major Findings

> Headline numbers below are **research outcomes**, framed to convey the science. They describe a
> *non-deployable* candidate. No profitable strategy is claimed or implied.

![Alpha discovery funnel](docs/assets/alpha_discovery_funnel.png)

- **Classic edges failed.** Carry, mean reversion, and factor/residual approaches did not survive after costs.
- **Markets are non-stationary.** Regimes do not repeat reliably; *which* state is profitable cannot be learned
  from the past and applied to the future. **Fixed-regime scheduling is not deployable.**
- **One real gross edge exists.** A long-gamma / breakout-style family showed a genuine *before-cost* quality
  score (Sharpe ≈ 1.5) that is **causally tied to market-breaking events**.
- **A turnover cost wall dominates.** Most of that gross edge (~85–90%) is consumed by the cost of trading too often.
- **A liquidity mirage.** The edge concentrates in **less-liquid assets**; filtering to liquid names destroys it.
- **Execution mode is first-order.** Switching from aggressive to **passive** order placement roughly **doubled**
  the net result and moved the candidate from "untradable" to a small viable band.
- **Capacity is limited.** The opportunity is net-positive only below a clear capital ceiling — a **boutique niche**.
- **Instability is the blocker.** Even net-positive configurations are reliable in only ~1 of 4 out-of-sample
  windows. This is a property of market non-stationarity, not of execution.

Detail: [`docs/RESEARCH_FINDINGS.md`](docs/RESEARCH_FINDINGS.md) · market structure: [`docs/MARKET_DISCOVERIES.md`](docs/MARKET_DISCOVERIES.md).

## Lessons Learned

The discipline did not decorate the conclusions — **it changed them.**

- **A "fully deployable" result was a lookahead bug.** A robustness metric briefly read 3-of-4 out-of-sample
  windows; the statistic had used whole-sample (future-aware) information. Corrected to past-only, it **collapsed to 1-of-4.**
- **Several false positives were eliminated:** a signal with negative before-cost edge; a controller that
  "improved" results only by holding cash; degenerate edge cases.
- **Assumptions that failed:** stable regimes; "execution alone can fix it"; "smart sizing/leverage adds return";
  "aggressive (taker) costs are the right execution model."
- **Methodology improvements that resulted:** causal-only thresholds; constant-average-leverage comparisons;
  strict in-sample-calibrate / out-of-sample-test separation; reconciliation of every result to ground truth.

Full account: [`docs/LESSONS_LEARNED.md`](docs/LESSONS_LEARNED.md).

## Current Status

![Execution cost waterfall](docs/assets/execution_cost_waterfall.png)

- **Best candidate:** a long-gamma / breakout-style family, traded **passively** with reduced turnover, at
  **boutique scale**. Net quality is attractive in aggregate but **walk-forward-fragile (≈1/4 windows).**
- **Classification:** **CAPACITY-LIMITED — not deployable.** It is a characterized near-miss, not a product.
- **The single blocker:** time-instability (non-stationarity) of the edge. It survived every execution and
  allocation fix attempted.

Living snapshot: [`docs/CURRENT_STATE.md`](docs/CURRENT_STATE.md).

## Future Roadmap

![Capacity curve](docs/assets/capacity_curve.png)

1. **Robustness / non-stationarity study** of the candidate's walk-forward instability — the one blocker. *(Highest value.)*
2. **Real order-book validation** of the passive-execution capacity result before any capital decision.
3. **Second, uncorrelated edge discovery** — the only path to scale and to a rotation mechanism.
4. **Capacity-aware & portfolio-level research**; longer-term, **adaptive systems** that respond to non-stationarity.

Detail: [`docs/ROADMAP.md`](docs/ROADMAP.md).

---

## Documentation

| Document | What's inside |
|---|---|
| [Project Story](docs/PROJECT_STORY.md) | The research journey, plainly told |
| [Research Findings](docs/RESEARCH_FINDINGS.md) | Regime / execution / capacity / event / validation results |
| [Market Discoveries](docs/MARKET_DISCOVERIES.md) | What was learned about crypto market structure |
| [Lessons Learned](docs/LESSONS_LEARNED.md) | False positives, lookahead bugs, discipline improvements |
| [Framework Evolution](docs/FRAMEWORK_EVOLUTION.md) | The 11-stage research arc |
| [Current State](docs/CURRENT_STATE.md) | What we know / don't / falsified / promising |
| [Roadmap](docs/ROADMAP.md) | Reality-aligned next steps |
| [System Overview](docs/system_overview.md) · [Architecture](docs/architecture.md) | The research engine |
| [Hypothesis Example](docs/hypothesis_example.md) · [Example Run](docs/example_run.md) | One idea, end to end |
| [Interactive Dashboard](docs/dashboard.html) | Public overview (GitHub-Pages friendly) |

## What this is *not*

- It does not execute trades or manage positions.
- It does not optimize toward a target return, or tune signals to look good.
- It does **not** contain a profitable or deployable strategy. The honest output is a body of rejections plus one
  capacity-limited candidate that is **not** deployable.

---

*Public, sanitized portfolio overview of a larger private research system. It communicates design, philosophy,
and findings without exposing internal implementation, signal construction, raw data, or execution internals.*
