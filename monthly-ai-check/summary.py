#!/usr/bin/env python3
"""Summarise log.csv: how often Reviewell is named / cited, per month, engine and prompt."""
import csv
from collections import defaultdict
from pathlib import Path

here = Path(__file__).parent
rows = list(csv.DictReader(open(here / "log.csv", encoding="utf-8")))
prompts = {r["id"]: r for r in csv.DictReader(open(here / "prompts.csv", encoding="utf-8"))}
if not rows:
    raise SystemExit("log.csv is nog leeg: voeg eerst de metingen van deze maand toe.")

yes = lambda v: v.strip().lower() in {"ja", "yes", "y", "j", "1"}
pct = lambda n, d: f"{100 * n / d:4.0f}%" if d else "   -"
by_month = defaultdict(list)
for r in rows:
    by_month[r["date"][:7]].append(r)

for month in sorted(by_month):
    rs = by_month[month]
    named = sum(yes(r["named"]) for r in rs)
    cited = sum(yes(r["cited"]) for r in rs)
    print(f"\n== {month}: {len(rs)} antwoorden · genoemd {pct(named, len(rs))} · geciteerd {pct(cited, len(rs))}")
    engines = defaultdict(list)
    for r in rs:
        engines[r["engine"].strip().lower()].append(r)
    for e, ers in sorted(engines.items()):
        print(f"   {e:<10} genoemd {pct(sum(yes(r['named']) for r in ers), len(ers))}  geciteerd {pct(sum(yes(r['cited']) for r in ers), len(ers))}  ({len(ers)})")
    print("   per vraag (genoemd/geciteerd over alle systemen):")
    per = defaultdict(list)
    for r in rs:
        per[r["prompt_id"].strip().upper()].append(r)
    for pid in sorted(per):
        prs = per[pid]
        p = prompts.get(pid, {})
        print(f"   {pid} [{p.get('type', '?'):<7}] {sum(yes(r['named']) for r in prs)}/{len(prs)} · {sum(yes(r['cited']) for r in prs)}/{len(prs)}  {p.get('prompt', '')[:70]}")
    urls = [r["our_url"].strip() for r in rs if r["our_url"].strip()]
    if urls:
        print("   geciteerde reviewell.com-pagina's:", ", ".join(sorted(set(urls))))
    rivals = defaultdict(int)
    for r in rs:
        for name in r["top_named"].replace(";", ",").split(","):
            if name.strip():
                rivals[name.strip()] += 1
    if rivals:
        print("   meest genoemd:", ", ".join(f"{k} ({v})" for k, v in sorted(rivals.items(), key=lambda x: -x[1])[:6]))
