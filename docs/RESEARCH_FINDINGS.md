# Research Findings

> A public summary of the program's major findings, organized by research area. Each finding is stated as
> **Question → Method → Result → Implication.** Figures are headline *outcomes*, framed to convey the science;
> they describe a **non-deployable** candidate. **No proprietary signal construction or alpha logic is disclosed,
> and no profitable strategy is claimed.**

## Reading these results

- **"Gross"** means before trading costs; **"net"** means after realistic costs. A result that only works gross
  is treated as a **failure**.
- **"Walk-forward"** counts how many of four sequential out-of-sample windows the result stayed positive; it is
  the program's stability bar (target ≥ 3 of 4).
- Strategy types are named only at the generic class level (e.g. "long-gamma / breakout-style"). Construction,
  parameters, and venue/dataset specifics are intentionally omitted.

---

## A. Regime Research

**Question.** If an edge isn't there on average, is it reliably present inside identifiable market *regimes*?

**Method.** Detect market states from causal features; measure a candidate signal's profitability per state;
then test whether a controller that uses **only past data** to decide which regimes to trade can reproduce that
profitability out-of-sample. A hindsight ("oracle") controller was also run as an explicit upper bound.

**Result.** Every regime was unprofitable *in-sample* after costs; the only marginally-positive state **flipped
sign** between earlier and later in-sample windows. A past-only controller therefore **declined to trade.** Even
the hindsight oracle failed: switching exposure on/off around the favorable windows introduced enough trading
cost to erase the advantage.

**Implication.** **Fixed-regime scheduling is not a deployable mechanism** for these signals — market regimes do
not repeat reliably enough to schedule capital. Regimes remain useful as a *diagnostic* lens, not a switch.

---

## B. Event Research

**Question.** If stable states don't carry the edge, do market *transitions* (events) carry it?

**Method.** Build a causal **event-intensity score** from backward-looking disruption signals (volatility,
correlation-structure, liquidity, dispersion). Bucket bars into LOW / MID / HIGH intensity and measure each
candidate family's gross and net behavior, monotonicity across intensity, and the shape of the post-event return.

**Result.** One family — long-gamma / breakout-style — had a gross edge that **rose monotonically with event
intensity** and was **causally anchored** (profit appeared *after* the event, not symmetrically around it,
ruling out a timing artifact). No other family showed this. However, the same edge **failed net**: it died above
a low cost threshold and was concentrated in illiquid names.

**Implication.** Opportunity in this market is genuinely **event-conditional** — it lives where the market
breaks. But for this candidate the event edge is **gross-real, net-noise**: real before costs, consumed by costs
and illiquidity before it reaches a book.

![Event-driven research map](assets/event_driven_research_map.png)

---

## C. Execution Research

**Question.** Where does the gross edge leak between paper and reality, and can execution recover it?

**Method.** Decompose the gap between the before-cost result and the realizable result into named components
(spread, market impact, fees), reconciled to the original backtest. Then test execution-only changes — trading
less often, staggering entries, passive vs aggressive order placement — across a cost grid, with no change to the
signal.

**Result.** The dominant leak is **turnover**: the strategy re-trades too often, and ~85–90% of the gross edge is
consumed by microstructure cost. **Reducing turnover** flipped the net result from clearly negative to positive
and roughly tripled the cost the strategy could absorb before breaking even. **Passive order placement** roughly
**doubled** the net result versus aggressive crossing. Adding execution **delay destroyed** the edge (the signal
decays faster than the benefit of waiting).

**Implication.** **Execution is a first-order driver, not a footnote.** For this market, *how often* and *how* you
trade matters more than most signal refinements — and execution capability is a genuine, ownable advantage.

![Execution cost waterfall](assets/execution_cost_waterfall.png)

---

## D. Capacity Research

**Question.** How much capital can the edge absorb under realistic execution?

**Method.** Build a **capacity surface** — net quality versus deployed capital — across multiple execution modes,
with market-impact cost that grows with the order's share of available liquidity, and with cost that rises during
high-event bars. Also measure how the edge is distributed across liquidity tiers.

**Result.** The edge is net-positive only at **modest capital** and turns negative beyond a clear ceiling. It
concentrates in **less-liquid assets**; restricting to the most liquid names **destroys** the gross edge. The
opportunity is therefore a **boutique-scale, capacity-limited niche** — not an institutional product.

**Implication.** **Capacity is strategy-specific and, here, small.** Scale cannot be bought with more capital or
with a "trade only liquid names" filter; it requires a *different*, uncorrelated edge.

![Capacity curve](assets/capacity_curve.png)

---

## E. Validation Research

**Question.** Are the positive-looking results real, or artifacts of methodology?

**Method.** Enforce causal-only statistics, strict in-sample-calibrate / out-of-sample-test separation, constant
average leverage (so "sitting out" cannot masquerade as skill), and reconciliation of every net result to the
originating backtest. Re-examine any surprising win for lookahead and selection bias.

**Result.** Multiple positive-looking results were **eliminated on review**: a configuration that briefly read
3-of-4 walk-forward windows depended on a **whole-sample (future-aware) statistic** and **collapsed to 1-of-4**
once corrected; a signal with **negative before-cost edge**; a controller that "won" only by **holding cash**;
and degenerate edge cases. The genuine candidate's instability (≈1-of-4 windows) **persisted** through every
execution and allocation remedy.

**Implication.** The program's primary value is its **resistance to self-deception.** Discipline did not merely
confirm conclusions — it **reversed** several. The one surviving edge is honestly characterized, down to *why* it
is not deployable.

---

## The single most important result

Across all five areas, one fact recurs: a real, event-anchored gross edge exists, but it is **cost-fragile,
liquidity-trapped, and time-unstable**. The **walk-forward instability (≈1/4 windows)** is the irreducible
blocker — a property of market **non-stationarity**, not of execution, sizing, or universe. It is the single
question standing between "interesting research" and "deployable strategy."
