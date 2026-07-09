# Future Work

> Where the program goes next — framed as the *natural evolution* of a completed research phase, not a wish list. The
> research operating system answered its central question; the answer itself defines the successor project. This
> document records the pivot from **Research OS → Strategy Engineering** and the reality-aligned roadmap that flows
> from the findings. Ranked by information value. For why the rejected paths are *not* here, see
> [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md).

## The pivot: from searching for alpha to engineering systems

The Research OS was built to answer one question: *does crypto perpetual price data contain a durable, deployable
edge — and if not, exactly why not?* It answered completely (see [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md)):

- **Information is real** (event intensity, order flow, volatility magnitude, higher-timeframe trend all measurable).
- **A single scalable robust alpha is not** — confirmed independently on an 8h grid, in the microstructure, across a
  360M-bar intraday lake, and by a genetic search.
- **The binding constraint is a second uncorrelated edge, which requires orthogonal *data*** — not another transform
  of the same price series.

That conclusion changes the objective. The next project is not another alpha search; it is **Strategy Engineering**:
treating a small set of weak-but-real, low-correlation edges as *components*, and engineering robust, risk-managed,
capacity-aware **systems** from them and from new orthogonal data sources. The Research OS is the foundation the new
project builds on — its engine, data lake, edge evaluator, feature library, and cemetery of dead ends are exactly
what a strategy-engineering practice needs on day one.

```mermaid
flowchart LR
    A[Quant Research OS<br/>find what is real, and why] --> B[Knowledge base<br/>edges · features · cemetery · infra]
    B --> C[Strategy Engineering<br/>build systems from weak edges + orthogonal data]
    classDef a fill:#1f2937,stroke:#60a5fa,color:#e5e7eb;
    class A,B,C a;
```

## Roadmap, ranked by information value

| # | Direction | Why it matters | Depends on |
|---|---|---|---|
| **1** | **Orthogonal data acquisition** — funding/basis carry, options-implied surfaces, on-chain flow, cross-venue quotes, token-unlock calendars | The *only* path to a second uncorrelated edge; every price-based avenue is exhausted | data pipelines (some already in hand) |
| 2 | **Non-directional return sources** — carry/basis, volatility harvesting, market-making | The program never tested these; they do not require directional prediction | #1 (funding/basis already available) |
| 3 | **Real order-book execution validation** | Confirms or kills the modeled passive-execution / capacity results before any capital | live depth/quote data |
| 4 | **A third independent edge for the production book** | `EdgePortfolioV1` rests on ~2 edges; a third materially improves robustness | #1, #2 |
| 5 | **Portfolio & rotation layer** | Turns independent edges into a diversified system; revives the "rotate between strategies" idea honestly | #2, #4 |
| 6 | **Grow the Alpha Factory** | Onboard, monitor, and retire new edges online with belief tracking and a candidate lifecycle | #1–#5 |

## The single highest-value next step

### → #1 — Orthogonal data acquisition

Every negative result converged on the same diagnosis: the problem is not signal cleverness but **data coverage**.
The program has thoroughly mapped what directional perp price/flow data can and cannot yield. The next edge will not
come from a smarter transform of that data — it will come from a *different kind of data* whose returns are
structurally uncorrelated with trend and momentum. The gap analysis already ranks the candidates, led by
**funding/basis carry** (data in hand) and **options-implied volatility** (the natural home of the one non-directional
signal the program *did* find — volatility magnitude).

**Discipline carries over unchanged:** causal-only statistics, cross-symbol replication, cost-aware net evaluation,
nested walk-forward, and the beta-in-disguise gate. The Strategy Engineering project inherits the Research OS's
standards wholesale — that is the point of having built it.

## Explicitly *not* on the roadmap

Re-testing anything in the cemetery: classic persistent edges, fixed-regime alpha scheduling, dynamic sizing/leverage
as a return source, liquid-only filtering for capacity, non-breakout event families as net edges, latency entry, and
directional intraday price alpha. Re-walking these would be a governance failure, not research — they are documented
with evidence in [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md).

## Decision gate

- If orthogonal data yields a **second uncorrelated edge** → build the diversified portfolio (#4–#5) toward a small,
  honest, multi-edge deployment.
- If it does **not** → the honest conclusion stands: crypto perpetual markets, with the data available, support a
  thin survivable book but not a scalable alpha program — and the effort is better spent elsewhere. Either way, the
  answer will be reached the same way every answer in this program was: *falsifiably, out-of-sample, and on the
  record.*
