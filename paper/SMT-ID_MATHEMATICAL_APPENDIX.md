# SMT-ID — Mathematical Appendix

*Formal definitions, derivations, and statistical proofs behind the
Salient Market Theory of Informed Development. Companion to
`paper/SMT-ID_TEXTBOOK.md` and `KNOWLEDGE_SMH.md`. All estimators are
stated with their assumptions; all measured quantities carry their
design-sample caveat. The forward calibration record remains the only
zero-selection-bias judge.*

**What this appendix does not claim.** No lookahead, no future
information, no "time travel": every decision rule here is a function
of data at indices ≤ t only (Theorem 1). No direction (Theorem 8: the
measured boundary is 0.505). No guaranteed inevitability: events are
conditional probabilities with bands, and kill lines can kill every
claim (Section 9).

---

## 1. Data model and causality

**Definition 1.1 (bar series).** A market series is a sequence of
positive closes c_0..c_{n-1}; log closes x_t = ln c_t. A *decision at
bar t* is any function f_t of (c_0..c_t).

**Theorem 1 (strict causality).** Every rule in the strategy —
sigma_w, tercile state, crash-zone cross, compression cross, entries,
exits, sizing — is a function of closes at indices ≤ t.
*Proof.* sigma_w(t) uses x_{t-35..t} (trailing 8 weekly returns ending
at t). The tercile state at t uses sig[WARMUP..t]. The weekly return
at t uses x_{t-5..t}. Entry at t uses the cross at t; exit at t uses
the horizon set at entry. Hence all are functions of data ≤ t. ∎
*Empirical audit:* perturbing all closes after bar 300 leaves every
decision at bars < 300 and the equity path up to 300 byte-identical
(asserted in the 40-check suite).

## 2. The clock variable

**Definition 2.1 (weekly return).** r_t = x_t − x_{t−5} for t ≥ 5
(daily bars, WEEK=5).

**Definition 2.2 (sigma_w).** σ_w(t) = sample std of the last SIGMA_W=8
weekly returns ending at t:
σ_w(t)² = (1/7) Σ_{i=0}^{7} (r_{t−5i} − r̄)², r̄ = (1/8)Σ r_{t−5i}.

## 3. The state machine

**Definition 3.1 (expanding tercile state).** Let H_t = {σ_w(k) :
WARMUP ≤ k ≤ t, σ_w(k) > 0}, sorted. If |H_t| < 60 or σ_w(t)=0, state
= −1; else with q1 = H_t[⌊|H_t|/3⌋], q2 = H_t[⌊2|H_t|/3⌋]:
state(t) = 0 if σ_w(t) ≤ q1, 1 if ≤ q2, else 2. States: 0 compression,
1 mid, 2 stress.

**Definition 3.2 (compression cross / THE TRIGGER).** t is a cross iff
state(t)=0 and state(t−1)>0.

The fast path (incremental sorted-history insertion, `state_series`) is
proved equal to the per-bar recompute by a bar-for-bar parity assert in
the test suite.

## 4. The event and its estimator

**Definition 4.1 (the frozen event).** From entry t with entry sigma
s=σ_w(t): the first completed week ending k ∈ (t, t+60] with
|x_k − x_{k−5}| ≥ θ, θ = EVENT_SIG · s = 2.5s, is the event; its offset
is k−t. If none, the window is a quiet miss. θ is frozen at entry.

**Definition 4.2 (Kaplan-Meier with Greenwood).** Over n armed windows
with durations d_i and event indicators e_i, the survival function is
Ŝ(u) = Π_{u_j ≤ u} (1 − d_j/n_j), where d_j = events at time u_j, n_j =
at risk. Greenwood variance: Var(Ŝ(u)) ≈ Ŝ(u)² Σ_{u_j≤u} d_j/(n_j(n_j−d_j)).
The 95% band on the cumulative event F(u)=1−Ŝ(u) uses the
complementary log-log transform: CI = 1 − exp(−exp(log(−log Ŝ) ±
1.96·SE/|log Ŝ|)), SE = √Var/|log Ŝ|.

**Measured (design sample).** Compression entries: F(60 bars) = 0.634,
Greenwood 95% [0.487, 0.782]; climatology F = 0.441 [0.411, 0.471]. The
bands are disjoint ⇒ the lower bound of the trigger exceeds the upper
bound of doing nothing. Weekly rate ratio 2.16 [1.38, 3.39].
Hazard front-loading: median lag 5 weeks; F(20 bars) = 0.268. Waiting:
entry-anchored 0.634; 4 weeks later 0.500; 6 weeks 0.348.

## 5. The crash-zone edge (the directional component)

**Definition 5.1.** Entry at the week-close bar t with r_t ∈ [−0.10,
−0.05); exit at t+20; trade return R = c_{t+20}/c_t − 1.

**Measured.** Moderate-crash bucket: median R = +2.0–2.2%, 60–62%
positive, n=709. Anchored 206-episode book: median +1.69%, 57.3%
positive. Replication on 11 untouched global indexes: +3.07% median,
71.4% positive. Nuclear red (<−15%): +1.1%, 54%, n=96 ⇒ excluded.
Hold ladder: 1w fails the dual-split gate; 2–3w below the 4w baseline;
4w stands. Profit take at first +4% week: median up (0.0415 vs 0.0169)
but calendar-grid total −36.0% vs +83.6% (CAGR +11.3%, maxDD 46.6%) ⇒
no profit take.

## 6. Sizing mathematics (the W1 engine)

**Definition 6.1 (lift bounds).** Given CPCV lift samples, the lower
bound is the q=0.10 quantile by linear interpolation:
q(p) = v_{⌊p(m−1)⌋}·(1−frac) + v_{⌊p(m−1)⌋+1}·frac.

**K1.** size = 0 unless lift LB > 1.0 (posterior straddling the
baseline refuses).

**K2 (net-of-cost EV).** EV(p) = p·μ_R − (1−p) − cost, with p =
min(baseline·LB, 1), μ_R = mean payoff R-distribution. EV ≤ 0 ⇒ refuse.

**Kelly.** For a binary bet with win probability p and payoff odds b
(win pays b per unit risked), the growth-optimal fraction is
f* = (p(b+1) − 1)/b; the engine uses f = 0.25·f* (quarter-Kelly), sized
only on the lift LB. Measured inputs: LB 1.121, p = 0.441·1.121 =
0.494, μ_R from the measured R-distribution, cost 0.05 ⇒ size 0.0322.

**CVaR constraint.** CVaR_0.10 = mean of the worst 10% of simulated
outcomes at the proposed size; require −CVaR ≤ drawdown_budget, else
scale size to budget/(−CVaR), or refuse if even minimum exposure breaches.

**Input honesty.** Any None/empty/NaN/inf/non-numeric input is a
refusal (size 0 with named reasons) — NaN comparisons are all False and
would silently pass every kill line.

## 7. Portfolio statistics

**Definitions.** Daily portfolio return ρ_t = (1/m)Σ_i ρ_{i,t} over the
m series present at date t (equal weight; date-aligned). Equity
E_t = E_{t−1}(1+ρ_t). Sharpe = (mean ρ)/sd(ρ)·√252. CAGR =
E_T^{1/(T/252)} − 1. maxDD = max_t (peak_{≤t} − E_t)/peak_{≤t}.
Trade stats: median, pct_positive (strictly > 0). Winsorize tails at
5/95% before quoting them.

**Measured (in-sample).** Anchored-only book: total +0.60%, maxDD
0.17%, Sharpe 0.95, positive 45/61 months. Combined: +8.50%, maxDD
1.46%, Sharpe 0.52, 33/61 months; top solo asset +959% (TIAUSD) — the
crypto tail. Cost grid: anchored Sharpe 0.95→0.60 at 50bps/trade;
majors 0.01→−0.09.

## 8. The direction boundary

**Theorem 8 (measured).** Across n=15,386 directional episodes,
P(up) = 0.505 with 95% CI [0.497, 0.513] (normal approx to the
binomial, SE = √(p(1−p)/n)). The CI contains 0.5 and excludes any
tradeable directional edge from price-derived features. Direction, if
it exists, requires data outside this feature set (order flow, book) —
currently blocked on the L2 gate.

## 9. Kill lines as a sequential test

The occurrence claim is scored at checkpoints (10,3), (20,8), (40,19),
(60,31): at each checkpoint k, if Σ_{i≤k} e_i ≤ thr_k the claim dies.
This is a pre-declared sequential boundary; thresholds are frozen before
any row is scored and never re-declared. In-sample chronological scoring
fired DEAD at k=10 (2 events) — recorded as-is; in-sample scoring is
not the pre-registered forward test.

## 10. Cross-validation and leakage

Purged combinatorial CV: purge the label horizon (wall-clock) from
training folds; embargo after the test window. Leakage-proof means
asserted zero index intersections and zero label-window overlaps across
all splits (verified on 6.8M real event-clock rows). Underpowered folds
(<50 events) are merged or flagged — non-rejection there is a power
failure, not evidence. Constant-hazard null: the LR test must reject in
≥30% of folds with ≥50 events.

## 11. What is proved vs what is measured vs what is refused

- **Proved (mathematically, this appendix):** strict causality
  (Thm 1); the estimators' definitions and their variance formulas
  (Sec 4, 7); the Kelly/CVaR/EV algebra (Sec 6); the sequential kill-line
  rule (Sec 9).
- **Measured (design-sample, in-sample; forward log is the judge):**
  the 0.634/0.441 gradient, the 2.16 rate ratio, the crash-zone medians,
  all Part VI portfolio numbers, the 58.4% in-sample clock rate.
- **Refused (by measurement):** direction from price (0.505); dates and
  targets; Fibonacci ratios as predictions; any claim of future
  information. There is no time travel: the theory's anticipatory power
  is a measured conditional probability over a *state*, available at
  the decision close — which is exactly why it can be scored in public
  and Elliott's could not.

## 12. Reproducibility

- `python3 strategy/test_smh_salience_strategy.py` — 40 checks, all green.
- `python3 strategy/smh_salience_portfolio.py --out paper/research/smh_strategy`
  — regenerates every measured number above, deterministically.
