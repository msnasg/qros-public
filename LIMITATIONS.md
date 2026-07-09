# Limitations

> An honest account of what this program did *not* establish, where its methods have boundaries, and what a reader
> should not conclude from it. Stating limitations plainly is part of the discipline that makes the positive claims
> credible. Nothing here is a hedge against the findings — it is the perimeter around them.

## Scope of the market studied

- **One asset class, one venue family.** The research is on **crypto perpetual futures**, predominantly Binance
  USDT-margined. Conclusions about non-stationarity, cost walls, and the absence of directional alpha are specific to
  this market and should not be assumed to transfer to equities, FX, or spot crypto without re-testing.
- **Directional, price/flow-based signals.** The program's entire footprint is *directional transforms of price and
  order flow*. It did **not** test non-directional return sources — carry/basis, volatility harvesting, or
  market-making — which are precisely the gaps named in [`FUTURE_WORK.md`](FUTURE_WORK.md).

## Data limitations

- **No full Level-2 order-book history.** Depth was only partially available; conclusions that would require full
  book reconstruction (e.g. queue-position or true passive-fill probability at scale) are **modeled, not measured**.
- **Liquidations are WebSocket-only.** There is no REST backfill for forced liquidations, so liquidation-based
  features cover only the forward-collected window, not full history.
- **No exogenous data.** Options surfaces, on-chain flows, cross-venue quotes, and token-unlock schedules were not
  ingested. Any market-structure claim that such data might overturn is left explicitly open.
- **Cost/impact is a model.** The capacity and passive-execution results rest on a calibrated cost/impact model, not
  on live fills at size. The program flags this as *unproven until validated on real order-book execution*.

## Methodological boundaries

- **Walk-forward has finite folds.** "Reliable in ~1 of 4 windows" is measured over a limited number of sequential
  windows; it characterizes instability but cannot prove a signal will *never* stabilize with different horizons or
  data.
- **Absence of evidence, not proof of impossibility.** "No deployable directional intraday alpha" means none was
  found under this program's rigorous, replication-based search — not that none can exist. The claim is *strong and
  well-supported*, but it is an empirical negative, not a theorem.
- **Backtest realism has a ceiling.** Even order-level simulation cannot fully reproduce adverse selection, latency
  races, and exchange-side effects. The production layer narrows this gap (backtest≡live parity) but does not close
  it.
- **Survivorship handled, not eliminated.** The lake retains delisted/settling symbols, but reconstructing the exact
  tradable universe at every past instant (listing dates, borrow, funding availability) is approximate.

## Product limitations

- **`EdgePortfolioV1` is thin, not scalable.** It is positive in bull and falling markets at a low drawdown on a
  **majors** universe, but its edges are thin, trend-biased, and capacity-limited. It is a *survivable* book, not a
  high-Sharpe or high-capacity one. It is presented as an engineering result, **not** as investment advice or a
  performance guarantee.
- **Two edges, not a portfolio.** The production book rests on only ~2 independent edges. Until a third,
  uncorrelated edge exists, its diversification — and therefore its robustness — is inherently limited.
- **Past backtest performance is not a forward guarantee.** All figures are historical backtests under stated
  assumptions; markets are non-stationary, which the program itself established.

## What a reader should *not* conclude

- ❌ "Crypto markets have no edges." → The program found *real information and one deployable (if thin) book*; it
  found no *single scalable robust standalone alpha in directional perp price data*.
- ❌ "The project failed." → It reached its intended research conclusion, built durable infrastructure, and defined
  the next project. The primary deliverable was always *knowledge*, not a strategy (see [`README.md`](README.md)).
- ❌ "These results are final truths." → They are rigorous, evidence-backed findings within a stated scope, with the
  open questions above deliberately left open.
