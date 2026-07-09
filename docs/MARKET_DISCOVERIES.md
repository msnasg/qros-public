# Market Discoveries

> A public-facing summary of what the program learned about **crypto market structure** — independent of any
> single strategy. Each discovery is stated as **Observation → Evidence → Practical implication.** These are
> empirical properties of the market, not signals; nothing here is a trade recommendation.

---

## 1. Markets are non-stationary
- **Observation.** Stable, repeatable structure is largely absent. A pattern that works in one period frequently
  vanishes in the next, and *which* market state is profitable drifts over time.
- **Evidence.** Strategies scheduled to trade only in their historically-favorable regime could not be calibrated
  on the past and applied to the future; the favorable state itself changed sign across the in-sample boundary.
- **Practical implication.** Treat any fixed, persistent-regime model with suspicion. Build for **adaptation**,
  and validate every result across multiple sequential out-of-sample windows, not one.

## 2. Execution matters as much as signals
- **Observation.** *How* and *how often* you trade can change net outcomes more than refining the signal.
- **Evidence.** For the program's one real gross edge, the majority of before-cost performance was consumed by
  turnover; reducing trading frequency and switching to passive order placement each recovered large fractions of it.
- **Practical implication.** Execution capability (passive placement, turnover discipline, smart routing) is a
  first-class research area and a genuine competitive advantage — not an afterthought.

## 3. Capacity is strategy-dependent (and can be small)
- **Observation.** The amount of capital an edge can absorb is a property of the edge, set largely by the
  liquidity of where it lives.
- **Evidence.** A capacity study showed the candidate edge net-positive only at modest capital, turning negative
  beyond a clear ceiling as market impact grew.
- **Practical implication.** "How much can it hold?" must be answered *before* deployment. A strong-looking edge
  with tiny capacity is a boutique opportunity, not a fund strategy.

## 4. Alpha concentration is real
- **Observation.** Opportunity is not spread evenly; it concentrates in particular assets and particular moments.
- **Evidence.** The candidate's gross edge was concentrated in specific liquidity tiers and in high-event-intensity
  bars, and was weak or absent elsewhere.
- **Practical implication.** Aggregate backtests can hide concentration. Always measure *where* and *when* the
  edge lives — concentration is both an opportunity and a fragility.

## 5. Event intensity matters
- **Observation.** Predictable structure concentrates around market disruptions (volatility expansions,
  correlation breaks, liquidity shocks), not around calm periods.
- **Evidence.** One family's gross edge rose monotonically with a causal event-intensity score and was causally
  anchored to the events (profit appeared after the disruption, not symmetrically around it).
- **Practical implication.** An "event field" lens is more productive than a "regime state" lens for this market —
  but the cost of trading also peaks during events, so the gross opportunity is partly self-consuming.

## 6. Liquidity is not uniform
- **Observation.** Liquidity varies enormously across assets, and edges often hide precisely where liquidity is thin.
- **Evidence.** The candidate's gross edge was strongest in less-liquid names and was **destroyed** when the
  universe was filtered to the most liquid names.
- **Practical implication.** A "liquidity mirage": an edge can be real and untradable-at-size simultaneously.
  Liquidity-aware universe construction and impact modeling are essential, not optional.

## 7. Net-vs-gross divergence is the norm, not the exception
- **Observation.** A genuine before-cost edge can be entirely consumed by realistic frictions.
- **Evidence.** The candidate's strong gross quality collapsed to a small, fragile net result after costs and
  capacity constraints.
- **Practical implication.** Gross backtests are misleading on their own. Only **net, after-realistic-execution,
  capacity-aware** results should inform a decision.

## 8. Time-instability can be irreducible
- **Observation.** A real, causally-anchored edge can still be reliable only a fraction of the time.
- **Evidence.** The candidate stayed positive in only ~1 of 4 sequential out-of-sample windows, and this survived
  every execution and allocation remedy attempted.
- **Practical implication.** Stability is a separate, harder bar than average profitability. A strategy can be
  net-positive on average and still undeployable because it is unreliable through time.

## 9. Information is abundant; deployable alpha is not

- **Observation.** Many signals carry genuine, causally-anchored *information* — yet almost none becomes a
  deployable *alpha* once realistic execution is charged.
- **Evidence.** Signed order flow (OFI/VPIN) had a small control-surviving gross signal but was net-negative after
  fill/slippage/impact (−3 bps calm, −57 bps stressed); a nested-walk-forward tribunal over the whole microstructure
  stack returned *no surviving strategy*.
- **Practical implication.** Treat "this signal contains information" and "this signal is tradeable" as separate
  claims with separate bars. The gap between them — the execution transform — is where most edges die.

## 10. Significance is replication, not a p-value

- **Observation.** On a large universe, some assets will look significant by chance; a per-symbol edge that does not
  recur across many names is usually noise.
- **Evidence.** Full-universe testing on a ~360-million-bar intraday lake **eliminated several five-symbol "edges"**
  that had looked real on a convenient subset; the only property to replicate universally was volatility magnitude
  (which is non-directional).
- **Practical implication.** Demand cross-symbol replication before believing an edge — and build the data to make
  that test possible (survivorship-complete, whole-universe).

---

## The composite picture

Crypto perpetual markets behave as a **non-stationary, event-driven field with a punishing cost-and-liquidity
microstructure.** Easy, persistent, scalable edges are largely absent; what exists tends to be **small,
event-local, illiquidity-trapped, and time-unstable.** The durable advantage this implies is **methodology and
execution capability** — the ability to test honestly, model costs and capacity realistically, and execute
patiently — rather than any single clever signal.
