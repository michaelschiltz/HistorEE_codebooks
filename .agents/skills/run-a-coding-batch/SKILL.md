---
name: "run-a-coding-batch"
description: "Run a HistorEE_codebooks coding batch end to end: set up the blind bundle and the separate coding chat, then apply an approved proposal to the live repo — schema, vocabulary, data, generated files, logbooks, CHANGELOG and commit messages. Use when planning a batch, building a blind bundle, or when the maintainer says to write a proposal into the live tree."
metadata:
  version: "2026-12-12.1"
  canonical: "HistorEE_codebooks/.agents/skills/run-a-coding-batch"
---

# Running a coding batch, end to end

This skill is the envelope around a coding pass. **For turning sources into rows, use the `code-a-form` skill.** This one covers what happens before it (the blind, the separate chat) and after it (applying an approved proposal to the live tree). The repository is `HistorEE_codebooks` and the vault is `HistorEE_vault` (the maintainer's clones are `~/GitHub/HistorEE_codebooks` and `~/GitHub/HistorEE_vault`). `AGENTS.md`, `CONTRIBUTING.md` and `CHARACTER-CODING.md` in the repo carry the doctrine and take precedence over anything here.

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

## The operator's part: primary editions and the blind economy

The operator chat reads `references/operator.md` in full before any reconnaissance. It covers settling the reading of a primary edition before any row exists, and the blind economy: the spend ladder, budgets and their reconciliation, spent blinds, holdbacks, redacting a definition without removing its scope, and the structural limit of `--withhold-types`.

## Priors, and why an mtime is not evidence

**Write the priors down in a file before opening the source, and quote them back verbatim in answer 3.** An expectation reconstructed after reading is not a falsification, and the difference is invisible to a reader unless the file predates the reading.

**A filesystem timestamp does not establish that.** An mtime is mutable and carries no commitment, so a priors file written after the fact is indistinguishable from one written before. An audit on 2026-09-08 found that the census carried **one** `PRIORS` file against **four** blind coding batches, while the string `falsif` appeared **67 times** across the tracked record. Most falsification claims therefore rested on the coder's own narrative, written in the same session as the coding. That is a weaker thing and should be read as such.

**So: write `records/PRIORS-<slug>-<date>.md` and have the maintainer COMMIT it before the coding chat opens a source.** A commit that precedes another commit is evidence; a file that merely exists is not. It costs one commit per batch, and it is the only thing that makes the blind checkable by someone who was not here. A batch whose priors were not committed first should say so in its own notes.

**The coding chat confirms the priors commit itself, by its hash, before it opens a source; a report is not evidence** (ruled 2026-12-04, CONTRIBUTING §3). On 2026-12-04 the shirka-shutafut priors import failed unnoticed (`python` is not on the maintainer's Mac) and the coder opened its sources on «Everything was pushed» with nothing committed (`records/CORRECTIONS-shirka-shutafut-priors-ordering-2026-12-04.md`). Before opening `sources/`, the coder needs either the `git log` line of the priors commit pasted by the maintainer, with the priors' sha256 printed from `records/` matching the hash the coder printed when writing them, or, where it can read the live tree, the file in `.git/index` with the matching blob hash. Without one of the two it waits.

**The prompt on record must be the prompt given, and its hash proves it** (ruled 2026-12-10, CONTRIBUTING §3). With its priors, the coding chat prints the sha256 of the prompt exactly as it received it: the file at the bundle's root, or the text the maintainer pasted, saved as a file first. At application the copy that goes into `records/PROMPT-…` must carry that hash. If the operator's copy differs, the bundle's copy goes in under a successor name (`-bundle-copy-`) and a `CORRECTIONS-` file says which one was given. On 2026-12-10 the tracked `PROMPT-chartered-corporation-coding-v2-2026-09-06.txt` (90 lines) turned out not to be what the coder had read; the 145-line copy at the bundle's root was, and it was settled only because the coder's notes happened to repeat four sentences found in it alone (`records/CORRECTIONS-chartered-corporation-prompt-v2-2026-12-10.md`).

## Where the paperwork lives

There are two directories, and the line between them is a line about **what the deposit is allowed to cite**.

**`records/` is tracked and preserved verbatim.** It holds the artefacts of a completed batch that the tracked record reasons from: selection briefs, coding notes, priors, the prompts handed to a blind chat, the rows as proposed, and the only surviving copy of anything deleted from the census. **Nothing in it is ever reformatted, re-wrapped or re-aligned.** `check_softwrap.py` and `check_tables.py` both exclude it, on the same ground as the verbatim `LICENSE-DATA.md`. Reformatting evidence is the wrong instinct. **The rule attaches at a file's first commit** (adopted by MS on 2026-11-21, CONTRIBUTING §3). A file this session writes into `records/` itself (operator brief, rulings, corrections ledger, collation, shortlist) gets `python3 scripts/check_tables.py --fix --new-record <file> ...` before it is handed over for commit. The script reads `.git/index` and refuses any file already tracked, so it cannot touch the committed record. **Never pass it a file carried out of a blind bundle** (coder's notes, priors, prompt, proposed rows, instance files): those go in byte-exact, and the `cmp` in step 6 of the application pipeline (`references/application.md`) must pass. **A record corrected later is succeeded, not rewritten**: write a dated successor file and a corrections ledger beside it, as on 2026-11-03 (`act-census-2026-11-03.csv` beside `-2026-10-27.csv`).

**`records/` is append-only, and since 2026-12-04 the commit enforces it.** The pre-commit hook refuses a commit that modifies, deletes or renames a tracked file in `records/` (`records/README.md` apart). The one way through is a new `records/CORRECTIONS-*.md`, staged in the same commit and named in `RECORDS_REWRITE_CORRECTIONS`. **Never extract a zip into `records/`, and never tell the maintainer to.** On 2026-12-03 two adjudication zips were unzipped there by hand, and each carried a top-level file named like an existing record. The first replaced the pass's scope and conventions; the second replaced seven files of the first (`records/CORRECTIONS-geniza-partnership-rulings-overwrite-2026-12-04.md`). **Bring files in with `python3 scripts/import_bundle.py <zip or dir>`**, `--dry-run` first. It copies byte for byte and skips identical files. If any name exists with other bytes, it refuses the whole import and writes nothing.

**A manifest declares what the deposit will not hold.** `check_counts.py` C8 checks every `MANIFEST-*.sha256` entry against the tracked tree. Source PDFs under `./sources/` are excepted as a class; nothing else is, unless the manifest's own header declares it with a reason. Write every manifest with `python3 scripts/write_manifest.py <dir> <MANIFEST-…sha256> --uncommitted 'GLOB | reason' --withheld 'GLOB | reason'`, which refuses a declaration without a reason. What goes where:

- **`uncommitted`:** third-party text and images (digital editions under a non-compatible licence, library images).
- **`withheld`, naming the event that releases them:** anything that would undo a blind before its replication. That means a holdback list, and any seeded script that regenerates one.
- **Committed:** our own scripts, logs and summaries.

Before 2026-12-04 the PDF class was the only exception. The geniza pass's digital editions and page images matched none of it, and C8 failed 317 times on its first records commit, which nobody had audited before committing. A manifest is a record, so a missing declaration cannot be added afterwards: older manifests carry theirs in `MANIFEST_CLASSES` in the script.

**`proposed*/` stays gitignored** and holds work in flight and drafts superseded by the thing they became: open `PATCH-` proposals, `COMMIT-MSG-` files whose text Git already holds, `LOGBOOK-DRAFT-` files whose content is in the logbooks.

**The citation rule.** A logbook entry, a `key_source` or a cell note may cite `records/` as **evidence**. It may cite `proposed-of/` only as a **pointer to open work**, and that pointer must be resolved when the work is. **Never write a citation to a file that is not in the repository.** On 2026-09-08 the tracked record was found citing the ignored folder 47 times, nine of them at files an earlier tidy had already removed, and one of those from a coded cell in `data.csv`. **A batch that cites its own coding record must copy that record out of the bundle at application time**, or it has written a dangling reference in advance.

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

## The application pipeline

The application chat reads `references/application.md` in full before it writes anything into the live tree: the pipeline in order, rewriting a CSV without reformatting it, version bumps, and the checks, with what each one does and does not test. The pipeline ends with two steps that are easy to leave for later and must not be: **closing the bundle** (step 11) and, for a batch that coded documents with public images, **putting the documents into Zotero as source items** (step 12).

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

**Clean up your own side-effects.** `build_views.py --format tex` writes a `.tex` and nothing else; it compiles **no** PDF, on either dataset. A PDF has no `--check` and cannot be verified stale, so a committed one belongs in the tree as a **dated snapshot** (`--risk-pooling-2026-08-19.pdf`) rather than as a file claiming to track the data. Check what you leave behind before handing the tree over, and never leave an untracked artefact where a `git add -A` will sweep it up. **A bundle you wrote into cannot be restored**, because its `data.csv` is the scrubbed copy and the live file has moved on. Say it is spent, copy its record into `records/` first, and only then archive or delete it. **Closing the bundle is a step of the pipeline, not a later tidy** (`references/application.md`, step 11): every file the bundle holds that the repository does not is brought in or set aside with a reason before the bundle goes. On 2026-12-10, 21 spent bundles in `~/GitHub` were found to hold the only copies of twelve bundle manifests, two prompts and a whole coding record (`records/NOTES-bundle-rescue-2026-12-10.md`).

**Judge the batch by what the matrix learned, not by cells filled.** Name the value that gained an instance, the pair that stopped being a function, the facet that learned nothing. **Report new *signatures* and new *value-instances* separately.** A row can add twenty-three substantive cells, occupy a component signature no form held before, and contribute no new state anywhere. A component that gained nothing is a result and belongs in the CHANGELOG. **An uncoded row with a reasoned refusal is a result too**: `confraternita`, `joint_stock`.

## Finally

End every recoding session with a report note in the Foam vault (`HistorEE_vault/notes/`), so the session is not forgotten. In every environment that note is the session record: status, files changed, checks, what was coded, headline results, and what is still open for the maintainer. Where your environment also has a shared store the maintainer's next session reads (in claude.ai, the Project: `references/env-claude-ai.md`), write the same record there. **When a later pass supersedes a record, correct the old one in place and give it a forward pointer**, because two records that disagree are worse than one that is merely out of date.