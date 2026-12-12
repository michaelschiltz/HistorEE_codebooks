# run-a-coding-batch: the application pipeline

Part of the `run-a-coding-batch` skill, moved here verbatim on 2026-12-05 so that `SKILL.md` stays short. The application chat reads it in full before writing anything into the live tree. The rules it enforces are in `SKILL.md`, "Rules this pipeline exists to enforce".

## The application pipeline, in order

**"Stage" is ambiguous, and you never resolve it by running `git`.** Asked to "stage the changes so I can commit", ask which is meant. One meaning is writing into the live working tree: that is this pipeline, and it needs the folder granted and the `data.csv` prohibition lifted in so many words. The other is merely moving the proposal files somewhere reachable. `git add` is not on the table in either case.

Ask once, up front (with your environment's question tool where it has one, otherwise in plain text): **which tree**, and **how far** (schema and data only, or also the generated files, the logbooks, the CHANGELOG). Then:

1. **Verify the destination is the tree the batch assumes, before writing anything.** `cmp` every file the batch touches against the bundle: `data.csv` row count and last id, the type vocabulary's code count, `datapackage.json` version, `codebook.md`, every view, every script. **Expect `data.csv` and the logbooks to differ, because the bundle's are scrubbed, and expect everything else to be identical. A difference anywhere else is the signal to stop.** Run the check suite, `check_counts.py` included, and confirm it is green *before* you make it dirty. If it is not, count the failures by check and by file, and report any later change in that number, not just the total. Record in the logbook that you did this and that no cell was reconsidered afterwards.
2. **Schema first, if a schema fix is what unblocks the batch.** A constraint that fails CI must land ahead of the rows, not after them.
3. **Vocabulary rows**, including any cross-dataset back-references (see "Write the reverse declaration too" in `SKILL.md`). **A value, definition or type-row term named after a source term carries that term in the source's script, with a locator** (`code-a-form`, Step 3). If the ruled or adjudicated text gives only a transliteration, put the scripted form to the maintainer before entering it. Do not add it silently, and do not leave it out. On 2026-12-03 a new value went in under its transliteration alone, without the formula in the source's script, and the gap was caught only after the commit.
4. **Data rows.** A **re-coding edits the existing rows in place and mints nothing**: `(type_id, char_id)` is unique across the census, and ids a coder minted inside a bundle whose `data.csv` lacks the form are an artefact to be discarded.
5. **Regenerate, never hand-edit:** `build_codebook.py`, then `build_views.py` for every affected component (`--mechanism all` for `organizational_forms`). **Know what the generators actually contain before reporting a regeneration.** `codebook.md` is built from `datapackage.json` alone: the columns, the row count, the version, the missingness tokens. The views carry coded values, the value-type gloss and each type row's `name · tradition · period`. **An edit to a `definition`, a `key_source` or a `notes` field surfaces in no generated file at all.**
6. **Copy the batch's record out of the bundle into `records/` with `python3 scripts/import_bundle.py`, never by extracting a zip** (priors, coding notes, prompt, proposed rows, and the instance files, and also what the coder was given and how the bundle was built: the bundle's `README`, its priors template and scope files, and the builder's `*.manifest.md`, build log and redaction log beside the bundle folder, named `BUNDLE-MANIFEST-<slug>.md`, `BUNDLE-BUILD-LOG-<slug>.txt`; `.gitignore` drops `*.log`, so a log goes in as `.txt`). **The prompt's sha256 must equal the hash the coder printed with its priors** (`SKILL.md`, "Priors"); if it does not, see the successor rule there. `cmp` each copy before the bundle is archived or deleted. A manifest the applying session writes is written with `scripts/write_manifest.py`, with every entry the deposit will not hold declared. These copies are never aligned or tidied: a failed `cmp` means a copy was touched, and the bundle's version is the record. Any file the applying session itself writes into `records/` (rulings, a manifest, a corrections ledger) is aligned with `--new-record` before the commit message is handed over. **Register the instance files as a pass in `PASSES` in `scripts/check_counts.py`, in the same commit that adds them.** C6 fails both on a records file the script does not name and on a named file that does not exist, so the files and their registration must land together: on 2026-11-19 a commit order that split them would have failed CI.
7. **Logbooks.** Add a new entry at the **top** of each file, `## YYYY-MM-DD — ai — <what changed and why it matters>`, soft-wrapped, **with every Markdown table padded to equal column widths** (`check_tables.py --fix`). Logbook 1 is architecture · 2 inclusion/exclusion · 3 scripts and generators · 4 tests and results · 5 sources · 6 other. A second entry the same day takes `(ii)`.
8. **CHANGELOG.** Add a new `## <dataset> — <date>` block at the top, in the house register: bold lead sentence, then bullets, ending with the version decision and the checks.
9. **Commit messages** go in the chat, hard-wrapped at 72 with the subject ≤ 72. The maintainer commits himself; a copy in `proposed-of/` is optional. Where a batch was proposed and then applied, write **two**: the proposal message, and an `-applied-` one naming what actually landed, on the `shielding-witness` precedent.

   **Hand over staging that cannot go wrong.**
   - **One line per commit.** Give each commit as `cd ~/GitHub/HistorEE_codebooks && git add <paths> && git status --short`, and say what the status should show. A bare `git add` from a terminal opened elsewhere fails with `pathspec … did not match any files`, as it did on 2026-12-04.
   - **Write `python3`, never `python`.** The maintainer's Mac has no `python`; on 2026-12-04 a priors import failed on it unnoticed, and the blind's ordering was lost.
   - **A batch whose units bear on several forms** (pages of a treatise, not deeds) cannot pass `check_counts.py` C4, which keys on (unit, characteristic). Register its instance files in `STANDALONE` with the reason, until C4 keys on `type_id` (ruling 3 of `records/RULINGS-shirka-shutafut-adjudication-2026-12-04.md`).
   - **Never ask for hunk staging.** When two commits change the same file, put the working tree into the first commit's state, keep the second commit's edits aside, and restore them after the maintainer reports the first commit.
   - **Confirm each commit before building on it, by reading files, not by running `git`.** Read `.git/logs/HEAD` for the subject. Compare each file's blob hash (`sha1(b"blob <len>\0" + bytes)`, with CRLF normalised for `eol=lf` text) against the entries in `.git/index`. **Do this again whenever the maintainer answers mid-application.** A ruling can arrive just after a commit you have not seen; on 2026-12-08 it did, and the working-tree copies of committed files, a `records/` file among them, were edited before the commit was noticed.
   - **Hand over a staging line only when the writing is finished, and say so.** If more edits may follow, say «still writing, do not stage yet». A staging line given while the chat is still writing produced `ca00681`: it committed recoded notes without the recoding rows they cite (logbook 4, 2026-12-08).
10. **Re-run the whole check suite** and report.
11. **Close the bundle, after the maintainer has committed and pushed the batch.** Hash every file the bundle holds against the repository: every blob in its history and every tracked file by sha256 (a CRLF file differs from its LF blob, so compare sha256 on disk too), plus the local `proposed-of/`. Cover the bundle's top level, every `proposed*/` and `Claude outputs/` inside it, the builder's sibling files, and any operator working folder (`_work-<slug>/`). What matches nothing is either brought in with `import_bundle.py` under successor names where a name is taken, or listed with its reason in a short `NOTES-bundle-close-<slug>-<date>.md`: drafts superseded by what they became, the redacted repository copy (the manifest records its removals), third-party source text. Check the manifests for anything withheld for a replication before they enter `records/`. Only then ask the maintainer to delete the bundle; deletion needs his word, and a holdback's bundle stays until its replication. The method and its first run: `records/NOTES-bundle-rescue-2026-12-10.md`.
12. **Source items in Zotero, for a batch that coded documents with public images** (ruled 2026-12-10, on the Fukuoka *nagegane* and Geniza precedents). One `manuscript` item per document, in a numbered subcollection of the form's collection and in *HistorEE — source editions*:
    - title `<shelfmark or catalogue no.>: <kind> (<place>, <year>)`; archive, location in archive, URL of the catalogue page; the edition's or catalogue's description as abstract, credited;
    - Extra: the document's identifier, the date as written with its calendar, the image manifest, the holder's **rights statement copied from the holder's own page or manifest**, the editors and translators, the pinned source of the texts, and a pointer to the batch's instance file;
    - citation key `<collection prefix><identifier>` (e.g. `pgp929`), so a cell can cite the item;
    - attachments as **linked files** under `ZoteroFiles/` (the storage quota is full): the images as one PDF per document, and the texts **exactly as the coder read them** in one HTML file;
    - tags `HistorEE-source-editions`, `primary-original-image` and the batch tag.

    **Do not download images whose holder forbids copying** (on 2026-12-10, BL OR 10126(1).6 via the National Library of Israel): make the item, say why in Extra, and link the viewer. **A holdback's documents go in only after its replication**, so that no session browsing Zotero meets them first. Record the run in the Project, as `claude/geniza-zotero-import-2026-12-10.md` does. **Then refresh the Zotero connector's semantic index** (incremental) as the last step of the filing (ruled 2026-12-12): the connector re-indexes on its own only when it starts, so items filed in a long-running session are otherwise missing from semantic search until the next restart.

### Rewriting a CSV without reformatting the whole file

Appending is safe; rewriting is not, and a vocabulary edit usually forces a rewrite because a row in the middle changes. Before writing:

- **Round-trip the original first and `cmp` it against itself.** Read with `csv.reader`, write with `csv.writer(lineterminator='\n')`, and confirm the output is byte-identical to the file on disk. If it is, a rewrite touches only the rows you changed. If it is not, stop and append instead, or the diff will be the whole file. Some older `records/` files are CRLF; round-trip them with `lineterminator='\r\n'` to prove the reading, and write any successor file LF.
- **`csv.writer` defaults to CRLF.** `.gitattributes` requires LF, and `check_vocabularies.py` fails on CRLF.
- **Assert that an "append-only" edit really is one** (for example `new_key_source.startswith(old_key_source.rstrip())`) rather than trusting that you appended.
- **Take the next `record_id` from the live file, not from arithmetic**, and assert the ids you mint are absent from it. Ids come from `max(existing) + 1`. Contiguity is not a rule, and since 2026-09-06 row count and last id no longer agree.

### Version bumps

`CONTRIBUTING` §5 ties the bump to schema growth. Rows and vocabulary codes alone are **not** a bump: fourteen batches in a row correctly declined one. Rewriting a `definition`, a `name` or a `key_source` is not one either, and neither is re-coding a cell. Widening a declared constraint (an enum gaining a code) **is**, on the precedent that took `organizational_forms` to `0.2.0`.

### Checks

```sh
python3 scripts/check_vocabularies.py
python3 scripts/check_softwrap.py
python3 scripts/check_tables.py                       # --fix aligns; records/ excluded
python3 scripts/check_tables.py --new-record records/<files this session wrote>   # uncommitted only; never bundle copies
python3 scripts/check_dependence.py datasets/<ds>     # the DIRECTORY, not data.csv
python3 scripts/build_codebook.py --check
python3 scripts/build_views.py --dataset <ds> --component <c> [--mechanism all] --check
python3 scripts/check_citations.py
python3 scripts/check_quotations.py --strict
python3 scripts/check_counts.py                       # reads Git's index; --worktree before staging
python3 scripts/check_error_rates.py
python3 -m frictionless validate datasets/<ds>/datapackage.json
```

**Several of these pass or fail on the wrong question, and a green check reads as evidence.**

- `check_dependence.py` wants the dataset **DIRECTORY**. The `--dataset` flag form *and* a path pointed at `data.csv` both print "no characteristic vocabulary registered" and exit 0, having checked nothing.
- Bare `build_views.py --check` verifies *one* view, not the directory.
- **`--mechanism all` is MANDATORY on `organizational_forms`, which has no mechanism characteristic, and MEANING-CHANGING on `loss_mitigation_forms`, where the flag defaults to `pooling`.** Carrying it across datasets makes `--check` report staleness that does not exist. That happened on 2026-09-07 and had to be retracted the next day.
- **A published view states its own filter in its second line; read that before believing a `--check`.**
- `frictionless` may be missing from your environment; install it (`pip install frictionless`) before reporting a schema check.
- **`check_counts.py` reads Git's index (since 2026-12-04).** A file you have just written into `records/` does not count until the maintainer stages it, so a C8 or C9 failure on it before staging is expected. Run with `--worktree` to check the tree as written. The pre-commit hook runs it again on what is staged whenever `records/` is touched. A `withheld` warning is not a failure: it lasts until the event its declaration names.

Say which form you ran and what it printed. A check that printed nothing and exited 0 has not passed.

Re-sweep the data from the file rather than from your own earlier output:

- id uniqueness;
- every `type_id` and `char_id` resolving;
- `value` against `allowed_values`;
- `.NA` propagating through all five fields;
- `.NR` carrying `confidence=.NR` and `articulation=.NR`;
- uniform `coder`, `reviewed_by` and `review_status`;
- no `[verify]`.

Regenerate every generated file twice and `cmp`: nothing may be order- or time-dependent.

**Sweep the whole file, not only your own rows, and expect the sweep to falsify something you already wrote.** **A claim about house practice must be a count over the column, never a sample.** It is the same rule as "a count can prove a vault clean", applied to the data. On 2026-09-07 a `.NR` `source_lang` convention, flagged as a divergence on the strength of three rows, turned out to be the **majority** practice. On 2026-09-08 the standing sweep item "`high` only on a full read" turned out to describe **42 of 258** `high` cells. It is not this census's practice, and flagging it from the handful of rows in front of you repeats the same error. Expect the sweep to surface pre-existing defects too: 101 rows carry `source_ref` = `[verify]` and nothing else, and 19 `.NA` cells carry `source_read=partial`. **Say how many there are, flag them, and do not repair them.**
