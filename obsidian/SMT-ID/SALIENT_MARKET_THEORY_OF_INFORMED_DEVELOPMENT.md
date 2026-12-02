# The Salient Market Theory of Informed Development (SMT-ID)

*A successor to Elliott Wave, built from scratch, with the information
asymmetry at its core. Filed as a continuation of the Salient Market
Hypothesis (KNOWLEDGE_SMH.md) and the salience-strategy record
(`paper/research/smh_strategy/`).*

**Binding caveats, unchanged and binding on this document:** every
quantitative claim below is a design-sample/in-sample measurement on
the repo's universe (195 assets, 2021-11 → 2026-11); the forward
calibration record is the only judge with zero selection bias; the
pre-declared kill lines are immutable; nothing here trades live. The
asset is the method.

---

## 1. How Elliott did it in his own book

Ralph Nelson Elliott's *The Wave Principle* (1938) worked the way all
classical chart reading works: **count a form, then read the crowd
through it.** Concretely, his method in his own book:

1. **Impulse/correction alternation.** Markets move in waves: five
   waves up (the impulse, labeled 1-2-3-4-5), three waves down (the
   correction, a-b-c). This is real — and the SMH measures it as
   horizon-structured return autocorrelation (persistence at
   weeks-to-months, reversal at multi-year horizons).
2. **Fixed geometry.** The impulse is *always* five, the correction
   *always* three; sub-waves subdivide by the same 5-3 rule at every
   scale. Elliott's own disciple Copsey later showed every impulse can
   be counted as a three — a form that cannot be counted wrong cannot
   be counted right.
3. **Fibonacci ratios as targets.** Wave relationships "are" 0.382,
   0.618, 1.618... used as price targets and retracement levels. No
   statistical evidence anywhere in the canon supports them as
   predictions; they survive only as measurement geometry.
4. **Crowd psychology in phases.** Each wave has a mass-psychology
   character (euphoria in wave 3, panic in wave 5...). Real as a
   footprint (herding, order-flow correlation, effort-vs-result volume)
   — unfalsifiable as a map, because any count can be relabeled.
5. **The practitioner's loop:** look at the chart, count the waves,
   apply the ratios, be right. When wrong, recount. The method has no
   mechanism that can fail in public — which is exactly why it cannot
   be scored, and why it survived a century on reputation rather than
   evidence.

Elliott's genius was recognizing that **crowd behavior leaves
measurable footprints and alternates**. His fatal gap: the theory says
*where* (price geometry) and never *when* — every "when" in wave
practice is retro-fitted after the move. He had no clock, no
probability, and no way to be wrong.

## 2. The gap Elliott never closed: information before evidence

The deepest fact about markets is the one Elliott's method cannot
represent: **informed participants act on information that is not yet
evident in the price path.** The transaction price oscillates around a
latent efficient price (Hasbrouck); the efficient price moves on
information and inventory pressure. The informed buy the *state*, not
the chart — and the state is measurable at the decision close, while
the outcome is not.

That is the core of SMT-ID: **anticipation is a measurable conditional
probability, not a mystique.** When no public clue marks the future —
no news, no pattern, no ratio — the only thing that can anticipate a
surprise significant move is a *state variable* whose information
content has been measured. In this programme that variable is the
salience gradient: a compression cross of sigma_w (trailing 8-week
weekly volatility) into its lower expanding tercile raises
P(significant week |r| ≥ 2.5σ within 12 weeks) from climatology
**0.441 [0.411, 0.471]** to **0.634 [0.487, 0.782]** — disjoint bands,
weekly rate ratio 2.16 [1.38, 3.39]. The informed see the quiet; the
crowd sees nothing until the move.

## 3. SMT-ID from scratch: the axioms

Built from scratch, the theory has four layers, each replacing one of
Elliott's pillars:

1. **The state layer replaces wave counting.** A market is in a
   measurable state — compression / mid / stress, defined by expanding
   terciles of sigma_w — not in "wave 3 of 5". States transition with
   measured probabilities; the alternation Elliott asserted is the
   measured transition structure, with unscheduled timing.
2. **The clock layer replaces Fibonacci timing.** Time is a first-class
   dimension (Clark's subordination: markets run on trading time, not
   calendar time). The armed clock: hazard is front-loaded (median lag
   5 weeks, 0.268 cumulative by week 4); entering at the cross captures
   0.634 of the window, waiting 6 quiet weeks leaves 0.348. Elliott
   said where; SMT-ID says when, in measured hazard units.
3. **The event layer replaces price targets.** The anticipated event is
   frozen before the fact: a completed week with |r1| ≥ 2.5σ_w at entry,
   within 60 bars. Thresholds in sigma units (heavy tails, law 2), never
   in points or ratios.
4. **The triangle replaces direction claims.** A rule that is certain,
   timed AND directional cannot survive being seen. So: CERTAINTY
   lives at the distribution (six laws), PROBABILITY at the event
   (0.634 vs 0.441), HAZARD at the clock — and DIRECTION is refused:
   P(up) = 0.505 [0.497, 0.513] across 15,386 episodes from
   price-derived features. The informed trade the MOVE, not the sign.

The six unconditional laws carry over as the distribution layer:
volatility persists then mean-reverts; tails are heavy; autocorrelation
has horizon structure; impact is concave in volume; events self-excite;
every edge decays (forward score + decay watch).

## 4. The strategy built from the theory

The theory compiles into the two-sleeve book already implemented and
filed (`strategy/smh_salience_strategy.py`, results in
`paper/research/smh_strategy/`):

- **WHEN sleeve:** compression cross arms the 12-week clock; size a
  MOVE-straddle via the W1 engine (quarter-Kelly on the lift lower
  bound 1.121, CVaR-capped, refusal on any unmeasured input → size
  0.0322 on measured inputs). Never a directional bet.
- **Crash-zone sleeve:** a completed week in [−10%, −5%) → long at the
  week close, held exactly 4 weeks, no profit take (the measured exit:
  the +4% take compounds to −36% vs +83.6% plain). Nuclear red (<−15%)
  is excluded (folklore: +1.1%, 54%).
- **Class gate:** the edge is anchored-only — indexes 92.9% positive
  (median of medians +2.94%), ETFs 100%, commodities +2.40%, major FX
  +1.14%; median crypto −3.70%, majors flat (Sharpe 0.011). Anchored
  book: Sharpe 0.95, maxDD 0.17%, positive 45/61 months, cost-robust to
  50bps/trade. Combined book: +8.50%, Sharpe 0.52, tail-driven.
- **Kill lines:** events ≤ 3/8/19/31 at 10/20/40/60 forward rows kill
  the occurrence claim publicly; in-sample chronological scoring
  already fired DEAD at 10 rows — recorded, not hidden.

## 5. How it explains any market

Universality comes from measuring in the market's own units, not from
global geometry: sigma_w thresholds, expanding terciles of the asset's
own volatility history, weekly bars aligned by date. Any market with a
price history gets a state, a clock, and an event — the theory explains
crypto, indexes, commodities, FX, and futures with the same four
layers, and the per-class table says exactly where the edge lives
(anchored assets) and where it does not (median crypto). What differs
across markets is not the theory but the class gate and the cost grid —
both re-measured per universe on every data refresh.

## 6. The supersession, stated honestly

| capability | Elliott (1938) | SMT-ID |
|---|---|---|
| predicts | fixed 5-3 price geometry + Fibonacci targets | conditional hazards by state (0.634 vs 0.441), timing in measured lags |
| time | retro-fitted "when" | the clock is the theory (median lag 5w, decay of waiting 0.634→0.348) |
| direction | claimed via wave labels | refused by measurement (0.505) — MOVE only |
| can fail in public | no — any count recounted | yes — kill lines frozen, forward log scored in advance |
| information core | crowd phases, asserted | salience gradient, measured, edge-local |
| practitioner loop | count waves, apply ratios | read the state, arm the clock, size by posterior, log the row, take the score |

The supersession is structural, not yet proven: every right-hand cell
is a claim that CAN fail, which is what Elliott never had. The forward
log earns the matrix row by row. Until then: unfalsified and unproved —
and light years ahead in the only sense that matters: it can be wrong
in public.

## 7. Verification

- `python3 strategy/test_smh_salience_strategy.py` — 40 passed, 0 failed.
- `python3 strategy/smh_salience_portfolio.py --out paper/research/smh_strategy` — regenerates every number cited above.
- Lessons: `KNOWLEDGE_SMH_LESSONS_500.md` (500 field lessons); field manual: `paper/research/smh_strategy/HEURISTICS.md`.
