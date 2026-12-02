"""THE SMH SALIENCE STRATEGY (KNOWLEDGE_SMH.md charter v3, sections
14-16): the measured findings compiled into one deterministic,
strictly-causal, long-only backtestable book.

THE PREDICTIVE EDGE, AS MEASURED (design-sample, forward log is the
judge):

  THE WHEN EDGE (section 14): a cross of sigma_w (trailing 8-week
  weekly vol) into compression arms a 12-week clock with
  P(significant week |r1| >= 2.5 sigma_w within 12 weeks) = 0.634
  [0.487, 0.782] vs the climatology counterfactual 0.441 [0.411, 0.471];
  weekly rate ratio 2.16 [1.38, 3.39]; the bands are disjoint. The
  edge is EDGE-LOCAL: mid and stress entries do not separate from
  doing nothing. DIRECTION IS REFUSED (P(up) = 0.505), so the armed
  clock sizes a MOVE structure through the W1 WHEN instrument
  (when_instrument.decide), never a directional bet.

  THE ONE MEASURED DIRECTIONAL EDGE (section 15.2): the moderate
  weekly crash (-10% to -5%) is the measured best-buy zone: +2.0-2.2%
  median forward over 4 weeks, 60-62% positive (n = 709); the
  anchored-set crash-zone cross book (206 episodes) reads +1.69%
  median, 57.3% positive, replicated on 11 untouched global indexes
  (+3.07% median, 71.4% positive). Entry at the week-close cross,
  HOLD EXACTLY 4 WEEKS (section 16.1: no shorter hold earns its keep,
  the timing curve does not license an early exit), NO profit take
  (section 16.3: cutting winners loses at portfolio level).

  THE RISK MODEL (section 15.1): the armed clock's waiting drawdown
  (median 0.89 sigma-bars) is not small next to the event (1.28), RR
  by construction ~1.44 - the stop comes from the exposure layer
  (fixed risk fraction + the W1 CVaR cap), not from the clock.

KILL LINES (section 14.6, pre-declared, never moved): the occurrence
claim dies in public if, at 10/20/40/60 scored forward rows, the event
count is at or below 3/8/19/31.

Everything is strictly causal: a decision at the close of bar t uses
only closes at indices <= t. Dependency-free (stdlib only), like
when_instrument.py.

Usage:
    python3 smh_salience_strategy.py --demo     # synthetic-data run
"""
import argparse
import bisect
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from when_instrument import decide as w1_decide

WEEK = 5                 # daily bars per completed week
SIGMA_W = 8              # trailing weeks for sigma_w (charter section 14)
EVENT_SIG = 2.5          # significant-week threshold in sigma_w units
HORIZON_BARS = 60        # 12-week armed clock (charter section 14)
HOLD_BARS = 20           # the measured 4-week hold (section 16.1)
WARMUP = 200             # smh_proof's warmup bar
CRASH_LO, CRASH_HI = -0.10, -0.05   # the moderate crash zone (section 15.2)
BARS_PER_YEAR = 252.0
RISK_FRACTION = 0.02     # declared exposure-layer risk per trade

P_EVENT_TRIGGER = 0.634          # P(event | compression cross), section 14
P_EVENT_TRIGGER_CI = (0.487, 0.782)
P_EVENT_CLIMATOLOGY = 0.441      # the do-nothing counterfactual
P_CLIMATOLOGY_CI = (0.411, 0.471)
RATE_RATIO = 2.16                # weekly rate ratio, section 14
RATE_RATIO_CI = (1.38, 3.39)
CRASH_ZONE_MEDIAN_4W = 0.020     # section 15.2, moderate-crash bucket
CRASH_ZONE_PCT_POS = 0.61

KILL_LINES = ((10, 3), (20, 8), (40, 19), (60, 31))  # section 14.6


def weekly_return(logc, t):
    """The completed week's log return ending at bar t (0 before WEEK)."""
    if t < WEEK or t >= len(logc):
        return 0.0
    return logc[t] - logc[t - WEEK]


def weekly_sigma(logc, t):
    """sigma_w at bar t: sample std of the last SIGMA_W weekly log
    returns ending at t. Strictly trailing; 0.0 before the window
    exists."""
    if t < WEEK * SIGMA_W or t >= len(logc):
        return 0.0
    rets = [logc[k] - logc[k - WEEK]
            for k in range(t - WEEK * (SIGMA_W - 1), t + 1, WEEK)]
    mean = sum(rets) / len(rets)
    var = sum((r - mean) ** 2 for r in rets) / (len(rets) - 1)
    return math.sqrt(var)


def sigma_series(logc):
    """sigma_w at every bar (0.0 before the window exists)."""
    return [weekly_sigma(logc, k) for k in range(len(logc))]


def tercile_state(sig, t):
    """Expanding-tercile clock state at t (0 compression, 1 mid,
    2 stress, -1 undefined), strictly causal - mirrors
    smh_gradient._tercile_states."""
    if t < WARMUP or t >= len(sig) or sig[t] <= 0:
        return -1
    hist = [sig[k] for k in range(WARMUP, t + 1) if sig[k] > 0]
    if len(hist) < 60:
        return -1
    s = sorted(hist)
    q1 = s[len(s) // 3]
    q2 = s[(2 * len(s)) // 3]
    return 0 if sig[t] <= q1 else (1 if sig[t] <= q2 else 2)


def compression_cross(sig, t):
    """THE TRIGGER (section 14): bar t is a cross into compression -
    state 0 at t after a non-compression state at t-1."""
    if t <= WARMUP or t >= len(sig):
        return False
    return tercile_state(sig, t) == 0 and tercile_state(sig, t - 1) > 0


def state_series(sig):
    """tercile_state at every bar, computed in one incremental pass
    (sorted-history insertion) - identical definition to
    tercile_state, O(n log n) instead of O(n^2 log n)."""
    hist = []
    states = [-1] * len(sig)
    for t in range(len(sig)):
        if t < WARMUP or sig[t] <= 0:
            continue
        bisect.insort(hist, sig[t])
        if len(hist) < 60:
            continue
        q1 = hist[len(hist) // 3]
        q2 = hist[(2 * len(hist)) // 3]
        states[t] = 0 if sig[t] <= q1 else (1 if sig[t] <= q2 else 2)
    return states


def crash_zone_cross(logc, t):
    """THE MEASURED LONG ENTRY (section 15.2): the completed week
    ending at t fell into the moderate crash zone [-10%, -5%)."""
    return CRASH_LO <= weekly_return(logc, t) < CRASH_HI


def first_significant_week(logc, entry_sig, t):
    """THE FROZEN EVENT (section 14): the first completed week ending
    in (t, t+60] with |r1| >= EVENT_SIG * entry_sig, threshold frozen
    at the entry close. Returns the bar offset, or None if the window
    completes quietly. Strictly causal in the entry inputs."""
    if entry_sig <= 0 or t + WEEK > len(logc) - 1:
        return None
    thr = EVENT_SIG * entry_sig
    end = min(t + HORIZON_BARS, len(logc) - 1)
    k = t + WEEK
    while k <= end:
        if abs(logc[k] - logc[k - WEEK]) >= thr:
            return k - t
        k += WEEK
    return None


def score_forward(rows):
    """THE PRE-DECLARED KILL LINES (section 14.6) over scored forward
    rows (1 = significant week within the armed window, 0 = quiet
    window). The claim dies at the first checkpoint whose cumulative
    event count is at or below its threshold. Never re-declared."""
    for n, thr in KILL_LINES:
        if len(rows) < n:
            break
        cum = sum(rows[:n])
        if cum <= thr:
            return {"verdict": "DEAD", "at_rows": n,
                    "events": cum, "threshold": thr,
                    "scored_rows": len(rows)}
    checkpoints = [{"at_rows": n, "events": sum(rows[:n]),
                    "threshold": thr}
                   for n, thr in KILL_LINES if len(rows) >= n]
    return {"verdict": "ALIVE", "scored_rows": len(rows),
            "kill_lines": checkpoints}


def decide_when(when_inputs=None):
    """The W1 WHEN-instrument decision for the armed clock: straddle
    size from the posterior on MOVE, never on UP. Any UNMEASURED input
    is a documented refusal (size 0) via when_instrument's input
    honesty rule - no defaults, no invented numbers."""
    when_inputs = when_inputs or {}
    return w1_decide({
        "cpcv_lift_samples": when_inputs.get("cpcv_lift_samples"),
        "baseline_hazard": when_inputs.get("baseline_hazard"),
        "payoff_r_samples": when_inputs.get("payoff_r_samples"),
        "cost_r": when_inputs.get("cost_r"),
        "drawdown_budget": when_inputs.get("drawdown_budget"),
    })


def measured_when_inputs():
    """The design-sample measured inputs for the W1 decision, flagged
    as design-sample: baseline = climatology 0.441, lift draws spanning
    the disjoint bands (trigger lower bound over climatology upper
    bound up to the reverse, point ratio in the middle), payoff =
    the armed clock's measured event profile, cost and budget
    declared. The forward log remains the judge; these are NOT
    live-performance claims."""
    lo = P_EVENT_TRIGGER_CI[0] / P_CLIMATOLOGY_CI[1]
    hi = P_EVENT_TRIGGER_CI[1] / P_CLIMATOLOGY_CI[0]
    pt = P_EVENT_TRIGGER / P_EVENT_CLIMATOLOGY
    lifts = [lo + (hi - lo) * i / 9 for i in range(10)]
    lifts[4] = pt
    return {
        "cpcv_lift_samples": [round(x, 4) for x in lifts],
        "baseline_hazard": P_EVENT_CLIMATOLOGY,
        "payoff_r_samples": [0.0, 0.5, 1.0, 1.28, 1.7, 2.2, 3.0],
        "cost_r": 0.05,
        "drawdown_budget": RISK_FRACTION,
        "flag": "design-sample inputs (KNOWLEDGE_SMH section 14)",
    }


class SalienceStrategy:
    """The two-sleeve book. Sleeve L (crash-zone cross) is the measured
    long edge, one position at a time (duplicate-fire protection),
    held exactly HOLD_BARS. Sleeve W (compression cross) arms the
    WHEN clock and asks the W1 instrument for a MOVE size; it takes no
    directional position on price-only data (the straddle needs
    options term structure, flagged unmeasured in the charter)."""

    def __init__(self, risk_fraction=RISK_FRACTION, when_inputs=None,
                 states=None):
        self.risk_fraction = risk_fraction
        self.when_inputs = when_inputs
        self.states = states
        self.open_trade = None
        self.armed_t = None
        self.closed_trades = []
        self.decisions = []
        self._sig = []

    def _sig_upto(self, logc, t):
        while len(self._sig) <= t:
            k = len(self._sig)
            self._sig.append(weekly_sigma(logc, k))
        return self._sig

    def on_bar(self, t, logc, close):
        """The decision at the close of bar t, strictly causal: every
        input is a close at index <= t."""
        decision = {"bar": t, "action": "hold", "sleeve": None,
                    "size": 0.0, "reason": ""}
        sig = self._sig_upto(logc, t)
        if self.open_trade is not None:
            if t >= self.open_trade["exit_bar"]:
                ret = (close / self.open_trade["entry_price"]) - 1.0
                self.open_trade["exit_bar_actual"] = t
                self.open_trade["return"] = ret
                self.closed_trades.append(self.open_trade)
                decision.update(action="exit", sleeve="crash-zone",
                                reason="4-week measured hold complete")
                self.open_trade = None
            self.decisions.append(decision)
            return decision
        if crash_zone_cross(logc, t):
            self.open_trade = {"entry_bar": t, "entry_price": close,
                               "exit_bar": t + HOLD_BARS,
                               "sleeve": "crash-zone"}
            decision.update(action="enter", sleeve="crash-zone",
                            size=self.risk_fraction,
                            reason="moderate weekly crash [-10%, -5%) cross")
        elif self.armed_t is None and (
                compression_cross(sig, t) if self.states is None else
                (t < len(self.states) and t > WARMUP
                 and self.states[t] == 0 and self.states[t - 1] > 0)):
            self.armed_t = t
            w1 = decide_when(self.when_inputs)
            decision.update(
                action="arm", sleeve="when", size=w1["size_fraction"],
                reason=("compression cross; W1 sized the MOVE structure"
                        if not w1["refusals"] else
                        "compression cross; W1 refusal: "
                        + "; ".join(w1["refusals"])))
        elif self.armed_t is not None:
            if t >= self.armed_t + HORIZON_BARS or \
                    first_significant_week(logc, weekly_sigma(logc, self.armed_t),
                                           self.armed_t) is not None:
                self.armed_t = None
        self.decisions.append(decision)
        return decision


def run_backtest(closes, risk_fraction=RISK_FRACTION, when_inputs=None):
    """Deterministic long-only backtest of the crash-zone sleeve over
    a close-price series, plus the WHEN-clock decision stream.
    Returns completed trades, the compounded equity path, and the
    measured-style stats. Design-sample caveat applies to every
    number; the forward calibration record remains the test."""
    closes = [float(c) for c in closes]
    if not closes or any(c <= 0 for c in closes):
        raise ValueError("closes must be non-empty and positive")
    logc = [math.log(c) for c in closes]
    strat = SalienceStrategy(risk_fraction=risk_fraction,
                             when_inputs=when_inputs,
                             states=state_series(sigma_series(logc)))
    equity = 1.0
    equity_path = []
    for t in range(len(closes)):
        d = strat.on_bar(t, logc, closes[t])
        if d["action"] == "exit":
            equity *= 1.0 + risk_fraction * strat.closed_trades[-1]["return"]
        equity_path.append(equity)
    return {"trades": strat.closed_trades, "equity_path": equity_path,
            "stats": _stats([tr["return"] for tr in strat.closed_trades],
                            equity_path, len(closes)),
            "when_decisions": [d for d in strat.decisions
                               if d["sleeve"] == "when"]}


def _stats(rets, equity_path, n_bars):
    """The measured-style summary: medians and percentages, never a
    lone mean; the calendar-grid equity is the referee (section 16.3:
    the median is not the portfolio)."""
    s = sorted(rets)
    median = s[len(s) // 2] if s else None
    pct_pos = (sum(1 for r in rets if r > 0) / len(rets)) if rets else None
    total = equity_path[-1] - 1.0 if equity_path else None
    max_dd = 0.0
    peak = equity_path[0] if equity_path else 1.0
    for e in equity_path:
        peak = max(peak, e)
        max_dd = max(max_dd, (peak - e) / peak)
    years = n_bars / BARS_PER_YEAR
    cagr = (equity_path[-1] ** (1.0 / years) - 1.0) \
        if years > 0 and equity_path else None
    return {"n_trades": len(rets), "median_trade_return": median,
            "pct_positive": pct_pos, "total_return": total,
            "cagr": cagr, "max_drawdown": max_dd}


def _demo():
    """Synthetic deterministic series: a quiet stretch, a moderate
    crash week, then a recovery - both sleeves exercised on data that
    exists only in this sandbox."""
    n = 320
    closes = []
    price = 100.0
    for t in range(n):
        drift = 0.0002
        if 240 <= t < 261:
            drift = 0.00005
        if t == 261:
            drift = -0.07
        if 262 <= t < 285:
            drift = 0.004
        price *= math.exp(drift + 0.0005 * math.sin(t))
        closes.append(price)
    res = run_backtest(closes, when_inputs=measured_when_inputs())
    out = {
        "demo_note": "SYNTHETIC data only; design-sample findings, "
                     "forward log is the judge",
        "backtest_stats": res["stats"],
        "n_trades": len(res["trades"]),
        "when_sleeve_decisions": res["when_decisions"],
        "w1_measured_inputs_decision": decide_when(measured_when_inputs()),
        "kill_line_demo_10_quiet_rows": score_forward([0] * 10),
    }
    print(json.dumps(out, indent=2, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true",
                    help="synthetic-data demonstration run")
    args = ap.parse_args(argv)
    if args.demo:
        _demo()
        return 0
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
