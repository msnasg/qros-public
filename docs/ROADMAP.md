# Roadmap

> Reality-aligned next steps, ranked by **information value** — how much each moves the central open question.
> Completed work is recorded as history, not as a future plan. No new alpha search is prioritized until the
> candidate's instability is understood. This roadmap reflects the program's honest state: a method that works,
> and one characterized but non-deployable edge.

## Already completed (history, not roadmap)

These were once roadmap items; they are done and their conclusions are folded into the docs above:

- ✅ Hypothesis-testing engine, regime research, stability research, change-point research.
- ✅ Strategy-family search (found the one gross edge).
- ✅ Execution attribution, execution research (turnover reduction).
- ✅ Capital-allocation and meta-strategy research.
- ✅ Event-driven research (event-intensity conditioning).
- ✅ Execution Reality Layer (capacity surface + passive execution).

## Active and future roadmap

| # | Topic | Why it matters | Difficulty | Depends on |
|---|---|---|---|---|
| **1** | **Robustness / non-stationarity study** of the candidate's walk-forward instability | Directly addresses the *only* blocker between candidate and deployable | Medium | nothing new |
| 2 | **Execution-reality validation on real order-book data** | Confirms or kills the passive-execution capacity result before any capital | Medium-High | live depth/quote data |
| 3 | **Second uncorrelated edge discovery** | The only path to scale and to a rotation mechanism | High | informed by #1 |
| 4 | **Capacity-aware research** (impact, routing, capacity ceiling) | Tests whether the boutique ceiling can be raised responsibly | High | #2 |
| 5 | **Portfolio-level research** (combining edges, diversification, rotation) | Turns isolated edges into a system; revives the "switch between strategies" idea | High | #3 |
| 6 | **Adaptive-systems research** | Long-term: methods that respond to non-stationarity rather than assuming it away | Research-grade | #1, #5 |

## The single highest-value next experiment

### → #1 — Robustness / non-stationarity diagnosis

Every framework converged on one fact: positive net is achievable, but **walk-forward stability never clears the
bar** under honest (causal) estimation. Until we understand *why* the edge is unstable through time, no execution
or allocation engineering makes it deployable, and no capital decision is defensible.

**It must answer, falsifiably:**
1. Is the instability **structural or artifactual** (e.g. coverage, survivorship, a single time window)?
2. How **concentrated** is the out-of-sample result in a handful of events — i.e. is it a process or a small lucky sample?
3. Is there an execution-side **holding regime** where stability improves *without* touching the signal?
4. Does it survive a **true holdout** never used by any prior stage (closing the selection-bias loop)?

**Discipline (mandatory):** signal frozen; causal-only statistics; constant-average-leverage; strict holdout;
negative results reported. **No** signal tuning and **no** new alpha search inside this study.

**Decision gate after #1:**
- If the instability is **fixable** → proceed to #2 (real-data validation) toward a small, honest deployment.
- If it is **fundamental non-stationarity** → stop engineering this signal; reclassify it as an opportunistic
  overlay and reallocate research to #3 (a second edge).

## Explicitly not on the roadmap

Re-testing rejected approaches (carry, simple mean reversion, factor/residual models, fixed-regime scheduling,
dynamic sizing/leverage as a return source, non-breakout event families as net edges, latency entry, liquid-only
filtering). Re-walking these would be a governance failure, not research — they are documented in
[`LESSONS_LEARNED.md`](LESSONS_LEARNED.md).
