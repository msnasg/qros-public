# The Data Lake

> The data infrastructure that underpins the program's research. This describes *what was built and why it is
> trustworthy* — the engineering, not the raw data itself, which is not published. A backtest is only as honest as
> the data beneath it, so the lake was treated as a first-class research subject, not plumbing.

## Why data was a research subject, not plumbing

Early in the program, several apparent edges turned out to be **data artifacts** rather than market structure:
survivorship bias (testing only symbols that still exist), silently dropped microstructure fields (signed order
flow lost because taker-buy volume was discarded on ingestion), and coverage gaps that concentrated a "result" in
a handful of well-covered names. Each of these can manufacture a false positive. The response was to build the data
lake to a standard where those failure modes are *structurally* impossible to hit unnoticed.

## Two generations of data

| | 8h research grid (Era II) | Full-universe intraday lake (Era V) |
|---|---|---|
| **Universe** | 525 USDT-perpetuals | **~552 symbols** (incl. delisted / settling) |
| **Resolution** | 8-hour bars | **1m / 5m / 15m / 1h** |
| **Depth** | ~3 years | Maximum available history (1h reaches ~6 years) |
| **Scale** | ~3,300 bars/symbol | **~360 million bars** total |
| **Snapshotting** | Content-addressed, per-experiment | Manifest-driven, resumable, budgeted |
| **Flow data** | Funding / trade counts | Real **taker-buy volume** (0% missing) → causal OFI/VPIN |

The intraday lake is the program's most durable asset. Its headline coverage: **552 symbols, ~360 million bars**,
across 1m and 5m materializations with 15m/1h derived, **100% coverage on materialized spans, zero gaps**.

## Engineering properties

Every property below exists to prevent a specific class of false positive.

- **Survivorship-complete.** Delisted and *settling* symbols are retained (23 settling names alongside 529 active).
  A universe that silently drops dead coins inflates every backtest; keeping them is non-negotiable.
- **Causal by construction.** Every derived feature (order flow, volatility, regime labels) uses only
  backward-looking information available at the bar's close. This is enforced, not assumed, and audited by a
  program-wide leakage harness.
- **Resumable and idempotent.** The lake builds as a manifest-driven, budgeted batch that can be stopped and
  restarted without corruption or duplication — essential because a full build is a multi-day job. Re-running a
  span produces byte-identical output.
- **Coverage-audited.** A coverage report gates downstream use: per-symbol, per-timeframe row counts, missing-bar
  detection, and maximum-gap analysis. A symbol/timeframe with gaps is quarantined, not quietly used.
- **Flow-preserving.** The second-generation ingestion recovers signed order flow that a naive kline download
  discards, enabling causal OFI/VPIN without any paid microstructure feed.
- **Native, no framework lock-in.** Ingestion runs on a native exchange client (REST + WebSocket), not a
  third-party trading framework, so the data path is fully owned and inspectable.

## What the lake enabled — and what it did not

**Enabled:** full-universe research where *significance means cross-symbol replication, not a pooled p-value.* This
single capability killed several five-symbol "edges" that were flukes — a result only visible because the lake
covers the entire universe, not a convenient subset. It also enabled the feature-research program to decompose
indicators into their information content across 328 symbols, producing a reusable, replication-tested feature
library.

**Did not enable:** a directional intraday edge. The data is excellent; the market simply does not contain a
deployable directional signal in perpetual price/flow at 1m–1h resolution (see [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md)).
The lake's honest verdict is that it *proved the negative rigorously* — and that the missing ingredient is not more
price data at higher resolution but **orthogonal data** (options, on-chain, cross-venue, funding/basis carry), which
the [`FUTURE_WORK.md`](FUTURE_WORK.md) roadmap targets.

## What is deliberately absent

- **Level-2 order-book history** and a full **liquidation history** were only partially available (liquidations are
  WebSocket-only with no REST backfill). The program documented this gap rather than papering over it, and treated
  any microstructure conclusion depending on unavailable data as *unproven*, not assumed.
- The **raw data itself is not published** in this public repository. What is public is the design, the coverage
  characteristics, and the engineering discipline — enough to evaluate the rigor without redistributing exchange
  data or exposing the private research store.
