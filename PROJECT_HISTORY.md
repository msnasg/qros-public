# Project History

> The complete chronological arc of the Quant Research OS program — from an event-sourced research engine, through
> a multi-year search for a durable crypto edge, to the deliberate pivot into **Strategy Engineering**. This is a
> conceptual history: it describes *what was built, what was tested, what was learned, and why each phase gave way
> to the next.* No proprietary signal construction, parameters, or raw datasets are disclosed.

The program did not run one experiment; it ran a **chain of research frameworks**, each built because the previous
one hit a wall, and each isolating exactly one explanation for why a real-looking edge failed to become a
deployable one. The value of the project is this map — *which doors were opened, what was behind each, and why the
next door was the right one to try.*

```
Era I    Research Operating System        — the event-sourced engine and its discipline
Era II   The Framework Chain              — persistent-edge search through the Execution Reality Layer
Era III  Microstructure Reality          — higher-resolution data confirms "information without alpha"
Era IV   Profit-Seeking Inversion         — relaxing the bar to find survivable pockets
Era V    The Intraday Data Lake           — full-universe infrastructure and directional discovery
Era VI   Strategy Engineering             — from research OS to deployable, risk-managed systems
```

Related reading: [`FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md) (stage-by-stage of Era II) ·
[`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md) (findings) · [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md) (rejections) ·
[`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md) (the subsystems named below).

---

## Era I — The Research Operating System

**The founding idea.** Most market ideas are wrong, and a research system's hardest job is not finding patterns —
it is *not believing patterns that aren't real, including patterns its own authors want to believe.* The program
began not with a strategy but with an **instrument**: an event-sourced, append-only research engine whose job is to
turn every experiment — especially the failures — into permanent, auditable knowledge.

**What was built.** A hash-chained event store as the single source of truth; deterministic, isolated experiment
runs pinned to content-addressed data snapshots; falsification-first hypothesis records (trigger, expected
direction, measurable outcome, pre-declared null and pass/fail rule); read-only projections, reports, and a
research-lineage graph derived by folding the event log. The governing rules — causal-only statistics, strict
in-sample-calibrate / out-of-sample-test separation, cost-aware evaluation, and immutability — were made
*mechanical*, not optional. See [`docs/system_overview.md`](docs/system_overview.md) and
[`ARCHITECTURE.md`](ARCHITECTURE.md).

**Why it mattered.** This discipline is the reason the program's negative results are trustworthy and its one
false "deployable" result was caught (Era II). The engine is the project's most reused asset.

---

## Era II — The Framework Chain (persistent-edge search → Execution Reality Layer)

The first research campaign ran on a universe of **525 Binance USDT-perpetuals on an 8-hour grid (~3 years)**. It
advanced as eleven linked frameworks, each answering one question and handing the next its unsolved remainder.
The full stage-by-stage account is in [`docs/FRAMEWORK_EVOLUTION.md`](docs/FRAMEWORK_EVOLUTION.md); the arc:

1. **Hypothesis testing.** Classic, persistent edges (carry, mean reversion, factor/residual models) were tested
   as falsifiable claims, out-of-sample, after costs. **They did not survive.** No easy persistent edge.
2. **Regime research.** If not on average, is an edge reliably present inside identifiable market *states*? Some
   states looked favorable historically.
3. **Stability research.** Those favorable states proved **weakly stable** — the market is non-stationary; the
   favorable state drifts.
4. **Change-point research.** If states are unstable, maybe the *transitions* between them carry information. They
   do — opportunity clusters around disruptions.
5. **Strategy-family research.** A panel of causal, dollar-neutral families found **exactly one** with a real
   *gross* (before-cost) edge concentrated in events: a **long-gamma / breakout-style** family (gross Sharpe ≈ 1.5)
   — but it failed *net* because it traded too often.
6. **Execution attribution.** An implementation-shortfall waterfall decomposed the gross→net gap and named the
   culprit: **turnover** consumed ~85–90% of the edge.
7. **Execution research.** Turnover reduction and passive placement recovered the net *level* (negative → positive)
   — but **walk-forward stability did not improve.**
8. **Capital allocation.** Sizing and leverage proved **inert** (they only redistribute volatility); diversification
   helped only partway. A briefly "deployable" result was exposed as a **lookahead artifact** and collapsed when
   corrected — the program's single most important methodology catch.
9. **Meta-strategy.** A regime-aware controller using only past data **declined to deploy** (no regime was reliably
   positive in-sample); the edge is **un-schedulable**.
10. **Event-driven research.** The breakout edge was found to be **uniquely monotonic in event intensity** and
    **causally anchored** (profit appears *after* the disruption) — but net, it is **structural event noise**: it
    dies above a low cost threshold and lives in the illiquid tail.
11. **Execution Reality Layer.** A capacity surface across passive/aggressive execution modes showed **passive
    execution roughly doubles** the net result and makes the candidate net-positive below a modest capital ceiling
    (~$10M) — but it remained **walk-forward-fragile (≈1/4 windows).**

**Verdict of Era II.** One real, event-anchored gross edge, characterized down to a **capacity-limited,
walk-forward-fragile candidate that is not deployable.** The single irreducible blocker is **walk-forward
instability** — a property of market non-stationarity, not of execution or allocation. Every subsequent era was an
attempt to attack that blocker from a new angle.

---

## Era III — Microstructure Reality

Era II worked on an 8-hour grid with modeled costs. Era III asked: *does a real edge appear at higher resolution,
in the microstructure itself, once execution is simulated order-by-order?* This required rebuilding the data.

**What was built.** A second-generation microstructure feature store (`microstructure_v2`) that recovered signed
order flow (OFI/VPIN) from previously-dropped taker-buy volume, plus a live order-book resync engine and an
open-interest / liquidation pipeline. On top of it, a full evaluation stack was assembled:

- an **order-level execution engine** (fill / slippage / Kyle-λ impact / PnL),
- an **execution-regime intelligence** layer (interpretable microstructure regimes → execution-risk score),
- an **alpha-selection engine** (what should *not* be traded) and an **alpha-validation tribunal** (A/B/C/D/E
  verdicts on a hypothesis),
- a **cross-sectional (market-neutral) alpha engine**, a **tradable-universe optimizer** (525 → 98 names), a
  **cluster-alpha-stability engine**, an **execution-constrained (multi-timeframe) alpha engine**, and a
  **strategy-conditioning engine**,
- capped by a **robustness tribunal** — a ten-phase nested walk-forward court with a bias to reject.

**What was learned.** The recurring verdict was **"information without alpha."** Order flow carried a small,
control-surviving *gross* signal, but net of realistic cost it was negative. The tradable-universe optimizer
produced the era's most useful engineering result — a *high-liquidity-majors* cluster that cut execution drag
**~13×** — but did not manufacture a signal. The execution-constrained engine showed the same informational signal
could be net-negative at 1h and net-positive at 1d (*executable only at a slow horizon*). And the robustness
tribunal delivered the era's headline: **no strategy survives nested walk-forward** — the conditioning "survivors"
were multiple-testing luck. Meta-diagnostics (`system_interaction`, `mvas`) localized the bottleneck precisely: it
is the **execution transform and selection echo, not the signal.**

**Verdict of Era III.** Higher resolution confirmed, at finer grain, the Era-II conclusion: information is real,
deployable alpha is not, and the binding constraint is the cost of turning information into executed positions.

---

## Era IV — Profit-Seeking Inversion

Every framework so far had demanded *universal robustness*. Era IV inverted the philosophy: instead of asking
"does this survive every test," it asked "**where, specifically, is there a survivable pocket** under a relaxed but
honest bar (net-positive out-of-sample, not net-positive everywhere)?"

**What was built.** An **execution-calibrated alpha discovery** engine that searches for low-beta, low-turnover
pockets, followed by live capital layers: a **capital-survivability** allocator, a **trade-management / capital-
efficiency** overlay suite, a **system-specification / explainability** sheet (a full spec per candidate *before*
any verdict), and an **adaptive-execution v2** engine (integrated exits, sizing, rotation, portfolio).

**What was learned.** The inversion *did* find structure: ~8 tradeable low-beta pockets at roughly **1–1.5%/month**
out-of-sample with drawdowns in the mid-teens. But three independent capital engines converged on the same
uncomfortable lesson: **equal-weight-and-hold is hard to beat.** Management optimization overfit; sizing and
leverage could not add risk-adjusted return (expected value and drawdown are positively coupled — tilting toward
return concentrates risk); stops destroyed the 1–2-bar continuation edge rather than protecting it. The honest
output was a small, DD-controlled book that did *not* beat naive parsimony risk-adjusted.

**Verdict of Era IV.** Relaxing the bar surfaced real pockets but no *scalable, management-improvable* system. The
most valuable engineering finding was negative: **parsimony wins; overlays overfit.**

---

## Era V — The Intraday Data Lake

The Era II–IV verdicts all concerned an 8-hour and multi-hour world. Era V asked whether the answer changes with
**genuine intraday resolution across the entire universe** — and, in the process, built the program's most durable
piece of infrastructure.

**What was built.** A resumable, manifest-driven, budgeted **full-universe data lake**: **552 symbols** (including
delisted/settling names for survivorship) across 1m/5m/15m/1h at maximum available history — **~360 million bars**,
with real taker-buy flow and coverage auditing. See [`DATA_LAKE.md`](DATA_LAKE.md). On top of it: a pure-discovery
**intraday alpha** campaign (full universe × dozens of hypotheses × multiple phases), an **MTF directional** engine
(HTF regime consensus + 1m timing), a rule-based **intraday trading system** run as a real backtest (126k trades),
a **feature-research program** (30 features / 20 families, indicators decomposed into their information content),
and a **trading-policy engine** that judges features only inside a complete trading system.

**What was learned.** The intraday world told the same story with new emphasis. **No deployable directional edge**
appeared at 1m/5m; the only property that replicated across symbols was **volatility magnitude** (non-directional —
a source for options, not perps). The methodological upgrade of the era was decisive: *significance is
cross-symbol **replication**, not a pooled p-value* — full-universe testing killed several five-symbol "edges" that
were flukes. The feature-research program distilled a reusable library: **10 stable features** (volatility-magnitude
strong, mean-reversion small) and **18 rejected** (order-flow, momentum, CVD, breadth, cross-asset did not
replicate). The trading-policy engine's best assembled system was **marginal** — the best drawdown-controlled book
found, beating random and all directional baselines, but still Sharpe-negative net of cost.

**Verdict of Era V.** A world-class data lake and a validated feature library, and a firm negative on intraday
directional alpha in perpetual price data. The gap analysis that followed named the missing ingredient plainly:
the program's entire footprint is *directional perp price transforms*; it had **never** tested non-directional
return sources (carry / basis / volatility / market-making) or exogenous data (options, on-chain, cross-venue,
token unlocks).

---

## Era VI — Strategy Engineering

By this point the research verdict was clear and stable across three independent data regimes: **information is
real; a single, universal, robust alpha is not.** The response was not to keep searching for the perfect signal but
to change discipline entirely — from a **Research Operating System** to **Strategy Engineering**: assembling
*multiple weak-but-real edges* into complete, risk-managed, deployable systems and judging them as engineered
products.

**What was built.**

- **Strategy-knowledge extraction.** A legacy strategy repository (~229 files) was distilled into a reusable body
  of engineering knowledge — a five-layer strategy genome, an entry/exit/risk knowledge base, and a **failure-mode
  library** (martingale, overfit, cost-death). See [`SYSTEM_COMPONENTS.md`](SYSTEM_COMPONENTS.md).
- **The Edge Platform.** A library of **16 structural edges** with one uniform causal evaluator (net EV, capacity,
  turnover, drawdown, degradation probability, and a *beta-in-disguise* gate that rejects bull-beta masquerading as
  alpha). Result: **5 of 16 validated, but only ~2 independent** — converging on a low-correlation pair of
  {higher-timeframe trend context, low-correlation short-fade}.
- **A production book.** Those two edges were translated into fee- and execution-aware, immediately-backtestable
  strategies — **`EdgePortfolioV1`** (4h Donchian long/short trend with a chandelier trailing stop + a
  low-correlation short-fade sleeve) and a conservative long-only sibling — wrapped in a **production robustness
  layer** (regime adaptation, gradual drawdown de-risking, ≤1× risk-reducing leverage, execution-cost modeling).
  The book is **positive in both a bull and a falling market at an 8% drawdown** — thin edges made survivable by
  turnover discipline, 1× leverage, and letting winners run.
- **A genetic search and an online factory.** **PBSEE**, a genetic-algorithm evolution engine over structurally
  distinct genomes with a held-out out-of-sample gate, was run as an independent check: **no genome survived OOS**
  (in-sample +2.1 Sharpe → OOS −1.4; did not beat equal-weight). The **Alpha Factory** — an online, per-source ×
  regime belief engine with a candidate → production → cooling → retired lifecycle — became the onboarding and
  monitoring layer for future edges.

**What was learned.** Combining weak edges is the right frame, but the platform could not manufacture a *second
uncorrelated production alpha* out of the same 4h price data. Every genetic and ensemble attempt reconfirmed it.
**The binding constraint is not the assembler — it is the absence of a second, orthogonal signal, which requires
orthogonal *data*.**

**Verdict of Era VI.** A real, honest, deployable production book (thin, majors, bull-biased) plus the engineering
machinery to run and grow one — and a precise statement of the one thing the program lacks.

---

## The intended conclusion

The program set out to answer one question honestly, at scale: *does crypto perpetual price data contain a durable,
after-cost, deployable edge — and if not, exactly why not?* It answered that question completely.

- **Information is real.** Order flow, event intensity, volatility magnitude, and higher-timeframe trend context all
  carry measurable, causally-anchored information.
- **A single universal alpha is not.** No signal survived honest nested walk-forward as a standalone, scalable
  strategy — a conclusion reached independently on an 8h grid, in the microstructure, in the full-universe intraday
  lake, and by a genetic search.
- **The binding constraints are execution cost, non-stationarity, and the absence of orthogonal data** — not a lack
  of cleverness in signal construction.
- **The durable products are infrastructure and knowledge:** an event-sourced research engine, a 360-million-bar
  data lake, a uniform edge evaluator, a validated feature library, a failure-mode library, and a documented map of
  what works, what does not, and why.

That map is exactly what a strategy-engineering practice needs as its foundation. The project reached its intended
research conclusion and **evolved, by design, into its successor** — a shift from *searching for alpha* to
*engineering systems from known, weak, real edges and orthogonal data sources.* The next phase is described in
[`FUTURE_WORK.md`](FUTURE_WORK.md).
