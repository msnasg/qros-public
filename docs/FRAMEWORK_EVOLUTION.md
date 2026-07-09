# Framework Evolution

> The program advanced as a **chain of frameworks**, each built because the previous one hit a wall. For every
> stage: *what was believed, what was tested, what was discovered, and why the framework had to evolve.* This is
> a conceptual account — no signal construction, parameters, or datasets are disclosed.
>
> This document details the **eleven stages of the first research campaign** (Era II), which ended at the Execution
> Reality Layer. The program then continued through three further eras (microstructure, the intraday data lake, and
> strategy engineering); those are summarized at the end and told in full in [`../PROJECT_HISTORY.md`](../PROJECT_HISTORY.md).

![Framework evolution map](assets/framework_evolution_map.png)

```
Hypothesis Testing → Regime Research → Stability Research → Change-Point Research
→ Strategy-Family Research → Execution Attribution → Execution Research
→ Capital Allocation → Meta-Strategy → Event-Driven Research → Execution Reality Layer
```

---

### 1. Hypothesis Testing
- **Believed:** classic, persistent edges (carry, mean reversion, factor/residual models) exist and can be found by disciplined testing.
- **Tested:** each as a falsifiable claim with pre-declared rules, out-of-sample and after costs.
- **Discovered:** they **did not survive** after costs. No easy, persistent edge.
- **Evolved because:** "no edge on average" invites the question — *is it there only some of the time?*

### 2. Regime Research
- **Believed:** an unprofitable-on-average signal might be reliably positive inside identifiable market states.
- **Tested:** detect regimes from causal features; measure profitability per state.
- **Discovered:** some states *looked* favorable historically.
- **Evolved because:** a "favorable regime" is only useful if it **persists** — which had to be tested directly.

### 3. Stability Research
- **Believed:** favorable regimes are stable enough to rely on.
- **Tested:** whether regime-conditional profitability holds across sequential out-of-sample windows.
- **Discovered:** **weak stability** — the market is non-stationary; favorable states drift.
- **Evolved because:** if states are unstable, maybe the *transitions between them* carry the signal.

### 4. Change-Point Research
- **Believed:** structural breaks and transitions are where information concentrates.
- **Tested:** build causal detectors of correlation/volatility/structure change; relate them to forward behavior.
- **Discovered:** transitions are **informative** — opportunity clusters around disruptions.
- **Evolved because:** this needed a systematic way to ask *which strategy class* exploits disruptions.

### 5. Strategy-Family Research
- **Believed:** some *family* of strategies fits an event-driven market.
- **Tested:** a panel of causal strategy families, evaluated out-of-sample, after costs, by event bucket.
- **Discovered:** **one** family (long-gamma / breakout-style) had a real **gross** edge concentrated in events — but it failed **net** because it traded too often.
- **Evolved because:** the gap between gross and net demanded a precise account of *where the edge leaks.*

### 6. Execution Attribution
- **Believed:** the gross→net gap can be decomposed into nameable costs.
- **Tested:** an implementation-shortfall waterfall (spread, impact, fees), reconciled to the backtest.
- **Discovered:** the dominant leak is **turnover** — ~85–90% of the gross edge consumed by trading frequency.
- **Evolved because:** if turnover is the wall, can execution-only changes climb it?

### 7. Execution Research
- **Believed:** execution redesign alone could make the candidate net-deployable.
- **Tested:** turnover reduction, entry staggering, and other execution-only changes across a cost grid, signal frozen.
- **Discovered:** net **level** recovered (clearly negative → positive), but **walk-forward stability did not** improve.
- **Evolved because:** the blocker was no longer cost — it was *instability*. Maybe capital allocation could fix it.

### 8. Capital Allocation
- **Believed:** sizing, leverage, cooldowns, and portfolio construction could stabilize the edge.
- **Tested:** each policy independently and jointly, under constant-average-leverage.
- **Discovered:** sizing and leverage were **inert** (they only shift volatility); diversification helped only
  partway; and a briefly "deployable" result was a **lookahead artifact** that collapsed when corrected.
- **Evolved because:** if allocation can't stabilize it, perhaps the system should decide *whether to deploy at all.*

### 9. Meta-Strategy
- **Believed:** selectively *not* participating in bad regimes could convert instability into an edge.
- **Tested:** a controller that uses only past data to decide which regimes deserve capital; a hindsight oracle as upper bound.
- **Discovered:** every regime was unprofitable in-sample → the controller **declined to deploy**; the edge is
  **un-schedulable** (non-stationary across the test boundary). Even the oracle failed on switching costs.
- **Evolved because:** regimes were a dead end; the market is better modeled as a continuous **event field**.

### 10. Event-Driven Research
- **Believed:** opportunity is conditional on **event intensity**, not regime labels.
- **Tested:** a causal event-intensity score; strategy families measured across intensity bands, with decay and
  failure diagnostics.
- **Discovered:** the candidate is **uniquely monotonic in event intensity** and **causally anchored** — but net
  it is **structural event noise** (dies above a low cost threshold, lives in the illiquid tail, partly turnover-driven).
- **Evolved because:** the edge was real but illiquid and cost-fragile — the last untested lever was *passive execution and capacity.*

### 11. Execution Reality Layer
- **Believed:** realistic **passive** execution, within some capacity band, might rescue the event edge.
- **Tested:** a capacity surface (net quality vs capital) across passive/aggressive execution modes, with
  event-intensity-dependent costs and impact that grows with order size.
- **Discovered:** **passive execution roughly doubled** the net result and made the candidate net-positive up to a
  modest capital ceiling — but it remained **walk-forward-fragile**. Verdict: **capacity-limited, not deployable.**
- **Evolved because:** this isolated the **sole remaining blocker** — time-instability — which is a property of
  market non-stationarity, not of execution. That is now the program's primary open question.

---

## Why the shape matters

Each framework removed exactly one explanation for the gross→net→deployable gap. What remains is a **single,
well-characterized blocker**: walk-forward instability. The evolution is the value — not a strategy, but a map of
*which doors were opened, what was behind each, and why the next door was the right one to try.*

---

## Beyond the framework chain — Eras III–VI

The eleven stages above were the *first* research campaign. Its blocker — walk-forward instability driven by
non-stationarity — was then attacked from three further angles, each a full era of work. In brief (full account in
[`../PROJECT_HISTORY.md`](../PROJECT_HISTORY.md)):

- **Era III — Microstructure Reality.** Rebuilt the data to recover signed order flow and simulated execution
  order-by-order across a stack of evaluators, capped by a nested-walk-forward *robustness tribunal*. **Believed:** a
  real edge hides at higher resolution. **Discovered:** *information without alpha* — order flow is net-negative after
  cost, and **no strategy survives** the tribunal. The bottleneck is the execution transform, not the signal.
- **Era IV — Profit-Seeking Inversion.** Relaxed the bar from "universally robust" to "survivable pocket."
  **Discovered:** ~8 real low-beta pockets, but three independent capital engines agreed that **equal-weight-and-hold
  is hard to beat** and management overlays overfit.
- **Era V — The Intraday Data Lake.** Built a survivorship-complete full-universe lake (~552 symbols, ~360M bars) and
  searched directional alpha with *replication* as the significance test. **Discovered:** **no deployable directional
  intraday edge**; only volatility magnitude (non-directional) replicates. A reusable feature library survived.
- **Era VI — Strategy Engineering.** Stopped searching for one signal and **assembled** weak, low-correlation edges
  into a risk-managed production book (`EdgePortfolioV1`, positive in bull *and* falling markets at 8% DD), checked by
  a genetic search (**no OOS survivor**). **Discovered:** the frame is right, but the binding constraint is a *second
  uncorrelated edge*, which requires **orthogonal data** — the mandate of the successor project.

The through-line across all six eras is one finding, reached five independent ways: **real information, no single
scalable robust alpha, blocked by non-stationarity, execution cost, and the absence of orthogonal data.**
