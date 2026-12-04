#!/usr/bin/env python3
"""Copy a session's zip or folder into records/ without ever replacing a file.

records/ is append-only: a record is succeeded, never rewritten (records/README.md).
On 2026-12-03 two adjudication zips were extracted into records/ by hand. Each carried a
top-level file named like an existing record, and the extraction replaced it:
the scope-and-conventions file once, then seven files of the first adjudication
(records/CORRECTIONS-geniza-partnership-rulings-overwrite-2026-12-04.md). This script
is the safe way in.

    python scripts/import_bundle.py SOURCE [--dest records] [--dry-run]

SOURCE is a .zip or a directory. Every file is copied to the same relative path under
--dest, byte for byte (records/ files go in exactly as received). Before anything is
written, every target is checked:

  - absent                 -> copied;
  - present, same bytes    -> skipped and reported (an earlier import of the same file);
  - present, other bytes   -> REFUSED: nothing at all is written, and the clashing names
                              are listed. Rename the new file as a successor (`-v2`, or a
                              new date) and import again;
  - an absolute path or `..` in a zip member -> REFUSED.

Standard library only. Exit 1 on refusal.
"""
import argparse
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent


def members(src):
    if src.is_dir():
        for f in sorted(p for p in src.rglob("*") if p.is_file()):
            yield f.relative_to(src).as_posix(), f.read_bytes
    elif zipfile.is_zipfile(src):
        z = zipfile.ZipFile(src)
        for i in z.infolist():
            if i.is_dir() or i.filename.startswith("__MACOSX/") or i.filename.endswith(".DS_Store"):
                continue
            yield i.filename, (lambda i=i: z.read(i))
    else:
        sys.exit(f"import_bundle: {src} is neither a directory nor a zip")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", type=Path)
    ap.add_argument("--dest", type=Path, default=ROOT / "records")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    plan, same, clash, bad = [], [], [], []
    for name, read in members(a.source):
        p = PurePosixPath(name)
        if p.is_absolute() or ".." in p.parts:
            bad.append(name)
            continue
        target = a.dest / Path(*p.parts)
        data = read()
        if target.exists():
            (same if target.read_bytes() == data else clash).append(name)
        else:
            plan.append((target, data))

    for n in bad:
        print(f"REFUSED unsafe path: {n}")
    for n in clash:
        print(f"REFUSED exists with other bytes: {a.dest.name}/{n}")
    if bad or clash:
        print("import_bundle: nothing written. Give the new files successor names and import again.")
        return 1
    for n in same:
        print(f"skip (identical): {a.dest.name}/{n}")
    for target, data in plan:
        print(f"{'would copy' if a.dry_run else 'copy'}: {target.relative_to(a.dest.parent)}")
        if not a.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            with open(target, "xb") as fh:  # "x": fail rather than replace, even in a race
                fh.write(data)
    print(f"{len(plan)} {'to copy' if a.dry_run else 'copied'}, {len(same)} identical skipped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
