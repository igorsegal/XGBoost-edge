"""Список инструментов набора mito0o852/dukascopy-ticks: покрытие датами и объём. Запускается в облаке."""
import json, re, sys, urllib.request

REPO = "mito0o852/dukascopy-ticks"

def get(url):
    items = []
    while url:
        req = urllib.request.Request(url, headers={"User-Agent": "xgboost-edge"})
        with urllib.request.urlopen(req, timeout=120) as r:
            items += json.load(r)
            m = re.search(r'<([^>]+)>;\s*rel="next"', r.headers.get("Link") or "")
        url = m.group(1) if m else None
    return items

top = [x["path"].split("/")[-1] for x in get(f"https://huggingface.co/api/datasets/{REPO}/tree/main/data") if x["type"] == "directory"]
rows = []
for s in sorted(top):
    try:
        fs = [x for x in get(f"https://huggingface.co/api/datasets/{REPO}/tree/main/data/{s}") if x["path"].endswith(".parquet")]
    except Exception as e:
        rows.append((s, "ошибка: %s" % e, "", 0, 0)); continue
    names = [x["path"].rsplit("/", 1)[1][:-8] for x in fs]
    firsts = sorted(n.split("_")[0] for n in names if "_" in n); lasts = sorted(n.split("_")[-1] for n in names if "_" in n)
    gb = sum(x.get("lfs", x).get("size", 0) for x in fs) / 1e9
    rows.append((s, firsts[0] if firsts else "", lasts[-1] if lasts else "", len(fs), round(gb, 1)))
out = ["# Инструменты набора %s" % REPO, "", "Всего папок: %d" % len(rows), "", "| Инструмент | С | По | Файлов | ГБ |", "|---|---|---|---|---|"]
out += ["| %s | %s | %s | %s | %s |" % r for r in rows]
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
