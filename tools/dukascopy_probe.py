"""Пробная загрузка тиков Dukascopy напрямую: один инструмент, одна неделя. Только стандартная библиотека.
Использование: python dukascopy_probe.py ИНСТРУМЕНТ ГГГГ-ММ-ДД(понедельник) файл_отчёта"""
import concurrent.futures as cf, datetime as dt, lzma, struct, sys, time, urllib.request, urllib.error

sym, day0, out = sys.argv[1], dt.date.fromisoformat(sys.argv[2]), sys.argv[3]
digits = 3 if sym.endswith("JPY") else 5
div = 10 ** digits

def fetch(day, hour):
    url = f"https://datafeed.dukascopy.com/datafeed/{sym}/{day.year}/{day.month - 1:02d}/{day.day:02d}/{hour:02d}h_ticks.bi5"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
                raw = r.read()
            return (day, hour, len(raw), lzma.decompress(raw) if raw else b"", None)
        except urllib.error.HTTPError as e:
            if e.code == 404: return (day, hour, 0, b"", None)
            err = f"HTTP {e.code}"
        except Exception as e:
            err = type(e).__name__
        time.sleep(2 * (attempt + 1))
    return (day, hour, 0, b"", err)

jobs = [(day0 + dt.timedelta(days=d), h) for d in range(7) for h in range(24)]
t0 = time.time(); res = []
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda a: fetch(*a), jobs): res.append(r)
el = time.time() - t0
ticks = 0; errs = [r for r in res if r[4]]; bars = {}; sp = []
for day, hour, n, data, err in res:
    base = int(dt.datetime(day.year, day.month, day.day, hour, tzinfo=dt.timezone.utc).timestamp())
    for i in range(len(data) // 20):
        ms, ask, bid, av, bv = struct.unpack(">IIIff", data[i * 20:i * 20 + 20])
        ticks += 1; t = base + ms // 1000; k = t // 900 * 900; p = bid / div
        b = bars.get(k)
        if b is None: bars[k] = [p, p, p, p, (ask - bid), 1]
        else: b[1] = max(b[1], p); b[2] = min(b[2], p); b[3] = p; b[4] += ask - bid; b[5] += 1
files_nonempty = sum(1 for r in res if r[2])
ks = sorted(bars); first = bars[ks[0]] if ks else None
lines = [f"# Проба Dukascopy: {sym}, неделя с {day0}", "",
         f"- файлов запрошено {len(jobs)}, непустых {files_nonempty}, ошибок {len(errs)}",
         f"- время {el:.0f} с ({el / len(jobs):.2f} с на файл при 4 потоках)",
         f"- тиков {ticks}, баров M15 {len(bars)}",
         f"- объём скачанного {sum(r[2] for r in res) / 1e6:.1f} МБ (сжатых)"]
if ks:
    ps = [bars[k][3] for k in ks]; avg_sp = sum(b[4] / b[5] for b in bars.values()) / len(bars) / div / (10 ** -(digits - 1)) 
    lines += [f"- цена от {min(ps):.3f} до {max(ps):.3f}, средний спред {avg_sp:.2f} пункта",
              f"- первая свеча {dt.datetime.fromtimestamp(ks[0], dt.timezone.utc)}, последняя {dt.datetime.fromtimestamp(ks[-1], dt.timezone.utc)}"]
if errs: lines += ["", "Ошибки: " + ", ".join(sorted({f'{r[0]} {r[1]}h {r[4]}' for r in errs[:10]}))]
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n"); print("\n".join(lines))
