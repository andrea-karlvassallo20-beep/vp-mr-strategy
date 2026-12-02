# The Inferential Trader — practical heuristics derived from the SMH data

Every rule below is tied to a measured quantity in this repo
(KNOWLEDGE_SMH charter v3; `results.json`, `per_asset_results.csv`,
`THESIS.md`). All numbers are in-sample on the design universe;
the forward calibration record remains the judge. This is a research
artifact, not live-trading advice: the programme's rule is that
nothing here trades live, and the pre-declared kill lines below are
binding.

## The ten field rules

1. **Bet on MOVE, never on direction.** P(up) = 0.505 [0.497, 0.513]
   from price-derived features — a coin flip. Any directional claim
   must come from data that study did not use (order flow, book).
   The WHEN clock is a timing instrument; size it as a straddle
   (W1 engine, quarter-Kelly on the lift lower bound, CVaR-capped),
   never as a directional position.

2. **Arm at the compression cross, enter immediately.** Crossing into
   the lowest sigma_w tercile arms a 12-week clock with P(significant
   week within 12w) = 0.634 [0.487, 0.782] vs climatology 0.441. Waiting
   forfeits measured hazard: 4 quiet weeks leaves 0.500, 6 leaves 0.348.
   Timeliness is measured, not felt.

3. **Buy only the moderate crash, hold exactly 4 weeks.** A completed
   week in [−10%, −5%) is the measured best-buy zone (+2.0–2.2% median
   forward, 60–62% positive). Hold exactly 20 bars; no shorter hold
   earns its keep and the timing curve does not license early exit.

4. **No profit targets, no confirmation filters.** The +4% take raises
   the per-trade median but cuts the mean and compounds to −36% vs
   +83.6% for the plain hold at portfolio level. The median is not the
   portfolio — the calendar-grid equity is the referee. The
   v4-confirmed filter's better median did not survive starved exposure.

5. **Never buy nuclear red.** Weeks worse than −15% read +1.1% median
   at 54% positive — folklore on these assets. The moderate crash is
   the entry the data supports.

6. **Gate by asset class: anchored only.** Indexes (92.9% positive,
   median of medians +2.94%), ETFs (100%), commodities (+2.40%),
   major FX (+1.14%) carry the edge. Median crypto reads −3.70%
   (memecoins −10% to −14%); the 11 majors alone are flat
   (Sharpe 0.011). Crypto is at most a small tail satellite, never
   the core.

7. **Size small and check costs first.** 2% of equity per trade,
   one position per asset. The anchored book survives 50bps/trade
   (Sharpe 0.95 → 0.60); the majors sleeve dies at any cost
   (0.01 → −0.09). If your venue's cost exceeds ~20bps, the edge is
   marginal — measure before deploying.

8. **The stop comes from the exposure layer, not the clock.** The
   armed clock's waiting drawdown (median 0.89 sigma-bars) is not small
   next to the event (1.28); RR by construction ~1.44. Cap the book by
   drawdown budget (CVaR), not by per-trade stops.

9. **Score forward, die by the kill lines.** Pre-declared: at
   10/20/40/60 scored rows, the occurrence claim dies if events are
   ≤ 3/8/19/31. In-sample chronological scoring already fires DEAD at
   10 rows (2 events) — treat the edge as unproven until forward rows
   earn it, and never move a kill line after seeing results.

10. **Refuse what you cannot measure.** Unmeasured inputs (options
    term structure, full-depth L2) are refusals, not proxies. The W1
    sizer returns size 0 on any UNKNOWN input by construction.

## Machine-readable form

`heuristics.json` carries the same rules with their measured evidence
and thresholds for programmatic use.

## Verification

- `python3 strategy/test_smh_salience_strategy.py` — 40 passed, 0 failed.
- All evidence regenerates via
  `python3 strategy/smh_salience_portfolio.py --out paper/research/smh_strategy`.
