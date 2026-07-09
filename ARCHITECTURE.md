# Architecture

> How the whole platform is put together — from the event-sourced research engine, through the data lake and the
> evaluation stack, to the production strategy layer. This is a conceptual architecture; it describes structure and
> data flow without exposing internal schemas, signal construction, or execution internals. For the engine's
> component-by-component detail see [`docs/architecture.md`](docs/architecture.md); for the catalog of every named
> subsystem see [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md).

## The two architectures

A central lesson of the program (see [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md)) is that **research and production
demand different architectures**, and conflating them is a source of self-deception.

| | Research architecture | Production architecture |
|---|---|---|
| **Goal** | Learn the truth about a hypothesis, cheaply and honestly | Trade a known edge survivably |
| **Optimizes for** | Auditability, reproducibility, resistance to self-deception | Risk control, execution realism, backtest≡live parity |
| **Core primitive** | Append-only event log + immutable experiment record | One risk-managed order book with a single source of truth |
| **Failure mode it fights** | False positives (lookahead, selection, cost-blindness) | Ruin (drawdown, leverage, execution slippage) |
| **Realized as** | Era I engine + the evaluation stack | `EdgePortfolioV1` + the production robustness layer |

The rest of this document describes both, and how the first produced the inputs to the second.

---

## Layer 1 — The event-sourced research engine

A one-way, append-only pipeline. Nothing downstream can rewrite what happened upstream — that is the foundation of
the system's trustworthiness.

```mermaid
flowchart LR
    A[Market Data<br/>versioned snapshots] --> B[Hypothesis<br/>Generator]
    B --> C[Experiment<br/>Runner]
    C --> D[(Append-only<br/>Event Store)]
    D --> E[Projections]
    E --> F[Research Lineage Graph]
    E --> G[Reports]
    E --> H[Dashboard]
    classDef core fill:#1f2937,stroke:#60a5fa,color:#e5e7eb;
    classDef io fill:#0f172a,stroke:#34d399,color:#e5e7eb;
    class B,C,D,E core; class A,F,G,H io;
```

The **hash-chained event log is the single source of truth.** All entity state, dashboards, and reports are
*derived* by folding events and are fully rebuildable; nothing mutates state except appending an event. Each
experiment runs in isolation, pinned to a content-addressed data snapshot, learns thresholds in-sample, judges
out-of-sample after costs, and applies a pre-declared pass/fail rule. See [`docs/architecture.md`](docs/architecture.md).

**Architectural properties:** event-driven · append-only · one-way data flow · deterministic · isolated runs ·
data-versioned. Together they make a result *hard to fake, even by accident.*

---

## Layer 2 — The data platform

The research is only as trustworthy as its data. The program built a **content-addressed snapshot layer** for the
8h campaign and, later, a **full-universe intraday data lake** for high-resolution research.

```mermaid
flowchart TB
    subgraph Ingest
      X1[Native Binance REST/WS client]
      X2[Universe + survivorship metadata]
      X3[Funding / OI / liquidation feeds]
    end
    X1 & X2 & X3 --> R[Raw store<br/>idempotent, resumable]
    R --> M[Manifest + coverage audit]
    M --> L[(Intraday Data Lake<br/>~552 symbols · ~360M bars<br/>1m/5m/15m/1h)]
    L --> F[Feature store<br/>causal OFI/VPIN, vol, regimes]
    F --> EV[Evaluation stack]
    classDef s fill:#0f172a,stroke:#34d399,color:#e5e7eb;
    class X1,X2,X3,R,M,L,F,EV s;
```

Key properties: **survivorship-complete** (delisted/settling symbols retained), **resumable** (manifest-driven,
budgeted, restartable batch builds), **causal** (features use only backward-looking information), and **audited**
(coverage and gap reports gate every downstream use). Full detail in [`DATA_LAKE.md`](DATA_LAKE.md).

---

## Layer 3 — The evaluation stack

Between "a signal exists" and "a strategy is deployable" sits a gauntlet of independent, reusable evaluators. Each
was built to kill a specific illusion; a candidate must pass all of them.

```mermaid
flowchart LR
    S[Candidate signal] --> V1[Causality &amp; leakage audit]
    V1 --> V2[Cost-aware execution engine<br/>fill / slippage / impact]
    V2 --> V3[Execution-regime adjustment]
    V3 --> V4[Universe &amp; capacity constraint]
    V4 --> V5[Cross-symbol replication]
    V5 --> V6[Nested walk-forward<br/>robustness tribunal]
    V6 --> V7[Alpha-selection &amp; classification<br/>A / B / C / D / E]
    V7 --> OUT{Keep · Reduce · Discard}
    classDef g fill:#1f2937,stroke:#f59e0b,color:#e5e7eb;
    class V1,V2,V3,V4,V5,V6,V7 g;
```

The stack's guiding principles:

- **A gross-only edge is a failure.** Net-of-realistic-cost is the only metric that decides.
- **Significance is replication, not a p-value.** An edge must hold across many symbols, not pool into one.
- **Beta is not alpha.** A dedicated gate rejects bull-market beta masquerading as skill.
- **Nested walk-forward is the final court.** In-sample selection followed by honest out-of-sample judgment; the
  tribunal is biased to reject and forces no winner.

See [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md) for each named evaluator.

---

## Layer 4 — The strategy-engineering / production layer

The output of the evaluation stack is a short list of **weak-but-real, low-correlation edges**. The production
layer assembles them into a single risk-managed book and enforces backtest≡live parity.

```mermaid
flowchart TB
    E1[Validated edge:<br/>HTF trend context] --> BOOK
    E2[Validated edge:<br/>low-corr short-fade] --> BOOK
    subgraph BOOK[Production book · EdgePortfolioV1]
      direction TB
      P1[Regime adaptation<br/>trend / chop / shock]
      P2[Risk layer<br/>DD de-risk · ≤1x lev · stop policy]
      P3[Execution-cost model<br/>same in backtest and live]
      P4[Portfolio caps<br/>max concurrent · correlation control]
    end
    BOOK --> AF[Alpha Factory<br/>online belief + lifecycle<br/>candidate→production→cooling→retired]
    AF -.monitors, onboards.-> BOOK
    classDef p fill:#1f2937,stroke:#60a5fa,color:#e5e7eb;
    class P1,P2,P3,P4,AF,E1,E2 p;
```

`production_core.py` is the **one source of truth** shared by backtest and live, so a result cannot be an artifact
of a research-only code path. The **Alpha Factory** wraps the book with an online, per-source × regime belief
engine and a candidate lifecycle, so new edges can be onboarded and monitored — and retired — without touching the
production core.

---

## How the layers connect

```mermaid
flowchart LR
    D[Layer 2<br/>Data platform] --> R[Layer 1<br/>Research engine]
    R --> EV[Layer 3<br/>Evaluation stack]
    EV --> K[(Knowledge:<br/>edges · features · cemetery)]
    K --> PR[Layer 4<br/>Production / Strategy Engineering]
    K -.feeds back.-> R
    classDef a fill:#0f172a,stroke:#34d399,color:#e5e7eb;
    class D,R,EV,K,PR a;
```

Data feeds the research engine; the engine feeds the evaluation stack; the stack writes *knowledge* — validated
edges, a feature library, and a permanent cemetery of rejections; and that knowledge is the raw material of the
production layer. The knowledge base also feeds back into the engine: the cemetery prevents re-walking dead paths.
This closed loop — with an honest, append-only knowledge base at its center — **is** the architecture.
