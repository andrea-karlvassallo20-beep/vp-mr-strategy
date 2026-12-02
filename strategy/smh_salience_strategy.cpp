// SMH SALIENCE STRATEGY - C++ reference implementation.
// Mirrors strategy/smh_salience_strategy.py (pure stdlib Python).
// Two sleeves: WHEN clock (compression cross arms a 12-week clock,
// sized on MOVE only) and the crash-zone cross (week in [-10%,-5%)
// -> long at the week close, held exactly 20 bars). Strictly causal:
// a decision at bar t uses only closes at indices <= t.
//
// Build:  g++ -O2 -std=c++17 -o smh_salience_strategy smh_salience_strategy.cpp
// Run:    ./smh_salience_strategy            (synthetic demo)
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <numeric>
#include <vector>

namespace {

constexpr int WEEK = 5;          // bars per completed week
constexpr int SIGMA_W = 8;       // trailing weeks for sigma_w
constexpr double EVENT_SIG = 2.5;
constexpr int HORIZON_BARS = 60; // 12-week armed clock
constexpr int HOLD_BARS = 20;    // the measured 4-week hold
constexpr int WARMUP = 200;
constexpr double CRASH_LO = -0.10, CRASH_HI = -0.05;
constexpr double RISK_FRACTION = 0.02;

double weekly_return(const std::vector<double>& x, int t) {
    return (t >= WEEK && t < (int)x.size()) ? x[t] - x[t - WEEK] : 0.0;
}

double weekly_sigma(const std::vector<double>& x, int t) {
    if (t < WEEK * SIGMA_W || t >= (int)x.size()) return 0.0;
    double rets[SIGMA_W], mean = 0.0;
    for (int i = 0; i < SIGMA_W; ++i) {
        rets[i] = x[t - WEEK * (SIGMA_W - 1 - i)] - x[t - WEEK * (SIGMA_W - i)];
        mean += rets[i];
    }
    mean /= SIGMA_W;
    double var = 0.0;
    for (int i = 0; i < SIGMA_W; ++i) var += (rets[i] - mean) * (rets[i] - mean);
    return std::sqrt(var / (SIGMA_W - 1));
}

std::vector<double> sigma_series(const std::vector<double>& x) {
    std::vector<double> s(x.size());
    for (int t = 0; t < (int)x.size(); ++t) s[t] = weekly_sigma(x, t);
    return s;
}

// Expanding-tercile state: 0 compression, 1 mid, 2 stress, -1 undefined.
std::vector<int> state_series(const std::vector<double>& sig) {
    std::vector<double> hist;
    std::vector<int> st(sig.size(), -1);
    for (int t = 0; t < (int)sig.size(); ++t) {
        if (t < WARMUP || sig[t] <= 0) continue;
        hist.insert(std::lower_bound(hist.begin(), hist.end(), sig[t]), sig[t]);
        if ((int)hist.size() < 60) continue;
        double q1 = hist[hist.size() / 3], q2 = hist[(2 * hist.size()) / 3];
        st[t] = sig[t] <= q1 ? 0 : (sig[t] <= q2 ? 1 : 2);
    }
    return st;
}

bool crash_zone_cross(const std::vector<double>& x, int t) {
    double r = weekly_return(x, t);
    return r >= CRASH_LO && r < CRASH_HI;
}

// First week in (t, t+60] with |r| >= EVENT_SIG*entry_sig; offset or -1.
int first_significant_week(const std::vector<double>& x, double entry_sig, int t) {
    if (entry_sig <= 0 || t + WEEK > (int)x.size() - 1) return -1;
    double thr = EVENT_SIG * entry_sig;
    int end = std::min(t + HORIZON_BARS, (int)x.size() - 1);
    for (int k = t + WEEK; k <= end; k += WEEK)
        if (std::fabs(x[k] - x[k - WEEK]) >= thr) return k - t;
    return -1;
}

struct Trade { int entry_bar, exit_bar; double ret; };

struct Result {
    std::vector<Trade> trades;
    std::vector<double> equity;
    int when_arms = 0;
};

Result run_backtest(const std::vector<double>& closes) {
    std::vector<double> x(closes.size());
    for (int t = 0; t < (int)closes.size(); ++t) x[t] = std::log(closes[t]);
    auto sig = sigma_series(x);
    auto states = state_series(sig);
    Result res;
    double equity = 1.0;
    bool open = false; int exit_bar = 0; double entry_price = 0.0;
    int armed = -1;
    for (int t = 0; t < (int)closes.size(); ++t) {
        if (open) {
            if (t >= exit_bar) {
                double ret = closes[t] / entry_price - 1.0;
                res.trades.push_back({t - HOLD_BARS, t, ret});
                equity *= 1.0 + RISK_FRACTION * ret;
                open = false;
            }
        } else if (crash_zone_cross(x, t)) {
            open = true; exit_bar = t + HOLD_BARS; entry_price = closes[t];
        } else if (armed < 0 && t > WARMUP && states[t] == 0 && states[t - 1] > 0) {
            armed = t; ++res.when_arms;
        } else if (armed >= 0) {
            if (t >= armed + HORIZON_BARS ||
                first_significant_week(x, sig[armed], armed) >= 0)
                armed = -1;
        }
        res.equity.push_back(equity);
    }
    return res;
}

} // namespace

int main() {
    // Synthetic demo: quiet stretch, a -7% crash week, recovery.
    std::vector<double> closes;
    double price = 100.0;
    for (int t = 0; t < 320; ++t) {
        double drift = 0.0002;
        if (t >= 240 && t < 261) drift = 0.00005;
        if (t == 261) drift = -0.07;
        if (t >= 262 && t < 285) drift = 0.004;
        price *= std::exp(drift + 0.0005 * std::sin(t));
        closes.push_back(price);
    }
    Result res = run_backtest(closes);
    double peak = res.equity[0], mdd = 0.0;
    for (double e : res.equity) { peak = std::max(peak, e); mdd = std::max(mdd, (peak - e) / peak); }
    std::printf("{\"n_trades\": %zu, \"total_return\": %.6f, \"max_drawdown\": %.6f, \"when_arms\": %d}\n",
                res.trades.size(), res.equity.back() - 1.0, mdd, res.when_arms);
    for (size_t i = 0; i < res.trades.size() && i < 3; ++i)
        std::printf("  trade: entry_bar=%d exit_bar=%d return=%.6f\n",
                    res.trades[i].entry_bar, res.trades[i].exit_bar, res.trades[i].ret);
    return 0;
}
