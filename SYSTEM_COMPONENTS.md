# System Components

> A catalog of the major subsystems built across the program, grouped by function. Each entry states *what it is*
> and *what it concluded* — enough to navigate the architecture, without exposing internal implementation. Verdict
> tags use the program's classification vocabulary (see the note at the end). Names in `monospace` are the internal
> subsystem identifiers, listed so the private architecture and this public catalog line up.

Legend for the outcome column: **Infra** = reusable infrastructure · **Method** = a methodological upgrade ·
**Finding** = a research conclusion (often negative) · **Product** = a deployable artifact.

---

## A. Research engine & discipline (Era I)

| Component | What it is | Outcome |
|---|---|---|
| Event store | Append-only, hash-chained log; the single source of truth. All state is a fold of events. | **Infra** — the platform's most reused asset. |
| Experiment runner | Deterministic, isolated runs pinned to content-addressed data snapshots; IS-calibrate / OOS-judge; cost-aware; pre-declared pass/fail. | **Infra** |
| Hypothesis records | Falsifiable claims: trigger, expected direction, measurable outcome, null, pass/fail rule fixed before testing. | **Infra** |
| Projections / lineage / reports | Read-only, rebuildable views derived from the event log; a research-lineage graph linking ideas → tests → verdicts. | **Infra** |
| Leakage-audit harness | A program-wide causal-leakage auditor (`scripts/leak_audit.py`). | **Method** — certified the program *causal* (only minor warmup leaks in already-rejected modules). |

---

## B. The framework chain (Era II)

Named stages of the persistent-edge search; the full narrative is in [`docs/FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md).

| Component | What it is | Outcome |
|---|---|---|
| Phase-0 experiments | Carry, mean-reversion, factor/PCA-residual, cross-sectional, regime-conditioning tests. | **Finding** — no persistent edge after costs. |
| Strategy-Family Lab (`strategy_family_lab`) | Six causal, dollar-neutral families evaluated by event bucket. | **Finding** — one gross edge (long-gamma / breakout). |
| Execution attribution (`execution_attribution`) | Implementation-shortfall waterfall, reconciled to backtest. | **Finding** — turnover consumes ~85–90% of the edge. |
| Execution research (`execution_research_framework`) | 18 execution-only transforms across a cost grid; signal frozen. | **Finding** — recovers net level, not stability. |
| Execution policy / capital allocation (`execution_policy_layer`) | Sizing / leverage / cooldown / portfolio overlays, constant-average-leverage. | **Finding** + **Method** — sizing/leverage inert; caught a lookahead false-positive. |
| Meta-strategy (`execution_meta_strategy`) | Regime-aware deploy/decline controller with an oracle ceiling. | **Finding** — the edge is un-schedulable. |
| Event-driven alpha (`event_driven_alpha`, `event_state_space`) | Causal event-intensity field; families measured across intensity bands. | **Finding** — breakout uniquely monotonic in event intensity; net = event noise. |
| Execution Reality Layer (`erl_capacity_execution`) | Capacity surface × passive/aggressive execution modes. | **Finding** — passive ~2× net; capacity-limited, still WF-fragile. |

---

## C. Microstructure & execution reality (Era III)

| Component | What it is | Outcome |
|---|---|---|
| Microstructure feature store (`microstructure_v2`) | Recovers signed order flow (OFI/VPIN) from dropped taker-buy volume; live order-book resync; idempotent Parquet store. | **Infra** |
| Open-interest / liquidation pipeline (`oi_liquidation`) | Binance OI backfill + `forceOrder` liquidation features, causal as-of join. | **Infra** |
| Execution engine (`execution_engine`) | Order-level fill / slippage / Kyle-λ impact / PnL simulator. | **Infra** — quantifies edge→alpha decay (gross OFI → negative net). |
| Execution-regime intelligence (`execution_regime`) | Interpretable microstructure regimes → execution-risk score → alpha-survival matrix. | **Infra** + **Finding** — same signal nets −3 bps calm vs −57 bps stressed. |
| Alpha-selection engine (`alpha_selection`) | "What should *not* be traded": survivability + robustness + hard filters → keep/reduce/discard. | **Method** — operationalizes *information ≠ alpha*. |
| Alpha-validation tribunal (`alpha_validation`) | Five-layer falsification (reality / causality / kill / economic / classify) → A/B/C/D/E. | **Method** |
| Cross-sectional alpha (`cross_sectional_alpha`) | Market-neutral long/short factor families with IC / RankIC / permutation. | **Finding** — informative but median cost kills it (use *median* per-name cost). |
| Tradable-universe optimizer (`tradable_universe`) | Tiers → embedding → k-means clusters → per-cluster alpha; 525 → 98 names. | **Infra** — a majors cluster cut execution drag ~13×. |
| Cluster-alpha stability (`cluster_alpha_stability`) | Does cluster alpha survive time/regime/execution/composition? | **Finding** — no stable clusters (cost destroys the spread). |
| Execution-constrained alpha (`execution_constrained_alpha`) | Multi-timeframe transform of informational → executable alpha. | **Finding** — a signal net-negative at 1h can be net-positive at 1d. |
| Strategy conditioning (`strategy_conditioning`) | Hierarchical conditioning of known strategies, IS-select / OOS-report. | **Method** — caught and fixed in-sample selection bias. |
| Robustness tribunal (`robustness_tribunal`) | Ten-phase nested walk-forward court, biased to reject. | **Finding** — *no strategy survives*; conditioning "winners" were multiple-testing luck. |
| System assembly / interaction / MVAS (`system_assembly`, `system_interaction`, `mvas`) | Meta-diagnostics that assemble and stress whole systems. | **Finding** — bottleneck is the execution transform + selection echo, not the signal. |

---

## D. Profit-seeking & capital layers (Era IV)

| Component | What it is | Outcome |
|---|---|---|
| Execution-calibrated discovery (`eca_discovery`) | Searches for low-beta, low-turnover survivable pockets under a relaxed OOS bar. | **Finding** — ~8 tradeable pockets, ~1–1.5%/month OOS. |
| Capital survivability (`capital_survivability`) | Live capital-allocation layer over the pockets. | **Method** — always sanity-check managed vs naive equal-weight-hold. |
| Trade management / capital efficiency (`trade_management`, `adaptive_execution`) | Exit / sizing / rotation / portfolio overlays. | **Finding** — parsimony wins; overlays overfit; stops destroy continuation edges. |
| System spec / explainability (`system_spec`) | A full specification sheet per candidate *before* any verdict. | **Method** — never a verdict without the complete sheet. |

---

## E. Intraday data lake & discovery (Era V)

| Component | What it is | Outcome |
|---|---|---|
| Intraday data lake (`intraday`) | Resumable, survivorship-complete full-universe lake: ~552 symbols × 1m/5m/15m/1h, ~360M bars, real taker-buy flow. | **Infra** — the program's most durable asset. See [`DATA_LAKE.md`](DATA_LAKE.md). |
| Intraday alpha discovery (`intraday_alpha`) | Full-universe pure-discovery campaign on the 1m lake. | **Finding** — 0 deployable directional edges; only volatility magnitude replicates. |
| MTF directional (`mtf_directional`) | HTF regime consensus + 1m timing, bi-directional. | **Finding** — no directional edge; full-universe testing killed a 5-symbol fluke. |
| Intraday trading system (`intraday_system`) | A real rule-based strategy backtested full-universe (126k trades). | **Finding** — no tradable edge; converges to break-even, not profit. |
| Feature-research program (`feature_research`) | 30 features / 20 families; indicators decomposed into information content. | **Infra** — a reusable library: 10 stable, 18 rejected. |
| Trading-policy engine (`trading_policy_engine`) | Judges features only inside a complete trading system. | **Finding** — best system is marginal (DD-controlled, still Sharpe-negative net). |
| Research gap analysis (`knowledge/research_gap_analysis`) | What the program has *never* tested. | **Method** — named the missing ingredient: non-directional sources + exogenous data. |

---

## F. Strategy engineering & production (Era VI)

| Component | What it is | Outcome |
|---|---|---|
| Strategy-knowledge extraction (`knowledge/strategy_extraction`) | Distills a legacy strategy repo into a five-layer genome + a **failure-mode library**. | **Infra** — reusable engineering knowledge. |
| Edge Platform (`edge_platform`) | 16 structural edges + one uniform causal evaluator (net EV, capacity, turnover, DD, degradation, beta-in-disguise gate) + low-correlation risk-parity portfolio. | **Infra** — 5/16 validated, ~2 independent. |
| Production strategies (`EdgePortfolioV1`, `MtfTrendContext`) | Fee- and execution-aware deployable books: 4h Donchian long/short trend + low-corr short-fade. | **Product** — positive in bull *and* falling markets at ~8% DD. |
| Production robustness layer (`production_core`, `production_mixin`) | One source of truth for backtest≡live; regime adaptation, DD de-risk, ≤1× leverage, execution-cost model. | **Infra** — walk-forward profitable through a −48% bear. |
| PBSEE (`pbsee`) | Genetic-algorithm evolution over structurally-distinct genomes with a held-out OOS gate. | **Finding** — no OOS survivor; independent confirmation of no-robust-alpha. |
| Alpha Factory (`alpha_factory`, `AlphaFactoryV1`) | Online per-source × regime belief engine + candidate → production → cooling → retired lifecycle. | **Infra** — onboarding & monitoring engine for future edges. |

---

## A note on the verdict vocabulary

Several engines classify a hypothesis or system on a shared A–E scale, used consistently across the catalog above:

| Class | Meaning |
|---|---|
| **A** | Deployable, robust alpha. *Reserved — nothing in the program earned it under honest nested walk-forward.* |
| **B** | Conditional / marginal edge (works in a specific regime, horizon, or universe). |
| **C** | Information without deployable alpha (real signal, killed by cost/instability). |
| **D** | Reactionary / execution-destroyed (the signal is a consequence, not a cause; or cost destroys the spread). |
| **E** | Dead (indistinguishable from noise or a random control). |

The distribution of verdicts — heavily **C/D/E**, no **A** — is itself the program's headline finding. See
[`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md) and [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md).
