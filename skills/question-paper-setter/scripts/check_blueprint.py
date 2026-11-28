"""Check a question-paper blueprint: totals by unit, course outcome and Bloom's level.

Usage:
    python check_blueprint.py blueprint.csv --total 100

CSV columns: question,part,unit,co,level,marks,choice_group
For either/or pairs give both rows the same choice_group label; the pair is
counted once (using the first row) because a student answers only one.
Exits with status 1 if the counted total differs from --total.
"""
import argparse
import csv
import sys
from collections import defaultdict


def summarise(rows):
    seen, counted = set(), []
    for r in rows:
        group = (r.get("choice_group") or "").strip()
        if group:
            if group in seen:
                continue
            seen.add(group)
        counted.append(r)
    totals = {k: defaultdict(float) for k in ("unit", "co", "level")}
    for r in counted:
        for k in totals:
            totals[k][r[k].strip()] += float(r["marks"])
    return sum(float(r["marks"]) for r in counted), totals


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--total", type=float, required=True, help="maximum marks for the paper")
    args = ap.parse_args()
    with open(args.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    missing = {"question", "unit", "co", "level", "marks"} - set(rows[0] if rows else {})
    if missing:
        sys.exit(f"missing columns: {', '.join(sorted(missing))}")
    total, totals = summarise(rows)
    for k, label in (("unit", "Unit"), ("co", "CO"), ("level", "Bloom's level")):
        print(f"\nMarks by {label}:")
        for key, marks in sorted(totals[k].items()):
            print(f"  {key:<10} {marks:>6.1f}  ({marks / total:.0%})")
    print(f"\nTotal counted marks: {total:g} (expected {args.total:g})")
    if abs(total - args.total) > 1e-9:
        print("MISMATCH: adjust the blueprint.")
        sys.exit(1)
    print("OK")


def _self_test():
    rows = [
        {"question": "1", "unit": "U1", "co": "CO1", "level": "K1", "marks": "2", "choice_group": ""},
        {"question": "11a", "unit": "U2", "co": "CO2", "level": "K3", "marks": "13", "choice_group": "11"},
        {"question": "11b", "unit": "U2", "co": "CO2", "level": "K3", "marks": "13", "choice_group": "11"},
    ]
    total, totals = summarise(rows)
    assert total == 15 and totals["unit"]["U2"] == 13 and totals["level"]["K1"] == 2


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        _self_test()
        print("self-test passed")
    else:
        main()
