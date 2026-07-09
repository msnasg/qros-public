# Contributing & Scope

> This repository is the **archived, public, documentation-only** record of the Quant Research OS program. It is a
> portfolio and knowledge artifact, not an actively developed codebase. This document explains what the repository
> is, what it deliberately excludes, and how to engage with it.

## Project status: archived

The research program has reached its intended conclusion and is in **archive mode**. Its successor project —
**Strategy Engineering** (see [`FUTURE_WORK.md`](FUTURE_WORK.md)) — carries the work forward in a separate effort.
This repository is therefore **complete and stable**: it is maintained for accuracy and readability, not extended
with new research.

## What is public here

- **Design & architecture** — how the research engine, data lake, evaluation stack, and production layer are built
  ([`ARCHITECTURE.md`](ARCHITECTURE.md), [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md), [`DATA_LAKE.md`](DATA_LAKE.md)).
- **The full research history** ([`PROJECT_HISTORY.md`](PROJECT_HISTORY.md)) and stage-by-stage framework evolution
  ([`docs/FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md)).
- **Findings, negative results, and lessons** ([`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md),
  [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md), [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md),
  [`ENGINEERING_DECISIONS.md`](ENGINEERING_DECISIONS.md)).
- **An honest perimeter** ([`LIMITATIONS.md`](LIMITATIONS.md)) and the forward roadmap ([`FUTURE_WORK.md`](FUTURE_WORK.md)).
- **Teaching artifacts** — one worked hypothesis end-to-end ([`docs/hypothesis_example.md`](docs/hypothesis_example.md),
  [`docs/example_run.md`](docs/example_run.md)) and a static overview dashboard ([`docs/dashboard.html`](docs/dashboard.html)).

## What is deliberately excluded

By design, and non-negotiably, this repository does **not** contain:

- proprietary **signal construction**, exact parameters, or alpha logic;
- the private **research source code** or the event-store internals;
- **raw or derived market data** (the data lake itself is not redistributed);
- production **credentials, keys, or venue-specific execution internals**.

See decision [`ENGINEERING_DECISIONS.md`](ENGINEERING_DECISIONS.md#d11--documentation-only-public-repository) for the
reasoning. The goal is to convey *what the system does and why it can be trusted* at the level a quant researcher,
engineer, recruiter, or technical investor needs — without exposing IP or redistributing exchange data.

## How to engage

- **Reading it as a portfolio.** Start at [`README.md`](README.md); it is the front door and the repository index.
- **Evaluating the rigor.** [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md) and [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md)
  are the most credibility-relevant documents — they show the method catching and correcting itself.
- **Reusing the ideas.** The engineering decisions, the edge-evaluation discipline, and the negative-results catalog
  are meant to be transferable. Cite freely.

## Corrections

Because the value of this archive is its **historical accuracy and technical honesty**, the one welcome form of
contribution is a **factual correction** — a place where the documentation misstates what the program did, found, or
concluded. Corrections should preserve the honest framing: negative results stay negative, limitations stay stated,
and no claim of a scalable profitable strategy is introduced. Archived documents under [`docs/archive/`](docs/archive/)
are **not** maintained and are kept only for historical reference.

## A note on tone

The repository is written to be **technically honest**: it documents a large body of rejections and one thin,
survivable production book as what they are. That honesty is the point. Please keep it.
