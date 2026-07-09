# Quant Research OS

> A complete quantitative **research operating system** for crypto markets — and a transparent, archived record of
> what it found. Its primary output is not a profitable strategy but **reusable research infrastructure and a
> documented understanding of what works, what does not, and why.** That understanding is what defined and enabled
> its successor project: **Strategy Engineering.**

[![Status](https://img.shields.io/badge/status-archived%20·%20research%20complete-blue)](#)
[![Architecture](https://img.shields.io/badge/architecture-event--sourced-success)](#)
[![Philosophy](https://img.shields.io/badge/philosophy-falsification--first-critical)](#)
[![Data Lake](https://img.shields.io/badge/data%20lake-~552%20symbols%20·%20~360M%20bars-informational)](DATA_LAKE.md)
[![Outcome](https://img.shields.io/badge/outcome-infrastructure%20%2B%20knowledge-orange)](#)

---

## What this project is

Quant Research OS is a falsification-first research platform built to answer one question honestly, at scale:
**does crypto perpetual price data contain a durable, after-cost, deployable edge — and if not, exactly why not?**

Over its life the program designed a complete research operating system, built a massive crypto data lake, developed
institutional-grade evaluation infrastructure, tested dozens of hypotheses across three independent data regimes,
and documented every result — positive and negative. It answered its question completely, and in doing so produced
the thing a research program is actually *for*: **a reusable body of engineering knowledge and infrastructure**, and
a precise map of the search space. That map is what the next project builds on.

This repository is a **public, sanitized, documentation-only** portfolio of a larger private system. It communicates
design, philosophy, and findings **without exposing implementation, signal construction, raw data, or execution
internals** (see [`CONTRIBUTING.md`](CONTRIBUTING.md)).

## Research philosophy

- **Falsification first.** Every hypothesis declares its null and its pass/fail rule *before* it is tested.
- **Out-of-sample by default.** Thresholds are learned in-sample and judged on untouched out-of-sample data, after costs.
- **Significance is replication.** An edge must hold across many symbols, not pool into a single flattering p-value.
- **Failure is data.** Rejected ideas are kept as first-class negative knowledge, never deleted.
- **Causality is non-negotiable.** Any statistic that decides an action uses only information available at that moment.
- **Reproducibility over convenience.** If a result cannot be rebuilt from pinned inputs, it does not count.

## Architecture at a glance

A one-way, append-only research pipeline feeds a data lake, an evaluation stack, and — for validated edges — a
production layer. Nothing downstream can rewrite what happened upstream; that is the foundation of the system's
trustworthiness. Full detail: [`ARCHITECTURE.md`](ARCHITECTURE.md).

```mermaid
flowchart LR
    D[Data platform<br/>~552 symbols · ~360M bars] --> R[Event-sourced<br/>research engine]
    R --> EV[Evaluation stack<br/>cost · replication · nested WF]
    EV --> K[(Knowledge base<br/>edges · features · cemetery)]
    K --> P[Production layer<br/>EdgePortfolioV1 + Alpha Factory]
    K -.prevents re-walking.-> R
    classDef a fill:#1f2937,stroke:#60a5fa,color:#e5e7eb;
    class D,R,EV,K,P a;
```

## The research arc

The program ran as a **chain of frameworks across six eras**, each built because the previous one hit a wall, each
isolating one explanation for why a real-looking edge failed to become a deployable one.

![Framework evolution map](docs/assets/framework_evolution_map.png)

```
Era I   Research Operating System    Era II  The Framework Chain (11 stages → Execution Reality Layer)
Era III Microstructure Reality       Era IV  Profit-Seeking Inversion
Era V   The Intraday Data Lake       Era VI  Strategy Engineering
```

Full story: [`PROJECT_HISTORY.md`](PROJECT_HISTORY.md) · stage-by-stage: [`docs/FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md).

## Headline findings

> Research outcomes, framed to convey the science. They describe non-deployable candidates and one thin production
> book. No scalable profitable strategy is claimed. Detail in [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md).

![Alpha discovery funnel](docs/assets/alpha_discovery_funnel.png)

- **Information is real; a single scalable robust alpha is not** — confirmed independently on an 8h grid, in the
  microstructure, across a 360M-bar intraday lake, and by a genetic search.
- **Markets are non-stationary.** Regimes do not repeat reliably; fixed-regime scheduling is not deployable.
- **One real gross edge exists** (a long-gamma / breakout family, event-anchored) — but it is turnover-cost-fragile,
  liquidity-trapped, and walk-forward-unstable.
- **Execution is a first-order driver.** Turnover consumed ~85–90% of the one gross edge; passive execution roughly
  doubled net.
- **Information ≠ alpha.** Order flow carries a gross signal that is net-negative after realistic cost.
- **No directional intraday edge.** Only volatility magnitude (non-directional) replicates across the full universe.
- **Combining weak edges works — thinly.** `EdgePortfolioV1` is positive in *both* a bull and a falling market at an
  8% drawdown; the binding constraint on doing better is a *second uncorrelated edge*, which requires orthogonal data.

## Why the discipline matters

The program's conclusions are trustworthy **because several were overturned by its own checks.** A configuration once
read "fully deployable" (walk-forward 3/4) — until review found it depended on a **lookahead bug**; corrected to
past-only, it collapsed to 1/4. Other apparent wins were eliminated the same way (a negative-gross signal, a
controller that "won" only by holding cash, management overlays that overfit). Discipline did not decorate the
conclusions; it *changed* them. See [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md) and [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md).

## The outcome, and the evolution

The project reached its intended research conclusion. Its durable products are an **event-sourced research engine, a
360-million-bar data lake, a uniform edge evaluator, a validated feature library, a failure-mode library, and a
documented map of what works and what does not.** That is exactly what a strategy-engineering practice needs as its
foundation — so the program **evolved by design into its successor**, shifting from *searching for alpha* to
*engineering systems from known weak edges and orthogonal data*. See [`FUTURE_WORK.md`](FUTURE_WORK.md).

---

## Repository index

### Start here
| Document | What's inside |
|---|---|
| [`PROJECT_HISTORY.md`](PROJECT_HISTORY.md) | The complete research arc, all six eras |
| [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md) | Findings by research area + final state |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | The whole platform: engine, data, evaluation, production |

### The knowledge
| Document | What's inside |
|---|---|
| [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md) | Engineering knowledge, each tied to evidence |
| [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) | The cemetery of rejections, documented professionally |
| [`ENGINEERING_DECISIONS.md`](ENGINEERING_DECISIONS.md) | Design decisions and trade-offs (ADRs) |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | A ledger of every major campaign and its verdict |
| [`LIMITATIONS.md`](LIMITATIONS.md) | Honest perimeter around the findings |

### The infrastructure
| Document | What's inside |
|---|---|
| [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md) | Catalog of every major subsystem |
| [`DATA_LAKE.md`](DATA_LAKE.md) | The ~360M-bar, survivorship-complete data platform |
| [`FUTURE_WORK.md`](FUTURE_WORK.md) | The Strategy Engineering pivot and roadmap |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Scope, boundaries, and how to engage |

### Deeper reference
| Document | What's inside |
|---|---|
| [`docs/`](docs/) | Engine reference, teaching artifacts, diagrams, dashboard, and archive ([`docs/README.md`](docs/README.md)) |
| [`docs/FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md) · [`docs/MARKET_DISCOVERIES.md`](docs/MARKET_DISCOVERIES.md) | Stage-by-stage arc · market-structure discoveries |
| [`docs/hypothesis_example.md`](docs/hypothesis_example.md) · [`docs/example_run.md`](docs/example_run.md) | One idea, end to end |

## What this is *not*

- It does not execute trades or manage positions (the research engine); the production strategies are a separate,
  documented layer.
- It does not optimize toward a target return or tune signals to look good.
- It does **not** claim a scalable profitable strategy. The honest output is a large body of rejections, a thin
  survivable production book, and — most importantly — **reusable infrastructure and knowledge.**

---

*Public, sanitized, archived portfolio of a larger private research system. It communicates design, philosophy, and
findings without exposing internal implementation, signal construction, raw data, or execution internals.*
