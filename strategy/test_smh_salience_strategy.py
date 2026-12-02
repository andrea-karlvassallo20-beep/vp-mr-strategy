"""SMH salience strategy suite: the two sleeves measured against
KNOWN ground truth both ways - the crash-zone cross fires exactly on a
hand-built moderate crash week and stays silent on shallow and nuclear
weeks; the compression cross fires on a hand-built vol collapse; the
frozen event uses the entry-frozen threshold; the backtest enters at
the cross and exits exactly HOLD_BARS later; a future-perturbation
audit proves zero lookahead; the kill lines die at the pre-declared
checkpoints; the W1 sizing refuses UNKNOWN inputs. Harness file,
pytest-compatible."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from smh_salience_strategy import (CRASH_HI, CRASH_LO, HOLD_BARS,
                                   KILL_LINES, RISK_FRACTION, WEEK, WARMUP,
                                   SalienceStrategy, compression_cross,
                                   crash_zone_cross, decide_when,
                                   first_significant_week, measured_when_inputs,
                                   run_backtest, score_forward, sigma_series,
                                   state_series, tercile_state,
                                   weekly_return, weekly_sigma)

PASS = FAIL = 0


def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  PASS  {name}")
    else:
        FAIL += 1
        print(f"  FAIL  {name}")


def make_logc(weekly_moves, drift=0.0):
    """Hand-built log-close series: each entry of weekly_moves is one
    completed 5-bar week's log return, bars inside the week flat."""
    logc = [0.0]
    for r in weekly_moves:
        for j in range(WEEK):
            logc.append(logc[-1] + (r if j == WEEK - 1 else drift))
    return logc


# --- sigma_w is strictly trailing --------------------------------------
base = make_logc([0.01 + 0.002 * math.sin(i) for i in range(30)])
sig_at = weekly_sigma(base, len(base) - 1)
perturbed = list(base)
for k in range(len(base) - 1, len(base) - 6, -1):
    perturbed[k] += 5.0
check("weekly_sigma ignores the future (perturbation audit)",
      weekly_sigma(perturbed, len(base) - 1 - 5) ==
      weekly_sigma(base, len(base) - 1 - 5))
check("weekly_sigma at t is unchanged by perturbing bars > t",
      weekly_sigma(perturbed, len(base) - 8) ==
      weekly_sigma(base, len(base) - 8))
check("weekly_sigma is 0 before the window exists",
      weekly_sigma(base, 10) == 0.0)


def _hand_std(xs):
    m = sum(xs) / len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


t_last = len(base) - 1
wr = [base[k] - base[k - WEEK]
      for k in range(t_last - WEEK * 7, t_last + 1, WEEK)]
check("weekly_sigma equals the hand-computed sample std of 8 weekly rets",
      abs(weekly_sigma(base, t_last) - _hand_std(wr)) < 1e-12)

# --- the crash-zone cross: fires on moderate, silent otherwise ---------
crash = make_logc([0.005] * 20 + [-0.07] + [0.003] * 10)
t_cross = 21 * WEEK
check("crash-zone cross fires on a -7% week",
      crash_zone_cross(crash, t_cross))
check("weekly return hand-checked at the cross bar",
      abs(weekly_return(crash, t_cross) - (-0.07)) < 1e-12)
shallow = make_logc([0.005] * 20 + [-0.03] + [0.003] * 10)
check("no cross on a -3% week", not crash_zone_cross(shallow, t_cross))
nuclear = make_logc([0.005] * 20 + [-0.12] + [0.003] * 10)
check("no cross on a -12% week (nuclear red is folklore, section 15.2)",
      not crash_zone_cross(nuclear, t_cross))
check("zone bounds are the frozen [-10%, -5%)",
      CRASH_LO == -0.10 and CRASH_HI == -0.05)

# --- the compression cross on a hand-built vol collapse -----------------
loud = make_logc([(0.02 + 0.03 * abs(math.sin(i * 1.7)))
                  * (1 if i % 2 == 0 else -1) for i in range(60)])
quiet = make_logc([0.0002 * (1 if i % 2 == 0 else -1) for i in range(30)])
collapse = loud + quiet[1:]
sig = sigma_series(collapse)
crosses = [t for t in range(WARMUP + 1, len(collapse))
           if compression_cross(sig, t)]
check("a vol collapse produces a compression cross",
      len(crosses) >= 1)
check("the collapse itself produces a cross inside the quiet stretch",
      any(t >= len(loud) for t in crosses))
fast = state_series(sig)
check("state_series matches tercile_state bar-for-bar (fast path parity)",
      all(fast[t] == tercile_state(sig, t) for t in range(len(sig))))
fast_crosses = [t for t in range(WARMUP + 1, len(collapse))
                if fast[t] == 0 and fast[t - 1] > 0]
check("state_series reproduces the same compression crosses",
      fast_crosses == crosses)

# --- the frozen event: threshold frozen at the entry close -------------
ev = make_logc([0.005] * 30 + [0.06] + [0.002] * 10)
t0 = 30 * WEEK
check("a 3-sigma week at offset 5 is the first event",
      first_significant_week(ev, 0.02, t0) == WEEK)
calm = make_logc([0.005] * 30 + [0.04] + [0.002] * 10)
check("a 2-sigma week is not an event (threshold frozen at 2.5 sigma)",
      first_significant_week(calm, 0.02, t0) is None)
check("zero entry sigma -> no event computable (refusal, not a guess)",
      first_significant_week(calm, 0.0, t0) is None)

# --- kill lines: pre-declared checkpoints, both ways -------------------
r = score_forward([0] * 10)
check("10 quiet rows -> DEAD at the first checkpoint",
      r["verdict"] == "DEAD" and r["at_rows"] == 10 and r["events"] == 0)
r = score_forward([1] * 60)
check("60 rows with 60 events -> ALIVE",
      r["verdict"] == "ALIVE" and len(r["kill_lines"]) == 4)
r = score_forward([1] * 3 + [0] * 7 + [1] * 50)
check("3 events in the first 10 rows -> DEAD at 10 (at-or-below)",
      r["verdict"] == "DEAD" and r["at_rows"] == 10 and r["events"] == 3)
check("kill lines are the frozen 10/20/40/60 vs 3/8/19/31",
      KILL_LINES == ((10, 3), (20, 8), (40, 19), (60, 31)))
r = score_forward([1] * 5)
check("fewer rows than the first checkpoint -> ALIVE (not yet scored)",
      r["verdict"] == "ALIVE" and r["scored_rows"] == 5)

# --- the W1 sizing: UNKNOWN refuses, measured inputs decide ------------
r = decide_when(None)
check("UNKNOWN when-inputs -> W1 refusal, size 0",
      r["size_fraction"] == 0.0 and len(r["refusals"]) >= 1)
r = decide_when({})
check("empty when-inputs -> refusal (input honesty rule)",
      r["size_fraction"] == 0.0)
r = decide_when(measured_when_inputs())
check("measured design-sample inputs -> no refusals",
      r["refusals"] == [] and r["size_fraction"] >= 0.0)
check("the sized posterior stays under 1.0 (quarter-Kelly cap)",
      r["size_fraction"] < 1.0)
check("the lift bounds come from the disjoint bands",
      r["echo"]["lift_lower_bound"] > 1.0)

# --- the backtest: entry at the cross, exit exactly HOLD_BARS later ----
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
check("the synthetic crash week produces at least one trade",
      res["stats"]["n_trades"] >= 1)
tr = res["trades"][0]
logc = [math.log(c) for c in closes]
check("entry fires at the crash-zone cross bar",
      tr["entry_bar"] == 261 and crash_zone_cross(logc, 261))
check("exit is exactly HOLD_BARS after entry (the measured 4-week hold)",
      tr["exit_bar_actual"] == tr["entry_bar"] + HOLD_BARS)
check("trade return is entry-to-exit only (no lookahead in the payoff)",
      abs(tr["return"] -
          (closes[tr["exit_bar_actual"]] / closes[tr["entry_bar"]] - 1.0))
      < 1e-12)
check("stats report median and pct-positive, never a lone mean",
      res["stats"]["median_trade_return"] is not None
      and res["stats"]["pct_positive"] is not None)

# --- zero lookahead: perturbing the future leaves the past untouched ---
closes2 = list(closes)
for t in range(300, n):
    closes2[t] *= 3.0
res2 = run_backtest(closes2, when_inputs=measured_when_inputs())
sig_a = SalienceStrategy(when_inputs=measured_when_inputs())
sig_b = SalienceStrategy(when_inputs=measured_when_inputs())
la = [math.log(c) for c in closes]
lb = [math.log(c) for c in closes2]
dec_a = [sig_a.on_bar(t, la, closes[t]) for t in range(300)]
dec_b = [sig_b.on_bar(t, lb, closes2[t]) for t in range(300)]
check("future perturbation leaves every decision at bars < 300 identical",
      dec_a == dec_b)
check("equity path identical up to the perturbation boundary (bar 300)",
      res["equity_path"][:300] == res2["equity_path"][:300])

# --- determinism --------------------------------------------------------
res3 = run_backtest(closes, when_inputs=measured_when_inputs())
check("backtest is deterministic (identical rerun)",
      res3["stats"] == res["stats"] and res3["trades"] == res["trades"])

# --- input hardening ----------------------------------------------------
try:
    run_backtest([100.0, -5.0, 101.0])
    check("non-positive close raises", False)
except ValueError:
    check("non-positive close raises", True)

# --- asset-class gate (the anchored-only book, per-class verdict) ------
from smh_salience_portfolio import classify
check("crypto symbols classify as crypto", classify("BTCUSD") == "crypto")
check("index symbols classify as index", classify("GSPC") == "index")
check("ETF symbols classify as etf", classify("SPY") == "etf")
check("commodity symbols classify as commodity", classify("CLF") == "commodity")
check("major FX classify as other", classify("AXJO") == "other")

print(f"\n{PASS} passed, {FAIL} failed")
sys.exit(1 if FAIL else 0)
