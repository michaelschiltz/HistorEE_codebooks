#!/usr/bin/env python3
"""Count audit of the batch record: nothing dropped, nothing added, nothing orphaned.

A pass that prints DONE can still have lost rows -- a parse failure, a rate
limit, a successor file built from a filter that missed something. The log
says nothing; only the counts do. This script checks the counts that the
tracked record makes checkable, and checks nothing else.

  C1  instances -> corpus     every instance names an act that is in its corpus
                              census, in the same volume.
  C2  instance identity       instance ids are unique.
  C3  instances <-> codings   every coded row names an instance that exists, and
                              every instance carries at least one coded row,
                              except an instance assigned to `neither` whose
                              instance row has no blank field: it was read in
                              full and evidences no characteristic (ruled by MS,
                              records/RULINGS-count-audit-2026-11-15.md).
  C4  coded rows              no blank `state`; no articulated state (anything
                              but .NR, .IL, .NA) without a quote; no repeated
                              (instance, characteristic) pair.
  C5  successors              a successor record keeps its predecessor's set of
                              keys exactly. A correction changes fields, not
                              membership; a membership change (an act split in
                              two) is declared below with the record that makes it.
  C6  registration            every census, instance and coding file
                              in records/ is named below, as current, superseded
                              or standalone. An unregistered file fails, so a new
                              successor cannot be skipped by this script unseen.
  C7  blind scope             every cell in a bundle's cells-in-scope.csv exists
                              in data.csv with the same form and characteristic,
                              and its blind recoding id exists in recodings.csv.
  C8  manifests               every hash in a MANIFEST-*.sha256 is the hash of a
                              tracked file, under any name, or is excepted with
                              its reason. Source PDFs under ./sources/ are never
                              committed (records/README.md) and are excepted as a
                              class. Any other class is DECLARED, with a reason:
                              in the manifest's own header, written when the
                              manifest is (scripts/write_manifest.py), or, for a
                              manifest committed before declarations existed, in
                              MANIFEST_CLASSES below. `uncommitted` entries are
                              excepted; `withheld` entries (to be committed at a
                              stated event, such as a replication) are excepted
                              and reported as warnings until then. A declaration
                              without a reason fails.
  C9  quoted hashes           every sha256 quoted in backticks in records/*.md,
                              logbook/*.md or CHANGELOG.md is the hash of a
                              tracked file, or of a manifest entry excepted
                              under C8 (a source PDF or a declared class). A
                              bundle manifest's "Skills shipped" line quotes a
                              digest over a skill folder and is not checked.

"Tracked" means in Git's index, read from .git/index without running Git, so
that a pre-commit run checks what is staged and a local run agrees with CI. A
file lying in the tree but not staged does not count. Where there is no index
(a deposit unpacked from Zenodo) or with --worktree, every file on disk outside
proposed*/ counts, as before 2026-12-04.
  C10 sample -> instances     where the census marks its sample, every sampled act
                              has an instance and every instance's act is sampled.

The pass list is explicit rather than inferred, for the reason
check_dependence.py keeps its blocking values explicit: which file is current
is a decision, not a pattern. C6 is what keeps the explicit list honest.

records/ is read, never written (records/README.md).

Usage:  python scripts/check_counts.py [--worktree]
Exit:   1 if any check fails, else 0.
"""
import csv
import fnmatch
import hashlib
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REC = ROOT / "records"
MISSING = {".NR", ".IL", ".NA", ".TI", ".NV"}
ROMAN = {"I": "1", "II": "2", "III": "3", "IV": "4"}

# --- Passes ---------------------------------------------------------------
# corpus_key / instance_key name the act number in each file; vol names the
# volume column where both files carry one (values compared through ROMAN).
# id_col / id_prefix: where the instance file has no instance_id column, the id
# is id_prefix + the value of id_col (geniza-partnership keys on pgpid, and its
# INSTANCE-CHARS file writes PGPID-<n>; added 2026-12-03).
PASSES = [
    {
        "name": "venetian-pass",
        "corpus": "CORPUS-morozzo-lombardo-2026-11-05-ii.csv",
        "corpus_key": "act",
        "instances": "INSTANCES-venetian-pass-2026-11-05-ii.csv",
        "instance_key": "act_no",
        "vol": "vol",
        "chars": "INSTANCE-CHARS-venetian-pass-2026-10-25.csv",
    },
    {
        "name": "comanda-primary",
        "corpus": "act-census-2026-11-03.csv",
        "corpus_key": "doc_no",
        "instances": "instances-2026-12-18.csv",
        "instance_key": "doc_no",
        "chars": "instance-chars-2026-11-03.csv",
        # C10: census rows in the sample, by the census's own column.
        "sample": ("in_sample", {"mod3", "directed", "non-contract"}),
    },
    {
        # Two editions (Cassinese, Scriba); no census file was built for them.
        "name": "commenda-primary",
        "corpus": None,
        "instances": "INSTANCES-commenda-primary-2026-09-28.csv",
        "chars": "INSTANCE-CHARS-commenda-primary-2026-09-28.csv",
    },
    {
        # One normative text read by paragraph (Hevia 1629, lib. I, cap. 3): an
        # instance is a paragraph, not a document, and no corpus file exists.
        # A paragraph with no coded row is marked bears_on_row=no, not assigned to
        # `neither` (records/NOTES-compania-castilla-operator-2026-12-01.md, S4).
        "name": "compania-castilla",
        "corpus": None,
        "instances": "INSTANCES-compania-castilla-2026-12-01.csv",
        "chars": "INSTANCE-CHARS-compania-castilla-2026-12-01.csv",
        "no_row": ("bears_on_row", "no"),
        # A paragraph may carry two quotations for one characteristic (same state).
        "repeat_same_state": True,
        # Paragraphs that bear on the row but on no characteristic, and why.
        "no_row_except": {"HB3-§14": "custom stands between pact and statute: a caveat on every "
                          "cell, entered in the type row, not a characteristic reading"},
    },
    {
        # 67 Cairo Geniza legal documents from the Princeton Geniza Project's
        # digital editions; one row per document, keyed by pgpid, no corpus file
        # (the PGP export is the corpus: records/NOTES-geniza-partnership-operator-2026-12-03.md).
        # A document read in full with no coded row is marked assigned=n (C1, A10).
        "name": "geniza-partnership",
        "corpus": None,
        "instances": "INSTANCES-geniza-partnership-2026-12-03.csv",
        "id_col": "pgpid",
        "id_prefix": "PGPID-",
        "chars": "INSTANCE-CHARS-geniza-partnership-2026-12-03.csv",
        "no_row": ("assigned", "n"),
        "no_row_except": {"PGPID-1421": "assigned, and one instance with PGPID 2180 under C10 "
                          "(a scribal note of the same arrangement); coded there"},
    },
    {
        # Blind first coding of kaijogin (海上銀), 2026-12-08: 40 documents printed by
        # Matsutake 1989a/b, seven Shimai documents (Fukuoka City Museum images), Oka 2001
        # and 2021. One row per loan or document, no corpus file. Rows with no coded
        # characteristic are assigned `neither`, or listed below with their reason
        # (records/NOTES-kaijogin-coding-2026-12-08.md).
        "name": "kaijogin",
        "corpus": None,
        "instances": "INSTANCES-kaijogin-2026-12-08.csv",
        "chars": "INSTANCE-CHARS-kaijogin-2026-12-08.csv",
        "no_row": ("assigned_type", "neither"),
        "no_row_except": {
            **{i: "translation-only: a translation is not a witness of clauses (README C9)"
               for i in ("MT-1", "MT-3", "MT-5", "MT-13", "MT-15", "MT-17", "MT-18", "MT-19",
                         "MT-20", "MT-21", "MT-22a", "MT-26", "MT-28", "MT-30", "MT-31", "MT-32")},
            **{i: "described-only: the loan is known by reference or description, its deed is not in the bundle"
               for i in ("MT-11b", "MT-23", "MT-24b", "MT-25b", "FK-2003B00122b",
                         "OKA21-98", "OKA21-101", "OKA21-113")},
            **{i: "not-a-loan: a petition, letter or order, read for context"
               for i in ("OKA01-2", "OKA01-3", "OKA01-6", "OKA01-7", "OKA01-8")},
            **{i: "other-contract: entrusted silver (kotozutegin type), out of the form's scope"
               for i in ("OKA01-4", "OKA01-5")},
            **{i: "kaijogin, second witness of a loan coded under its other witness (linked_to); counted once"
               for i in ("MT-24", "MT-25", "FK-2003B00122a", "OKA21-110")},
        },
    },
]

# Superseded record -> its successor, and the key whose set must be kept.
SUCCESSORS = [
    ("CORPUS-morozzo-lombardo-2026-10-25.csv", "CORPUS-morozzo-lombardo-2026-11-05.csv", "act"),
    ("CORPUS-morozzo-lombardo-2026-11-05.csv", "CORPUS-morozzo-lombardo-2026-11-05-ii.csv", "act"),
    ("INSTANCES-venetian-pass-2026-10-25.csv", "INSTANCES-venetian-pass-2026-11-05.csv", "instance_id"),
    ("INSTANCES-venetian-pass-2026-11-05.csv", "INSTANCES-venetian-pass-2026-11-05-ii.csv", "instance_id"),
    ("act-census-2026-10-27.csv", "act-census-2026-11-03.csv", "doc_no"),
    ("instances-2026-10-27.csv", "instances-2026-11-03.csv", "instance_id"),
    ("instances-2026-11-03.csv", "instances-2026-12-18.csv", "instance_id"),  # date census, 2026-12-18
]

# Membership changes a successor may make, each with the record that makes it.
SUCCESSOR_ADDS = {
    "instances-2026-11-03.csv": ({"CMD-174-2", "CMD-204-2", "CMD-217-2"},
        "three acts split in two (records/CORRECTIONS-madurell-translation-2026-11-03.md)"),
}

# Records that belong to no pass with instances, and why.
STANDALONE = {
    "CORPUS-she-associations-2026-10-13.csv": "census of Yamamoto IV(A); no instance pass has been run on it",
    "TYPE-CENSUS-commenda-primary-2026-09-28.csv": "type census of the pass; rows are types, not instances",
    "TYPE-CENSUS-venetian-pass-2026-10-25.csv": "type census of the pass; rows are types, not instances",
    "instance-chars-2026-10-27.csv": "codings of 2026-10-27, superseded by instance-chars-2026-11-03.csv with derived rows added",
    "INSTANCES-compania-sevilla-2026-11-19.csv": "deed-level record of the compania-sevilla first coding (ten deeds, Martinez Gijon 1970); cells coded at form level in data.csv, no instance-chars file",
    "INSTANCE-CHARS-DELTA-geniza-partnership-2026-12-03-adjudication.csv": "the five VF1 instance recodes of MS ruling 7 "
        "(state_frozen -> state_adjudicated); the frozen INSTANCE-CHARS file of the pass is untouched and stays its record",
    "INSTANCES-shirka-shutafut-2026-12-04.csv": "unit-level record of the shirka-shutafut first coding (70 printed pages of al-Sarakhsi, Mabsut 11; 60 halakhot of Maimonides); units bear on several forms at once and carry form_addressed/bears_on_row as the pass README fixed them, not form_assigned, so C3 does not apply; cells coded at form level in the proposed rows",
    "INSTANCE-CHARS-shirka-shutafut-2026-12-04.csv": "unit-level readings of the same pass, one row per unit, characteristic, form and quotation (type_id in notes); not unique on (unit, characteristic) by the pass README's design and in part by the coding chat's error (several quotations per unit and form); C4 not applicable until check_counts keys on type_id",
    "INSTANCES-own-goods-2026-12-14.csv": "deed-level record of the blind own-goods coding (91 acts drawn from five passes, "
        "OG1 own capital and OG2 terrain; records/SELECTION-own-goods-2026-12-14.md); its variables are not data.csv "
        "characteristics and it feeds the HistorEE_models record test, so it has no instance-chars file. OG-69 and "
        "OG-77 are one act (records/RULINGS-own-goods-adjudication-2026-12-14.md, ruling 3)",
    "INSTANCES-lanfranco-census-T1-2026-12-14.csv": "deed-level record of the blind Lanfranco census, tomo I "
        "(acts 1-916 and 22 check items; loss variables LN1, FORM, PC, PCT, PCP and own-goods OG1, OG2; "
        "records/NOTES-lanfranco-census-coding-2026-12-14.md); its variables are not data.csv characteristics, "
        "so it has no instance-chars file. Tomo II follows in its own record",
    "INSTANCES-lanfranco-census-T2-2026-12-14.csv": "deed-level record of the blind Lanfranco census, tomo II "
        "(acts 917-1799 and the check items among them; same variables as the T1 record; "
        "records/NOTES-lanfranco-census-coding-T2-2026-12-14.md); no instance-chars file, as for T1",
    "INSTANCES-lanfranco-census-T2S-2026-12-15.csv": "deed-level record of the blind Lanfranco census supplement "
        "(the 96 acts the 2026-12-14 frame left out, records/CORRECTIONS-lanfranco-census-frame-2026-12-15.md; "
        "same variables as T1 and T2; records/NOTES-lanfranco-census-coding-supplement-2026-12-15.md); "
        "no instance-chars file, as for T1",
}

# Registered records whose session is still running: named above so that the commit that
# brings one in needs no edit here, and exempt from the existence check (C6) until then.
# Once the file is in records/ it is checked like any other; remove its line here when it is.
PENDING = set()

# C3: an instance may carry no coded row only if it is assigned to `neither` and
# its instance row is complete -- every field a value, .NR or n/a, none blank --
# so that "read in full, evidences nothing" is distinguishable from "not reached".
# Ruled by MS, 2026-11-15 (records/RULINGS-count-audit-2026-11-15.md, ruling 1).
NO_ROW_FORM = "neither"

# Manifest entries that are legitimately not tracked under their bundle-time hash.
MANIFEST_EXCEPTIONS = {
    ("MANIFEST-commenda-primary-2026-09-28.sha256", "./PRIORS-commenda-primary-2026-09-28.md"):
        "bundle-time copy; the committed priors is records/PRIORS-commenda-primary-2026-09-28.md, "
        "whose hash NOTES-commenda-primary-coding-2026-09-28.md records",
    ("MANIFEST-commenda-secondary-2026-09-28.sha256", "./PRIORS-commenda-secondary-2026-09-28.md"):
        "bundle-time copy; the committed priors is records/PRIORS-commenda-secondary-2026-09-28.md",
}

# Classes of manifest entries that are not committed, for manifests written before
# manifests declared their own (2026-12-04). Records are verbatim, so the declaration
# lives here: {manifest: [(kind, glob, reason)]}. kind is "uncommitted" or "withheld".
# Ruled by MS, 2026-12-04 (R2 of the geniza follow-up ruling sheet; logbook 3, 2026-12-04).
_PGP = ("Princeton Geniza Project digital editions and metadata, CC BY-NC 4.0: outside the "
        "deposit's CC BY 4.0 grant and outside the public-domain rule of 2026-10-25 (records/README.md)")
_HOLD = ("withheld until the replication on the 20 held-back documents: the extract script "
         "regenerates the holdback list from the public PGP commit and seed 20261203")
MANIFEST_CLASSES = {
    "MANIFEST-geniza-partnership-bundle-2026-12-03.sha256": [
        ("uncommitted", "./sources/*",
         "the bundle's source material: " + _PGP + "; Cambridge Digital Library page images, "
         "third-party; and the bundle's own image fetch log, kept with the images"),
    ],
    "MANIFEST-geniza-partnership-sources-2026-12-03.sha256": [
        ("uncommitted", "./editions/*", _PGP),
        ("uncommitted", "./clerk-reading/*", _PGP),
        ("uncommitted", "./core-coded.csv", _PGP),
        ("withheld", "HOLDBACK-pgpids.txt", _HOLD),
        ("withheld", "./build_geniza_extract.py", _HOLD),
    ],
}

# A manifest's own declarations: one header line per class, before the entries.
#   # uncommitted: <glob> | <reason>
#   # withheld: <glob> | <reason, naming the event at which the files are committed>
DECL_RE = re.compile(r"#\s*(uncommitted|withheld):\s*(\S+)\s*(?:\|\s*(.*?))?\s*$")

failures = []
warnings = []


def fail(check, msg):
    failures.append(f"{check}: {msg}")


def read(name):
    with (REC / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def vol(v):
    v = (v or "").strip()
    return ROMAN.get(v, v)


def check_pass(p):
    inst = read(p["instances"])
    for r in inst:
        if "instance_id" not in r and p.get("id_col"):
            r["instance_id"] = p.get("id_prefix", "") + r[p["id_col"]]
    ids = [r["instance_id"] for r in inst]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        fail("C2", f"{p['instances']}: repeated instance ids {sorted(dup)[:5]}")

    if p.get("corpus"):
        corpus = read(p["corpus"])
        keys = [r[p["corpus_key"]] for r in corpus]
        if len(keys) != len(set(keys)):
            fail("C1", f"{p['corpus']}: act numbers are not unique, so instances cannot be matched")
        by_act = {r[p["corpus_key"]]: r for r in corpus}
        for r in inst:
            act = r[p["instance_key"]]
            if act not in by_act:
                fail("C1", f"{p['instances']}: {r['instance_id']} names act {act}, not in {p['corpus']}")
            elif p.get("vol") and vol(r[p["vol"]]) != vol(by_act[act][p["vol"]]):
                fail("C1", f"{r['instance_id']}: volume {r[p['vol']]} against corpus {by_act[act][p['vol']]}")

    chars = read(p["chars"])
    coded = {r["instance_id"] for r in chars}
    by_id = {r["instance_id"]: r for r in inst}
    no_row = 0
    for i in sorted(set(ids) - coded):
        r = by_id[i]
        blank = [k for k, v in r.items() if not (v or "").strip()]
        col, val = p.get("no_row", ("form_assigned", NO_ROW_FORM))
        if i in p.get("no_row_except", {}):
            no_row += 1
            continue
        if not r.get(col, "").startswith(val):
            fail("C3", f"{p['name']}: instance {i} has no coded row and is not marked `{col}={val}`")
        elif blank:
            fail("C3", f"{p['name']}: instance {i} has no coded row and blank fields {blank[:4]}, "
                       f"so it cannot be shown to have been read")
        else:
            no_row += 1
    if p.get("sample"):
        col, values = p["sample"]
        sampled = {r[p["corpus_key"]] for r in corpus if r[col] in values}
        have = {r[p["instance_key"]] for r in inst}
        for a in sorted(sampled - have):
            fail("C10", f"{p['corpus']}: act {a} is in the sample ({col}) but has no instance")
        for a in sorted(have - sampled):
            fail("C10", f"{p['instances']}: act {a} has an instance but is not in the sample ({col})")
    for i in sorted(coded - set(ids)):
        fail("C3", f"{p['name']}: {p['chars']} codes {i}, which is not in {p['instances']}")

    pairs = {}
    for n, r in enumerate(chars, start=2):
        state = r["state"].strip()
        if not state:
            fail("C4", f"{p['chars']} line {n}: blank state ({r['instance_id']} {r['char_id']})")
        elif state not in MISSING and not r.get("quote", "").strip():
            fail("C4", f"{p['chars']} line {n}: state {state} with no quote ({r['instance_id']} {r['char_id']})")
        pair = (r["instance_id"], r["char_id"])
        # A pass may allow one paragraph several quotations for one characteristic,
        # provided they support the SAME state; two states for one pair is a fault.
        if pair in pairs and not (p.get("repeat_same_state") and pairs[pair] == state):
            fail("C4", f"{p['chars']} line {n}: {pair} coded twice")
        pairs.setdefault(pair, state)
    return len(inst), len(chars), no_row


def check_successors():
    for old, new, key in SUCCESSORS:
        a = {r[key] for r in read(old)}
        b = {r[key] for r in read(new)}
        allowed = SUCCESSOR_ADDS.get(new, (set(), ""))[0]
        if a - b or (b - a) - allowed:
            fail("C5", f"{new} drops {sorted(a - b)[:5]} / adds {sorted((b - a) - allowed)[:5]} against {old}")


def check_registration():
    named = set(STANDALONE)
    for p in PASSES:
        named |= {p["instances"], p["chars"]} | ({p["corpus"]} if p.get("corpus") else set())
    for old, new, _ in SUCCESSORS:
        named |= {old, new}
    for f in sorted(REC.glob("*.csv")):
        if re.match(r"(CORPUS|INSTANCES|INSTANCE-CHARS|TYPE-CENSUS|act-census|instances|instance-chars)-", f.name) \
                and f.name not in named:
            fail("C6", f"records/{f.name} is not registered in check_counts.py (current, superseded or standalone)")
    for n in sorted(named):
        if not (REC / n).exists() and n not in PENDING:
            fail("C6", f"check_counts.py names records/{n}, which does not exist")
    return sorted(n for n in PENDING if not (REC / n).exists())


def check_scope():
    data, rec_ids = {}, {}
    for d in ("organizational_forms", "loss_mitigation_forms"):
        with (ROOT / "datasets" / d / "data.csv").open(encoding="utf-8", newline="") as f:
            data[d] = {r["record_id"]: r for r in csv.DictReader(f)}
        with (ROOT / "datasets" / d / "recodings.csv").open(encoding="utf-8", newline="") as f:
            rec_ids[d] = {r["recoding_id"] for r in csv.DictReader(f)}
    n = 0
    for scope in sorted(REC.glob("BUNDLE-*/cells-in-scope.csv")):
        with scope.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                n += 1
                cell = data[r["census"]].get(r["record_id"])
                if cell is None or (cell["type_id"], cell["char_id"]) != (r["type_id"], r["char_id"]):
                    fail("C7", f"{scope.parent.name}: {r['record_id']} is not {r['type_id']} {r['char_id']} in data.csv")
                if r["recoding_id_blind"] not in rec_ids[r["census"]]:
                    fail("C7", f"{scope.parent.name}: blind recoding {r['recoding_id_blind']} missing from recodings.csv")
    return n


def index_entries():
    """{path: blob sha1} from Git's index, read without running Git (formats 2 and 3).

    None where there is no .git/index (a deposit unpacked from Zenodo) or the index
    uses format 4, whose compressed paths this reader does not decode."""
    f = ROOT / ".git" / "index"
    if not f.is_file():
        return None
    d = f.read_bytes()
    if d[:4] != b"DIRC":
        return None
    ver, n = struct.unpack(">II", d[4:12])
    if ver not in (2, 3):
        return None
    pos, out = 12, {}
    for _ in range(n):
        start = pos
        sha = d[pos + 40:pos + 60].hex()
        flags = struct.unpack(">H", d[pos + 60:pos + 62])[0]
        pos += 62
        if ver == 3 and flags & 0x4000:
            pos += 2
        end = d.index(b"\0", pos)
        out[d[pos:end].decode("utf-8")] = sha
        pos = end + 1
        while (pos - start) % 8:
            pos += 1
    return out


def blob_sha1(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def line_ending_forms(data):
    """sha256 of a file as it lies, and of its LF and CRLF forms.

    .gitattributes stores text with LF (`* text=auto eol=lf`), so a CSV a coder wrote with
    CRLF (Python's csv default) is committed as LF, and a fresh checkout holds LF bytes.
    A record that quotes the hash of the file as written then matched only on the machine
    that committed it, and C9 failed in CI (fixed 2026-12-15, after the Lanfranco census:
    records/CORRECTIONS-lanfranco-census-line-endings-2026-12-15.md). Both forms are
    hashed; for a file with no lone CR or LF the round trip between them is exact."""
    lf = data.replace(b"\r\n", b"\n")
    forms = {data, lf}
    if b"\r" not in lf:
        forms.add(lf.replace(b"\n", b"\r\n"))
    return {hashlib.sha256(x).hexdigest() for x in forms}


def tracked_hashes(worktree=False):
    """sha256 -> paths, over the tracked files (module docstring, "Tracked")."""
    out = {}
    idx = None if worktree else index_entries()
    if idx is None:
        for f in ROOT.rglob("*"):
            # proposed*/ is ignored as a directory (.gitignore); a file in records/ named
            # proposed-rows-… is tracked and counts (fixed 2026-12-10: the test read the
            # file name too, so --worktree missed every records/proposed-* file).
            rel = f.relative_to(ROOT).parts
            if f.is_file() and ".git" not in rel and not any(part.startswith("proposed") for part in rel[:-1]):
                for h in line_ending_forms(f.read_bytes()):
                    out.setdefault(h, []).append(f)
        return out, "working tree"
    unstaged = []
    for path, sha in idx.items():
        f = ROOT / path
        if not f.is_file():
            continue
        data = f.read_bytes()
        # Git hashes eol=lf text with CRLF normalised (.gitattributes), so compare both.
        if sha not in (blob_sha1(data), blob_sha1(data.replace(b"\r\n", b"\n"))):
            unstaged.append(path)
        for h in line_ending_forms(data):
            out.setdefault(h, []).append(f)
    if unstaged:
        warnings.append(f"{len(unstaged)} tracked file(s) differ from the index and were hashed as on disk "
                        f"(stage them, or the check reads a state you are not committing): "
                        + ", ".join(unstaged[:5]) + (" …" if len(unstaged) > 5 else ""))
    return out, "Git index"


def manifest_entries(report=False):
    """Yield (manifest name, sha256, entry name, kind, reason) for every manifest entry.

    kind is "pdf", "uncommitted" or "withheld" where the entry is excepted as a class,
    "pair" where MANIFEST_EXCEPTIONS excepts it singly, else None. A declaration without
    a reason excepts nothing, and with report=True it fails C8."""
    for m in sorted(REC.glob("MANIFEST-*.sha256")):
        classes = list(MANIFEST_CLASSES.get(m.name, []))
        for line in m.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            if line.startswith("#"):
                d = DECL_RE.match(line)
                if d:
                    if (d.group(3) or "").strip():
                        classes.append((d.group(1), d.group(2), d.group(3).strip()))
                    elif report:
                        fail("C8", f"{m.name}: declaration '{d.group(1)}: {d.group(2)}' gives no reason "
                                   "and excepts nothing")
                continue
            h, name = line.split(None, 1)
            name = name.strip()
            kind, reason = None, ""
            if name.startswith("./sources/") and name.lower().endswith(".pdf"):
                kind, reason = "pdf", "source PDF"
            elif (m.name, name) in MANIFEST_EXCEPTIONS:
                kind, reason = "pair", MANIFEST_EXCEPTIONS[(m.name, name)]
            else:
                for k, g, r in classes:
                    if fnmatch.fnmatchcase(name, g):
                        kind, reason = k, r
                        break
            yield m.name, h, name, kind, reason


def check_manifests(hashes):
    n = {"pdf": 0, "uncommitted": 0, "withheld": 0}
    withheld = {}
    for mname, h, name, kind, reason in manifest_entries(report=True):
        if h in hashes:
            continue
        if kind in n:
            n[kind] += 1
            if kind == "withheld":
                withheld.setdefault((mname, reason), []).append(name)
            continue
        if kind == "pair":
            continue
        fail("C8", f"{mname}: {name} ({h[:12]}…) matches no tracked file and is not excepted")
    for (mname, reason), names in sorted(withheld.items()):
        warnings.append(f"C8 withheld, {mname}: {', '.join(names)} ({reason})")
    return n


def manifest_excepted_hashes():
    """Hashes of manifest entries excepted under C8 as a class (source PDFs, declared classes).

    C9 takes the same exception for a quoted hash, but only where a manifest records
    the file: a note that quotes a source's hash is then checkable against the
    manifest, not waved through. Added 2026-11-19 for source PDFs, when the
    compania-sevilla coding notes quoted the hash of theirs; widened 2026-12-04 to
    the declared classes."""
    return {h for _, h, _, kind, _ in manifest_entries() if kind in ("pdf", "uncommitted", "withheld")}


def check_quoted(hashes):
    files = sorted(REC.glob("*.md")) + sorted((ROOT / "logbook").glob("*.md")) + [ROOT / "CHANGELOG.md"]
    pdfs = manifest_excepted_hashes()
    n = 0
    for f in files:
        for m in re.finditer(r"sha256[^`\n]{0,40}`([0-9a-f]{64})`", f.read_text(encoding="utf-8")):
            n += 1
            if m.group(1) in hashes or m.group(1) in pdfs:
                continue
            # A bundle manifest's "Skills shipped" line quotes a digest over a whole skill
            # folder (make_blind_bundle.skills_shipped), not the hash of a file, and the
            # skill it names may since have changed. No tracked file can match it; it is
            # checked against the bundle, not here. Added 2026-12-10, when the first
            # manifest with such lines came into records/ (NOTES-bundle-rescue-2026-12-10.md).
            line = f.read_text(encoding="utf-8")[:m.end()].rsplit("\n", 1)[-1]
            if re.match(r"- `[^`]*\.agents/skills/[^`/]+` version \S+ -- sha256 `", line):
                continue
            fail("C9", f"{f.relative_to(ROOT)}: quoted sha256 {m.group(1)[:12]}… matches no tracked file")
    return n


def main():
    for p in PASSES:
        ni, nc, nr = check_pass(p)
        print(f"{p['name']}: {ni} instances, {nc} coded rows; {nr} `{NO_ROW_FORM}` instances read in full with no row")
    check_successors()
    pending = check_registration()
    if pending:
        print(f"pending: {len(pending)} registered record(s) not yet in records/ ({', '.join(pending)})")
    print(f"blind scope: {check_scope()} cells")
    hashes, mode = tracked_hashes(worktree="--worktree" in sys.argv[1:])
    print(f"tracked files read from: {mode}")
    n = check_manifests(hashes)
    print(f"manifests: {n['pdf']} source PDFs excepted as a class; {n['uncommitted']} entries "
          f"declared uncommitted; {n['withheld']} withheld (warnings until committed)")
    print(f"quoted hashes: {check_quoted(hashes)} checked")
    for w in warnings:
        print("warning:", w)
    for f in failures:
        print("FAIL", f)
    print(f"{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
