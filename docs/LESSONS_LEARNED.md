# Lessons Learned

> How scientific discipline changed the program's conclusions. This is the most credibility-relevant document
> in the repository: it records where the research **caught itself being wrong** and what it did about it.
> No proprietary details are required to tell this story.

## Why this page exists

A research system's hardest job is not finding patterns — it is **not believing patterns that aren't real.**
The episodes below are kept on the public record precisely because they show the method working: each one is a
case where a positive-looking result was tested harder and **did not survive.**

---

## 1. The lookahead bug that produced a false "deployable" result

**What happened.** A capital-allocation configuration briefly appeared **robust and deployable** — its stability
metric read **3 of 4** out-of-sample windows positive, clearing the bar.

**The flaw.** A threshold inside the controller was computed from a **whole-sample** statistic — a value that, at
any given moment, secretly incorporated information from the *future* of the test period. That is **lookahead**:
the controller "knew" things a live system could not.

**The fix and its effect.** Recomputing the same statistic using **only past data** (a trailing estimate)
changed the result completely: walk-forward stability **collapsed from 3/4 to 1/4**, and the "deployable"
verdict evaporated.

**The lesson.** **Any statistic that influences an action must use only information available at that moment.**
This is now a hard rule, checked explicitly. It is also the single clearest example in the program of discipline
*reversing* a conclusion rather than confirming it.

---

## 2. False positives that were eliminated

- **A signal with no real edge.** One classic pattern looked plausible until its **before-cost** edge was
  measured to be **negative** — there was nothing for execution to rescue. Tools that attribute "where the edge
  leaks" are meaningless if there is no edge to begin with; the system flagged this rather than producing a
  spurious decomposition.
- **"Improvement" by inactivity.** A regime controller appeared to improve risk-adjusted return — but only
  because it **stopped trading** and sat in cash. Going flat is not skill. A rule was added: a controller must
  *meaningfully deploy* before any improvement is credited.
- **Degenerate edge cases.** A carry-style construction and an over-sparse signal stream produced extreme,
  meaningless numbers; they were detected and excluded rather than ranked.

---

## 3. Assumptions that failed

| Assumption | Outcome |
|---|---|
| Markets have stable, repeatable regimes you can schedule | **False** — regimes do not persist across the test boundary |
| Classic edges (carry, mean reversion, factor models) work here | **False** — refuted after costs |
| Better execution *alone* can make the candidate deployable | **Partly false** — it fixes the cost *level*, not the *stability* |
| Smart position sizing / leverage adds risk-adjusted return | **False** — they only redistribute volatility |
| Aggressive (taker) costs are the right execution model | **False** — passive execution changed the verdict materially |

Each failed assumption was, at the time, a reasonable industry-standard belief. Testing them was due diligence;
the value is in having tested them *honestly*.

---

## 4. Rejected approaches (a partial cemetery)

To prevent re-walking dead paths, the program keeps a permanent record of rejected ideas. Publicly, at the class
level, these include: funding-style carry; simple mean-reversion fades; factor/residual mean-reversion and
hedging; **fixed-regime scheduling as a deployment mechanism**; dynamic sizing/leverage as a *return* source;
non-breakout event families as *net* edges; delayed/latency entry for the candidate; and "filter to liquid names
to gain capacity" (it destroys the edge).

---

## 5. Methodology improvements that resulted

The failures above hardened the method:

1. **Causal-only thresholds.** No statistic that decides an action may use future information (see §1).
2. **Constant-average-leverage comparisons.** Policies are normalized to deploy the same average capital, so a
   policy can only help through *timing*, never by quietly sitting out or adding leverage.
3. **Strict in-sample-calibrate / out-of-sample-test separation.** Anything *learned* (thresholds, schedules,
   selections) is fixed on past data and judged on untouched future data.
4. **Reconciliation to ground truth.** Every execution result must tie back to the originating backtest; an
   unexplained "net better than gross" is treated as a red flag, not a win.
5. **Hindsight ("oracle") results are labelled as upper bounds**, never reported as achievable.
6. **Reject degenerate wins.** Improvements from inactivity or from extreme edge cases do not count.

---

## The takeaway

> The program's conclusions are trustworthy **because** several of them were overturned by its own checks. A
> "fully deployable" headline became "capacity-limited, not deployable" the moment the lookahead was removed.
> That is not a weakness of the research — it is the entire point of it.
