# Negative Results

> A professional catalog of the program's rejections. Negative results are **first-class research outcomes** — a
> documented "this does not work, and here is why" prevents the entire field (and the next project) from re-walking
> a dead path. Each entry follows the same schema: **Hypothesis · Method · Evidence · Result · Lesson · Future
> recommendation.** Nothing here is hidden or softened; the map of dead ends is one of the program's most valuable
> deliverables.

The verdict tags (**C** = information without alpha, **D** = reactionary / execution-destroyed, **E** = dead) are
defined in [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md#a-note-on-the-verdict-vocabulary). The recurring shape:
signals are often *real* (not E) but *not deployable* (C/D). No candidate earned an **A**.

---

## 1. Classic persistent edges (carry, mean reversion, factor/residual)

- **Hypothesis.** Standard, persistent edges exist in crypto perpetuals and can be found by disciplined testing.
- **Method.** Each tested as a falsifiable claim, out-of-sample, after costs, with regime conditioning.
- **Evidence.** Funding carry settled net-negative under every conditioning; z-score mean reversion was
  regime-fragile with near-zero out-of-sample trades; factor/PCA-residual approaches were supported *in-sample only*.
- **Result.** ❌ Refuted after costs. (One MR construction had *negative gross* edge — nothing for execution to save.)
- **Lesson.** "Textbook" edges are arbitraged away or were never there net-of-cost in this market.
- **Future recommendation.** Do not re-test as standalone directional edges. Carry/basis is worth revisiting only as
  a *non-directional* return source with the funding/basis data already in hand (see [`FUTURE_WORK.md`](FUTURE_WORK.md)).

## 2. Fixed-regime scheduling as a deployment mechanism

- **Hypothesis.** An unprofitable-on-average signal is reliably positive inside identifiable regimes you can schedule.
- **Method.** Detect regimes from causal features; deploy only in historically-favorable, stable regimes using a
  past-only controller; compare against a hindsight oracle upper bound.
- **Evidence.** Every regime was net-negative in-sample; the one marginally-positive state flipped sign across
  windows; the past-only controller deployed 0% of the out-of-sample period; even the oracle lost to switching cost.
- **Result.** ❌ Refuted — the edge is **un-schedulable**.
- **Lesson.** Regime profitability is non-stationary across the in-sample/out-of-sample boundary; regimes are a
  diagnostic lens, not a switch.
- **Future recommendation.** Use regimes for *risk adaptation* (as the production layer does), never as an
  alpha-scheduling mechanism.

## 3. "Execution alone can make it deployable"

- **Hypothesis.** Execution redesign alone (no signal change) turns the breakout candidate net-deployable.
- **Method.** 18 execution-only transforms across a cost grid, one pre-declared parameter each, signal frozen; later
  re-checked order-by-order on a microstructure execution engine.
- **Evidence.** Net *level* recovered (clearly negative → positive; break-even cost roughly tripled), but
  walk-forward stability stayed at ~1/4 windows in every variant.
- **Result.** ⚠️ Partial — fixes cost level, not stability (**C**).
- **Lesson.** Execution is a first-order driver but cannot cure non-stationarity.
- **Future recommendation.** Keep the turnover-reduction and passive-execution gains; stop expecting execution to
  fix a stability problem.

## 4. Capital allocation as a stability fix (sizing / leverage)

- **Hypothesis.** Position sizing, leverage, cooldowns, and portfolio construction stabilize a fragile edge.
- **Method.** Each overlay tested independently and jointly under **constant-average-leverage** (so a policy can only
  help through timing, never by hidden leverage or sitting in cash).
- **Evidence.** Sizing and leverage deltas were **0.00** (they only redistribute volatility); diversification reached
  only 2/4 windows; a greedy joint policy was 1/4.
- **Result.** ❌ Refuted as a return/stability source (**C**).
- **Lesson.** Sizing and leverage move risk around; they do not create risk-adjusted return.
- **Future recommendation.** Size for survival, not for alpha. This is now a production rule.

## 5. The lookahead "deployable" false positive

- **Hypothesis.** (Apparent) A capital-allocation configuration is robust and deployable (walk-forward 3/4).
- **Method.** A threshold inside the controller was computed from a **whole-sample** statistic.
- **Evidence.** Recomputing the same statistic with **only past data** collapsed walk-forward from 3/4 to **1/4**.
- **Result.** ❌ Falsified as a **lookahead artifact**.
- **Lesson.** Any statistic that influences an action must use only information available at that moment — checked
  explicitly, never assumed. This is the clearest case of the method *reversing* a conclusion.
- **Future recommendation.** Treat every "net better than expected" surprise as a leakage suspect until proven causal.

## 6. Liquid-only universe filtering for capacity

- **Hypothesis.** Restricting to the most liquid names buys capacity without losing the edge.
- **Method.** Capacity surface + liquidity-decile decomposition of the gross edge.
- **Evidence.** The gross edge concentrates in mid/illiquid deciles and is **destroyed** in the top liquidity decile.
- **Result.** ❌ Refuted — a **liquidity mirage** (real edge, untradable at size).
- **Lesson.** An edge can be simultaneously real and uninvestable-at-scale; capacity is a property of *where* the
  edge lives.
- **Future recommendation.** Answer "how much can it hold?" before any capital decision; do not assume liquidity
  filtering is free.

## 7. Microstructure order flow as a standalone edge

- **Hypothesis.** Signed order flow (OFI/VPIN) at high resolution contains deployable directional alpha.
- **Method.** Recover signed flow, simulate execution order-by-order, adjust for execution regime, require
  cross-symbol replication, and submit to a nested-walk-forward tribunal.
- **Evidence.** A small control-surviving gross signal that was **net-negative** after cost (−3 bps calm, −57 bps
  stressed); no strategy survived the tribunal.
- **Result.** ❌ **C** (order flow is largely *reactionary* — a consequence of price, not a leading cause: **D**).
- **Lesson.** Information ≠ alpha; the execution transform is the bottleneck.
- **Future recommendation.** Use flow for *execution timing / risk*, not as a directional signal.

## 8. Intraday directional alpha (1m–1h, full universe)

- **Hypothesis.** Genuine intraday resolution across the whole universe reveals a directional edge.
- **Method.** Full-universe pure-discovery on ~360M bars; significance = cross-symbol replication; an independent
  126k-trade rule-based backtest.
- **Evidence.** Zero deployable directional edges; only **volatility magnitude** (non-directional) replicated; the
  rule-based system converged to break-even; full-universe testing killed several five-symbol flukes.
- **Result.** ❌ Refuted (directional); volatility magnitude is real but non-directional (**a perp cannot trade it**).
- **Lesson.** Significance is replication, not a pooled p-value; a five-symbol edge is usually a fluke.
- **Future recommendation.** Trade volatility magnitude with *options*, not perps; stop searching for directional
  intraday price alpha.

## 9. Management overlays and self-optimizing systems

- **Hypothesis.** Exit/sizing/rotation overlays, and adaptive/meta systems, improve a portfolio of real pockets.
- **Method.** Overlays tested with fixed a-priori parameters; three independent capital engines; a genetic search
  (PBSEE) with a held-out OOS gate.
- **Evidence.** Equal-weight-and-hold was not beaten risk-adjusted; overlays overfit; stops destroyed 1–2-bar
  continuation edges; PBSEE found **no OOS survivor** (in-sample +2.1 Sharpe → OOS −1.4).
- **Result.** ❌ Refuted — parsimony wins; complexity overfits.
- **Lesson.** Added machinery is a liability until proven otherwise on honest out-of-sample data.
- **Future recommendation.** Default to the simplest book that survives; add complexity only against a held-out gate.

---

## Why this catalog exists

> A rejected idea kept on the record is worth more than a fresh idea untested. Each entry above is a door the next
> project does not need to open. Together they define the *shape of the search space that has already been
> exhausted* — which is exactly what makes the [`FUTURE_WORK.md`](FUTURE_WORK.md) roadmap credible: it points only at
> doors that are genuinely still closed.
