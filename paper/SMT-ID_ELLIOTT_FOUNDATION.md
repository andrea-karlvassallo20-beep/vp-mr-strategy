# From Elliott's 500 Pages to SMT-ID: What He Could Not Continue

*The Elliott Wave foundation in extensive detail, then the Salient
Market Theory of Informed Development on top of it: what selectively
must inevitably happen but has not yet — the surprise — and how to
enter timely before it, despite the lack of clues. With C++ and
Python reference implementations.*

*Companion to `paper/SMT-ID_TEXTBOOK.md`, `paper/SMT-ID_MATHEMATICAL_APPENDIX.md`,
`KNOWLEDGE_SMH.md`. Standing caveats, binding: every measured number is
design-sample/in-sample; the forward log is the only judge; kill lines
are frozen; no lookahead exists or is claimed — the WHEN is a measured
hazard, never a date; nothing trades live.*

---

# PART A — ELLIOTT WAVE: THE BASE IDEOLOGY IN FULL

## A.1 The books and the method

Ralph Nelson Elliott's *The Wave Principle* (1938) — roughly 500 pages
of charts, counts, and rules — and *The Financial Principle of the
Elliott Wave* (1978) established the most influential charting theory
of the 20th century. His method, as written in his own books:

1. **The alternation axiom.** Markets move in waves: an impulse of five
   waves (1-2-3-4-5) followed by a correction of three (a-b-c), at
   every degree of trend, recursively. Impulse and correction alternate
   forever.
2. **The three cardinal rules** (hard rules in the book):
   - Wave 2 never retraces beyond the start of wave 1.
   - Wave 3 is never the shortest of waves 1, 3, 5.
   - Wave 4 never enters the price territory of wave 1.
   Violating any rule means the count is wrong.
3. **The guidelines** (soft, can be broken): alternation (wave 2 and
   wave 4 differ in form — sharp vs sideways), extension (one of 1/3/5
   is extended, usually 3), truncation (wave 5 fails to exceed wave 3),
   equality and channeling (parallel trend channels; throw-overs at
   channel lines).
4. **The Fibonacci grammar.** Wave lengths and retracements relate by
   Fibonacci ratios: 0.236, 0.382, 0.5, 0.618, 0.786, 1.0, 1.618,
   2.618... The book presents these as the market's own arithmetic and
   uses them as price targets and time targets.
5. **Degrees of trend.** Waves exist in a nested hierarchy — Grand
   Supercycle down to Subminuette — so any count can be embedded in a
   larger one.
6. **Mass psychology.** Each wave has a crowd-mood character: wave 1
   disbelief, wave 2 doubt, wave 3 euphoria, wave 4 consolidation,
   wave 5 mania; corrections carry their own moods. The theory reads
   the crowd through the count.
7. **The practitioner's loop.** Count the waves on the chart, measure
   the ratios, project the targets, take the trade. If the market
   violates a rule, recount at a higher degree. This is the method's
   engine — and its fatal loop.

## A.2 What the ideology got right (and is now measured)

- **Alternation is real.** Horizon-structured autocorrelation:
  persistence at weeks-to-months, reversal at multi-year horizons.
- **Self-similarity is real — in variance.** Volatility is
  multifractal; correlations aggregate across heterogeneous horizons
  (HARCH, Bouchaud). Not a fixed price geometry.
- **Crowd footprints are real.** Herding, order-flow correlation,
  effort-vs-result volume relations — documented stylized facts.
- **Channels and alternation have microstructural meaning** — but as
  descriptions, not predictions.

## A.3 What the ideology could not continue (and why)

- **Copsey's countability proof.** Elliott's own disciple showed every
  impulse can be counted as a three. A form that cannot be counted
  wrong cannot be counted right. The 5-3 cage is not a law.
- **Fibonacci targets have no statistical support** anywhere in the
  canon. Ratios survive as measurement geometry only.
- **The degree hierarchy makes the theory unfalsifiable.** Any violation
  is absorbed by recounting at a higher degree. A theory that cannot
  fail in public predicts nothing and cannot be scored — the reason a
  century of practice produced no scoreboard.
- **No time.** Elliott says where, never when. Every "when" is
  retro-fitted. There is no clock, no probability, no kill line.
- **No information model.** The theory never says *why* waves happen —
  only that they do. It cannot represent informed flow, inventory
  pressure, or the fact that some participants act before the move is
  visible.

That is the gap this book continues: **what selectively must inevitably
happen but has not yet** — and the WHEN, which supervenes all else in
value.

---

# PART B — SMT-ID ON TOP OF THE BASE: THE INEVITABLE-BUT-NOT-YET

## B.1 Inevitability without a date — the honest form

Elliott's word "inevitable" was a prophecy. The measured form is
actuarial, exactly like a life table: the region chain is irreducible
(all six directed links observed, none absorbing), so the compression
trigger **recurs indefinitely**; therefore the anticipated event is
actuarially inevitable across the cycle — **no death dated, death
certain**. Inevitability lives in the recurrence; probability lives at
the entry (0.634 vs 0.441); hazard lives in the clock (median lag
5 weeks). The date and the sign stay refused until forward rows earn
them. This is what "selectively must inevitably but hasn't till it does
surprise" means when measured: a conditional probability that rises
sharply in one state and is a coin flip on direction.

## B.2 The WHEN supervenes all else in value

WHEN is the question everything else serves. WHAT (state) and HOW MUCH
(size) are answered by measurement; WHICH WAY is refused (0.505). The
clock's measured content: entering at the cross captures 0.634 of the
12-week window; waiting 4 quiet weeks leaves 0.500; waiting 6 leaves
0.348. **Timeliness is not a felt skill; it is a measured
0.634-versus-0.348.** The timely entry despite the lack of clues is the
cross itself: no news, no pattern, no ratio — just the measurable state
change.

## B.3 The entry despite the lack of clues

Two measured entries, both clue-free at the decision close:

1. **The compression cross** arms the WHEN clock (salience gradient,
   disjoint bands) — the surprise significant move becomes 0.634
   probable within 12 weeks; size the MOVE via the W1 engine.
2. **The moderate crash zone** [−10%, −5%) — the one measured
   directional edge: +2.0–2.2% median over the 4-week hold, 60–62%
   positive; anchored-book +1.69% median / 57.3% positive over 206
   episodes; replicated +3.07% / 71.4% on 11 untouched indexes.
   Exit at exactly 20 bars; no profit take (cutting winners measured
   −36% vs +83.6% at portfolio level).

## B.4 The class gate and the cost grid (where the edge lives)

Anchored assets only: index 92.9% positive (median of medians +2.94%),
ETF 100%, commodity +2.40%, major FX +1.14%; median crypto −3.70%,
majors flat (Sharpe 0.011). Anchored book: Sharpe 0.95, maxDD 0.17%,
45/61 positive months, robust to 50bps/trade. Crypto is a capped
satellite at most.

---

# PART C — REFERENCE IMPLEMENTATIONS

## C.1 Python (the tested engine)

`strategy/smh_salience_strategy.py` — pure stdlib, 40-check suite
(`strategy/test_smh_salience_strategy.py`), portfolio runner
(`strategy/smh_salience_portfolio.py`). Core loop:

```python
sig = sigma_series(logc)                 # trailing 8-week weekly vol
states = state_series(sig)               # expanding terciles, causal
for t in range(len(closes)):
    if crash_zone_cross(logc, t):        # week in [-10%, -5%)
        enter long at closes[t], exit at t + HOLD_BARS   # exactly 20 bars
    elif states[t] == 0 and states[t-1] > 0:             # compression cross
        arm the 12-week clock; size = decide_when(inputs)  # W1, MOVE only
res = run_backtest(closes, risk_fraction=0.02, when_inputs=measured_when_inputs())
```

## C.2 C++ (parity reference, compiles clean with g++ -std=c++17)

Filed as `strategy/smh_salience_strategy.cpp` — mirrors the Python
sleeve logic exactly; on the same synthetic demo it produces the
identical trade (entry bar 261, exit bar 281, return +0.0827, total
+0.001654, matching Python to 6 decimals):

```cpp
constexpr int WEEK = 5, SIGMA_W = 8, HOLD_BARS = 20, WARMUP = 200;
constexpr double CRASH_LO = -0.10, CRASH_HI = -0.05, RISK_FRACTION = 0.02;
// weekly_return / weekly_sigma / state_series (expanding terciles) /
// crash_zone_cross / first_significant_week: identical definitions to Python.
// Build: g++ -O2 -std=c++17 -o smh_salience_strategy smh_salience_strategy.cpp
```

(The full compilable source is in `strategy/smh_salience_strategy.cpp`.)

---

# PART D — WHAT IT ALL BOILS DOWN TO

1. Elliott counted forms and could not be wrong; SMT-ID measures states
   and can be wrong in public — that is the upgrade.
2. The inevitable-but-not-yet is actuarial: recurrence makes the event
   certain across the cycle; the entry state makes it 0.634 probable
   within 12 weeks; the date and the sign are refused (0.505).
3. The WHEN supervenes all else: enter at the cross (0.634), not after
   the clue appears (0.348). Timely entry despite the lack of clues is
   the measurable state change, not a vision of the future.
4. Trade it on anchored assets only, 2% per trade, 4-week holds, no
   profit takes, costs checked first, kill lines frozen.
5. The forward log is the only judge. Until it scores, everything here
   is unfalsified and unproved — and that honesty is the standard.

## Verification

- Python: `python3 strategy/test_smh_salience_strategy.py` — 40/40 green.
- C++: `g++ -O2 -std=c++17 -o smh smh_salience_strategy.cpp && ./smh`
  — demo output matches Python to 6 decimals.
- All numbers regenerate: `python3 strategy/smh_salience_portfolio.py --out paper/research/smh_strategy`.
