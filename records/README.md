# `records/` — the batch record, tracked and preserved verbatim

**These files are evidence, not prose.** They are committed so that the claims the deposit makes *about how it was made* can be checked by someone who was not here, and they are preserved **verbatim**: nothing in this directory is reformatted, re-wrapped, re-aligned or tidied, ever. `check_softwrap.py` and `check_tables.py` both exclude it for that reason, on the same ground that excludes the verbatim `LICENSE-DATA.md` from the soft-wrap rule. **The rule attaches at a file's first commit.** A file a session writes here itself may have its tables aligned once, before that commit, by `check_tables.py --fix --new-record`, which refuses any file already tracked; nothing carried out of a blind bundle is touched (CONTRIBUTING §3, adopted by MS on 2026-11-21).

## Why this directory exists

Until 2026-09-08 every artefact here lived in `proposed-of/`, which `.gitignore` excludes as "working artefacts of one session, not part of the deposit: the rows themselves live in `data.csv` and the reasoning lives in the logbooks, both of which are tracked." **That description had stopped being true.** An audit on 2026-09-08 found the tracked record citing that ignored folder **47 times across 23 files** — including five times from `data.csv` cell notes — with **nine of those citations already broken** by an earlier tidy. The logbooks were not containing the reasoning at those points; they were delegating to a folder that was in no commit, had no history, and could be destroyed by a single `git clean -xdf`.

The contradiction had only two consistent resolutions: stop citing the folder, or track what is cited. This is the second.

## The line between here and `proposed-of/`

**`records/` holds the artefacts of a completed batch that the tracked record reasons from** — selection briefs, coding notes, the priors written before the sources were opened, the prompts handed to a blind coding chat, the rows as proposed (against which what actually landed can be diffed), and anything preserving content that was removed from the census.

**`proposed-of/` stays ignored and holds work in flight and drafts superseded by the thing they became** — open `PATCH-` proposals awaiting a decision, `COMMIT-MSG-` files whose text Git already holds, and `LOGBOOK-DRAFT-` files whose content is in the logbooks.

**The citation rule that follows:** the deposit may cite `records/` as *evidence*; it may cite `proposed-of/` only as a *pointer to open work*, and such a pointer must be resolved when the work is. A citation from a coded cell or a logbook entry to something that is not in the repository is a promise the repository cannot keep.

## What is here, and what each class is evidence of

- **`PRIORS-…md`** — expectations written down **before** a source was opened, quoted back verbatim when the coding is scored. *Evidence of ordering.* **There is currently one**, for the 2026-09-07 deed-of-settlement recode, against four blind coding batches run to date. The other three scored their falsifications from the coder's own narrative, written in the same session as the coding, which is a weaker thing and should be read as such.
- **`PROMPT-…txt`** — what a blind coding chat was actually given. *Evidence for the channel-check*: a selection brief that claims its withheld predictions were "checked absent from the prompt by term count" is checkable only while the prompt survives. One of these, the 2026-09-06 chartered-corporation prompt, exists in two versions because the first leaked two of its own predictions and was withdrawn — which is exactly the kind of thing a record is for.
- **`NOTES-…md`** — selection briefs (operator) and coding records (coder), including the coder's six answers, its declarations of non-independence, and what it refused to code and why.
- **`proposed-rows-…csv`, `proposed-type-rows-…csv`** — the rows as the coder proposed them, before application. *Evidence of the difference between what was proposed and what landed.*
- **`proposed-retire-joint-stock-cells-…csv`** and its README — the only surviving copy of `OF-0032` and `OF-0033`, deleted from the census on 2026-09-06 under the gaps policy.
- **`BUNDLE-EXCISIONS-…md`** — what a blind bundle removed and why, which is how a reader judges whether the blind was real.

## Getting files in, and keeping them as they came

**Append-only, enforced at commit (since 2026-12-04).** A committed file here is never modified, deleted or renamed: a correction is a new file (`CORRECTIONS-…`), and a revision is a successor under a new name. The pre-commit hook refuses a commit that changes a tracked file here, apart from this README. A deliberate exception names, in `RECORDS_REWRITE_CORRECTIONS`, the new corrections file staged in the same commit that records it. On 2026-12-03, two adjudication zips extracted by hand replaced eight committed records, among them the scope and conventions of the geniza pass (`CORRECTIONS-geniza-partnership-rulings-overwrite-2026-12-04.md`).

**Bring a session's zip or folder in with `python scripts/import_bundle.py <zip or dir>`, not by extracting it here.** The script copies byte for byte, skips a file already present with the same bytes, and refuses the whole import, writing nothing, if any name exists here with other bytes. A chat that builds a zip gives a revision new names (`-v2`), never the old ones.

**A manifest declares what it lists but the deposit will not hold.** `MANIFEST-*.sha256` files say which bytes a session worked from, and `check_counts.py` C8 checks every entry against the tracked tree. Source PDFs under `./sources/` are excepted as a class. Every other entry that is not committed is declared in the manifest's own header, with a reason, when the manifest is written:

    # uncommitted: <glob> | <reason>          never committed (third-party text, images)
    # withheld: <glob> | <reason and event>   committed later (a holdback list, at its replication)

`python scripts/write_manifest.py <dir> <MANIFEST-…sha256> --uncommitted 'GLOB | reason' --withheld 'GLOB | reason'` writes the file in that form, and refuses a declaration without a reason or one that matches nothing. A declaration without a reason fails C8 and excepts nothing. `withheld` entries are reported as warnings until committed. Manifests written before 2026-12-04 carry no declarations, so theirs live in `check_counts.py` (`MANIFEST_CLASSES`), with the same reasons.

## A standing weakness, stated here rather than buried

**An untracked priors file proved nothing.** A filesystem mtime is mutable and carries no commitment; a priors file written after the fact is indistinguishable from one written before. Committing these files gives them a place in the hash chain, which is far stronger — **but only if a priors file is committed *before* the coding commit that it is later scored against.** Tracking the folder does not by itself establish the ordering for anything already here; it makes the ordering establishable from now on. The batch procedure is where that has to be enforced, and this directory is not a substitute for it.

## Source text taken from modern editions

**Decided by MS on 2026-10-25** (logbook 5, 2026-10-25 (ii)), first for Morozzo della Rocca & Lombardo, *Documenti del commercio veneziano* (1940), held as the BEIC digital reproduction under CC BY-NC-ND 3.0. A blind bundle's source text may be committed here even where the edition is modern or the copy carries a restrictive licence, **on two conditions**:

1. **Strictly stripped.** The committed file holds only the text of the primary documents as the edition prints it. The editors' own writing is removed: regests and headings, archival and description lines, notes, introductions and indexes. Bracketed restorations inside the document text stay, as part of the critical text. Page images and the edition's PDF are never committed.
2. **Marked as outside the deposit's CC BY 4.0 grant.** A header in the file states: what it is (the documents' text as printed in the named edition, editorial matter removed); the copy it was taken from, credited, with that copy's licence; and that it is offered as public-domain text, the documents being medieval and any protection of the edition as a critical edition having expired, with no rights claimed by this project. `LICENSE-DATA.md` stays verbatim; the exception lives in the file.

**Check before applying.** Whether the edition's protection has expired depends on its date and its jurisdiction. Italian law protects a critical edition of a public-domain text for 20 years from publication (art. 85-quater of law 633/1941), which the 1940 Venetian volumes passed in 1960; a recent edition, or one under another law, may not have. Where the protection may still run, the source text stays out and is replaced by page references and a SHA-256 hash of the file the coder was given. This is a research judgement, not legal advice.

**The residual cost, accepted:** pushes are anchored in the public ledger and history is never rewritten, so a file committed here cannot be withdrawn from the history, only deleted going forward.
