#!/usr/bin/env python3
"""Apply the fraterna/compagnia batch of 2026-08-31 to HistorEE_codebooks.

Run from the repository root. It touches four tracked files:

  datasets/organizational_forms/data.csv          + 64 rows, OF-0580..OF-0643
  vocabularies/organizational_form_type.csv       2 rows replaced in place
  logbook/1. database architecture.md             + 1 entry at the top
  logbook/2. data inclusion and exclusion.md      + 1 entry at the top
  logbook/5. quality and nature of sources.md     + 1 entry at the top

It reads its inputs from proposed-of/ and proposed/, which are gitignored.
IT DOES NOT RUN git, DOES NOT REGENERATE codebook.md OR views/, AND DOES NOT
BUMP THE DATAPACKAGE VERSION. Those are yours; the script prints what is left.

Every precondition is checked before anything is written. If a check fails the
script exits non-zero having changed nothing. Re-running after a successful
apply aborts on the "already applied" check rather than duplicating rows.

    python3 proposed/apply-fraterna-compagnia-2026-08-31.py            # dry run
    python3 proposed/apply-fraterna-compagnia-2026-08-31.py --write    # apply
"""
import csv, re, sys, os, shutil

WRITE = "--write" in sys.argv

DATA  = "datasets/organizational_forms/data.csv"
TYPES = "vocabularies/organizational_form_type.csv"
PROP  = "proposed-of/proposed-fraterna-compagnia-2026-08-31.csv"
PTYPE = "proposed-of/proposed-type-rows-fraterna-compagnia-2026-08-31.csv"
LOGD  = "proposed/logbook-draft-fraterna-compagnia-2026-08-31.md"

LOGBOOKS = {
    "logbook/1. database architecture.md":      "logbook/1.",
    "logbook/2. data inclusion and exclusion.md": "logbook/2.",
    "logbook/5. quality and nature of sources.md": "logbook/5.",
}

def die(msg):
    print("ABORT: " + msg, file=sys.stderr)
    sys.exit(1)

def rd(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.reader(fh))

# ---------------------------------------------------------------- preconditions
for p in (DATA, TYPES, PROP, PTYPE, LOGD, *LOGBOOKS):
    if not os.path.exists(p):
        die(f"{p} not found. Run from the repository root, with proposed-of/ and "
            f"proposed/ copied in from the bundle.")

data, prop = rd(DATA), rd(PROP)
if data[0] != prop[0]:
    die("data.csv header does not match the proposal header.\n"
        f"  repo:     {data[0]}\n  proposal: {prop[0]}")

existing = {r[0] for r in data[1:]}
incoming = [r[0] for r in prop[1:]]
if existing & set(incoming):
    die(f"{len(existing & set(incoming))} record_ids already in data.csv "
        "(e.g. " + sorted(existing & set(incoming))[0] + "). Already applied?")

nums = sorted(int(r[0][3:]) for r in data[1:] if re.fullmatch(r"OF-\d{4}", r[0]))
nxt = nums[-1] + 1
first = int(incoming[0][3:])
if first != nxt:
    die(f"record_id mismatch. data.csv ends at OF-{nums[-1]:04d}, so the next free "
        f"id is OF-{nxt:04d}, but the proposal starts at {incoming[0]}.\n"
        f"       The batch was numbered against the bundle's copy. Renumber the "
        f"proposal from OF-{nxt:04d} before applying, or say so and I will.")
if incoming != [f"OF-{n:04d}" for n in range(first, first + len(incoming))]:
    die("proposal record_ids are not contiguous.")

coded = {r[1] for r in data[1:]}
for t in ("fraterna", "compagnia"):
    if t in coded:
        die(f"{t} already has rows in data.csv. This batch is a FIRST coding.")

types, ptypes = rd(TYPES), rd(PTYPE)
if types[0] != ptypes[0]:
    die("type vocabulary header does not match the proposal header.")
tcodes = {r[0] for r in types[1:]}
for r in ptypes[1:]:
    if r[0] not in tcodes:
        die(f"type code {r[0]} is not in {TYPES}; this batch replaces rows, "
            "it does not add them.")

# logbook draft: split on the "## FOR `logbook/N. ...`" wrappers
draft = open(LOGD, encoding="utf-8").read()
chunks = re.split(r"^## FOR `([^`]+)`\s*$", draft, flags=re.M)[1:]
entries = {}
for name, body in zip(chunks[0::2], chunks[1::2]):
    body = body.strip()
    body = re.sub(r"^---\s*$", "", body, flags=re.M).strip()
    # the draft writes entry headings at ###; a logbook entry is ##
    body = re.sub(r"^###(#*) ", r"##\1 ", body, flags=re.M)
    entries[name] = body
for path, prefix in LOGBOOKS.items():
    hits = [k for k in entries if k.startswith(prefix)]
    if len(hits) != 1:
        die(f"expected exactly one draft section for {prefix}, found {hits}")
    entries[path] = entries.pop(hits[0])
    if not entries[path].startswith("## 2026-08-31"):
        die(f"draft section for {path} does not begin with a '## 2026-08-31' heading")

print(f"preconditions OK")
print(f"  data.csv          {len(data)-1} rows, ends OF-{nums[-1]:04d} -> +{len(prop)-1} "
      f"rows ({incoming[0]}..{incoming[-1]}) = {len(data)-1+len(prop)-1}")
print(f"  type vocabulary   replace {', '.join(r[0] for r in ptypes[1:])}")
for path in LOGBOOKS:
    print(f"  {path:46s} insert {len(entries[path].splitlines())} lines at top")

if not WRITE:
    print("\ndry run - nothing written. Re-run with --write to apply.")
    sys.exit(0)

# ---------------------------------------------------------------------- write
for p in (DATA, TYPES, *LOGBOOKS):
    shutil.copy2(p, p + ".pre-fc-2026-08-31")

with open(DATA, "a", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    for r in prop[1:]:
        w.writerow(r)

repl = {r[0]: r for r in ptypes[1:]}
out = [types[0]] + [repl.get(r[0], r) for r in types[1:]]
with open(TYPES, "w", newline="", encoding="utf-8") as fh:
    csv.writer(fh, quoting=csv.QUOTE_MINIMAL, lineterminator="\n").writerows(out)

for path in LOGBOOKS:
    lines = open(path, encoding="utf-8").read().split("\n")
    i = next((n for n, l in enumerate(lines) if l.startswith("## ")), len(lines))
    lines[i:i] = entries[path].split("\n") + ["", ""]
    open(path, "w", encoding="utf-8").write("\n".join(lines))

print("\nwritten. Originals kept beside each file as *.pre-fc-2026-08-31 "
      "(delete them before committing).")
print("""
STILL TO DO, and none of it is done here:
  python3 scripts/check_vocabularies.py
  python3 -m frictionless validate datasets/organizational_forms/datapackage.json
  python3 scripts/check_dependence.py datasets/organizational_forms
  python3 scripts/build_codebook.py datasets/organizational_forms   # REGENERATE, it is stale
  python3 scripts/build_views.py --component entity-shielding       # and each committed view
Then decide whether this data-only batch bumps the datapackage version
(CONTRIBUTING sec.5 ties the bump to SCHEMA growth; nothing schematic changed here),
and commit yourself - this script never runs git.""")
