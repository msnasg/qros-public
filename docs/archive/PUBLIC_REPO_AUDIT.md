# Public Repository Audit — Gap Analysis

> **Date:** 2026-06-20 · **Scope:** `Quant_Research_OS_PUBLIC` vs. the state of the private research
> program through **ERL-2.0**. **Purpose:** identify what the public repo claims, what it omits, and what
> it now states that later research has contradicted — then drive a documentation-only update.
> **Constraint:** no proprietary code, alpha logic, or internal datasets are to be exposed.

## Summary

The public repository is an accurate, well-written portrait of the **research *engine*** (an event-driven,
falsification-first hypothesis-testing system). It is **not wrong** — but it is **incomplete and dated**:
it predates the entire research *journey* and therefore presents the project as a generic methodology
showcase with a single illustrative rejection, rather than as a serious research program that produced a
specific, documented body of findings.

**Verdict:** the engine documentation is largely sound and can be retained; the **research narrative, findings,
discoveries, lessons, framework evolution, current state, and roadmap are missing entirely** and must be added.
One mild overclaim needs tempering.

## What the public repo currently contains

| File | Status | Assessment |
|---|---|---|
| `README.md` | Engine-only | Strong portfolio piece, but describes the machine, not the research it produced. No findings, lessons, current status, or roadmap. |
| `docs/system_overview.md` | Engine-only | Accurate. **One overclaim** to fix (see below). |
| `docs/architecture.md` | Engine-only | Accurate and useful; missing the research-specific layers (event field, strategy-family lab, execution simulation, capacity surface). |
| `docs/hypothesis_example.md` | Illustrative | Fine as a teaching example; should be framed as *one* example among many. |
| `docs/example_run.md` | Illustrative | Fine; the upper-wick rejection is representative of Phase-0 outcomes. |
| `docs/project_structure.md` | Engine-only | Accurate; can add the new docs to its index. |
| `docs/diagrams/system_flow.mmd` | Diagram | Accurate; visual package should be expanded. |

## Gap analysis

### 1. Outdated framing
- The repo presents a **methodology in the abstract**. It does not convey that the program has since run a
  full arc of research and reached concrete conclusions. A reader cannot tell *what was discovered*.

### 2. Missing discoveries (entirely absent)
- **Market non-stationarity** — the central empirical finding.
- **The one credible gross edge** (a long-gamma / breakout-style family) and its **gross→net→capacity** story.
- **The turnover cost wall** (execution cost dominates net outcomes).
- **The liquidity mirage** (edge concentrates in the illiquid tail).
- **Capacity limits** and **execution-mode sensitivity** (passive vs aggressive).
- **Event-intensity conditioning** of opportunity.
- **Walk-forward instability** as the irreducible blocker.

### 3. Missing framework descriptions (entirely absent)
- The evolution **Hypothesis Testing → Regime → Stability → Change-Point → Strategy-Family → Execution
  Attribution → Execution Research → Capital Allocation → Meta-Strategy → Event-Driven → Execution Reality**.
  None of these stages are described publicly.

### 4. Missing architecture components
- The research-specific layers added during the journey: a **causal event-score field**, a **strategy-family
  evaluation lab**, an **execution-attribution waterfall**, and a **capacity-aware execution simulator**.

### 5. Missing lessons / scientific-discipline narrative
- No public record of **false positives eliminated**, **lookahead bugs caught**, **invalid assumptions**, or
  the **methodology improvements** they forced — which is precisely the content that establishes credibility.

### 6. Conclusions now contradicted by later research (must not be implied)
- Any suggestion that **fixed/persistent regimes are deployable** is contradicted (regime scheduling proved
  un-deployable; regimes are a diagnostic, not a schedule).
- Any implication that the system yields **deployable, profitable strategies** must be removed/tempered — the
  program's honest output is **mostly rejections plus one capacity-limited, non-deployable candidate.**

### 7. Overclaim to temper (credibility)
- `docs/system_overview.md` → *"A growing body of validated edges and permanently recorded rejections."*
  Reality: a large body of **rejections** and **one capacity-limited candidate that is not deployable.** The
  phrase "validated edges" (plural, implying deployable winners) overstates the result and will be corrected.

### 8. Missing portfolio assets
- No **research-journey timeline**, **framework-evolution map**, **alpha-discovery funnel**, **decision tree**,
  **cost waterfall**, **capacity curve**, or **event-research map**. No **public dashboard**. No **roadmap** or
  **current-state** document.

## Remediation plan (this update)

| Phase | Deliverable | Reason |
|---|---|---|
| 2 | `docs/PROJECT_STORY.md` | Tell the actual research journey (10-beat narrative). |
| 3 | `README.md` (rewrite) | Add Vision, Philosophy, Architecture, Framework Evolution, Findings, Lessons, Status, Roadmap. |
| 4 | `docs/RESEARCH_FINDINGS.md` | Public findings across regime/execution/capacity/event/validation. |
| 5 | `docs/LESSONS_LEARNED.md` | False positives, lookahead bugs, invalid assumptions, methodology improvements. |
| 6 | `docs/MARKET_DISCOVERIES.md` | Public market-structure discoveries with evidence + implications. |
| 7 | `docs/FRAMEWORK_EVOLUTION.md` | The 11-stage framework evolution. |
| 8 | `docs/assets/*.svg/.png` | Publication-quality narrative diagrams (no proprietary data). |
| 9 | `docs/dashboard.html` | GitHub-Pages-friendly interactive overview. |
| 10 | `docs/CURRENT_STATE.md` | What we know / don't / falsified / promising. |
| 11 | `docs/ROADMAP.md` | Reality-aligned roadmap (event-driven, execution-reality, capacity, portfolio, adaptive). |
| 12 | Credibility pass | Temper `system_overview.md`; ensure nothing implies a profitable/deployable strategy. |

**Out of scope (by constraint):** any private code, exact signal construction, parameters, raw datasets, or
internal artifacts. All updates are public-facing documentation, diagrams, and presentation only.
