# Research Summary

> The program's findings across its whole life, organized by research area. Each finding is stated as
> **Question → Method → Result → Implication.** Figures are research *outcomes*, framed to convey the science; they
> describe non-deployable candidates and a thin production book. **No proprietary signal construction is disclosed,
> and no scalable profitable strategy is claimed.** For the chronology behind these findings see
> [`PROJECT_HISTORY.md`](PROJECT_HISTORY.md); for the rejections in detail see [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md).

## How to read these results

- **"Gross"** means before trading costs; **"net"** means after realistic costs. A result that only works gross is
  treated as a **failure**.
- **"Walk-forward"** counts how many sequential out-of-sample windows a result stays positive; **nested**
  walk-forward additionally re-selects in-sample each fold, closing the selection-bias loop. It is the program's
  stability bar and its final court.
- **Significance means replication** — an edge holding across many symbols — not a single pooled p-value.
- Strategy types are named only at the generic class level (e.g. "long-gamma / breakout-style"). Construction,
  parameters, and venue/dataset specifics are intentionally omitted.

---

## A. Persistent edges — refuted

**Question.** Do classic, persistent edges (carry, mean reversion, factor/residual models) exist after costs?

**Method.** Each tested as a falsifiable claim with a pre-declared pass/fail rule, out-of-sample, after costs, with
regime conditioning.

**Result.** None survived. Carry settled negative under every conditioning; mean-reversion was regime-fragile;
factor/PCA-residual approaches were supported in-sample only.

**Implication.** There is **no easy, persistent edge** in this market. The absence of an average edge is what
motivated every conditional framing that followed.

---

## B. Regimes & non-stationarity — the central empirical finding

**Question.** If an edge isn't there on average, is it reliably present inside identifiable market *regimes*?

**Method.** Detect states from causal features; measure profitability per state; test whether a controller using
**only past data** can reproduce it out-of-sample; run a hindsight ("oracle") controller as an explicit upper bound.

**Result.** Every regime was unprofitable in-sample after costs; the only marginally-positive state **flipped sign**
across in-sample windows. A past-only controller **declined to trade.** Even the oracle failed — switching exposure
on/off around favorable windows introduced enough cost to erase the advantage.

**Implication.** **Crypto markets are strongly non-stationary; fixed-regime scheduling is not deployable.** Regimes
are a *diagnostic lens*, not a switch. This is the finding that recurs, in different clothes, in every later era.

---

## C. Events — real gross edge, net noise

**Question.** If stable states don't carry the edge, do market *transitions* (events) carry it?

**Method.** Build a causal event-intensity score from backward-looking disruption signals; bucket bars LOW / MID /
HIGH and measure each family's behavior, monotonicity, and post-event decay shape.

**Result.** One family — long-gamma / breakout-style — had a gross edge that **rose monotonically with event
intensity** and was **causally anchored** (profit appeared *after* the event, ruling out a timing artifact). No
other family showed this. But the same edge **failed net**: it died above a low cost threshold and concentrated in
illiquid names.

**Implication.** Opportunity is genuinely **event-conditional** — it lives where the market breaks — but for this
candidate the event edge is **gross-real, net-noise.**

![Event-driven research map](docs/assets/event_driven_research_map.png)

---

## D. Execution — a first-order driver

**Question.** Where does the gross edge leak between paper and reality, and can execution recover it?

**Method.** An implementation-shortfall waterfall (spread / impact / fees) reconciled to the backtest, then
execution-only changes (trading less, staggering, passive vs aggressive) across a cost grid, signal frozen; later
re-run order-by-order on the microstructure execution engine.

**Result.** The dominant leak is **turnover** (~85–90% of the gross edge). Reducing turnover flipped net from
clearly negative to positive; **passive order placement roughly doubled** net versus aggressive crossing; execution
*delay destroyed* the edge. At the microstructure level the same pattern held: gross order-flow signal → negative
net once fill/slippage/impact were charged.

**Implication.** **Execution is a first-order driver, not a footnote** — but it fixes the cost *level*, never the
*stability*. Execution capability is a genuine, ownable advantage that is nonetheless insufficient alone.

![Execution cost waterfall](docs/assets/execution_cost_waterfall.png)

---

## E. Capacity & liquidity — the mirage

**Question.** How much capital can the edge absorb under realistic execution?

**Method.** A capacity surface (net quality vs deployed capital) across execution modes, with impact growing in the
order's share of liquidity; measure the edge's distribution across liquidity tiers.

**Result.** Net-positive only at **modest capital**, negative beyond a clear ceiling (~$10M for the 8h candidate).
The edge concentrates in **less-liquid assets**; restricting to the most liquid names **destroys** it.

**Implication.** **Capacity is strategy-specific and, here, small** — a boutique niche. Scale cannot be bought with
capital or a "trade only liquid names" filter; it requires a *different, uncorrelated* edge. The tradable-universe
optimizer's most useful result was engineering, not alpha: a majors cluster cut execution drag ~13×.

![Capacity curve](docs/assets/capacity_curve.png)

---

## F. Microstructure — information without alpha

**Question.** Does a deployable edge appear at higher resolution, in signed order flow and the order book?

**Method.** Recover signed order flow (OFI/VPIN), simulate execution order-by-order, adjust for execution regime,
constrain by universe/capacity, and require cross-symbol replication before a nested-walk-forward tribunal.

**Result.** Order flow carried a small, control-surviving *gross* signal that was **net-negative** after realistic
cost — worse in stressed regimes (−3 bps calm vs −57 bps high-vol-low-liquidity). The robustness tribunal's verdict
across the whole microstructure stack was blunt: **no strategy survives nested walk-forward.**

**Implication.** **Information ≠ alpha.** The bottleneck is the *execution transform and selection echo*, not the
signal. This is the same non-stationarity/cost wall from Eras II–V, confirmed at finer grain.

---

## G. Intraday full-universe — no directional edge, one non-directional signal

**Question.** Does genuine 1m–1h resolution across the *entire* universe reveal a directional edge?

**Method.** A full-universe pure-discovery campaign on the 360M-bar lake, with significance defined as cross-symbol
replication; a real rule-based system backtested across 310 symbols (126k trades) as an independent check.

**Result.** **Zero deployable directional edges.** The only property that replicated is **volatility magnitude** —
which is *non-directional* (a source for options, not perps). The full-universe requirement killed several
five-symbol "edges" that were flukes. The rule-based system converged to break-even, not profit.

**Implication.** The negative on intraday directional alpha is now **rigorous, not anecdotal.** The missing
ingredient is orthogonal *data*, not higher-resolution price.

---

## H. Strategy engineering — a thin, honest production book

**Question.** Can multiple weak-but-real edges be *assembled* into a survivable, deployable system?

**Method.** A uniform causal edge evaluator (net EV, capacity, turnover, DD, degradation, and a beta-in-disguise
gate) over 16 structural edges; the validated, low-correlation subset translated into fee- and execution-aware
strategies with a production robustness layer; independently checked by a genetic search with a held-out OOS gate.

**Result.** Of 16 edges, **5 validated but only ~2 were independent** — a low-correlation pair of {higher-timeframe
trend context, low-correlation short-fade}. Assembled as `EdgePortfolioV1`, the book is **positive in both a bull
(+20.7%) and a falling market (+7.8% in a −4.4% tape) at an 8% drawdown**, with walk-forward profitability through a
−48% bear. The genetic search (**PBSEE**) found **no OOS survivor** (in-sample +2.1 Sharpe → OOS −1.4), independently
confirming there is no *robust standalone* alpha to be evolved.

**Implication.** Combining weak edges is the correct frame, and it produces a real, honest, deployable book — but a
*thin, majors-scale, trend-biased* one. The book cannot be improved by finding a cleverer transform of the same 4h
price data; the binding constraint is **a second uncorrelated edge, which requires orthogonal data.**

---

## The single recurring result

Across eight research areas, on three independent data regimes, and under a genetic search, one fact recurs: **real,
causally-anchored information exists, but a single scalable robust alpha does not.** The blockers are consistent —
**non-stationarity, turnover/execution cost, and the absence of orthogonal data** — and they are properties of the
market and the data, not of signal cleverness. The program's durable output is therefore infrastructure and
knowledge (see [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md), [`DATA_LAKE.md`](DATA_LAKE.md)) plus a precise map of
what to try next (see [`FUTURE_WORK.md`](FUTURE_WORK.md)).

## Final state (program archived)

- **Deployable product:** `EdgePortfolioV1` — a thin, DD-controlled long/short book on majors, positive in bull and
  falling markets. Honestly characterized as *survivable, not scalable.*
- **Best research candidate:** the long-gamma / breakout edge — real gross, event-anchored, but capacity-limited and
  walk-forward-fragile. *Not deployable.*
- **Falsified:** persistent edges; regime scheduling; execution-alone deployability; sizing/leverage as a return
  source; liquid-only filtering for capacity; a lookahead-driven "deployable" result; intraday directional alpha.
- **The one binding constraint:** no second uncorrelated production alpha from the data in hand.
- **The durable assets:** the research engine, the 360M-bar data lake, the edge evaluator, the feature library, the
  failure-mode library, and this documented body of findings.
