#!/usr/bin/env python3
"""Krippendorff's alpha (nominal) per characteristic, from the blind re-codings.

Ruled by MS on 2026-12-09 (ruling 2 of records/RULINGS-instrument-gaps-2026-12-09.md;
logbook 1, 2026-12-09 (iv)). Writes logbook/4-appendix-agreement.csv, which is generated:
never edit it by hand. `--check` writes nothing and fails if the file is stale.

What is measured, and what is not:

  * Only re-codings with condition = blind enter. An open re-coding is made knowing the
    value it re-examines (the nv-token pass of 2026-12-09 is one), so it is a correction,
    not a second rating, and counting it would inflate agreement.
  * Each blind re-coding is one unit with two ratings: the live value when the re-coding
    was fixed (`value_at_recoding`) and the re-coded `value`. Two re-codings of one cell
    are two units.
  * Two alphas per characteristic. `alpha_tokens` treats every missingness token as a
    category, because `.NR` against `0` is exactly the disagreement the census most needs
    to see. `alpha_values` keeps only units where both ratings are substantive values,
    and so measures agreement on what the state is, given that both coders found one.
  * A blind re-coding may read different evidence from the coding it re-examines (a
    primary pass against a secondary coding). Its disagreements then measure the evidence
    as well as the rater (vault: "Hold the rater fixed and vary the evidence"). The
    `source_class` counts are printed so that a reader can see which kind of pass a
    figure rests on. No threshold is declared; none is implied.
  * alpha is undefined, and printed empty, when every rating in the stratum falls in one
    category (no expected disagreement), or when there are no units.

Standard library only, deterministic, no wall-clock dependency.

Usage:
    python3 scripts/agreement.py           # write logbook/4-appendix-agreement.csv
    python3 scripts/agreement.py --check   # fail if the committed file is stale
"""

import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "logbook" / "4-appendix-agreement.csv"
DATASETS = ["organizational_forms", "loss_mitigation_forms"]
MISSING = {"", ".NR", ".IL", ".NA", ".TI", ".NV"}
FIELDS = ["dataset", "char_id", "units", "disagree", "alpha_tokens",
          "units_values", "alpha_values", "source_class", "passes"]


def alpha_nominal(pairs):
    """Krippendorff's alpha, nominal metric, for units of exactly two ratings each."""
    o = Counter()
    for a, b in pairs:
        o[(a, b)] += 1
        o[(b, a)] += 1
    n_c = Counter()
    for (c, _k), v in o.items():
        n_c[c] += v
    n = sum(n_c.values())
    if n < 2:
        return None
    observed = sum(v for (c, k), v in o.items() if c != k)
    expected = sum(n_c[c] * n_c[k] for c in n_c for k in n_c if c != k) / (n - 1)
    if expected == 0:
        return None
    return 1 - observed / expected


def fmt(x):
    return "" if x is None else f"{x:.3f}"


def rows_for(dataset):
    path = ROOT / "datasets" / dataset / "recodings.csv"
    with open(path, encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r["condition"] == "blind"]


def build():
    out = []
    for ds in DATASETS:
        by_char = defaultdict(list)
        for r in rows_for(ds):
            by_char[r["char_id"]].append(r)
        strata = sorted(by_char.items()) + [("ALL", [r for rs in by_char.values() for r in rs])]
        for char, rs in strata:
            pairs = [(r["value_at_recoding"], r["value"]) for r in rs]
            vals = [(a, b) for a, b in pairs if a not in MISSING and b not in MISSING]
            classes = Counter(r.get("source_class", "") or "blank" for r in rs)
            passes = sorted({r["pass"] for r in rs})
            out.append({
                "dataset": ds,
                "char_id": char,
                "units": len(pairs),
                "disagree": sum(a != b for a, b in pairs),
                "alpha_tokens": fmt(alpha_nominal(pairs)),
                "units_values": len(vals),
                "alpha_values": fmt(alpha_nominal(vals)),
                "source_class": "; ".join(f"{k} {v}" for k, v in sorted(classes.items())),
                "passes": "; ".join(passes),
            })
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="write nothing; fail if stale")
    a = ap.parse_args()
    text = build()
    if a.check:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print(f"{OUT.relative_to(ROOT)} is stale: run python3 scripts/agreement.py", file=sys.stderr)
            return 1
        print(f"{OUT.relative_to(ROOT)} current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({text.count(chr(10)) - 1} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
