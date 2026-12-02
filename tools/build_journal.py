"""Журнал идей: data/ideas_journal.csv.
Одна строка на статью, прошедшую жюри (data/passed_edges.jsonl):
статья -> гипотеза -> какое правило из реестра её проверяло -> статус и результат.
Запуск: python tools/build_journal.py  (ничего не скачивает, только читает репозиторий)."""
import csv, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDGES = os.path.join(ROOT, "data", "passed_edges.jsonl")
REGISTRY = os.path.join(ROOT, "registry", "rules_registry.json")
OUT = os.path.join(ROOT, "data", "ideas_journal.csv")

def short(v, n=300):
    if isinstance(v, (dict, list)):
        v = json.dumps(v, ensure_ascii=False)
    return " ".join(str(v or "").split())[:n]

def main():
    rules = json.load(open(REGISTRY, encoding="utf-8"))["rules"]
    by_url = {}
    for r in rules:
        url = (r.get("source") or {}).get("url")
        if url:
            by_url.setdefault(url, []).append(r)
    rows = []
    for line in open(EDGES, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        e = json.loads(line)
        linked = by_url.get(e.get("url"), [])
        rows.append({
            "год": e.get("published_year", ""),
            "статья": e.get("title", ""),
            "ссылка": e.get("url", ""),
            "тип": e.get("edge_type", ""),
            "гипотеза": short(e.get("formula_and_logic")),
            "тест_автора_вне_выборки": short(e.get("author_oos_metrics"), 200),
            "правила_в_реестре": ";".join(r["id"] for r in linked),
            "статус": ";".join(r.get("status", "") for r in linked) or "не взято в работу",
            "результат": short([r.get("results") for r in linked if r.get("results")], 400),
        })
    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=";")
        w.writeheader()
        w.writerows(rows)
    taken = sum(1 for r in rows if r["правила_в_реестре"])
    print(f"строк: {len(rows)}, взято в работу: {taken}, не взято: {len(rows) - taken}")

if __name__ == "__main__":
    main()
