# SMT-ID — The Salient Market Theory of Informed Development

### A textbook for the post-Elliott market: state, clock, event, and the information the informed see before anyone else

*Version 1.0 (research edition). Filed in `paper/`, linked from
`KNOWLEDGE_SMH.md` §23. Companion artifacts: the charter
(`KNOWLEDGE_SMH.md`), the 500 lessons (`KNOWLEDGE_SMH_LESSONS_500.md`),
the strategy (`strategy/smh_salience_strategy.py`), the results
(`paper/research/smh_strategy/`).*

> **Standing caveat, binding on every page.** Every quantitative claim
> in this book is a design-sample / in-sample measurement on the
> programme's universe (195 assets, 2021-11 → 2026-11, 61 months).
> The forward calibration record — rows logged in advance and scored
> only as windows close — is the only judge with zero selection bias.
> Kill lines are declared before testing and never moved. Nothing in
> this book trades live; the asset is the method. Claims that fail
> their kill lines die in public, with the mechanism named.

---

# PART I — THE LINEAGE: HOW ELLIOTT WORKED IN HIS OWN BOOK

## 1. The Wave Principle, as Elliott actually wrote it

Ralph Nelson Elliott published *The Wave Principle* in 1938 and the
fuller *The Financial Principle of the Elliott Wave* in 1978. His
method, in his own book's terms, has five moving parts:

1. **The alternation.** Markets advance in five waves and correct in
   three. The impulse is labeled 1-2-3-4-5; the correction a-b-c.
   Every impulse is followed by a correction; every correction
   eventually by an impulse. This is the book's foundational rhythm.
2. **The fixed count.** The impulse is *always* five waves, the
   correction *always* three, at every degree of trend. Sub-waves
   subdivide by the same 5-3 grammar: wave 1 of five contains five
   smaller waves, and so on recursively.
3. **The Fibonacci grammar.** Wave relationships are governed by
   Fibonacci ratios — 0.382, 0.618, 0.786, 1.618 — used as
   retracement levels and price targets. Elliott's book presents these
   as the market's own arithmetic.
4. **The psychology of phases.** Each wave has a characteristic crowd
   mood: cautious beginnings in wave 1, euphoria in wave 3, panic in
   wave 5, despair in wave c. The book maps mass psychology onto the
   count.
5. **The practitioner's loop.** Look at the chart, count the waves,
   measure the ratios, take the trade. When the count looks wrong,
   recount — a larger degree of trend always exists that makes the
   count right again.

## 2. What survived a century — and what did not

**Survived, because it is measured:**

- *Impulse/correction alternation.* Returns show horizon-structured
  autocorrelation: persistence at weeks-to-months, reversal at
  multi-year horizons. The alternation is real. The fixed 5-3 cage
  around it is not: Robert Copsey, Elliott's own disciple, showed that
  every impulse can be counted as a three. A form that cannot be
  counted wrong cannot be counted right.
- *Scale self-similarity.* True in the volatility sense: volatility is
  multifractal; correlations aggregate across heterogeneous trader
  horizons (Muller's HARCH; Bouchaud's stylized facts). Self-similarity
  lives in the variance process, not in a fixed price geometry.
- *Crowd footprints.* Herding, order-flow correlation, and the
  volume-price effort-vs-result relation are documented stylized
  facts. VSA read them verbally; order-flow research measures them.

**Did not survive, because it cannot fail:**

- *Fibonacci targets as predictions.* No statistical evidence anywhere
  in the canon. Ratios survive only as measurement geometry — a
  description, never a forecast.
- *Unfalsifiability.* Any count can be recounted, any correction
  extended into a larger degree. A theory that cannot fail in public
  predicts nothing and can never be scored.

## 3. The gap Elliott never closed

Elliott's theory says **where** — a price geometry — and never **when**.
Every "when" in wave practice is retro-fitted after the move. He had
no clock, no probabilities, and no mechanism that could be wrong. The
next standard must add exactly those three: a clock, a probability, and
a public kill line. That is what SMT-ID is.

---

# PART II — THE ONTOLOGY: WHAT A MARKET IS

## 4. Two prices

From the microstructure canon (Hasbrouck): a market is a matching
engine plus participants managing inventory plus informed flow. There
are two prices. The **latent efficient price** is moved by information
and inventory pressure. The **transaction price** oscillates around it:
the efficient path (near a random walk with drift) plus mean-reverting
noise. Chart reading sees only the second price; the theory must model
the first.

## 5. Trading time, not calendar time

From Clark and Mandelbrot: the efficient price does not evolve in
calendar time; it evolves in **trading time**, clocked by volume and
volatility. A quiet week can be an hour of trading time; a panic week
a month of it. Every "when" question must be posed in the right clock.
This is why SMT-ID measures events in completed weeks and sigma units
rather than in calendar dates and point distances.

## 6. Regimes, not geometry

From Hamilton and Diebold-Inoue: the process switches regimes slowly;
what looks like long memory can be a sequence of breaks. Structure
exists, but it is **statistical, not geometric**. Elliott drew
geometry; the market offers statistics.

---

# PART III — THE INFORMATION CORE: INFORMED DEVELOPMENT

## 7. The fact Elliott could not represent

**Informed participants act on information that is not yet evident in
the price path.** They buy the *state*, not the chart. The state is
measurable at the decision close; the outcome is not. When no public
clue marks the future — no news, no pattern, no ratio — the only
anticipatory information available is a **state variable whose
information content has been measured.**

## 8. The salience gradient: anticipation measured

In this programme the state variable is **sigma_w** — trailing 8-week
weekly volatility — crossed into its lower expanding tercile
(compression). Measured on the design universe:

- P(significant week |r1| ≥ 2.5σ_w within 12 weeks | compression
  cross) = **0.634 [0.487, 0.782]**
- climatology counterfactual = **0.441 [0.411, 0.471]**
- weekly rate ratio = **2.16 [1.38, 3.39]**; the bands are disjoint.
- gradient, same entry-anchored clock: compression 0.634 > mid 0.470
  ≈ climatology 0.441 > stress 0.273. **Salience is edge-local.**

The informed see the quiet. The crowd sees nothing until the move.
That gap — measurable state information in the absence of evident
clues — is the whole theory.

## 9. The certainty-timing-direction triangle

A public rule that is certain, timed AND directional cannot exist:
anyone who sees it trades it, and the event no longer happens as
forecast. So the claims are separated, and no model answers two:

- **CERTAINTY** lives at the distribution (the six laws, Part IV).
- **PROBABILITY** lives at the event (0.634 vs 0.441, above).
- **HAZARD** lives at the timing (the clock, Part V).
- **DIRECTION** is refused by measurement: across 15,386 directional
  episodes, P(up) = **0.505 [0.497, 0.513]** from price-derived
  features — a coin flip. Direction, if it ever exists, must come from
  data that study did not use: order flow, book dynamics, cancellations.

---

# PART IV — THE SIX UNCONDITIONAL LAWS

The inevitables — the axioms every market obeys, each with its
measured anchor:

1. **Volatility persists, then mean-reverts** — the clock itself.
2. **Tails are heavy** — thresholds live in sigma units, never points.
3. **Autocorrelation has horizon structure** — a directional prior
   exists only inside trend states (and is still ~0.505).
4. **Impact is concave in volume** — a significant event must be
   confirmed by volume: effort vs result.
5. **Events self-excite** — hazard is state-dependent, never constant.
6. **Every edge decays** — every rule carries a forward score and a
   decay watch.

Not on the list, by measurement: the direction of the next impulse at
a chosen time.

---

# PART V — THE FOUR LAYERS (THE THEORY PROPER)

## 10. Layer 1 — the state layer (replaces wave counting)

A market is in a measurable state — compression / mid / stress — defined
by expanding terciles of its own sigma_w history (warmup 200 bars, min
60-bar history, strictly causal). States transition with measured
probabilities; the region chain is irreducible (all six directed links
observed, none absorbing), so the trigger recurs indefinitely. Elliott's
alternation is this transition structure, with unscheduled timing.

## 11. Layer 2 — the clock layer (replaces Fibonacci timing)

The armed clock: on a compression cross, the 12-week (60-bar) window
opens. Hazard is front-loaded — median first-event lag **5 weeks**,
cumulative **0.268 by week 4**. Entering at the cross captures **0.634**
of the window; waiting 4 quiet weeks leaves **0.500**; waiting 6
leaves **0.348**. Median spell dwell is 4 weeks. An act dissolved at
spell end captures only 0.439 — anchor the forecast at entry. The clock
self-thins dead sessions: no events, no rows, no hazard from frozen
liquidity.

## 12. Layer 3 — the event layer (replaces price targets)

The anticipated event is **frozen before the fact**: the first completed
week ending in (t, t+60] with |r1| ≥ 2.5 × sigma_w(entry), threshold
locked at the entry close. Median overshoot ≈ 1.4× the threshold bar.
The event bar's volume runs above its trailing baseline (law 4 at the
entry grain). Arrival classes are measured separately: in-spell vs
escape-week vs post-escape (8 of 26 events arrive post-escape). Quote
flicker never counts; only trade-touched barriers do.

## 13. Layer 4 — the portfolio layer (replaces "the count tells you the trade")

Positions are sized by the posterior on MOVE and capped by the exposure
layer; the book compounds on the calendar grid, which is the referee —
the median is not the portfolio. Measured: the +4% profit take lifts
the per-trade median (0.0415 vs 0.0169) but compounds to **−36.0%**
against the plain 4-week hold's **+83.6%** (CAGR +11.3%, maxDD
46.6%), because it truncates the right tail while losers stay full.

---

# PART VI — THE STRATEGY BUILT FROM THE THEORY

## 14. The two sleeves

Implemented in `strategy/smh_salience_strategy.py` (deterministic,
strictly causal, stdlib-only; 40-check suite green):

- **Sleeve W — the WHEN instrument.** Compression cross arms the
  12-week clock; the W1 engine sizes a MOVE-straddle: quarter-Kelly on
  the lift **lower bound** (measured 1.121), net-of-cost EV at the bound
  +0.128R, CVaR-capped, size **0.0322** of the risk budget on the
  measured inputs. Kill lines K1 (lift LB ≤ 1.0 → refuse) and K2 (net EV
  ≤ 0 → refuse); any UNKNOWN or non-finite input → size 0 with named
  reasons. No directional position on price-only data — the straddle
  needs options term structure, flagged unmeasured.
- **Sleeve L — the crash-zone cross.** A completed week in **[−10%,
  −5%)** → long at the week close, held exactly **20 bars**, no stop,
  no target, one position per asset. The moderate crash is the measured
  best-buy zone: **+2.0–2.2% median forward over 4 weeks, 60–62%
  positive (n=709)**; the anchored-set book (206 episodes) reads +1.69%
  median, 57.3% positive; replicated on 11 untouched global indexes
  (+3.07% median, 71.4% positive). Nuclear red (<−15%) excluded:
  +1.1% at 54% — folklore.

## 15. The measured results (in-sample, 195 assets, 61 months)

Portfolios (calendar-grid equal-weight, 2%/trade, date-aligned):

| Book | Total | CAGR | MaxDD | Sharpe | Positive months |
|---|---|---|---|---|---|
| Combined (195) | +8.50% | +1.13% | 1.46% | 0.52 | 33/61 |
| **Anchored only (48)** | +0.60% | +0.12% | **0.17%** | **0.95** | **45/61 (74%)** |
| Index class (14) | +0.40% | +0.08% | 0.17% | 0.66 | — |
| ETF class (5) | +0.55% | +0.11% | 0.30% | 0.51 | — |
| Commodity class (4) | +0.68% | +0.14% | 0.41% | 0.53 | — |
| Crypto class (147) | +8.71% | +1.16% | 1.93% | 0.52 | tail-driven |
| Majors only (11) | +0.04% | — | 1.84% | 0.01 | flat |

Per-asset: 9,427 crash-zone trades; 51.8% of series positive on total
but only 22.6% positive on median — the right tail carries the book.
Class verdict: the edge is **anchored-only** (index 92.9% positive,
median of medians +2.94%; ETF 100%; commodity +2.40%; major FX
+1.14%; median crypto −3.70%, memecoins −10…−14%). The top solo asset
(TIAUSD, +959%) shows the crypto "return" is single-coin tail risk.

Cost grid (per-trade drag): anchored Sharpe 0.95 → 0.60 at 50bps —
robust; combined 0.52 → 0.48; majors 0.01 → −0.09 — dies at any cost.

WHEN clock in-sample: 25,987 arms, 58.4% event rate (consistent with
0.634); chronological kill-line check fired **DEAD at 10 rows**
(2 events ≤ 3) — recorded as-is; in-sample scoring is not the
pre-registered forward test.

## 16. Risk model

The armed clock's waiting drawdown (median 0.89 sigma-bars, p75 1.40)
is not small next to the event (1.28): RR by construction ~1.44. So the
stop comes from the **exposure layer** — 2% of equity per trade, CVaR
drawdown budget, class gate — never from the clock. A volatility clock
at RR ~1.4 is not a timing edge by itself (this is what closed the
daily program).

---

# PART VII — THE FALSIFICATION PROTOCOL (WHAT MAKES IT A STANDARD)

## 17. The rules that make the theory scoreable

1. Never "prove" — every claim is a conditional probability with a CI
   and an n.
2. WHEN / WHICH WAY / HOW MUCH are separate questions; no model answers two.
3. Labels computable at the decision moment from strictly earlier data.
4. Direction never from price-derived features (the 0.505 boundary).
5. Kill lines declared before testing, never moved after.
6. A failed test names the dead mechanism; no pivot to a nearby survivor.
7. Untestable with available data → say so and stop; no proxy substitution.
8. One instrument survives before any panel.

## 18. The kill lines (frozen)

Occurrence claim: at 10/20/40/60 scored forward rows, events ≤ 3/8/19/31
kill it. L2 test kill lines (physical asserts): concordance floor 0.52;
vol-tautology (compression HR CI over 1.0 beside sigma level);
constant-hazard LR rejection in ≥30% of powered folds; diurnal
stratification; scale-invariance whole-layer null.

## 19. The honest obituary

C1 daily compression hazard — dead by vol-tautology (4/4 cells) and two
nulls; compression was volatility wearing a costume. C2 — dead by
dependency. C3/C4 — closed unrun. Short mirror — coin flip before
costs. Commodity z-score — dies at 2× costs (DSR 0.38). T3 taker
wall-clock invariance — tested-fail (HR 0.9998, p=4.7e-42). T1 second
window — survives all kill lines, **sign inverted**. Post-event calm —
51.8%, no window. Nuclear-red buy — folklore. The 2026-11-12 watchlist
(KAVA, HOLO, GENIUS, SOL) — all broke downward; primed ≠ up.

---

# PART VIII — HOW IT EXPLAINS ANY MARKET

## 20. Universality by construction

SMT-ID measures in the market's own units: sigma thresholds, expanding
terciles of the asset's own volatility, weekly bars aligned by date.
Any market with a price history gets a state, a clock, and an event.
Crypto, indexes, commodities, FX, futures — the same four layers; what
varies is the **class gate** and the **cost grid**, both re-measured per
universe on every data refresh. The per-class table is the theory's
map of where the edge lives (anchored assets) and where it does not
(median crypto) — the theory explains any market by telling you which
class it is before you trade it.

## 21. The L2 frontier

The active research front is the order-book chain (C1-L2 → C8 →
convexity sizing). Layer-0 gate passed 2026-10-01 (gap rate 0.00009%,
mid 100%, depth 100% vs independent snapshots); 91–97% passive
cancellations confirm the cancel channel. C5 (absorption asymmetry) and
C6 (depth OFI) stay blocked on full-depth L2 — no proxies. Free Binance
archives carry no full-depth L2; the free data supports trade-flow
analysis only. The deciding experiment: does the compression effect
exist when the state is measured from the book rather than daily bars?

---

# PART IX — PRACTICE

## 22. The ten field rules

1. Bet on MOVE, never direction (0.505).
2. Arm at the compression cross; enter immediately (0.634; waiting 6w → 0.348).
3. Moderate crash [−10%, −5%) only; hold exactly 4 weeks.
4. No profit targets, no confirmation filters (median ≠ portfolio).
5. Never buy nuclear red (<−15%).
6. Gate by class: anchored only; crypto a capped satellite at most.
7. 2% per trade; check venue cost first (anchored survives 50bps).
8. Stops from the exposure layer (CVaR budget), not the clock.
9. Kill lines frozen; the forward log is the judge.
10. Refuse what you cannot measure; no proxy substitution.

Full detail: `paper/research/smh_strategy/HEURISTICS.md` +
`heuristics.json`; 500 numbered lessons: `KNOWLEDGE_SMH_LESSONS_500.md`.

## 23. The practitioner's daily loop

Fetch → gate → clock → gradient → forward log → record. Decisions only
at closes; entries at crosses; exits at horizons. The future-perturbation
audit (perturb all prices after bar t; decisions at ≤ t must not move)
is a standing test. Determinism is a test: identical input, byte-identical
output.

---

# PART X — STATUS, VERIFICATION, GLOSSARY

## 24. Honest status

The thesis stands published, **unfalsified and unproved**; the NQ weekly
track is archived (its honest timeline is 5–29 years of forward record).
The supersession over Elliott is structural, not yet proven: every claim
above can fail in public, which is precisely what Elliott Wave never
could. The forward log earns the matrix row by row.

## 25. Verification

- `python3 strategy/test_smh_salience_strategy.py` — 40 passed, 0 failed
  (lookahead audit, hand-checked sigma/cross/event math, kill lines both
  ways, W1 refusal paths, determinism, class gate).
- `python3 strategy/smh_salience_portfolio.py --out paper/research/smh_strategy`
  — regenerates every number in Part VI deterministically
  (`results.json`, `per_asset_results.csv`, `top500_results.csv`,
  `monthly_returns.csv`, equity SVGs, `THESIS.md`).

## 26. Glossary

**sigma_w** — trailing 8-week weekly volatility. **Salience gradient** —
the measured monotone ordering of 12-week event probability by entry
region. **Armed clock** — the 12-week window opened by a compression
cross. **Significant week** — |r1| ≥ 2.5σ_w at entry. **Crash zone** —
the [−10%, −5%) weekly return. **Anchored assets** — indexes, ETFs,
commodities, major FX, and majors that cannot go to zero. **W1** — the
WHEN-instrument sizer (K1/K2/quarter-Kelly/CVaR/refusal rules).
**Kill line** — a pre-declared, immutable death condition. **Forward
log** — append-only record of pre-logged forecast rows, scored as
windows close. **Calendar grid** — the compounding referee for any exit
or sizing rule.

## 27. Reading list (the canon this book stands on)

Elliott, *The Wave Principle* (1938) and *The Financial Principle of
the Elliott Wave* (1978); Copsey on countability; Frost & Prechter as
the later systematization; Hasbrouck (microstructure); Clark &
Mandelbrot (trading time, heavy tails); Muller (HARCH); Bouchaud
(stylized facts); Hamilton (regimes); Diebold & Inoue; the programme's
own KNOWLEDGE.md library (13 books studied in public).
