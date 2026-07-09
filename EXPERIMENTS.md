# Experiments

> A ledger of the program's major experiments and research campaigns — enough to see the *breadth* of what was
> tested and how each verdict was reached, without exposing signal construction or parameters. Verdict tags follow
> the A–E vocabulary in [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md#a-note-on-the-verdict-vocabulary). For the
> narrative behind these, read [`PROJECT_HISTORY.md`](PROJECT_HISTORY.md); for findings, [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md).

## How an experiment was run

Every experiment followed the same skeleton, enforced by the engine:

1. **Hypothesis** — a falsifiable claim with a trigger, expected direction, measurable outcome, null, and a
   pass/fail rule fixed *before* the run.
2. **Data** — pinned to a content-addressed snapshot; causal features only.
3. **Split** — thresholds learned in-sample, judged out-of-sample, then re-checked under (nested) walk-forward.
4. **Cost** — realistic fees, spread, and impact; a gross-only result is a failure.
5. **Verdict** — the pre-declared rule decides; the result is recorded immutably, win or lose.
6. **Reconciliation** — every net result must tie back to its originating backtest.

## The illustrative single run

A complete worked example — from a falsifiable idea to a permanent **REFUTED** verdict — is preserved as a teaching
artifact: [`docs/hypothesis_example.md`](docs/hypothesis_example.md) → [`docs/example_run.md`](docs/example_run.md).
It shows the machinery on one hypothesis; the ledger below shows the machinery at scale.

---

## Ledger

### Era II — the framework chain (8h grid, 525 perps)

| Campaign | Hypothesis (abbrev.) | Verdict |
|---|---|---|
| Persistent-edge (Phase 0) | Carry / mean-reversion / factor-residual edges exist net-of-cost | ❌ Refuted |
| Strategy-Family Lab | A causal family fits an event-driven market | ✅ One gross edge (long-gamma breakout) |
| Execution attribution | The gross→net gap decomposes into named costs | Turnover = ~85–90% of the leak |
| Execution research | Execution alone makes it deployable | ⚠️ Level yes, stability no (**C**) |
| Capital allocation | Sizing/leverage/portfolio stabilize the edge | ❌ Inert; lookahead false-positive caught |
| Meta-strategy | Schedule the edge by regime | ❌ Un-schedulable |
| Event-driven alpha | Alpha is event-intensity-conditional | ✅ at gross / ❌ at net (event noise, **B/C**) |
| Execution Reality Layer | Passive execution + capacity rescues it | Capacity-limited, WF-fragile (**C**) |

### Era III — microstructure reality

| Campaign | Hypothesis (abbrev.) | Verdict |
|---|---|---|
| Microstructure v2 + execution engine | Signed order flow contains deployable alpha | **C** (gross real, net-negative) |
| Execution-regime intelligence | Alpha survival depends on execution regime | Confirmed (−3 bps calm vs −57 bps stressed) |
| Cross-sectional alpha | Market-neutral factor families are tradeable | **C** (median cost kills it) |
| Tradable-universe optimizer | Universe reduction cuts execution drag | ✅ Infra (majors cluster, ~13× drag cut) |
| Cluster-alpha stability | Cluster alpha survives time/regime/exec | ❌ No stable clusters (**D**) |
| Execution-constrained alpha | Informational alpha becomes executable at a slower TF | **B** (net-negative @1h → net-positive @1d) |
| Robustness tribunal | Any conditioned strategy survives nested WF | ❌ No strategy survives |

### Era IV — profit-seeking inversion

| Campaign | Hypothesis (abbrev.) | Verdict |
|---|---|---|
| Execution-calibrated discovery | Low-beta survivable pockets exist under a relaxed bar | ✅ ~8 pockets, ~1–1.5%/mo OOS |
| Capital survivability | A capital layer beats naive hold | Marginal; must sanity-check vs equal-weight |
| Trade management / adaptive exec | Overlays improve the pockets | ❌ Overlays overfit; parsimony wins |

### Era V — intraday full-universe (360M-bar lake)

| Campaign | Hypothesis (abbrev.) | Verdict |
|---|---|---|
| Intraday alpha discovery (1m) | A directional intraday edge exists | ❌ 0 deployable; only vol-magnitude replicates |
| MTF directional | HTF consensus + 1m timing is directional | ❌ No edge; full-universe killed a fluke |
| Intraday trading system | A rule-based system is net-profitable | ❌ Break-even, not profit (126k trades) |
| Feature-research program | Which features carry stable information | ✅ Library: 10 stable / 18 rejected |
| Trading-policy engine | Features are tradeable inside a full system | **C** marginal (best DD-controlled, Sharpe-negative net) |

### Era VI — strategy engineering

| Campaign | Hypothesis (abbrev.) | Verdict |
|---|---|---|
| Edge Platform | Structural edges are validated + independent | 5/16 validated, ~2 independent |
| EdgePortfolioV1 | Assembled weak edges make a survivable book | ✅ Product (+ in bull & falling markets, 8% DD) |
| Production robustness layer | The book survives a real bear | ✅ Walk-forward profitable through −48% bear |
| PBSEE (genetic search) | Evolution finds a robust OOS genome | ❌ No OOS survivor (IS +2.1 → OOS −1.4) |
| AlphaFusionV1 (ensemble) | A 6-edge probabilistic ensemble is net-positive | ❌ Net-negative (re-confirms no 4h price alpha) |

---

## What the ledger shows

The distribution is the finding: **heavily C/D/E, exactly one Product (a thin book), and no A.** The breadth matters
as much as any single verdict — the same conclusion was reached independently on an 8h grid, in the microstructure,
across a full-universe intraday lake, and by a genetic search. That convergence is why the program's negative result
is *robust*, and why the forward roadmap targets orthogonal data rather than another price transform
([`FUTURE_WORK.md`](FUTURE_WORK.md)).
