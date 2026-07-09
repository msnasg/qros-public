# The Project Story

> A transparent account of what this research program set out to do, what it found, and how its
> understanding of crypto markets changed along the way. The tone is deliberately plain and scientific.
> Nothing here implies a profitable or deployable strategy — the value is in the *method* and the *findings*,
> including the failures.

## 1. The original goal

Build a disciplined system that can answer one question honestly, at scale: **does a given market pattern
contain a real, after-cost edge — or not?** The emphasis from day one was on *killing ideas cheaply* and
keeping a permanent, auditable record of every verdict, especially the rejections.

## 2. Why naive alpha discovery fails

The first lesson is the oldest one in quantitative research: if you test enough ideas and keep only the ones
that look good, you will "discover" edges that are pure noise. Naive discovery fails because of curve-fitting,
selection bias, ignored transaction costs, and the silent deletion of failures. The program was built
specifically to make those failure modes *mechanically* hard — in-sample/out-of-sample separation, pre-declared
pass/fail rules, cost-aware evaluation, and immutable records. Under that discipline, the standard catalogue of
"classic" edges (carry, mean reversion, factor/residual models) was tested and **did not survive after costs.**

## 3. Why regime detection was investigated

A natural response to "the edge isn't there on average" is: *maybe it's there only some of the time.* Markets
visibly alternate between calm and turbulent behavior, so the program invested in **regime detection** — trying
to identify stable market states in which an otherwise-unprofitable signal might be reliably positive.

## 4. What was learned about market non-stationarity

Regime research produced the program's most important empirical finding: **crypto markets are strongly
non-stationary.** A "regime" that looks profitable in one period does not reliably recur in the next. When a
strategy was scheduled to trade only in its historically-favorable regime, the schedule **could not be learned
from the past and applied to the future** — the relationship between regime label and profitability drifted
across the in-sample/out-of-sample boundary.

## 5. Why fixed regimes failed

Concretely: a controller that used only past data to decide *which regimes deserve capital* ended up declining
to trade, because no regime was reliably positive in-sample; and when a hindsight ("oracle") view was allowed to
cheat by selecting the regime that happened to work out-of-sample, the act of switching exposure on and off
around those windows introduced enough trading cost to erase the advantage. **Fixed-regime scheduling is not a
deployable mechanism** for the signals studied. Regimes remained useful as a *diagnostic lens*, not as a switch.

## 6. Why event-driven approaches emerged

If stable states don't carry the edge, perhaps **transitions** do. The program reframed the market not as a
sequence of regimes but as a continuous, non-stationary **event field** — a stream of disruptions (volatility
expansions, correlation breaks, liquidity shocks, structural shifts). A causal **event-intensity score** was
built from purely backward-looking signals, and opportunity was studied as a function of that intensity rather
than of any regime label. This lens was more productive: one strategy family's *gross* (before-cost) edge rose
**monotonically with event intensity** and was causally anchored to the events (its profit appeared *after* the
disruption, not symmetrically around it). The opportunity genuinely lives where the market *breaks*.

## 7. Why execution became central

Here the program hit the wall that defines the whole project. The one family with a real gross edge had a strong
before-cost quality score — but **most of it was destroyed by the cost of trading.** A purpose-built
**execution-attribution** step decomposed the gap between the paper result and the realizable result and showed
that the dominant leak was **turnover** — the strategy re-traded too often, and microstructure costs
(spread, market impact, fees) consumed the edge. From this point on, *execution stopped being a footnote and
became the primary research subject.* Reducing turnover, and later switching from aggressive to **passive**
order placement, each recovered a large fraction of the lost edge.

## 8. Why capacity matters

A second hard constraint emerged alongside cost: **the edge does not scale.** It concentrates in **smaller,
less-liquid assets**, and it is consumed by market impact as deployed capital grows. A capacity study — net
quality vs. capital across realistic execution models — showed the opportunity is positive only at modest
capital and turns negative beyond a clear ceiling. The honest conclusion is a **boutique-scale, capacity-limited
niche**, not an institutional product. "Just trade the liquid names" was tested and **destroyed** the edge.

## 9. Why research discipline matters

The program's most valuable safeguard proved its worth more than once. A configuration briefly appeared
**fully robust and deployable** — until a review found it depended on a **lookahead bug** (a statistic computed
using information from the whole sample, including the future). Once corrected to use only past information, the
"robust" result **collapsed.** Several other apparent wins were similarly eliminated: a signal with negative
before-cost edge, a controller that "improved" performance only by sitting in cash, and degenerate edge cases.
The lesson is structural: **a research system's primary job is to be hard to fool — including hard for its own
authors to fool.** Discipline did not decorate the conclusions; it *changed* them.

## 10. Current understanding of crypto market structure

After this arc, the program's working model of the market is concrete and sober:

- **Non-stationary** — stable, repeatable, schedulable structure is largely absent.
- **Event-driven** — opportunity concentrates around disruptions, not steady states.
- **Cost-dominated** — turnover and microstructure costs decide net outcomes more than signal cleverness.
- **Liquidity-tiered** — edges hide in the illiquid tail; liquidity is not uniform and capacity is strategy-specific.
- **Execution-sensitive** — *how* you trade (passive vs aggressive, how often, how much) is a first-order driver.
- **Time-unstable** — even a real, event-anchored edge can be reliable in only a fraction of out-of-sample windows.

The research advantage this implies is **methodology and execution capability**, not a magic signal. The program
found exactly one real gross edge, characterized it honestly down to a capacity-limited, walk-forward-fragile
candidate, and — critically — *knows why it is not deployable.* That clarity, and the cemetery of dead ideas
behind it, is the actual product.
