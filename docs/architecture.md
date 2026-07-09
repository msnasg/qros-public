# Architecture — The Research Engine

A high-level view of how an idea travels through the system, from raw market data to a permanent verdict. This page
details **Layer 1, the event-sourced research engine**. For the whole platform — data lake, evaluation stack, and
production layer — see the root [`ARCHITECTURE.md`](../ARCHITECTURE.md).

## End-to-end flow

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

Data flows in one direction. Anything downstream is a **read-only view** of what already happened — nothing can reach back and rewrite history. That one-way property is the foundation of the system's trustworthiness.

## Components

### 1. Market Data Sources
Real historical market data (e.g. crypto OHLCV candles). Before any test runs, the relevant slice of data is captured as a **versioned, content-addressed snapshot**. Every experiment is pinned to a specific snapshot, so a result can always be reproduced against the exact data that produced it.

### 2. Hypothesis Generator
Produces **falsifiable, data-driven** claims about market behavior. Rather than starting from intuition, it inspects market features — volatility, volume anomalies, candle microstructure, regime shifts, cross-timeframe relationships — and proposes structured hypotheses, each with a trigger, expected direction, measurable outcome, and explicit null hypothesis.

### 3. Experiment Runner
Executes each hypothesis as a **deterministic experiment** against real data:
- learns thresholds from **in-sample** data only,
- evaluates on a held-out **out-of-sample** segment,
- includes **transaction costs**,
- measures return, statistical significance, and fee-adjusted performance,
- applies a **pre-declared pass/fail rule** to reach a verdict.

Each experiment runs in **isolation** — its own workspace, its own records, nothing shared or overwritten.

### 4. Event-Driven Tracking System
The system's memory. Every meaningful step — hypothesis created, experiment started, evidence recorded, verdict reached — is written as an **immutable, ordered record**. Nothing is ever edited or deleted. This append-only log is the single source of truth; everything else is derived from it.

### 5. Projections
Read-only views built by replaying the tracked events. Projections turn the raw stream of "what happened" into useful shapes: dashboards of active research, summaries of outcomes, and the inputs to the lineage graph and reports. Because they are derived, they can always be rebuilt from scratch.

### 6. Research Lineage Graph
A connected map of the research itself: which hypotheses led to which experiments, which data they used, what evidence resulted, and what was decided. It makes the *relationships* between ideas visible — including clusters of related rejections and the chain of reasoning behind any validated edge.

### 7. Reports
Human-readable summaries generated purely from projections — experiment results, evidence write-ups, and outcome dossiers. Reports are rendered views, never a separate source of truth.

### 8. Dashboard
A read-only visual layer for exploring the current state of research: what's been tested, what survived, what was rejected, and how confident the evidence is.

## Architectural properties

| Property | What it means in practice |
|---|---|
| **Event-driven** | The ordered log of events is the source of truth; all views are derived from it. |
| **Append-only** | Records are never modified or deleted, so history is always auditable. |
| **One-way data flow** | Downstream components read; they never mutate upstream state. |
| **Deterministic** | The same inputs, code version, and seed always produce the same outputs. |
| **Isolated runs** | Each experiment is self-contained and independently reproducible. |
| **Data versioning** | Every result is pinned to an exact, content-addressed data snapshot. |

## Why this shape

The design exists to make results **hard to fake — even by accident**. Because state can only move forward and is never overwritten, and because every result is tied to versioned data and a fixed decision rule, any claim the system makes can be traced, audited, and rebuilt independently. That is the difference between a backtest and a research result.
