#!/usr/bin/env python3
"""Write a sha256 manifest of a directory, with its uncommitted classes declared in its header.

A records/MANIFEST-*.sha256 says "these are the bytes the session worked from", and
check_counts.py C8 checks every entry against the tracked tree. Files that are never
committed (third-party source text, page images) or not committed yet (a holdback list
before its replication) must be declared, with a reason, when the manifest is written:
a manifest is a record, so it cannot be amended afterwards. Until 2026-12-04 no manifest
did this, and the geniza-partnership pass put 316 C8 failures into the tree
(logbook 3, 2026-12-04).

    python scripts/write_manifest.py DIR OUT \\
        [--note "free text for the header"] \\
        [--uncommitted "GLOB | reason"] ... \\
        [--withheld "GLOB | reason, naming the event at which the files are committed"] ...

Entries are "<sha256>  ./<path>", sorted, the format of `sha256sum` and of every manifest
already in records/. GLOB is matched against that "./<path>" name (fnmatch: `*` crosses
`/`). The script refuses a declaration without a reason, a declaration that matches no
entry, and an OUT that already exists: a manifest is written once.

Standard library only. Writes OUT and nothing else.
"""
import argparse
import fnmatch
import hashlib
import sys
from pathlib import Path


def decl(kind, s):
    glob, sep, reason = s.partition("|")
    glob, reason = glob.strip(), reason.strip()
    if not sep or not glob or not reason:
        sys.exit(f"write_manifest: --{kind} needs 'GLOB | reason', got {s!r}")
    return kind, glob, reason


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--note", action="append", default=[])
    ap.add_argument("--uncommitted", action="append", default=[])
    ap.add_argument("--withheld", action="append", default=[])
    a = ap.parse_args()

    if a.out.exists():
        sys.exit(f"write_manifest: {a.out} exists; a manifest is written once, never replaced")
    if not a.dir.is_dir():
        sys.exit(f"write_manifest: {a.dir} is not a directory")
    decls = [decl("uncommitted", s) for s in a.uncommitted] + [decl("withheld", s) for s in a.withheld]

    out_res = a.out.resolve()
    entries = []
    for f in sorted(p for p in a.dir.rglob("*") if p.is_file() and p.resolve() != out_res):
        name = "./" + f.relative_to(a.dir).as_posix()
        entries.append((hashlib.sha256(f.read_bytes()).hexdigest(), name))

    for kind, glob, _ in decls:
        if not any(fnmatch.fnmatchcase(n, glob) for _, n in entries):
            sys.exit(f"write_manifest: --{kind} {glob!r} matches no entry")

    head = [f"# {n}" for n in a.note] + [f"# {k}: {g} | {r}" for k, g, r in decls]
    body = [f"{h}  {n}" for h, n in entries]
    a.out.write_text("\n".join(head + body) + "\n", encoding="utf-8")
    counts = {k: sum(any(fnmatch.fnmatchcase(n, g) for kk, g, _ in decls if kk == k) for _, n in entries)
              for k in ("uncommitted", "withheld")}
    print(f"wrote {a.out}: {len(entries)} entries; {counts['uncommitted']} declared uncommitted, "
          f"{counts['withheld']} withheld")


if __name__ == "__main__":
    main()
