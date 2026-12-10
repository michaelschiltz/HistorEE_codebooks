#!/usr/bin/env python3
"""Check the RD-test re-test table: python3 scripts/check_test_table.py proposed-of/TEST-residual-default-retest-2026-10-22.csv"""
import csv, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
path = Path(sys.argv[1])
raw = path.read_bytes()
errs = []
if b"\r" in raw:
    errs.append("CR found: line endings must be LF")
header = (root / "TEST-TABLE-HEADER.csv").read_text(encoding="utf-8").strip().split(",")
rows = list(csv.DictReader(raw.decode("utf-8").splitlines()))
if rows and list(rows[0].keys()) != header:
    errs.append("header differs from TEST-TABLE-HEADER.csv")
voc = {r["code"]: r for r in csv.DictReader(open(root / "vocabularies/loss_mitigation_characteristic.csv", encoding="utf-8"))}
allowed = {c: set(voc[c]["allowed_values"].split("|")) for c in ["RB3", "LS1", "LS3", "CN3", "GV1"]}
allowed["RD-test"] = {"fund", "all-members", "standing-subgroup", "officers", "deferred"}
IDS = {f"M{i:02d}" for i in range(1, 12)} | {"A03", "A04", "A05", "A06", "A07", "T01", "T02", "T03"}
seen = set()
for n, r in enumerate(rows, 2):
    k, c, v = r["id"], r["char_id"], r["value"]
    if k not in IDS: errs.append(f"line {n}: id {k} is not in scope")
    if c not in allowed: errs.append(f"line {n}: char_id {c} not under test"); continue
    if (k, c) in seen: errs.append(f"line {n}: duplicate {k}/{c}")
    seen.add((k, c))
    if v in (".NR", ".NA"):
        for f in ("confidence", "articulation"):
            if r[f] != v: errs.append(f"line {n}: {f} must be {v} when value is {v}")
        if v == ".NA":
            for f in ("source_ref", "source_lang"):
                if r[f] != ".NA": errs.append(f"line {n}: {f} must be .NA when value is .NA")
    else:
        if v not in allowed[c]: errs.append(f"line {n}: {c}={v} not in allowed values")
        if r["confidence"] not in ("high", "medium", "low"): errs.append(f"line {n}: bad confidence")
        if r["articulation"] not in ("articulated", "analyst-imposed"): errs.append(f"line {n}: bad articulation")
    if not r["notes"].strip(): errs.append(f"line {n}: empty note")
    if not r["place_as_printed"].strip(): errs.append(f"line {n}: place_as_printed blank (write 'not printed')")
    if not r["coder_model"] or not r["coder_effort"]: errs.append(f"line {n}: coder_model/effort blank")
missing = {(k, c) for k in IDS for c in allowed} - seen
for k, c in sorted(missing): errs.append(f"missing cell {k}/{c}")
print("\n".join(errs) if errs else f"OK: {len(rows)} cells, 19 rulebooks x 6 characteristics")
sys.exit(1 if errs else 0)
