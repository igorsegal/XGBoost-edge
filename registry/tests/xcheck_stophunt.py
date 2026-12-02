# Независимая проверка STOPHUNT_01: правило пересчитывается на Python по тексту registry/specs/STOPHUNT_01.md
# (поиск вперёд от каждой свечи выноса, а не конечным автоматом, как в тестере) и сравнивается с тестером сделка за сделкой.
# Использование: python xcheck_stophunt.py <tester> <registry/configs/stophunt_XXX_M15.json> [папка BAZA]
import sys, os, json, csv, subprocess, tempfile, bisect
import xcheck_common as X

tester, cfg_path = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
cfg = json.load(open(cfg_path, encoding='utf-8-sig'))
if len(sys.argv) > 3: cfg['data']['bars_dir'] = sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))
reg = json.load(open(os.path.join(here, '..', 'rules_registry.json'), encoding='utf-8-sig'))
RID = next(iter(cfg['rules']))
rule = next(r for r in reg['rules'] if r['id'] == RID)
P = {k: v['default'] for k, v in rule['params'].items()}
P.update(cfg['rules'][RID].get('params', {}))
pair, bdir = cfg['data']['pair'], cfg['data']['bars_dir']

with tempfile.TemporaryDirectory(dir=here) as tmp:      # папка проекта: путь без нелатинских букв
    cfg['output'] = os.path.join(tmp, 'res.json'); cfg['registry'] = os.path.join(here, '..', 'rules_registry.json')
    c2 = os.path.join(tmp, 'cfg.json'); json.dump(cfg, open(c2, 'w', encoding='utf-8'))
    tcsv = os.path.join(tmp, 'trades.csv')
    r = subprocess.run([tester, c2, '--trades=' + tcsv], capture_output=True)
    if r.returncode: print(r.stderr.decode('utf-8', 'replace')); sys.exit(2)
    res = json.load(open(cfg['output'], encoding='utf-8'))
    theirs = list(csv.DictReader(open(tcsv)))

M = X.load(os.path.join(bdir, pair, f'{pair}_M15.bin'), X.DEV_CUT)
T, O, Hi, Lo, C, SP, pt, per = M['T'], M['O'], M['H'], M['L'], M['C'], M['SP'], M['pt'], M['per']; n = len(T)
assert per == 900
pip = 10 * pt; LB = P['lookback_bars']; tol = P['touch_tol_pips'] * pip; minD = P['min_depth_pips'] * pip; maxD = P['max_depth_pips'] * pip
lot = 100000

tr = [Hi[0] - Lo[0]] + [max(Hi[i] - Lo[i], abs(Hi[i] - C[i - 1]), abs(Lo[i] - C[i - 1])) for i in range(1, n)]
acc = [0.0]
for v in tr: acc.append(acc[-1] + v)
p_ = P['atr_period']; A = [None if i + 1 < p_ else (acc[i + 1] - acc[i + 1 - p_]) / p_ for i in range(n)]

start_t = X.dev_windows(T[0])[0][1]; first = bisect.bisect_left(T, start_t)
stats = dict(sweeps=0, true_breakouts=0, too_deep=0, too_shallow=0, returns=0, rej_busy=0, rej_gap=0, rej_risk=0, entries=0)
trades = []; busy_until = -1
ask = lambda v, k: v + SP[k] * pt

def simulate(side, e, sl, tp):
    for k in range(e, n):
        o, h, l = (O[k], Hi[k], Lo[k]) if side == 1 else (ask(O[k], k), ask(Hi[k], k), ask(Lo[k], k))
        worst, best = (l, h) if side == 1 else (h, l)
        if k > e and side * (o - sl) <= 0: return k, o, 'SL'
        if side * (worst - sl) <= 0: return k, sl, 'SL'
        if side * (best - tp) >= 0: return k, tp, 'TP'
        if k - e + 1 >= P['max_bars']: return k, (C[k] if side == 1 else ask(C[k], k)), 'TIME'
    k = n - 1
    return k, (C[k] if side == 1 else ask(C[k], k)), 'END'

i = LB + 1
while i < n:
    if A[i - 1] is None or A[i - 1] <= 0: i += 1; continue
    hi, lo = max(Hi[i - LB:i]), min(Lo[i - LB:i])
    up, dn = Hi[i] > hi, Lo[i] < lo
    if up == dn: i += 1; continue
    s = 1 if up else -1; lvl = hi if up else lo
    touches, last = 0, -10 ** 9
    for k in range(i - LB, i):
        hit = Hi[k] >= lvl - tol if s == 1 else Lo[k] <= lvl + tol
        if hit and k - last >= P['touch_gap_bars']: touches += 1; last = k
    if touches < P['min_touches']: i += 1; continue
    counted = i + 1 >= first
    if counted: stats['sweeps'] += 1
    atr0 = A[i - 1]; ext = Hi[i] if s == 1 else Lo[i]; end = None; kind = None
    for q in range(i, min(i + P['max_return_bars'], n)):
        ext = max(ext, Hi[q]) if s == 1 else min(ext, Lo[q])
        depth = ext - lvl if s == 1 else lvl - ext
        back = C[q] < lvl if s == 1 else C[q] > lvl
        if depth > maxD + 1e-12: kind, end = 'deep', q; break
        if back: kind, end = 'ret', q; break
        if q - i + 1 >= P['max_return_bars']: kind, end = 'true', q; break
    if kind is None: break                        # данные кончились раньше решения
    nxt = end + 1
    if kind == 'deep':
        if end + 1 >= first: stats['too_deep'] += 1
    elif kind == 'true':
        if end + 1 >= first: stats['true_breakouts'] += 1
    elif depth < minD - 1e-12:
        if end + 1 >= first: stats['too_shallow'] += 1
    elif end + 1 >= first:
        d = -s; q = end; stats['returns'] += 1
        if busy_until > q: stats['rej_busy'] += 1
        elif q + 1 < n:
            e = q + 1
            if T[e] - (T[q] + per) > P['max_entry_gap_min'] * 60: stats['rej_gap'] += 1
            else:
                entry = ask(O[e], e) if d == 1 else O[e]
                pad = SP[q] * pt + P['sl_buffer_atr'] * atr0
                sl = ext - pad if d == 1 else ext + pad
                risk = d * (entry - sl)
                if not risk > 0: stats['rej_risk'] += 1
                else:
                    tp = entry + d * P['rr'] * risk
                    k, px, why = simulate(d, e, sl, tp)
                    comm = 7 / lot * (1 if pair.endswith('USD') else entry)
                    trades.append(dict(sig=q, e=e, out=k, dir=d, entry=entry, exit=px, sl=sl, tp=tp, pnl=d * (px - entry) - comm, why=why))
                    stats['entries'] += 1
                    busy_until = n if why == 'END' else k
    i = nxt

bad = 0
if len(trades) != len(theirs): bad += 1; print(f'ОШИБКА: сделок Python {len(trades)}, тестер {len(theirs)}')
mine = {T[t['e']]: t for t in trades}; other = {int(t['entry_time']): t for t in theirs}
only_m, only_t = sorted(set(mine) - set(other)), sorted(set(other) - set(mine))
if only_m or only_t: bad += 1; print('ОШИБКА: входы только в Python', only_m[:5], '; только в тестере', only_t[:5])
diff = 0
for key in sorted(set(mine) & set(other)):
    a, b = mine[key], other[key]
    ok = (T[a['sig']] == int(b['signal_time']) and T[a['out']] == int(b['exit_time']) and a['dir'] == int(b['dir']) and a['why'] == b['why']
          and all(abs(a[f] - float(b[f])) < 1e-6 * max(1, abs(a[f]) * 1e-1) for f in ('entry', 'exit', 'sl', 'tp', 'pnl')))
    if not ok:
        diff += 1
        if diff <= 5: print('ОШИБКА сделка', key, a, b)
bad += diff > 0
f = res['rules'][0]['funnel']
for k, v in stats.items():
    if f[k] != v: bad += 1; print(f'ОШИБКА: {k}: Python {v}, тестер {f[k]}')
print(f"{'OK ' if not diff else 'ОШИБКА'} {pair}: сделок сверено {len(set(mine) & set(other))}, расхождений {diff}")
seen = [(T[t['e']], t['pnl'] / (10 * pt)) for t in trades]
bad += X.compare(res, seen, T[0])
sys.exit(1 if bad else 0)
