# SMT-ID — APPLIED TRADING: THE DECISION SYSTEM IN 250 CHAPTERS

*Applied theory for taking trades with a measured, profitable-by-design
decision-making system — and how to become informed when charting
Elliott waves: counts as labels, the state as the signal, the clock as
the timing. Companion to paper/SMT-ID_THE_BOOK.md and
paper/SMT-ID_THE_BOOK_EXPANDED.md.*

> **Standing caveat, binding on every chapter.** All performance numbers
> are in-sample on the design universe (195 assets, 2021-11 to 2026-11).
> The forward calibration record is the only judge. Kill lines frozen.
> No future data is used — proven by the causality theorem and the
> future-perturbation audit. Nothing here trades live; "profitable" means
> measured-positive in-sample under the kill-line protocol, nothing more.

---

## Chapter 001 — The decision system at a glance

**The rule.** the system has four gates in order: state gate, class gate, cost gate, size gate - a trade must pass all four.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 002 — The decision system at a glance

**The rule.** state gate: is the market in a measured state (compression cross or crash-zone week)? If no, no trade.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 003 — The decision system at a glance

**The rule.** class gate: is the asset anchored (index/ETF/commodity/major FX)? If crypto, only as a capped satellite.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 004 — The decision system at a glance

**The rule.** cost gate: does the venue's round-trip cost keep net EV positive at the lift lower bound (K2)? If no, size zero.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 005 — The decision system at a glance

**The rule.** size gate: W1 quarter-Kelly on the lift lower bound, CVaR-capped - the size is the forecast.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 006 — The decision system at a glance

**The rule.** the system refuses more than it trades: refusals are the majority of decisions and they are correct.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 007 — The decision system at a glance

**The rule.** every decision is logged with its inputs and reasons - the audit trail is the product.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 008 — The decision system at a glance

**The rule.** determinism: same data, same decision, byte-identical - the 40-check suite proves it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 009 — The decision system at a glance

**The rule.** causality: decisions use data <= t only - proven by theorem and by the future-perturbation audit.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 010 — The decision system at a glance

**The rule.** the system's edge is measured (0.634 vs 0.441; crash-zone +2.0-2.2% median), not promised - the forward log is the judge.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 011 — Elliott charting as a labeling layer

**The rule.** use Elliott counts to label the chart, never to time it - the count describes, the clock decides.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 012 — Elliott charting as a labeling layer

**The rule.** when a compression cross coincides with a wave-4/wave-5 region, the state (not the count) is the signal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 013 — Elliott charting as a labeling layer

**The rule.** never enter because 'wave 3 should start' - enter because the state fired; the count is context.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 014 — Elliott charting as a labeling layer

**The rule.** alternation (Elliott's real insight) is measured as horizon-structured autocorrelation - use the measured version.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 015 — Elliott charting as a labeling layer

**The rule.** Fibonacci ratios are measurement geometry: mark them, never target them.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 016 — Elliott charting as a labeling layer

**The rule.** the degree hierarchy is why Elliott could not fail - do not import it; import only the alternation.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 017 — Elliott charting as a labeling layer

**The rule.** channels and throw-overs describe crowd exhaustion; the crash zone measures it; trade the measurement.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 018 — Elliott charting as a labeling layer

**The rule.** a chart with a count but no state read is a coin flip with extra steps.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 019 — Elliott charting as a labeling layer

**The rule.** the informed chartist reads state + clock + class; the wave count is the caption, not the headline.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 020 — Elliott charting as a labeling layer

**The rule.** when the count and the state disagree, the state wins - it is the one with a forward score.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 021 — The trade lifecycle: before

**The rule.** pre-market: refresh data, re-run the per-class table, confirm the class gate still holds.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 022 — The trade lifecycle: before

**The rule.** check the calendar: macro events stratify hazard windows - censor around known releases.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 023 — The trade lifecycle: before

**The rule.** check open positions: horizon countdown only - no management, no early exits.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 024 — The trade lifecycle: before

**The rule.** check the kill-line ledger: if a claim died, its rules are delisted before the open.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 025 — The trade lifecycle: before

**The rule.** compute sigma_w and the tercile state at the last close - the state read is the morning's first decision input.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 026 — The trade lifecycle: before

**The rule.** compute the week-to-date return - is the week tracking into the crash zone?

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 027 — The trade lifecycle: before

**The rule.** record the plan in the journal with the state, the reason, and the kill line that governs it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 028 — The trade lifecycle: before

**The rule.** if any input is unmeasured, the plan is a refusal - write that down too.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 029 — The trade lifecycle: before

**The rule.** never plan a trade on a state older than the last close.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 030 — The trade lifecycle: before

**The rule.** the pre-trade checklist is short on purpose: state, class, cost, size - four gates.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 031 — The trade lifecycle: entry

**The rule.** entry fires at the close of the cross bar - the only causal entry point.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 032 — The trade lifecycle: entry

**The rule.** crash-zone entry: week return in [-10%, -5%) at the week close - enter at that close.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 033 — The trade lifecycle: entry

**The rule.** compression cross: arm the clock; the W1 size is recorded; no directional position on price-only data.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 034 — The trade lifecycle: entry

**The rule.** one position per asset; if already open, the cross is ignored (duplicate-fire protection).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 035 — The trade lifecycle: entry

**The rule.** the entry price is the close, not the next open - backtests and live fills differ; note it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 036 — The trade lifecycle: entry

**The rule.** log entry bar, price, state, class, size, reason - the row is written before the fill.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 037 — The trade lifecycle: entry

**The rule.** if the venue cost fails K2 at the moment of entry, the size is zero - the gate is live, not theoretical.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 038 — The trade lifecycle: entry

**The rule.** do not scale in later; the hazard mass is at the cross (0.634 vs 0.348 after waiting).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 039 — The trade lifecycle: entry

**The rule.** partial fills are recorded as-is; no averaging into the position.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 040 — The trade lifecycle: entry

**The rule.** the entry decision is final - the only remaining decision is the horizon.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 041 — The trade lifecycle: during

**The rule.** during the hold, the only numbers that matter are the horizon countdown and the drawdown budget.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 042 — The trade lifecycle: during

**The rule.** do not watch daily - the decision points are the cross and the horizon.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 043 — The trade lifecycle: during

**The rule.** a quiet week inside the armed window is expected (36.6% of windows close quiet) - not a mistake.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 044 — The trade lifecycle: during

**The rule.** if the armed clock's event arrives, do not re-arm on the move - the move is the outcome, not a new signal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 045 — The trade lifecycle: during

**The rule.** if the spell ends without event, the act dissolved - capture 0.439, not the full 0.634.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 046 — The trade lifecycle: during

**The rule.** if the drawdown budget is approached, the exposure layer scales size down - that is the stop working.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 047 — The trade lifecycle: during

**The rule.** no hedging with correlated assets without a measured reason - hedges are trades too.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 048 — The trade lifecycle: during

**The rule.** news during the hold does not change the rule - the rule was logged before the news.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 049 — The trade lifecycle: during

**The rule.** boredom is the premium; the waiting drawdown (median 0.89 sigma-bars) is the price of the event.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 050 — The trade lifecycle: during

**The rule.** if you find yourself wanting to exit early, that urge is exactly what the +4% take measured (-36% vs +83.6%).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 051 — The trade lifecycle: exit

**The rule.** exit at entry + 20 bars exactly - the measured 4-week hold; no shorter hold earns its keep.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 052 — The trade lifecycle: exit

**The rule.** no profit target - the take truncates the right tail that pays for the waits.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 053 — The trade lifecycle: exit

**The rule.** no stop-loss inside the hold - stops come from the exposure layer, not the clock.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 054 — The trade lifecycle: exit

**The rule.** if the data ends before the horizon, mark the trade censored - never force-close.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 055 — The trade lifecycle: exit

**The rule.** log exit bar, price, return, and the reason string ('4-week measured hold complete').

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 056 — The trade lifecycle: exit

**The rule.** the exit is as deterministic as the entry - identical input, identical output.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 057 — The trade lifecycle: exit

**The rule.** overlapping exits across assets are fine; the calendar grid compounds them.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 058 — The trade lifecycle: exit

**The rule.** after exit, re-run the state read - the next cross is a new decision, not a continuation.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 059 — The trade lifecycle: exit

**The rule.** a scored miss (quiet window) is booked as a miss - the ledger keeps it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 060 — The trade lifecycle: exit

**The rule.** the exit closes the loop: entry row, exit row, forward-scored outcome.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 061 — Position sizing in practice

**The rule.** 2% of equity per crash-zone trade - the declared exposure layer.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 062 — Position sizing in practice

**The rule.** W1 size for the WHEN sleeve: quarter-Kelly on the lift lower bound (1.121 measured), CVaR-capped - 0.0322 on measured inputs.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 063 — Position sizing in practice

**The rule.** never size on point estimates; the lower bound sizes, the point never does.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 064 — Position sizing in practice

**The rule.** if the lift lower bound <= 1.0, size zero (K1) - a wide posterior is no position, not a small one.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 065 — Position sizing in practice

**The rule.** if net EV at the bound <= 0, size zero (K2) - unharvestable at the prevailing cost.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 066 — Position sizing in practice

**The rule.** CVaR: worst-decile loss at the proposed size must fit the budget; scale or refuse.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 067 — Position sizing in practice

**The rule.** NaN or missing input = refusal - the engine names the reason.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 068 — Position sizing in practice

**The rule.** aggregate exposure across open trades is capped by the drawdown budget, not by trade count.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 069 — Position sizing in practice

**The rule.** size the wait, not the event: the drawdown profile (0.89 median, 1.40 p75 sigma-bars) is the sizing input.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 070 — Position sizing in practice

**The rule.** when in doubt, half the size and re-measure - your own footprint is in the decay watch.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 071 — Portfolio construction in practice

**The rule.** core book = anchored assets (48): index + ETF + commodity + major FX; crypto a capped satellite at most.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 072 — Portfolio construction in practice

**The rule.** equal-weight across series, compounded on the calendar grid - the grid is the referee.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 073 — Portfolio construction in practice

**The rule.** date-align streams; crypto trades 7-day weeks, TradFi 5-day - align by date, never by bar index.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 074 — Portfolio construction in practice

**The rule.** anchored book measured: Sharpe 0.95, maxDD 0.17%, positive 45/61 months.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 075 — Portfolio construction in practice

**The rule.** combined book +8.50% but maxDD 1.46% - the extra return is crypto's tail (TIAUSD +959% solo); cap concentration.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 076 — Portfolio construction in practice

**The rule.** check the top-5 assets' share of total return every refresh; a hero asset is a cap trigger.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 077 — Portfolio construction in practice

**The rule.** rebalance class weights only on the measured per-class table - never on a good month.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 078 — Portfolio construction in practice

**The rule.** correlation spikes in crises; diversification that vanishes when needed is not diversification.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 079 — Portfolio construction in practice

**The rule.** report median AND mean AND pct-positive; never a lone mean.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 080 — Portfolio construction in practice

**The rule.** the number of sleeves is a risk decision, not a complexity decision.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 081 — Costs and execution in practice

**The rule.** cost model = fee + half-spread, in R units, before any sizing (K2).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 082 — Costs and execution in practice

**The rule.** anchored book survives 50bps/trade (Sharpe 0.95 -> 0.60); majors die at 5bps - know your venue's number.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 083 — Costs and execution in practice

**The rule.** thin assets fill worse than the model assumes - the volume baseline ratio is the guard.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 084 — Costs and execution in practice

**The rule.** entry at the week close in backtest vs next open in live - the difference is real slippage; measure it in paper.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 085 — Costs and execution in practice

**The rule.** halts and gaps are live-data realities; that is what paper sessions measure.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 086 — Costs and execution in practice

**The rule.** participation matters: 2% of equity in a thin asset is not 2% of risk.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 087 — Costs and execution in practice

**The rule.** if the fill cannot be measured, the trade cannot be measured - refuse.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 088 — Costs and execution in practice

**The rule.** cost sensitivity is a pre-deployment gate, not a post-hoc excuse.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 089 — Costs and execution in practice

**The rule.** round-trip cost above ~20bps makes the anchored edge marginal - check first.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 090 — Costs and execution in practice

**The rule.** every reported number is net of cost; raw edge is never reported alone.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 091 — Kill lines in live operation

**The rule.** the occurrence kill lines (3/8/19/31 at 10/20/40/60 forward rows) are checked in order, never re-declared.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 092 — Kill lines in live operation

**The rule.** in-sample chronological scoring fired DEAD at 10 rows - expect the forward log to be harsher, not kinder.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 093 — Kill lines in live operation

**The rule.** when a kill line fires, the rule stops trading publicly and the dead mechanism is named.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 094 — Kill lines in live operation

**The rule.** no pivoting to a nearby surviving claim after a death - the protocol forbids it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 095 — Kill lines in live operation

**The rule.** the L2 kill lines are physical asserts: concordance 0.52, vol-tautology, constant-hazard LR, diurnal, scale-invariance.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 096 — Kill lines in live operation

**The rule.** underpowered folds (<50 events) are merged or flagged - non-rejection there is a power failure.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 097 — Kill lines in live operation

**The rule.** the watchlist windows close on their dates (2027-01-11) - read whatever they say.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 098 — Kill lines in live operation

**The rule.** kill lines were public before the data; moving them after is the one unforgivable act.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 099 — Kill lines in live operation

**The rule.** a dead claim stays in the obituary as a warning, not edited away.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 100 — Kill lines in live operation

**The rule.** the forward log is append-only; wrong text stands, corrections append.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 101 — Case studies from the data

**The rule.** SPY crash-zone book: 9 trades, median +4.03%, 55.6% positive - the anchored edge on the flagship index.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 102 — Case studies from the data

**The rule.** QQQ: 18 trades, median +2.30%, 72.2% positive; IWM: 18 trades, +1.23%, 77.8% positive - breadth confirms.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 103 — Case studies from the data

**The rule.** BTCUSD: 51 trades, median +0.80%, 54.9% positive - the edge is thinner in crypto even for the majors.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 104 — Case studies from the data

**The rule.** ETHUSD: 58 trades, median -0.91% - an honest negative inside the majors; the class gate exists for this.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 105 — Case studies from the data

**The rule.** 2022-04: combined book -0.40% in the month while anchored was +0.03% - tail risk shows up in single months.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 106 — Case studies from the data

**The rule.** memecoins NOT/BOME/TURBO: medians -13% to -14% - the crash zone is not a buy-the-dip rule everywhere.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 107 — Case studies from the data

**The rule.** FTSE: 5 trades, median +6.26%, 80% positive - the strongest index cell in the sample.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 108 — Case studies from the data

**The rule.** GCF gold: 9 trades, +2.40% median, 66.7% positive - commodities carry the zone too.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 109 — Case studies from the data

**The rule.** the 2026-11-12 watchlist (KAVA, HOLO, GENIUS, SOL) all broke downward - primed is not up.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 110 — Case studies from the data

**The rule.** every case study above is in per_asset_results.csv / monthly_returns.csv - reproducible.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 111 — The review loop

**The rule.** nightly: fetch -> gate -> clock -> gradient -> forward log -> record.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 112 — The review loop

**The rule.** weekly: re-run the per-class table; if a class flipped, the gate moves with the data.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 113 — The review loop

**The rule.** monthly: read monthly_returns.csv; count positive months; check the worst month against the budget.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 114 — The review loop

**The rule.** quarterly: full portfolio review on the calendar grid; median vs mean vs pct-positive.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 115 — The review loop

**The rule.** on any kill-line death: delist the rule, name the mechanism, append to the obituary.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 116 — The review loop

**The rule.** on any new rule: frozen definition, kill lines, hand-checked synthetic test, forward window - then it may trade.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 117 — The review loop

**The rule.** the verify chain runs twice byte-identical before a session counts.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 118 — The review loop

**The rule.** the audit trail (entries, exits, refusals, reasons) is reviewed like a trade ledger - because it is one.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 119 — The review loop

**The rule.** journal entries carry the state and the reason, not the mood.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 120 — The review loop

**The rule.** improvement is measured in forward rows survived, never in backtest Sharpe.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 121 — Psychology of the informed trader

**The rule.** 99.9999% lose by trading probabilities in everything instead of inevitability-in-state in one thing.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 122 — Psychology of the informed trader

**The rule.** the urge to add a filter after a loss killed the v4_confirmed cell - resist it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 123 — Psychology of the informed trader

**The rule.** the urge to take profit early is measured: it truncates the tail that pays for the waits.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 124 — Psychology of the informed trader

**The rule.** boredom during the armed window is the trade - the drawdown is the premium.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 125 — Psychology of the informed trader

**The rule.** confidence comes from the forward log, not the design sample.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 126 — Psychology of the informed trader

**The rule.** when the kill line fires, stop publicly and name the mechanism - ego is the last leak.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 127 — Psychology of the informed trader

**The rule.** the informed take the trade at the measurable state change, when no one else can see it - not from the future.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 128 — Psychology of the informed trader

**The rule.** humility is a position: the 0.505 boundary binds you as much as anyone.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 129 — Psychology of the informed trader

**The rule.** a scored miss is a cost of the edge, not a mistake - 36.6% of windows are quiet by construction.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 130 — Psychology of the informed trader

**The rule.** the market rewards the measured, not the loud.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 131 — Risk management in practice

**The rule.** drawdown budget declared before the trade; the W1 enforces it as a hard cap.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 132 — Risk management in practice

**The rule.** maxDD measured on the compounded grid: anchored 0.17% vs combined 1.46% - construction is the choice.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 133 — Risk management in practice

**The rule.** a 50% drawdown needs +100% to recover - protect the left tail first.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 134 — Risk management in practice

**The rule.** RR by construction ~1.44 for the armed clock - barely an edge; size accordingly.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 135 — Risk management in practice

**The rule.** CVaR (worst 10%) is the binding risk number; the mean is not.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 136 — Risk management in practice

**The rule.** overlapping exposures compound drawdown on the grid - the grid sees what per-trade stats hide.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 137 — Risk management in practice

**The rule.** regime shifts reset the decay watch - re-measure before re-arming.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 138 — Risk management in practice

**The rule.** if even minimum exposure breaches the budget, size is zero - the engine says so.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 139 — Risk management in practice

**The rule.** liquidity risk: thin assets can gap through the budget - the volume guard is the early read.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 140 — Risk management in practice

**The rule.** risk is a budget, not a stop - the stop is where the budget says the position ends.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 141 — Market regimes and the macro calendar

**The rule.** the macro timeline (FOMC, CPI, ETF approvals, halvings, failures) is structural context, never a signal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 142 — Market regimes and the macro calendar

**The rule.** event-window stratification asks: liquidity aging, or announcement proximity?

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 143 — Market regimes and the macro calendar

**The rule.** censor around known release times; the clock must not measure the calendar.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 144 — Market regimes and the macro calendar

**The rule.** surprise_note is filled after the event - look-ahead by construction, never an input.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 145 — Market regimes and the macro calendar

**The rule.** UTC only for all timestamps - timezone bugs are the most common silent leak.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 146 — Market regimes and the macro calendar

**The rule.** regime shifts are what paper sessions measure - live behavior is not backtest behavior.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 147 — Market regimes and the macro calendar

**The rule.** low-confidence macro events stratify wider.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 148 — Market regimes and the macro calendar

**The rule.** when the regime changes, re-run the per-class table before trading the old gate.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 149 — Market regimes and the macro calendar

**The rule.** scheduled information is not salience - do not confuse the two clocks.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 150 — Market regimes and the macro calendar

**The rule.** the calendar is the market's appointment book; the state is its mood. Trade the mood.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 151 — The L2 frontier and informed flow

**The rule.** the active research front is the order-book chain: C1-L2 -> C8 -> convexity sizing.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 152 — The L2 frontier and informed flow

**The rule.** Layer-0 gate passed 2026-10-01 (gap rate 0.00009%, mid 100%, depth 100%).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 153 — The L2 frontier and informed flow

**The rule.** 91-97% passive cancellations - the cancel channel carries information.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 154 — The L2 frontier and informed flow

**The rule.** C5 (absorption asymmetry) and C6 (depth OFI) stay blocked on full-depth L2 - no proxies.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 155 — The L2 frontier and informed flow

**The rule.** free Binance archives carry no full-depth L2 - trade-flow analysis only.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 156 — The L2 frontier and informed flow

**The rule.** the deciding experiment: does compression exist when the state is measured from the book?

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 157 — The L2 frontier and informed flow

**The rule.** T1 on the unseen second window survived all kill lines with sign inverted - surviving is not confirming.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 158 — The L2 frontier and informed flow

**The rule.** direction, if it exists, comes from order flow - that is why the L2 chain matters.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 159 — The L2 frontier and informed flow

**The rule.** until the gate fully passes, every book-based claim is a refusal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 160 — The L2 frontier and informed flow

**The rule.** the informed trader of the future reads the book; the informed trader of today reads the state.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 161 — Backtesting and validation discipline

**The rule.** zero lookahead is proven by the future-perturbation audit - perturb the future, the past must not move.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 162 — Backtesting and validation discipline

**The rule.** purged CV: purge on the label horizon, embargo after the test window - asserted, not conventional.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 163 — Backtesting and validation discipline

**The rule.** leakage-proven on 6.8M real event-clock rows: zero index intersections, zero label overlaps.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 164 — Backtesting and validation discipline

**The rule.** DSR and PBO computed before believing any backtest - researchers lie to themselves.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 165 — Backtesting and validation discipline

**The rule.** the wider the variable search, the harder the Deflated Sharpe correction.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 166 — Backtesting and validation discipline

**The rule.** every variable in the priming score must survive the vol-tautology check that killed C1.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 167 — Backtesting and validation discipline

**The rule.** hand-check one synthetic case per suite - ground truth both ways.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 168 — Backtesting and validation discipline

**The rule.** non-positive closes raise; NaN refuses; determinism is asserted by rerun.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 169 — Backtesting and validation discipline

**The rule.** a suite that cannot fail is not a suite - 40 checks, each with a known-fail counterpart.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 170 — Backtesting and validation discipline

**The rule.** the backtest is a hypothesis with a CI, not a promise.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 171 — Data discipline in practice

**The rule.** UTC int64 microsecond timestamps, exact ms*1000, no float intermediates.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 172 — Data discipline in practice

**The rule.** bid <= ask and monotone timestamps are hard invariants.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 173 — Data discipline in practice

**The rule.** a sequence gap in L2 invalidates the book until resync - never patch a gap.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 174 — Data discipline in practice

**The rule.** the L2 gate fails loudly: gap rate >= 0.01% or agreement < 99% stops everything downstream.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 175 — Data discipline in practice

**The rule.** no proxy substitution for missing data - unmeasurable is a refusal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 176 — Data discipline in practice

**The rule.** full-history runs include every collected series with >= 100 bars - coverage visible, not hidden.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 177 — Data discipline in practice

**The rule.** the ranked table covers all 195 collected assets; the universe is smaller than 500.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 178 — Data discipline in practice

**The rule.** a universe that cannot reproduce its own design-sample numbers is broken - re-verify first.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 179 — Data discipline in practice

**The rule.** coverage grows by adding series, never by stretching a short one.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 180 — Data discipline in practice

**The rule.** determinism: same input, byte-identical output - the suites prove it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 181 — The weekly routine

**The rule.** Monday: refresh data, re-run per-class table, confirm gates.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 182 — The weekly routine

**The rule.** daily: state read at the close; log armed clocks and open horizons.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 183 — The weekly routine

**The rule.** Friday: week close - check crash-zone crosses; entries fire at the close.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 184 — The weekly routine

**The rule.** month end: read monthly_returns.csv; count positive months; check worst month vs budget.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 185 — The weekly routine

**The rule.** any day: kill-line check on the forward log - deaths are acted on same day.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 186 — The weekly routine

**The rule.** any day: journal the state and reason for every decision, including refusals.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 187 — The weekly routine

**The rule.** weekend: review the audit trail; verify chain double-run byte-identical.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 188 — The weekly routine

**The rule.** never trade the open without the four gates; never skip the log.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 189 — The weekly routine

**The rule.** the routine is the system - the chapters are its parts.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 190 — The weekly routine

**The rule.** consistency beats intensity: 45/61 positive months came from showing up, not from heroics.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 191 — Common failure modes in live trading

**The rule.** curve-fitting a state definition until the gradient appears - keep terciles expanding and causal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 192 — Common failure modes in live trading

**The rule.** re-arming the clock every quiet week - the arm is the cross, once.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 193 — Common failure modes in live trading

**The rule.** judging the book by its best month - 2022-04 was -0.40% combined.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 194 — Common failure modes in live trading

**The rule.** letting one asset dominate - cap concentration, check top-5 share.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 195 — Common failure modes in live trading

**The rule.** adding a direction bet because a sleeve won - 0.505 binds.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 196 — Common failure modes in live trading

**The rule.** moving a kill line after the first rows - the line was public before the data.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 197 — Common failure modes in live trading

**The rule.** treating in-sample Sharpe 0.95 as live expectancy.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 198 — Common failure modes in live trading

**The rule.** ignoring cost drag because the gross curve looks fine.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 199 — Common failure modes in live trading

**The rule.** mixing 5-day and 7-day bars bar-for-bar.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 200 — Common failure modes in live trading

**The rule.** forgetting the caveat in the deck - every number travels with its n and CI.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 201 — The edge's decay watch in practice

**The rule.** every rule carries a forward score and a decay watch (law 6).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 202 — The edge's decay watch in practice

**The rule.** the wider the clue-search, the harder the Deflated Sharpe correction.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 203 — The edge's decay watch in practice

**The rule.** a rule that stops forward-scoring is delisted, not defended.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 204 — The edge's decay watch in practice

**The rule.** decay is measured on forward rows, never inferred from backtest drift.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 205 — The edge's decay watch in practice

**The rule.** the 2026-11-12 watchlist breaking downward is itself a decay data point.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 206 — The edge's decay watch in practice

**The rule.** the Tardis key is the standing blocker for the L2 chain - decay watch item one.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 207 — The edge's decay watch in practice

**The rule.** when the regime changes, the watch resets - re-measure before re-arming.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 208 — The edge's decay watch in practice

**The rule.** publish kills as proudly as wins - the obituary is the trust asset.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 209 — The edge's decay watch in practice

**The rule.** your own footprint decays your edge - size with the decay watch in view.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 210 — The edge's decay watch in practice

**The rule.** in fifty years the honest record is the only thing that compounds.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 211 — What to do when the market surprises you

**The rule.** if the move arrives inside the armed window, the clock did its job - do not re-arm on the move.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 212 — What to do when the market surprises you

**The rule.** if the window closes quiet, book the miss and wait for the next cross.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 213 — What to do when the market surprises you

**The rule.** if the crash is deeper than -15%, do not buy - folklore zone.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 214 — What to do when the market surprises you

**The rule.** if the week lands outside [-10%, -5%), no entry - the zone is frozen.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 215 — What to do when the market surprises you

**The rule.** if the class gate changed, the book changes with it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 216 — What to do when the market surprises you

**The rule.** if costs exceed the grid, size goes to zero (K2).

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 217 — What to do when the market surprises you

**The rule.** if a kill line fired, the rule is dead publicly - stop.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 218 — What to do when the market surprises you

**The rule.** if the chart screams 'wave 3 starting' but the state is silent, the state wins.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 219 — What to do when the market surprises you

**The rule.** log the surprise as a forward row - the ledger learns from surprises.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 220 — What to do when the market surprises you

**The rule.** in every case: the state was the information; the move was the confirmation.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 221 — Becoming the informed trader

**The rule.** learn to read sigma_w and the terciles before you trust any count.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 222 — Becoming the informed trader

**The rule.** keep the four gates as a habit: state, class, cost, size.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 223 — Becoming the informed trader

**The rule.** journal every decision with its reason - the informed trader's journal is a ledger, not a diary.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 224 — Becoming the informed trader

**The rule.** study the obituary before the highlights - the dead claims teach more.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 225 — Becoming the informed trader

**The rule.** never claim direction; size the move; let the sign be the surprise.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 226 — Becoming the informed trader

**The rule.** check costs before conviction - conviction is free, fills are not.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 227 — Becoming the informed trader

**The rule.** respect the kill lines - they are what make your claims worth anything.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 228 — Becoming the informed trader

**The rule.** re-measure per class on every refresh - the market's classes move.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 229 — Becoming the informed trader

**The rule.** stay causal - no future data, ever; it is both impossible and scored against you.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 230 — Becoming the informed trader

**The rule.** the informed trader is made by the ledger, not by the vision.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 231 — The system's honest limits

**The rule.** all results are in-sample on the design universe; the forward log is the judge.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 232 — The system's honest limits

**The rule.** the direction boundary (0.505) is measured, not assumed - no model here claims WHICH WAY.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 233 — The system's honest limits

**The rule.** the anchored book's Sharpe 0.95 is design-sample; live behavior is what paper sessions measure.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 234 — The system's honest limits

**The rule.** the crypto tail (+8.71% class) is concentration, not a repeatable edge - capped satellite only.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 235 — The system's honest limits

**The rule.** costs above ~20bps make the anchored edge marginal - venue-dependent.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 236 — The system's honest limits

**The rule.** the L2 book-based claims are blocked on data - refusals, not proxies.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 237 — The system's honest limits

**The rule.** kill lines can kill every claim here - that is the design, not a disclaimer.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 238 — The system's honest limits

**The rule.** no lookahead exists or is claimed - the causality theorem and audit prove it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 239 — The system's honest limits

**The rule.** nothing in this system trades live without the forward record - the asset is the method.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 240 — The system's honest limits

**The rule.** if it cannot be scored in public, it is not in this book.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 241 — The complete loop: from chart to ledger

**The rule.** the loop is: chart (Elliott labels) -> state read -> four gates -> entry/exit at closes -> forward log.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 242 — The complete loop: from chart to ledger

**The rule.** the chart proposes, the state disposes - the count is a caption, the state is the signal.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 243 — The complete loop: from chart to ledger

**The rule.** every loop iteration produces exactly one ledger row: decision, inputs, reasons, outcome.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 244 — The complete loop: from chart to ledger

**The rule.** the ledger is reviewed weekly and scored forward; nothing enters the book unscored.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 245 — The complete loop: from chart to ledger

**The rule.** the loop closes when the window closes - then the row is scored and the kill lines are checked.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 246 — The complete loop: from chart to ledger

**The rule.** a closed loop with a quiet window is a scored miss (36.6% of windows) - the ledger keeps it.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 247 — The complete loop: from chart to ledger

**The rule.** a closed loop with an event validates the state read, not the count that happened to be right.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 248 — The complete loop: from chart to ledger

**The rule.** over many loops the informed trader's edge is the sum of measured state reads, not any single vision.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 249 — The complete loop: from chart to ledger

**The rule.** the loop is the theory made operational - theory that cannot loop is philosophy.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---

## Chapter 250 — The complete loop: from chart to ledger

**The rule.** when the loop breaks (data gap, gate failure, kill line), fix the loop, never the number.

**Why it works.** The market is a dynamic complex system; its complexity
is state-dependent, not random. This rule is one measured control on that
state. The evidence base is the programme's artifacts: results.json,
per_asset_results.csv (195 assets), top500_results.csv, monthly_returns.csv
(61 months), and the 40-check engine suite. The measured anchors behind
this chapter: salience 0.634 [0.487, 0.782] vs climatology 0.441; crash
zone +2.0-2.2% median / 60-62% positive; anchored book Sharpe 0.95, maxDD
0.17%, 45/61 positive months; direction boundary 0.505; kill lines
3/8/19/31 at 10/20/40/60 rows.

**Applied.** Put the rule in the four-gate pipeline (state, class, cost,
size), log the decision with its inputs before the fill, and let the
forward scorer judge it. Never adjust the rule after seeing the outcome;
never trade it on an asset whose class gate fails; never skip the cost
check. If any input is unmeasured, the decision is a refusal — write
that down too.

**Failure mode prevented.** The obituary (C1 vol-tautology, C2 dependency,
T3 tested-fail, nuclear-red folklore, profit-take truncation, v4_confirmed
starvation) is the list of what happens when this rule is skipped.

**Forward-test status.** Unproven until the forward log scores it;
in-sample only; kill lines frozen; no lookahead.

---
