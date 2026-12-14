"""Check the numbers in README.md and data/numbers.json against the tables.

Adds up the residents in sight from every mesh block (data/tables/mesh_blocks_in_sight.csv), by distance from the
arch and by SA2, and compares them with data/numbers.json and data/tables/sa2_in_sight.csv.

    python scripts/check.py
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
numbers = json.loads((ROOT / "data" / "numbers.json").read_text(encoding="utf-8"))
blocks = list(csv.DictReader((ROOT / "data" / "tables" / "mesh_blocks_in_sight.csv").open(encoding="utf-8")))
sa2 = {r["name"]: r for r in csv.DictReader((ROOT / "data" / "tables" / "sa2_in_sight.csv").open(encoding="utf-8"))}

failed = []


def check(name, got, want, tol=1.0):
    ok = abs(got - want) <= tol
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {got:,.1f} (expected {want:,.1f})")
    if not ok:
        failed.append(name)


persons = sum(int(r["persons"]) for r in blocks)
in_sight = sum(float(r["persons_in_sight"]) for r in blocks)
check("mesh blocks", len(blocks), numbers["residents"]["blocks"], 0)
check("residents within 10 km", persons, numbers["residents"]["persons"], 0)
check("residents in sight", in_sight, numbers["residents"]["in_sight"], 2)
check("share in sight (%)", 100 * in_sight / persons, numbers["residents"]["share_pct"], 0.05)

for ring in numbers["rings"]:
    rows = [r for r in blocks if float(r["dist_km"]) <= ring["km"]]
    check(f"within {ring['km']} km: residents", sum(int(r["persons"]) for r in rows), ring["persons"], 50)
    check(f"within {ring['km']} km: in sight", sum(float(r["persons_in_sight"]) for r in rows), ring["in_sight"], 50)

by_sa2 = defaultdict(lambda: [0, 0.0])
for r in blocks:
    by_sa2[r["sa2_name"]][0] += int(r["persons"])
    by_sa2[r["sa2_name"]][1] += float(r["persons_in_sight"])
for top in numbers["top_sa2"]:
    p, s = by_sa2[top["sa2"]]
    check(f"{top['sa2']}: in sight", s, top["in_sight"], 2)
    check(f"{top['sa2']}: table", float(sa2[top["sa2"]]["in_sight"]), top["in_sight"], 1)

print()
if failed:
    print(f"{len(failed)} check(s) failed")
    sys.exit(1)
print("Every number checks out.")
