---
name: "run-a-coding-batch"
description: "Run a HistorEE_codebooks coding batch end to end: set up the blind bundle and the separate coding chat, then apply an approved proposal to the live repo — schema, vocabulary, data, generated files, logbooks, CHANGELOG and commit messages. Use when planning a batch, building a blind bundle, or when the maintainer says to write a proposal into the live tree."
metadata:
  version: "2026-12-05"
  canonical: "HistorEE_codebooks/.agents/skills/run-a-coding-batch"
---

# Running a coding batch, end to end

This skill is the envelope around a coding pass. **For turning sources into rows, use the `code-a-form` skill.** This one covers what happens before it (the blind, the separate chat) and after it (applying an approved proposal to the live tree). The repository is `HistorEE_codebooks` and the vault is `myfoamrepo` (the maintainer's clones are `~/GitHub/HistorEE_codebooks` and `~/GitHub/myfoamrepo`). `AGENTS.md`, `CONTRIBUTING.md` and `CHARACTER-CODING.md` in the repo carry the doctrine and take precedence over anything here.

## The shape: two chats, never one

A session that has seen the vault or the live matrix cannot un-see it. Blindness is the only thing that makes a falsified expectation mean anything, so the work splits across **separate chats**, and the split is the point. A *chat* here is one agent session with its own context — a claude.ai chat, a Claude Code or Codex session, and so on. What matters is that its context starts empty and that it is given access to nothing but what its role allows.

**Environment.** This procedure is written for any coding agent and names operations, not tools. If `references/env-<your environment>.md` exists in this skill's folder (`env-claude-ai.md`, `env-claude-code.md`, …), read it for the concrete tool calls. It changes how you do a step, never what the step is; where the two seem to disagree, this file wins.

**Chat A — operator / selection.** Chat A:

- reads the vault and chooses the forms;
- checks holdings in Zotero and measures page offsets;
- **for a printed primary edition, measures the text layer against the page images and settles the reading conventions as rulings** (see below);
- computes the zero-instance and one-instance value tables;
- declares co-occurrence **before** any row exists;
- writes a selection brief to `records/`, aligns its tables with `check_tables.py --fix --new-record <file>` before the maintainer first commits it, and specifies the bundle command.

**It spends the blind**, so it works to the blind economy below. It declares a spend budget before reconnaissance, reconciles it after, and files its row in the standing table in `logbook/4`.

**Chat B — coding.** A fresh chat, working *only* inside the blind bundle (e.g. `~/GitHub/_blind-mutual-pole-2026-09-04`). It does not look at the vault or the live repo and does not go looking for either. Deliverables land in the bundle's `proposed-of/` and are carried into the live `records/` when the batch is applied. Follow `code-a-form` here.

**Chat B tail, or Chat C — application.** This begins only after the maintainer lifts the prohibition in so many words and grants the live tree. **Freeze the coding record first:** every cell, and the coder's own six answers, must be written into the bundle's `proposed-of/` *before* the live tree is granted. Once it is granted the quarantine attaches to everything after that point, and a finding that cannot be shown to predate the grant is not a blind finding.

If a batch is small enough that A and B would be the same chat, say so and let the maintainer decide. Do not quietly collapse them, and do not compute a zero-instance set and then code against it in one breath.

**The prompt is the one channel the bundle cannot scrub.** A brief's withheld-predictions section can leak into the coding prompt verbatim. That happened on 2026-09-06 and was caught by the coding chat rather than by the operator. **Write the prompt, then read it back against the withheld section and delete every sentence that appears in both.**

**The skill files are a channel too.** On 2026-09-07 the `code-a-form` skill was found to contain the phrase *"as owner shielding did throughout 1720–1844"* in a worked example. That is `AP3` of the form then under blind coding and of no other. The coder reported it, did not use it, and reached its value from the evidence. **Read the skills back against the withheld section too.** Since 2026-12-05 they are tracked in the codebooks under `.agents/skills/` and ship in every bundle, so `make_blind_bundle.py`'s residual-mention sweep covers them whenever it runs (a re-coding, or withheld vault notes), and the manifest records a hash of the skill set the coder was given. On a first coding nothing sweeps them automatically; the read-back is yours. Where a leak is found and cannot be removed, disclose it in the coding notes rather than pretending the blind was whole.

## Primary editions: settle the reading before the rows

`CONTRIBUTING.md` §3, "Reading a printed primary edition", is the doctrine, and `code-a-form` Step 1.5 is the practice. The operator's share is three things, done before the bundle is built:

1. **Measure the text layer.** Read about ten pages against their images and record in the brief the errors by class: numerals, characters, structure, truncation and headings. Say which classes oblige image checks in the coding chat. Comparing `pdftotext` with Zotero's rendering does not count: both read the same layer, so the comparison checks layout, not OCR. Where a second OCR engine can be run, put its output in the bundle beside the layer so the coder can compare them line by line.
2. **Settle the reading conventions as rulings.** These are how an abbreviated clause, an incorporating "simile" entry, a salvage clause and an errand are assigned. Read one notary's (scribe's, register's) series in full, see whether the written-out clauses agree, and put the convention to the maintainer **before** the coding chat opens a source. Commit it with the priors. On the comanda pass the convention was set in the coding, and it sent abbreviated acts to the neither row. The full series showed every written-out clause naming the investor, and the corrected convention decided 60 of the 202 comanda acts (`records/RULINGS-madurell-translation-2026-11-03.md`). The OCR errors decided none.
3. **Tell the coder that editorial headings and regests are not evidence of roles.** The comanda edition's headings reverse investor and agent in two acts, and the coding followed one.
4. **Ask for the deed-level record in the prompt and the bundle README.** `INSTANCES-` (one row per document read, assigned or not) and `INSTANCE-CHARS-` (`instance_id,char_id,state,quote,locator,notes`), as `code-a-form` Step 3 (d) and `CONTRIBUTING.md` §3 require. The Seville bundle of 2026-11-19 asked only for an instance file, and got clause fields without per-characteristic states.

The bundle should carry the page images, or a way to render them, for every page the coder may need to check. A bundle with only the text layer cannot honour the rule that **an absence read off the layer is a claim about the layer.**

## Priors, and why an mtime is not evidence

**Write the priors down in a file before opening the source, and quote them back verbatim in answer 3.** An expectation reconstructed after reading is not a falsification, and the difference is invisible to a reader unless the file predates the reading.

**A filesystem timestamp does not establish that.** An mtime is mutable and carries no commitment, so a priors file written after the fact is indistinguishable from one written before. An audit on 2026-09-08 found that the census carried **one** `PRIORS` file against **four** blind coding batches, while the string `falsif` appeared **67 times** across the tracked record. Most falsification claims therefore rested on the coder's own narrative, written in the same session as the coding. That is a weaker thing and should be read as such.

**So: write `records/PRIORS-<slug>-<date>.md` and have the maintainer COMMIT it before the coding chat opens a source.** A commit that precedes another commit is evidence; a file that merely exists is not. It costs one commit per batch, and it is the only thing that makes the blind checkable by someone who was not here. A batch whose priors were not committed first should say so in its own notes.

**The coding chat confirms the priors commit itself, by its hash, before it opens a source; a report is not evidence** (ruled 2026-12-04, CONTRIBUTING §3). On 2026-12-04 the shirka-shutafut priors import failed unnoticed (`python` is not on the maintainer's Mac) and the coder opened its sources on «Everything was pushed» with nothing committed (`records/CORRECTIONS-shirka-shutafut-priors-ordering-2026-12-04.md`). Before opening `sources/`, the coder needs either the `git log` line of the priors commit pasted by the maintainer, with the priors' sha256 printed from `records/` matching the hash the coder printed when writing them, or, where it can read the live tree, the file in `.git/index` with the matching blob hash. Without one of the two it waits.

## Where the paperwork lives

There are two directories, and the line between them is a line about **what the deposit is allowed to cite**.

**`records/` is tracked and preserved verbatim.** It holds the artefacts of a completed batch that the tracked record reasons from: selection briefs, coding notes, priors, the prompts handed to a blind chat, the rows as proposed, and the only surviving copy of anything deleted from the census. **Nothing in it is ever reformatted, re-wrapped or re-aligned.** `check_softwrap.py` and `check_tables.py` both exclude it, on the same ground as the verbatim `LICENSE-DATA.md`. Reformatting evidence is the wrong instinct. **The rule attaches at a file's first commit** (adopted by MS on 2026-11-21, CONTRIBUTING §3). A file this session writes into `records/` itself (operator brief, rulings, corrections ledger, collation, shortlist) gets `python3 scripts/check_tables.py --fix --new-record <file> ...` before it is handed over for commit. The script reads `.git/index` and refuses any file already tracked, so it cannot touch the committed record. **Never pass it a file carried out of a blind bundle** (coder's notes, priors, prompt, proposed rows, instance files): those go in byte-exact, and the `cmp` in step 6 must pass. **A record corrected later is succeeded, not rewritten**: write a dated successor file and a corrections ledger beside it, as on 2026-11-03 (`act-census-2026-11-03.csv` beside `-2026-10-27.csv`).

**`records/` is append-only, and since 2026-12-04 the commit enforces it.** The pre-commit hook refuses a commit that modifies, deletes or renames a tracked file in `records/` (`records/README.md` apart). The one way through is a new `records/CORRECTIONS-*.md`, staged in the same commit and named in `RECORDS_REWRITE_CORRECTIONS`. **Never extract a zip into `records/`, and never tell the maintainer to.** On 2026-12-03 two adjudication zips were unzipped there by hand, and each carried a top-level file named like an existing record. The first replaced the pass's scope and conventions; the second replaced seven files of the first (`records/CORRECTIONS-geniza-partnership-rulings-overwrite-2026-12-04.md`). **Bring files in with `python3 scripts/import_bundle.py <zip or dir>`**, `--dry-run` first. It copies byte for byte and skips identical files. If any name exists with other bytes, it refuses the whole import and writes nothing.

**A manifest declares what the deposit will not hold.** `check_counts.py` C8 checks every `MANIFEST-*.sha256` entry against the tracked tree. Source PDFs under `./sources/` are excepted as a class; nothing else is, unless the manifest's own header declares it with a reason. Write every manifest with `python3 scripts/write_manifest.py <dir> <MANIFEST-…sha256> --uncommitted 'GLOB | reason' --withheld 'GLOB | reason'`, which refuses a declaration without a reason. What goes where:

- **`uncommitted`:** third-party text and images (digital editions under a non-compatible licence, library images).
- **`withheld`, naming the event that releases them:** anything that would undo a blind before its replication. That means a holdback list, and any seeded script that regenerates one.
- **Committed:** our own scripts, logs and summaries.

Before 2026-12-04 the PDF class was the only exception. The geniza pass's digital editions and page images matched none of it, and C8 failed 317 times on its first records commit, which nobody had audited before committing. A manifest is a record, so a missing declaration cannot be added afterwards: older manifests carry theirs in `MANIFEST_CLASSES` in the script.

**`proposed*/` stays gitignored** and holds work in flight and drafts superseded by the thing they became: open `PATCH-` proposals, `COMMIT-MSG-` files whose text Git already holds, `LOGBOOK-DRAFT-` files whose content is in the logbooks.

**The citation rule.** A logbook entry, a `key_source` or a cell note may cite `records/` as **evidence**. It may cite `proposed-of/` only as a **pointer to open work**, and that pointer must be resolved when the work is. **Never write a citation to a file that is not in the repository.** On 2026-09-08 the tracked record was found citing the ignored folder 47 times, nine of them at files an earlier tidy had already removed, and one of those from a coded cell in `data.csv`. **A batch that cites its own coding record must copy that record out of the bundle at application time**, or it has written a dangling reference in advance.

## The blind economy

Blind is a consumable. It is spent by *reconnaissance* at least as often as by reading, and reconnaissance is where it gets wasted, because the instruments differ enormously in cost and the expensive ones do not look expensive.

### The ladder — climb no higher than your question

0. **Catalogue metadata.** Is it held, by whom, what year, is there an attachment, does the DOI resolve. Spends nothing about content.
1. **Counts.** Files matching a term, hits per term, notes per slug, cells per form, values per column. Spends almost nothing: a count is weak evidence about a corpus, and the record already treats it so.
2. **Structure.** Page count, PDF metadata, page offset, table of contents, running heads, section titles of a *source* (not of a vault note), and the error profile of a source's text layer. Spends a source's shape, not its claims.
3. **Field values.** `source-session` slugs, tags, dates, note counts per slug. Metadata *about* notes without rendering the notes.
4. **Titles and filenames.** ⚠️ **In this vault a filename is a claim** (the disclosure of 2026-08-16, `logbook/4`). This rung looks like rung 1 and costs like rung 5. It is the rung that killed the Harris 2020 blind on 2026-09-05: one title, *"Harris 2020 on the late plurality of limited liability"*, is that article's thesis.
5. **Bodies, abstracts, coded values, zero-instance tables.** Spends everything on the topic.

**Write the question down before climbing.** A rung climbed without a question in hand is a rung spent for nothing, and that is the commonest way the blind gets wasted.

**Measuring a text layer is rung 2, and settling a reading convention is not free.** Reading a notary's series to see how he writes his risk clause is a reading of the source's form, not of the cells. But record it in the spend row per topic (for example, "clause drafting: spent; cell values: clean"), because a convention ruling tells the coder something about the evidence.

### Four rules that follow

**The bundle's own cost may never be assessed from the material the bundle would withhold.** `make_blind_bundle.py --withhold-sessions` takes **slugs**, which are rung 3: nine sessions can be quarantined without reading one title. On 2026-09-05 a session climbed to rung 4 to decide whether a bundle was worth building, and by finding out, made the answer no. If the honest conclusion is "too expensive to blind", reach it from counts and slug lists.

**A count can prove a vault clean; only a title can prove it dirty. So accept "clean" and stop.** Zero hits across the mechanism terms is a real result needing no confirmation. The 09-05 sweep had it: `double liability` 0 files, `reserve liability` 0, `unlimited liability` 1. The vault was clean on the mechanism and dirty on the frame, and that was the whole answer.

**Check the standing table before spending anything.** If a prior slug already spent this material, cite its row rather than re-spending. `entity-census-scheme` (08-29) and `mutual-pole-scheme` (09-04) each read the same 33 MOC titles, six days apart, and the second row says so in terms. Re-spending buys nothing and costs a slug.

**Prefer the instrument that answers without discriminating.** Whole-store term sweeps, per-form cell counts and offset measurement are rungs 1–2, and they are how most selection questions get answered. Reserve rungs 4–5 for a question you have written down and cannot answer lower.

### Scope the spend, don't just record it

**A blind is not binary, and the table should stop implying it is.** The 09-05 brief found the distinction and had nowhere structured to put it: *"the blind is not uniformly spent — it is spent on the frame and clean on the mechanism."* Record spend **per topic** (frame against mechanism, form against characteristic, period against doctrine) so a later session can still code blind on the clean half. A row that says only "prejudices later coding of X" throws away a usable distinction.

### Budget first, reconcile after

Draft the standing-table row **before** reconnaissance, as an intended budget: the questions to be answered, the highest rung planned for each, and why nothing lower will do. Reconcile it at the end against what was actually read. **A row that ends higher than it budgeted must say what forced it.** That sentence is the only mechanism by which the ladder gets tested rather than admired. Then file the row in `logbook/4`: slug, date, what it spent, what that prejudices. Never remove a line; a spent blind does not un-spend. **Deleting the bundle afterwards does not un-spend it either. The standing row is the permanent record and stands whether or not the directory exists.**

**Check that the previous session actually filed its row.** On 2026-09-07 the operator's own row, written out in full in §9 of his brief, was absent from the table. The applying session transcribed it verbatim and said whose words they were. Transcribing a row someone already wrote is a repair; inventing one on their behalf is not.

### When the blind is already spent

Say so early, name the slug that spent it, and re-plan in the open rather than staging bundle theatre. An open pass with the spend disclosed is worth more than a bundle with a hole in it. Note also what a blind never protected in the first place: **documentation, scope, disambiguation and verification are decided by argument, not by sight**, so a spent blind is no reason to defer them.

### A holdback is protected by the bundle, not by secrecy

Withholding documents for a replication protects them only from a coder who is not given the means to derive them. The geniza holdback of 2026-12-03 (20 of 87) can be derived without the withheld list. The selection rule, stated in the bundle README, gives the 87 from the PGP's public data, and the committed `INSTANCES-` file names the 67 that were coded. **So a replication bundle carries neither the first pass's instance files nor its bundle README, and the coding chat is not granted `records/`.** Withhold, beside the list itself, any seeded script that regenerates it: that is why `build_geniza_extract.py` is `withheld` in C8. Record in the replication's standing-table row what the coder could have derived, and from what.

### A structural limit of `--withhold-types`

**Withholding a form's rows withholds its *antecedents* too.** Any characteristic whose locator or applicability depends on another cell **of the same form** becomes uncodable inside the bundle, and the coder can only guess or flag. `AP3` and `LR1` depend on `CF1`; `PY1`–`PY3` on `PY0`; `VF2` on `VF1`; `DR2` on `DR1`. On 2026-09-07 a coder resolved `CF1` from the sources, concluded there was no labour-supplying party, and took the locator as `members`, but the live `CF1` was `P`. The values survived only because the previous coding had already made them robust to both readings. **A re-coding bundle should either withhold the dependent cells and hand the coder its own antecedents, or accept that every such cell comes back flagged.** Neither is free, and the choice belongs to the operator.

## What the coding chat hands back

Into the bundle's `proposed-of/`, and carried into the live `records/` on application:

- a proposed rows CSV;
- a proposed type-rows CSV;
- where documents were read in full, the `INSTANCES-` and `INSTANCE-CHARS-` files (the deed-level record);
- a `NOTES-…md`;
- a priors file;
- the prompt it was given;
- a logbook draft;
- a commit message.

**Check for a filename collision first**, because the selection brief may already occupy `NOTES-<slug>-<date>.md`. Never overwrite; suffix yours (`NOTES-<slug>-coding-<date>.md`) and say why.

**This holds for every file any chat hands back (operator, coder, adjudicator, applier), and for every revision.**

- **Check the names.** Before naming a deliverable, list `records/` (the bundle's copy, or the live one) and refuse any name already there.
- **A revision ships under new names** (`-v2`, or a new date), never under the names of the version it replaces.
- **Rulings get a name of their own** (`RULINGS-<slug>-adjudication-<date>.md`), never the operator's file name.

The 2026-12-03 adjudication broke all three: its rulings took the name of the operator's conventions file, and its v2 zip reused v1's names. A zip may be flat, because it goes in through `import_bundle.py`, which refuses a clash.

Then answer these six, plainly, unprompted:

1. what was coded and on what evidence;
2. what could not be coded and why, saying for each primary-edition absence whether the page image was read;
3. which of your own expectations were falsified;
4. any characteristic that did not fit the evidence;
5. any dependence or well-formedness problem noticed **and not repaired**;
6. what to acquire next, and which cell it would move.

## The application pipeline, in order

**"Stage" is ambiguous, and you never resolve it by running `git`.** Asked to "stage the changes so I can commit", ask which is meant. One meaning is writing into the live working tree: that is this pipeline, and it needs the folder granted and the `data.csv` prohibition lifted in so many words. The other is merely moving the proposal files somewhere reachable. `git add` is not on the table in either case.

Ask once, up front (with your environment's question tool where it has one, otherwise in plain text): **which tree**, and **how far** (schema and data only, or also the generated files, the logbooks, the CHANGELOG). Then:

1. **Verify the destination is the tree the batch assumes, before writing anything.** `cmp` every file the batch touches against the bundle: `data.csv` row count and last id, the type vocabulary's code count, `datapackage.json` version, `codebook.md`, every view, every script. **Expect `data.csv` and the logbooks to differ, because the bundle's are scrubbed, and expect everything else to be identical. A difference anywhere else is the signal to stop.** Run the check suite, `check_counts.py` included, and confirm it is green *before* you make it dirty. If it is not, count the failures by check and by file, and report any later change in that number, not just the total. Record in the logbook that you did this and that no cell was reconsidered afterwards.
2. **Schema first, if a schema fix is what unblocks the batch.** A constraint that fails CI must land ahead of the rows, not after them.
3. **Vocabulary rows**, including any cross-dataset back-references (see below). **A value, definition or type-row term named after a source term carries that term in the source's script, with a locator** (`code-a-form`, Step 3). If the ruled or adjudicated text gives only a transliteration, put the scripted form to the maintainer before entering it. Do not add it silently, and do not leave it out. On 2026-12-03 `VF1` `stipulated-trust` went in as "*neʾemanut*" without נאמן כשני עדים כשרים, and the gap was caught only after the commit.
4. **Data rows.** A **re-coding edits the existing rows in place and mints nothing**: `(type_id, char_id)` is unique across the census, and ids a coder minted inside a bundle whose `data.csv` lacks the form are an artefact to be discarded.
5. **Regenerate, never hand-edit:** `build_codebook.py`, then `build_views.py` for every affected component (`--mechanism all` for `organizational_forms`). **Know what the generators actually contain before reporting a regeneration.** `codebook.md` is built from `datapackage.json` alone: the columns, the row count, the version, the missingness tokens. The views carry coded values, the value-type gloss and each type row's `name · tradition · period`. **An edit to a `definition`, a `key_source` or a `notes` field surfaces in no generated file at all.**
6. **Copy the batch's record out of the bundle into `records/` with `python3 scripts/import_bundle.py`, never by extracting a zip** (priors, coding notes, prompt, proposed rows, and the instance files), and `cmp` each copy before the bundle is archived or deleted. A manifest the applying session writes is written with `scripts/write_manifest.py`, with every entry the deposit will not hold declared. These copies are never aligned or tidied: a failed `cmp` means a copy was touched, and the bundle's version is the record. Any file the applying session itself writes into `records/` (rulings, a manifest, a corrections ledger) is aligned with `--new-record` before the commit message is handed over. **Register the instance files as a pass in `PASSES` in `scripts/check_counts.py`, in the same commit that adds them.** C6 fails both on a records file the script does not name and on a named file that does not exist, so the files and their registration must land together: on 2026-11-19 a commit order that split them would have failed CI.
7. **Logbooks.** Add a new entry at the **top** of each file, `## YYYY-MM-DD — ai — <what changed and why it matters>`, soft-wrapped, **with every Markdown table padded to equal column widths** (`check_tables.py --fix`). Logbook 1 is architecture · 2 inclusion/exclusion · 3 scripts and generators · 4 tests and results · 5 sources · 6 other. A second entry the same day takes `(ii)`.
8. **CHANGELOG.** Add a new `## <dataset> — <date>` block at the top, in the house register: bold lead sentence, then bullets, ending with the version decision and the checks.
9. **Commit messages** go in the chat, hard-wrapped at 72 with the subject ≤ 72. The maintainer commits himself; a copy in `proposed-of/` is optional. Where a batch was proposed and then applied, write **two**: the proposal message, and an `-applied-` one naming what actually landed, on the `shielding-witness` precedent.

   **Hand over staging that cannot go wrong.**
   - **One line per commit.** Give each commit as `cd ~/GitHub/HistorEE_codebooks && git add <paths> && git status --short`, and say what the status should show. A bare `git add` from a terminal opened elsewhere fails with `pathspec … did not match any files`, as it did on 2026-12-04.
   - **Write `python3`, never `python`.** The maintainer's Mac has no `python`; on 2026-12-04 a priors import failed on it unnoticed, and the blind's ordering was lost.
   - **A batch whose units bear on several forms** (pages of a treatise, not deeds) cannot pass `check_counts.py` C4, which keys on (unit, characteristic). Register its instance files in `STANDALONE` with the reason, until C4 keys on `type_id` (ruling 3 of `records/RULINGS-shirka-shutafut-adjudication-2026-12-04.md`).
   - **Never ask for hunk staging.** When two commits change the same file, put the working tree into the first commit's state, keep the second commit's edits aside, and restore them after the maintainer reports the first commit.
   - **Confirm each commit before building on it, by reading files, not by running `git`.** Read `.git/logs/HEAD` for the subject. Compare each file's blob hash (`sha1(b"blob <len>\0" + bytes)`, with CRLF normalised for `eol=lf` text) against the entries in `.git/index`.
10. **Re-run the whole check suite** and report.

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

## Mine to do, and yours

**Mine, without asking:**

- read anything in the granted folders;
- run the scripts, `frictionless`, and any read-only diagnostic;
- write and regenerate files once the maintainer has said to apply;
- draft logbook entries, CHANGELOG blocks and commit messages;
- clean up artefacts I created.

**Yours, always:**

- **`git`.** Never run it: not `add`, not `commit`, not `stash`, not `checkout`. An agent's sandbox can leave `index.lock` files that block your client, and the history is yours. *Reading* `.git/logs/HEAD` or `.git/COMMIT_EDITMSG` is a file read, not running `git`, and is legitimate (see the reflog rule below).
- **Granting folders**, and lifting the no-edit prohibition on `data.csv`. Until you say so in so many words, the deliverable is a proposal. **A licence naming five rows does not reach a sixth**, even when the sixth is a defect the batch itself created.
- **Theory calls**: promoting a characteristic into a component set, a comparative claim, a co-occurrence declaration with no precedent, and anything touching another census's vocabulary that is not already implied by a declaration this batch made. **Declaring a claim set for a dataset that has none is one of these.** The loss census's `PR1`/`PY0` pair is legitimate because it was fixed *before* the coding; choosing a pair after the rows exist is retrospective selection. **A reading convention for a primary edition is one too**, and it is ruled before the rows.
- **Deletions and renames** of anything you did not create. **A licence to *recode* a cell is not a licence to remove it.** Where the defect is the row rather than the value, no recode is correct. Say so, propose the removal, and name any id-policy consequence it forces.

## Rules this pipeline exists to enforce

**Do not repair a defect inside the batch that motivated it.** Flag it, write the patch to `proposed-of/`, and leave it. The one exception is a defect that *blocks* the batch. That lands as its own commit ahead of the rows, and the logbook says it was flagged in the coding pass and applied afterwards.

**Declare non-independence before the rows, not after.** Two sources where the later cites the earlier are one witness on what they share. **One author twice is one witness**, and so are two works sharing an upstream. Two censuses coded from the same pages of one article are not independent, and no agreement between them is a finding. When a declaration is directed at you and is false under a scope decision you made, refuse it and say why.

**Declare the mirror case too, because it is the one that gets missed: an independent witness who does not testify is not a corroboration.** Independence is necessary but not sufficient. Harris 2000 was acquired precisely because it sits outside the Hansmann–Kraakman–Squire grid that four other rows depend on. It is outside it by measurement: 0 hits on all three names, 0 on `asset partitioning` and `entity shielding`. **It also never asks the creditor-ranking question**, so `AP1` came back `.NR`, and the row could neither corroborate nor contradict a single HKS-derived cell. **A recruitment hazard recorded on another row is discharged by evidence, never by an acquisition.** When the named corrective arrives and returns silence, say so in that row's `key_source`, mark the sentence it corrects, and leave the hazard standing.

**Write the reverse declaration too.** A cross-dataset co-occurrence declared in one vocabulary and not the other is invisible to half its readers. Precedent is bidirectional. The exception is an *assessed negative*, which must be left out and explained in prose, because `cooccurrence_basis` cannot express it. **Prose is the fallback for when the column cannot carry the relation, so check whether it actually cannot.** The single-basis defect bites only when the target row's existing basis differs from the one being declared. Where it is already the same basis, the column can carry it and the prose instruction is over-cautious. Say so, recommend both, and leave the choice to the maintainer.

**A citation string that names more than one held work is a defect, not a shorthand.** Resolve it from the cells' own internal evidence, and check the *store* rather than the catalogue for further candidates; the third one is the one nobody counted.

**When something you already wrote stops being true, correct it in place and mark the correction.** Do not leave it standing, and do not silently rewrite it. A logbook entry saying "left untouched, it will fail CI" is a lie the moment the thing gets fixed; add the forward pointer to the entry that fixed it. **This binds hardest on what you wrote earlier the same day.** A recommendation falsified by an acquisition made hours later is exactly the case the rule is for, and so is a housekeeping claim falsified by your own end-of-batch sweep. **And it binds hardest of all on a claim about your own evidence.** On 2026-09-08 an entry asserting that every falsification claim rested on demonstrable ordering was written hours before a count found one priors file against four blind batches. **A sentence about evidence is itself a claim that has to be counted.**

**A standing prohibition is discharged by an audit at the row count it was written for, not for ever.** When the census grows past that count, the prohibition binds rows the audit could not see. Re-run it over what was added, and say which run covered which rows.

**Before diagnosing drift, read the reflog, and check you ran the right command.** Absence of tooling is not absence of practice. A generated file that disagrees with its generator may have been changed by the maintainer on purpose, and `git log`'s messages will say so. Recommending a regeneration that destroys deliberate work is worse than leaving it alone. A `--check` that reports staleness may simply have been given the wrong arguments; verify the invocation before you report the file.

**Reconcile the operator's withheld predictions against the coding, and put the table in `logbook/4`.** The brief's withheld section exists to be tested; a batch that never scores it has thrown away its main product. Say which predictions were confirmed, which falsified, and **in which direction**. On 2026-09-07 the operator predicted `AP3=0` and the coding returned `.NR`: a failure toward a *stronger* claim than the brief expected, and that distinction is only visible from inside the source. **Score the misses too.** A prediction that the coder would notice a stale form count in a definition went unremarked, and the end-of-batch sweep caught what the coder had quoted without testing.

**Clean up your own side-effects.** `build_views.py --format tex` writes a `.tex` and nothing else; it compiles **no** PDF, on either dataset. A PDF has no `--check` and cannot be verified stale, so a committed one belongs in the tree as a **dated snapshot** (`--risk-pooling-2026-08-19.pdf`) rather than as a file claiming to track the data. Check what you leave behind before handing the tree over, and never leave an untracked artefact where a `git add -A` will sweep it up. **A bundle you wrote into cannot be restored**, because its `data.csv` is the scrubbed copy and the live file has moved on. Say it is spent, copy its record into `records/` first, and only then archive or delete it.

**Judge the batch by what the matrix learned, not by cells filled.** Name the value that gained an instance, the pair that stopped being a function, the facet that learned nothing. **Report new *signatures* and new *value-instances* separately.** A row can add twenty-three substantive cells, occupy a component signature no form held before, and contribute no new state anywhere. A component that gained nothing is a result and belongs in the CHANGELOG. **An uncoded row with a reasoned refusal is a result too**: `confraternita`, `joint_stock`.

## Finally

End every recoding session with a report note in the Foam vault (`myfoamrepo/notes/`), so the session is not forgotten. In every environment that note is the session record: status, files changed, checks, what was coded, headline results, and what is still open for the maintainer. Where your environment also has a shared store the maintainer's next session reads (in claude.ai, the Project: `references/env-claude-ai.md`), write the same record there. **When a later pass supersedes a record, correct the old one in place and give it a forward pointer**, because two records that disagree are worse than one that is merely out of date.