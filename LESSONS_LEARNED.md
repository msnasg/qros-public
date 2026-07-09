# Lessons Learned

> The program's most important deliverable: everything it learned, converted into transferable **engineering
> knowledge**. Each lesson states the principle, *why* it is true here, and the **evidence** that produced it. These
> are the lessons that shaped the pivot to Strategy Engineering — several of them reversed a conclusion the program
> initially believed. For the rejections that back these lessons, see [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md);
> for the decisions they drove, see [`ENGINEERING_DECISIONS.md`](ENGINEERING_DECISIONS.md).

---

## 1. A research system's primary job is to be hard to fool — including by its own authors

**Why.** Finding patterns is easy; *not believing false ones* is the hard part, and the failure is usually silent.

**Evidence.** A capital-allocation configuration briefly read walk-forward **3/4 (deployable)** — until review found
a threshold computed from a **whole-sample (future-aware) statistic**. Corrected to past-only, it collapsed to
**1/4**. Discipline did not decorate the conclusion; it *reversed* it. The program keeps this on the public record
because it is the clearest proof the method works.

**Consequence.** Causal-only statistics, constant-average-leverage comparisons, strict IS-calibrate/OOS-test
separation, and reconciliation of every net result to ground truth became mechanical, non-optional rules.

---

## 2. Searching for one universal alpha is the wrong objective

**Why.** A single, scalable, always-on edge is the rarest object in markets; organizing an entire program around
finding it guarantees mostly negative results and tempts you to overfit the one candidate you find.

**Evidence.** Across an 8h grid, the microstructure, and a 360M-bar intraday lake — three independent data regimes —
*and* an independent genetic search (PBSEE, no OOS survivor), no single robust standalone alpha appeared. The
conclusion was not data-specific; it was structural.

**Consequence.** The program reframed the goal from *find the signal* to *engineer a system from several weak,
real, low-correlation edges* — the founding premise of [`FUTURE_WORK.md`](FUTURE_WORK.md) and Era VI.

---

## 3. Combining multiple weak edges beats hunting for one perfect signal

**Why.** Weak, uncorrelated edges diversify; their combination can be survivable even when no component is
deployable alone. A single "perfect" signal is fragile precisely because everything rides on it.

**Evidence.** `EdgePortfolioV1` combines two low-correlation edges (higher-timeframe trend context + low-correlation
short-fade) and is **positive in both a bull and a falling market at an 8% drawdown** — while each edge alone is
thin and neither survived as a scalable standalone. The binding constraint on doing *better* is not the assembler
but the lack of a *third* uncorrelated edge.

**Consequence.** Edge *independence* (a correlation and beta-in-disguise gate) became a first-class acceptance
criterion, above raw in-sample performance.

---

## 4. Isolated feature engineering is insufficient — features must be judged inside a complete system

**Why.** A feature's information content and its *tradeable value* are different quantities. Cost, capacity,
turnover, and interaction with a full position-management policy can turn an informative feature into a net loss.

**Evidence.** The feature-research program found 10 statistically stable features, yet the trading-policy engine —
which judges features only inside a complete system — rated its best assembled system merely **marginal**
(DD-controlled but Sharpe-negative net of cost). An informative feature and a profitable system are not the same
thing.

**Consequence.** Features are never accepted on standalone IC/RankIC; they must earn their place inside a full,
cost-aware, risk-managed policy.

---

## 5. Execution quality is a first-order driver, not a footnote

**Why.** For real but thin edges, the cost of *how* and *how often* you trade often exceeds the signal itself.

**Evidence.** Turnover consumed **~85–90%** of the one gross edge; switching from aggressive to **passive** execution
roughly **doubled** net; execution *delay destroyed* it; at the microstructure level a positive gross flow signal
went net-negative once fill/slippage/impact were charged.

**Consequence.** Execution became a primary research subject with its own engine and regime layer, and the
production book models execution cost identically in backtest and live.

---

## 6. Portfolio construction and capacity are part of the edge, not add-ons

**Why.** An edge's capacity and its correlation structure determine whether it can hold capital at all — properties
invisible in a single-asset backtest.

**Evidence.** The best candidate concentrated in the **illiquid tail** and was destroyed by liquid-only filtering (a
liquidity mirage); capacity turned negative beyond ~$10M. The tradable-universe optimizer's most valuable output
was engineering — a majors cluster that cut execution drag **~13×** — not a new signal.

**Consequence.** "How much can it hold, and where does it live?" is answered *before* any deployment decision.

---

## 7. Regime awareness helps for *risk*, and hurts for *alpha scheduling*

**Why.** Regimes are real and useful for adapting exposure, but *which* regime is profitable is itself
non-stationary — so scheduling alpha by regime bakes in a future-leaking assumption.

**Evidence.** A regime controller **declined to deploy** (no regime reliably positive in-sample) and the edge proved
un-schedulable; yet in the production layer, regime-adaptive *de-risking* (trend/chop/shock) is what let the book
survive a −48% bear. Heavy regime *gating* tested net-negative, so the production default is deliberately **light**.

**Consequence.** Use regimes to reduce risk, never to schedule alpha — and prefer light-touch gating.

---

## 8. Walk-forward — especially *nested* walk-forward — is the only honest court

**Why.** In-sample selection followed by out-of-sample reporting still leaks: the selection itself is a choice made
with foresight. Only re-selecting in-sample within each fold measures what a live system would actually experience.

**Evidence.** Conditioning "survivors" that looked strong under single-split OOS were exposed by the **robustness
tribunal** as multiple-testing luck once selection was nested; PBSEE's in-sample +2.1 Sharpe became OOS −1.4.

**Consequence.** Nested walk-forward is the final gate; the tribunal is biased to reject and forces no winner.

---

## 9. Research and production require different architectures

**Why.** Research optimizes for auditability and resistance to self-deception; production optimizes for survival and
backtest≡live parity. A single codebase serving both invites research-only code paths that flatter results.

**Evidence.** The research engine is event-sourced and append-only; the production layer is a single risk-managed
book with `production_core.py` as the *one source of truth shared by backtest and live*. Keeping them separate is
what makes the production numbers trustworthy. See [`ARCHITECTURE.md`](ARCHITECTURE.md#the-two-architectures).

**Consequence.** Two architectures, one knowledge base between them.

---

## 10. Significance means replication, not a p-value

**Why.** On a large universe, some symbols will look significant by chance; pooling them hides the noise.

**Evidence.** Full-universe testing on the intraday lake **killed several five-symbol "edges"** that were flukes — a
result only visible because the lake covers the entire universe, not a convenient subset.

**Consequence.** An edge must replicate across many symbols before it is believed; the data lake was built
survivorship-complete specifically to make this test possible.

---

## 11. Data is a research subject, not plumbing

**Why.** Survivorship bias, dropped microstructure fields, and coverage gaps each manufacture false positives before
a single model runs.

**Evidence.** Signed order flow was recovered only after noticing taker-buy volume had been silently dropped on
ingestion; the lake retains delisted/settling symbols specifically to defeat survivorship bias. See
[`DATA_LAKE.md`](DATA_LAKE.md).

**Consequence.** Coverage audits gate downstream use; causality is enforced at the feature layer.

---

## 12. Negative results are the product

**Why.** A documented, evidence-backed "this does not work, and here is why" is permanent, transferable knowledge
that saves the next project from re-walking the path.

**Evidence.** The bulk of the program's output is a well-characterized cemetery of rejections
([`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md)) — and it is precisely that cemetery that makes the forward roadmap
credible, because it defines the search space already exhausted.

**Consequence.** Rejections are kept as first-class records, never deleted; the knowledge base is the deliverable,
not any single strategy.

---

## Assumptions: confirmed vs rejected

| Assumption | Verdict | Evidence |
|---|---|---|
| Classic persistent edges exist net-of-cost | ❌ Rejected | §2, [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) #1 |
| Markets have schedulable, stable regimes | ❌ Rejected | §7, #2 |
| Execution alone can rescue a fragile edge | ❌ Rejected | §5, #3 |
| Sizing/leverage add risk-adjusted return | ❌ Rejected | #4 |
| Higher resolution reveals directional alpha | ❌ Rejected | §10, #8 |
| Opportunity is event-conditional | ✅ Confirmed (at gross) | [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md) C |
| Execution quality is first-order | ✅ Confirmed | §5 |
| Combining weak uncorrelated edges is survivable | ✅ Confirmed | §3 |
| Non-stationarity is the core market property | ✅ Confirmed | §1, §7, §8 |
| Information ≠ deployable alpha | ✅ Confirmed | §4, §5, [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md) F |
