# Project Structure

This public repository is a curated overview of the system. It communicates the design and philosophy without exposing internal implementation, raw data, or execution internals.

## This repository

```
qros-public/
├── README.md                     # Portfolio overview: problem, philosophy, capabilities
└── docs/
    ├── system_overview.md        # The mental model and how the pieces fit together
    ├── architecture.md           # The pipeline, component by component
    ├── hypothesis_example.md     # How one falsifiable claim is structured
    ├── example_run.md            # A complete run, from idea to verdict
    ├── project_structure.md      # This file
    └── diagrams/
        └── system_flow.mmd       # End-to-end Mermaid diagram
```

## The conceptual layout of the full system

The private system is organized around the one-way research pipeline. At a conceptual level, its major areas are:

```
quant-research-os/
├── data/                # Versioned, content-addressed market data snapshots
├── hypotheses/          # Falsifiable, data-driven claims about market behavior
├── experiments/         # Deterministic tests + measured evidence (isolated per run)
├── tracking/            # Append-only, event-driven record of everything that happened
├── projections/         # Read-only views derived by replaying tracked events
├── knowledge/           # Validated edges + permanently recorded rejections
├── lineage/             # The research lineage graph linking ideas, tests, and outcomes
├── reports/             # Human-readable summaries rendered from projections
└── dashboard/           # Read-only visual exploration layer
```

> Folder names here are illustrative groupings of responsibility, not the literal internal layout. The goal is to convey *how the system is organized to think*, not to document its source tree.

## How to read it

1. Start with the [README](../README.md) for the big picture and the architecture diagram.
2. Read the [System Overview](system_overview.md) for the philosophy.
3. See the [Architecture](architecture.md) for how data moves through the pipeline.
4. Follow one idea end-to-end: [Hypothesis Example](hypothesis_example.md) → [Example Run](example_run.md).

## A note on scope

The internals — the event schemas, validation rules, execution engine, and full knowledge graph — are intentionally **not** included here. This export is designed to show *what the system does and why it can be trusted*, at the level a recruiter, quant researcher, engineer, or technical investor needs to evaluate the work.
