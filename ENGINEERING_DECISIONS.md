# Engineering Decisions

> The significant design decisions behind the platform, recorded as lightweight ADRs (Architecture Decision
> Records): **Decision · Context · Alternatives · Trade-off · Outcome.** These explain *why the system is shaped the
> way it is* — the reasoning is often more reusable than the code. Decisions are grouped by concern. Related:
> [`ARCHITECTURE.md`](ARCHITECTURE.md), [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md).

---

## D1 — Event sourcing as the single source of truth

- **Decision.** Persist research as an append-only, hash-chained event log; derive all state, dashboards, and
  reports by folding events.
- **Context.** Research results are only trustworthy if they can be rebuilt and audited; mutable state invites silent
  corrections and irreproducibility.
- **Alternatives.** A conventional mutable database of results; ad-hoc notebooks and CSV outputs.
- **Trade-off.** More upfront engineering and indirection (state is always a projection) in exchange for full
  auditability, deterministic rebuilds, and immutability.
- **Outcome.** ✅ Kept. This is the platform's most reused asset and the reason its negative results are credible.

## D2 — Falsification-first, pre-declared pass/fail rules

- **Decision.** Every hypothesis declares its null and its pass/fail rule *before* the test runs; no manual override.
- **Context.** The dominant failure mode in quant research is retuning until the backtest smiles.
- **Alternatives.** Exploratory optimization with human judgment on borderline results.
- **Trade-off.** Fewer "wins" and no rescue of borderline ideas, in exchange for results that mean what they say.
- **Outcome.** ✅ Kept. Produced mostly rejections — which is the honest outcome and the point.

## D3 — Causal-only statistics and constant-average-leverage

- **Decision.** No statistic that decides an action may use future information; policies are normalized to deploy the
  same average capital.
- **Context.** A lookahead threshold produced a false "deployable" result; and a controller can fake skill by simply
  sitting in cash or adding leverage.
- **Alternatives.** Whole-sample normalization (simpler); unconstrained exposure comparisons.
- **Trade-off.** Trailing/causal estimates are noisier and constant-leverage comparisons are stricter — but they are
  the only honest ones.
- **Outcome.** ✅ Kept as hard rules. Directly caught the program's most important false positive
  ([`LESSONS_LEARNED.md`](LESSONS_LEARNED.md) §1).

## D4 — Native exchange client instead of a trading framework for ingestion

- **Decision.** Build ingestion on a native REST/WebSocket exchange client; do not depend on a third-party trading
  framework for the data path.
- **Context.** Ingestion silently dropped taker-buy volume once, destroying signed order flow; a framework hides the
  data path.
- **Alternatives.** Use an off-the-shelf framework's downloader (faster to start, less control).
- **Trade-off.** More code to own and maintain, in exchange for a fully inspectable, flow-preserving data path.
- **Outcome.** ✅ Kept for research/ingestion. (The *production* strategies deliberately target a mainstream trading
  framework for deployment — see D9.)

## D5 — Survivorship-complete, resumable data lake

- **Decision.** Retain delisted/settling symbols; build the lake as a manifest-driven, budgeted, idempotent,
  restartable batch with mandatory coverage audits.
- **Context.** A full build is a multi-day job; dropping dead symbols inflates every backtest; partial builds must
  not corrupt or duplicate.
- **Alternatives.** A one-shot download of currently-listed symbols (simpler, biased).
- **Trade-off.** Significant ingestion complexity in exchange for unbiased, restartable, audited data.
- **Outcome.** ✅ Kept — ~552 symbols, ~360M bars. See [`DATA_LAKE.md`](DATA_LAKE.md).

## D6 — Significance by cross-symbol replication, not pooled p-values

- **Decision.** An edge must replicate across many symbols to count; do not pool the universe into one test.
- **Context.** On a large universe, some names look significant by chance.
- **Alternatives.** A single pooled significance test (higher apparent power, hides noise).
- **Trade-off.** A higher, harder bar that rejects more candidates — including several five-symbol "edges" that were
  flukes.
- **Outcome.** ✅ Kept. The survivorship-complete lake exists partly to make this test possible.

## D7 — A uniform edge evaluator with a beta-in-disguise gate

- **Decision.** Score every candidate edge through one causal evaluator (net EV, capacity, turnover, drawdown,
  degradation probability) that explicitly rejects bull-market beta masquerading as alpha.
- **Context.** Long crypto strategies look like alpha in a bull market and collapse in a bear; many "edges" are just
  beta.
- **Alternatives.** Per-edge bespoke evaluation (inconsistent, gameable).
- **Trade-off.** A strict, uniform gate that fails many attractive-looking candidates.
- **Outcome.** ✅ Kept. Of 16 structural edges, 5 validated and only ~2 were independent — the honest number.

## D8 — Nested walk-forward as the final court, biased to reject

- **Decision.** Re-select in-sample within each fold and judge on the held-out remainder; force no winner.
- **Context.** Single-split OOS still leaks through the act of selection.
- **Alternatives.** A single chronological IS/OOS split (common, weaker).
- **Trade-off.** The strictest possible test; it declared "no strategy survives" for the microstructure stack.
- **Outcome.** ✅ Kept. The tribunal's willingness to return *no winner* is a feature, not a bug.

## D9 — Separate research and production architectures

- **Decision.** Keep the event-sourced research engine and the production book as distinct systems, joined only by
  the knowledge base; give production a single `production_core.py` shared by backtest and live.
- **Context.** A shared codebase invites research-only code paths that flatter results and break backtest≡live parity.
- **Alternatives.** One system for both (less duplication, more self-deception risk).
- **Trade-off.** Some duplicated modeling in exchange for trustworthy production numbers and clean separation of
  concerns.
- **Outcome.** ✅ Kept. See [`ARCHITECTURE.md`](ARCHITECTURE.md#the-two-architectures).

## D10 — Deploy the simplest book; add complexity only against a held-out gate

- **Decision.** Default to naive equal-weight / parsimony; accept an overlay only if it beats the simple book on
  honest out-of-sample data.
- **Context.** Three capital engines and a genetic search all found that management overlays overfit and equal-weight
  is hard to beat.
- **Alternatives.** Rich adaptive/meta systems (attractive, fragile).
- **Trade-off.** Leaves potential in-sample performance on the table in exchange for out-of-sample survival.
- **Outcome.** ✅ Kept as the production default; `EdgePortfolioV1` is deliberately simple and light-touch.

## D11 — Documentation-only public repository

- **Decision.** Publish design, architecture, findings, and lessons — but not proprietary signal construction,
  parameters, raw data, or the private research store.
- **Context.** The knowledge is portfolio-worthy and reusable; the specific alpha logic and data are private assets.
- **Alternatives.** Publish everything (exposes IP and redistributes exchange data) or nothing (wastes the knowledge).
- **Trade-off.** Readers cannot run the private pipeline, in exchange for a clean, shareable knowledge artifact.
- **Outcome.** ✅ This repository. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for scope boundaries.
