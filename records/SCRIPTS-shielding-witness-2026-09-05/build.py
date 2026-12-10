#!/usr/bin/env python3
"""Assemble the proposed rows CSV with placeholder record ids, in the dataset's
column order, and check every value against the vocabulary's allowed_values."""
import csv
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gen_dsc
import gen_ant

COLS = ["record_id", "type_id", "char_id", "value", "confidence", "articulation",
        "source_ref", "source_lang", "coder", "source_read", "reviewed_by",
        "review_status", "notes"]

CHAR_ORDER = ["LP1", "LP2", "LP3", "AP1", "AP2", "AP3", "AP4", "TS1", "TS2", "TS3",
              "TS4", "CI1", "CI2", "CI3", "CI4", "LR1", "LR2", "LR3", "LR4", "LR5",
              "LR6", "MG1", "MG2", "MG3", "MG4", "FP1", "FP2", "FP3", "FP4",
              "CF1", "CF2", "CF3"]


def ascii_only(s):
    """Match the repo's existing vocabulary/notes practice: plain ASCII, straight
    quotes. Spanish quotations are transliterated, which is recorded in the notes
    file as a deliberate choice."""
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.replace("’", "'").replace("‘", "'") \
            .replace("“", "'").replace("”", "'") \
            .replace("–", "-").replace("—", "-").replace(" ", " ")



DISC = (" EMPTY-VALUE DISCLOSURE: the allowed values with no instance in the census were "
        "recomputed from vocabularies/organizational_form_characteristic.csv and data.csv on "
        "2026-09-05, AFTER all 64 cells of this batch were written and fixed, and before these "
        "notes were finalised. {what} The computation did not change this cell; the notes file "
        "carries the full disclosure and the list.")

PATCH = {
 "LR2": DISC.format(what="'attenuated' has no instance on LR2 anywhere in the census, and it is the value the alternative reading recorded above would take."),
 "LR3": DISC.format(what="'P' has no instance on LR3 anywhere in the census."),
 "LR4": DISC.format(what="'P' has no instance on LR4 anywhere in the census."),
 "TS4": DISC.format(what="'1' has no instance on TS4 anywhere in the census, so a coder minded to fill an empty cell would be tempted here; that is a reason for more caution, not for coding."),
 "AP4": DISC.format(what="'0' and 'P' have no instance on AP4 anywhere in the census - the state AP4's own vocabulary definition already declares in terms."),
 "MG3": DISC.format(what="'P' has no instance on MG3 anywhere in the census."),
 "TS1": (" FALSIFICATION RECORDED, AND THE ORDER MATTERS: no form in this census had taken TS1=P "
         "before this batch - the coded values were 1, 0 and .NR only. This P was written from "
         "Televantos and only afterwards found to be new. The empty-value recompute that "
         "established it was run AFTER all 64 cells were fixed; see the notes file."),
}

rows = gen_dsc.ROWS + gen_ant.ROWS
by_type = {}
for r in rows:
    by_type.setdefault(r["type_id"], {})[r["char_id"]] = r

ordered = []
n = 0
for t in ("deed_of_settlement_company", "compagnie_antwerpen"):
    assert set(by_type[t]) == set(CHAR_ORDER), \
        f"{t}: missing {set(CHAR_ORDER) - set(by_type[t])}, extra {set(by_type[t]) - set(CHAR_ORDER)}"
    for c in CHAR_ORDER:
        n += 1
        r = dict(by_type[t][c])
        r["record_id"] = f"OF-XXXX-{n:02d}"
        r["notes"] = ascii_only(r["notes"] + PATCH.get(c, ""))
        ordered.append(r)

out = Path(sys.argv[1])
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    for r in ordered:
        w.writerow({k: r[k] for k in COLS})

# ---- hand sweep: value against allowed_values, with .NA / .NR propagation ----
vocab = Path(sys.argv[2])
chars = {r["code"]: r for r in csv.DictReader(vocab.open(encoding="utf-8"))}
MISSING = {".NR", ".IL", ".NA"}
bad = 0
for r in ordered:
    spec = chars[r["char_id"]]["allowed_values"].strip()
    permitted = set(spec.split("|")) | MISSING
    if r["value"] not in permitted:
        print(f"  BAD VALUE {r['record_id']} {r['type_id']} {r['char_id']}="
              f"{r['value']!r} not in {sorted(permitted)}")
        bad += 1
    # propagation: .NA and .NR must carry through the dependent metadata fields
    if r["value"] in (".NA", ".NR"):
        for f in ("confidence", "articulation", "source_ref", "source_lang", "source_read"):
            if r[f] != r["value"]:
                print(f"  PROPAGATION {r['record_id']} {r['char_id']}: value="
                      f"{r['value']} but {f}={r[f]!r}")
                bad += 1
    else:
        if r["confidence"] not in ("high", "medium", "low"):
            print(f"  BAD confidence {r['record_id']}: {r['confidence']!r}"); bad += 1
        if r["articulation"] not in ("articulated", "analyst-imposed"):
            print(f"  BAD articulation {r['record_id']}: {r['articulation']!r}"); bad += 1
        if r["source_lang"] not in ("ja", "nl", "de", "fr", "en", "es", "he", "arc",
                                    "ar", "la", "it", "tr", "pl", "pt"):
            print(f"  BAD source_lang {r['record_id']}: {r['source_lang']!r}"); bad += 1
        if r["source_read"] not in ("full", "partial", "none", "unknown"):
            print(f"  BAD source_read {r['record_id']}: {r['source_read']!r}"); bad += 1
        if r["articulation"] == "articulated" and r["source_ref"] in ("[verify]", ".NR", ""):
            print(f"  ARTICULATED WITHOUT CITATION {r['record_id']}"); bad += 1
    if r["review_status"] not in ("unreviewed", "source-checked", "coding-checked", "disputed"):
        print(f"  BAD review_status {r['record_id']}"); bad += 1
    if not r["reviewed_by"] or not r["coder"] or not r["record_id"]:
        print(f"  EMPTY REQUIRED FIELD {r['record_id']}"); bad += 1

for t in ("deed_of_settlement_company", "compagnie_antwerpen"):
    cells = by_type[t]
    sub = sum(1 for c in CHAR_ORDER if cells[c]["value"] not in MISSING)
    nrs = sum(1 for c in CHAR_ORDER if cells[c]["value"] == ".NR")
    nas = sum(1 for c in CHAR_ORDER if cells[c]["value"] == ".NA")
    art = sum(1 for c in CHAR_ORDER if cells[c]["articulation"] == "articulated")
    print(f"  {t}: {sub} substantive, {nrs} .NR, {nas} .NA, {art} articulated")

print(f"  hand sweep problems: {bad}")
sys.exit(1 if bad else 0)
