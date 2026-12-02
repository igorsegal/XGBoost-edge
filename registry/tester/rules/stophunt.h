// stophunt.h - STOPHUNT_01 «Охота за стопами»: вынос многократно тронутого уровня и возврат.
// Правила и допущения: registry/specs/STOPHUNT_01.md. Всё считается по закрытым свечам.
#pragma once
#include "tokyo_break.h"
#include "london_trap.h"
#include <algorithm>

inline OwnResult sh_run(const Params& P, const Bars& m, int start_idx, double comm, bool by_price) {
    auto par = [&](const char* k) { auto it = P.find(k); if (it == P.end()) throw std::runtime_error(std::string("STOPHUNT_01: нет параметра ") + k); return it->second; };
    const int LB = (int)par("lookback_bars"), minTouch = (int)par("min_touches"), touchGap = (int)par("touch_gap_bars"), maxRet = (int)par("max_return_bars"),
              maxBars = (int)par("max_bars"), atrP = (int)par("atr_period");
    const double tolPip = par("touch_tol_pips"), minDepthPip = par("min_depth_pips"), maxDepthPip = par("max_depth_pips"), buf = par("sl_buffer_atr"),
                 rr = par("rr"), maxGap = par("max_entry_gap_min") * 60;
    if (m.period_sec != 900) throw std::runtime_error("STOPHUNT_01 работает на M15");
    const int n = (int)m.size(); const double pt = m.point, pip = 10 * pt;
    const double tol = tolPip * pip, minD = minDepthPip * pip, maxD = maxDepthPip * pip;
    OwnResult R; R.sigs.assign(n, 0);
    const std::vector<double> A = lt_atr(m, atrP);
    long cSweep = 0, cTrue = 0, cDeep = 0, cShallow = 0, cRet = 0, cBusy = 0, cGap = 0, cRisk = 0, cEntry = 0, cSl = 0, cTp = 0, cTime = 0, cEnd = 0;

    bool pos = false; LtTrade T{};
    bool sw = false; int side = 0, sw0 = 0; double L = 0, ext = 0, swAtr = 0;
    bool pend = false; int p_sig = 0, p_dir = 0; double p_sl = 0;

    auto close_pos = [&](int i, double px, const char* why) {
        T.i_out = i; T.exit = px; T.why = why;
        T.pnl = (T.dir > 0 ? px - T.entry : T.entry - px) - comm * (by_price ? T.entry : 1.0);
        T.R = T.pnl / std::fabs(T.entry - T.sl);
        if (T.i_in >= start_idx) { if (T.why == "SL") ++cSl; else if (T.why == "TP") ++cTp; else if (T.why == "TIME") ++cTime; else ++cEnd; }
        R.trades.push_back(T); pos = false;
    };

    for (int i = 0; i < n; ++i) {
        const int64_t t = m.t[i]; const double sp = m.spread[i] * pt;

        // 1. отложенный вход по открытию этой свечи
        if (pend) {
            pend = false;
            if (t - (m.t[p_sig] + m.period_sec) > (int64_t)maxGap) { if (i >= start_idx) ++cGap; }
            else {
                const double entry = p_dir > 0 ? m.o[i] + sp : m.o[i];
                const double risk = p_dir > 0 ? entry - p_sl : p_sl - entry;
                if (!(risk > 0)) { if (i >= start_idx) ++cRisk; }
                else {
                    pos = true; T = LtTrade{p_sig, i, -1, p_dir, entry, 0, p_sl, entry + p_dir * rr * risk, 0, 0, 0, ""};
                    if (i >= start_idx) ++cEntry;
                }
            }
        }

        // 2. ведение позиции на этой свече
        if (pos) {
            if (T.dir > 0) {
                if (i > T.i_in && m.o[i] <= T.sl) close_pos(i, m.o[i], "SL");
                else if (m.l[i] <= T.sl) close_pos(i, T.sl, "SL");
                else if (m.h[i] >= T.tp) close_pos(i, T.tp, "TP");
                else if (i - T.i_in + 1 >= maxBars) close_pos(i, m.c[i], "TIME");
            } else {
                const double ao = m.o[i] + sp, ah = m.h[i] + sp, al = m.l[i] + sp;
                if (i > T.i_in && ao >= T.sl) close_pos(i, ao, "SL");
                else if (ah >= T.sl) close_pos(i, T.sl, "SL");
                else if (al <= T.tp) close_pos(i, T.tp, "TP");
                else if (i - T.i_in + 1 >= maxBars) close_pos(i, m.c[i] + sp, "TIME");
            }
        }

        // 3. поиск начала выноса: уровень из LB свечей перед этой
        if (!sw && i >= LB + 1 && !std::isnan(A[i - 1]) && A[i - 1] > 0) {
            double hi = m.h[i - LB], lo = m.l[i - LB];
            for (int k = i - LB + 1; k < i; ++k) { hi = std::max(hi, m.h[k]); lo = std::min(lo, m.l[k]); }
            const bool upB = m.h[i] > hi, dnB = m.l[i] < lo;
            if (upB != dnB) {
                const double lvl = upB ? hi : lo; int touches = 0, last = -1000000;
                for (int k = i - LB; k < i; ++k) {
                    const bool hit = upB ? m.h[k] >= lvl - tol : m.l[k] <= lvl + tol;
                    if (hit && k - last >= touchGap) { ++touches; last = k; }
                }
                if (touches >= minTouch) {
                    sw = true; side = upB ? 1 : -1; sw0 = i; L = lvl; ext = upB ? m.h[i] : m.l[i]; swAtr = A[i - 1];
                    if (i + 1 >= start_idx) ++cSweep;
                }
            }
        }

        // 4. ведение выноса
        if (sw) {
            ext = side > 0 ? std::max(ext, m.h[i]) : std::min(ext, m.l[i]);
            const double depth = side > 0 ? ext - L : L - ext;
            const bool back = side > 0 ? m.c[i] < L : m.c[i] > L;
            const int cnt = i - sw0 + 1;
            if (depth > maxD + 1e-12) { sw = false; if (i + 1 >= start_idx) ++cDeep; }
            else if (back) {
                sw = false;
                if (depth < minD - 1e-12) { if (i + 1 >= start_idx) ++cShallow; }
                else if (i + 1 >= start_idx) {
                    const int dir = -side; R.sigs[i] = dir; ++cRet;
                    if (pos) ++cBusy;
                    else if (i + 1 < n) { pend = true; p_sig = i; p_dir = dir; p_sl = dir > 0 ? ext - (sp + buf * swAtr) : ext + (sp + buf * swAtr); }
                }
            } else if (cnt >= maxRet) { sw = false; if (i + 1 >= start_idx) ++cTrue; }
        }
    }
    if (pos) close_pos(n - 1, T.dir > 0 ? m.c[n - 1] : m.c[n - 1] + m.spread[n - 1] * pt, "END");
    R.f = {{"sweeps", cSweep}, {"true_breakouts", cTrue}, {"too_deep", cDeep}, {"too_shallow", cShallow}, {"returns", cRet}, {"rej_busy", cBusy}, {"rej_gap", cGap},
           {"rej_risk", cRisk}, {"entries", cEntry}, {"exit_stop", cSl}, {"exit_target", cTp}, {"exit_time", cTime}, {"exit_end", cEnd}};
    return R;
}
