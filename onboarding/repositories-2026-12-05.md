---
marp: true
theme: historee
paginate: true
title: Two repositories, one discipline — a self-guided onboarding
---

<!-- _class: dark -->
<!-- _paginate: false -->

###### HistorEE · self-guided onboarding

# Two repositories, one discipline

#### How the codebooks and the Foam vault talk to each other, and why a coding session sometimes has to keep them apart.

Work through it alone first (60–75 minutes), then bring your answers to the seminar.

##### State described: 5 December 2026. A slide deck in Markdown: present it with Marp for VS Code (theme `onboarding/marp/historee.css`), or read it here. Facilitator notes appear on GitHub and are hidden on the slides.

> **Notes.** This deck follows `ONBOARDING.md`, the canonical manual. Where the deck and the repositories' own files disagree, the files win: `AGENTS.md`, `CONTRIBUTING.md` and `CHARACTER-CODING.md` in the codebooks; `AGENTS.md` and `tags.md` in the vault. Each "Try it" slide is followed by its answer; the notes under each slide give the manual's section and what the seminar will ask. The Claude Slides deck and the Google Slides copy in the project Drive folder are presentations of the same content.

<!-- Notes. This deck follows ONBOARDING.md, the canonical manual. Where the deck and the repositories' own files disagree, the files win: AGENTS.md, CONTRIBUTING.md and CHARACTER-CODING.md in the codebooks; AGENTS.md and tags.md in the vault. Each "Try it" slide is followed by its answer; the notes under each slide give the manual's section and what the seminar will ask. The Claude Slides deck and the Google Slides copy in the project Drive folder are presentations of the same content. -->

---

<!-- _class: cards3 -->

###### Start here

## How to use this deck on your own

- **Pause on every "Try it" slide**<br>Work the question on paper before you move on. The slide after it holds the answer.
- **Keep the notes open**<br>Each slide's notes name the section of the manual it comes from, and what the seminar will ask you.
- **Have both repositories open**<br>Clone HistorEE_codebooks and HistorEE_vault, and look up each file a slide names. That is half the learning.

#### You need pen and paper and 60–75 minutes. If a term stops you, the glossary is slide 27.

> **Notes.** The three exercises are slides 8, 13 and 23; the self-check is slide 28. In the seminar, collect everyone's answers before discussing them, so the group can see where readers diverged. One caution before opening the vault: if a newcomer may be asked to code blind soon, settle what to avoid with the maintainer first (`ONBOARDING.md` §10, step 6). Reading the vault cannot be undone.

<!-- Notes. The three exercises are slides 8, 13 and 23; the self-check is slide 28. In the seminar, collect everyone's answers before discussing them, so the group can see where readers diverged. One caution before opening the vault: if a newcomer may be asked to code blind soon, settle what to avoid with the maintainer first (ONBOARDING.md §10, step 6). Reading the vault cannot be undone. -->

---

<!-- _class: cards2 -->

###### The picture

## Evidence in one repository, claims in the other

- **HistorEE_codebooks · the evidence**<br>Two feature-coded censuses of historical institutional forms, with their schemas, controlled vocabularies and a record of every coding decision.
- **HistorEE_vault · the claims**<br>Several hundred atomic Markdown notes, each arguing one thing, linked by wikilinks and organised through hub notes (MOCs).

#### A coding session turns the vault's sources and arguments into rows. In its blind variant, it hides the vault from the coder, so the coding can contradict an expectation instead of restating it.

> **Notes.** `ONBOARDING.md` §1. The manual calls this double relation, the vault as the coder's evidence and as the coder's contaminant, "the single most important thing" in it. Seminar question: why can't one repository hold both? (Because the blind protocol has to be able to withhold the claims without touching the evidence.) Current note counts live in the vault's generated `graph/stats.md`, not in any manual.

<!-- Notes. ONBOARDING.md §1. The manual calls this double relation, the vault as the coder's evidence and as the coder's contaminant, "the single most important thing" in it. Seminar question: why can't one repository hold both? (Because the blind protocol has to be able to withhold the claims without touching the evidence.) Current note counts live in the vault's generated graph/stats.md, not in any manual. -->

---

###### The picture

## The two repositories at a glance

|                         | HistorEE_codebooks                      | HistorEE_vault (the vault)                       |
|-------------------------|-----------------------------------------|----------------------------------------------|
| Unit                    | One row: one characteristic of one form | One note: one claim                          |
| Format                  | UTF-8 CSV and a Frictionless schema     | Markdown, YAML frontmatter, wikilinks        |
| Generated, never edited | `codebook.md`, `views/`                 | `graph/graph.html`, `graph/stats.md`         |
| Enforcement             | CI and local check scripts              | Pre-commit hook and CI (`validate_vault.py`) |
| Narrative record        | Six logbooks, CHANGELOG, `records/`     | `source-session` frontmatter, `git blame`    |
| Editor                  | VS Code                                 | VS Code with the Foam extension              |

#### Both are public. A push is publication, under CC BY 4.0.

> **Notes.** `ONBOARDING.md` §2. Both are citable through Zenodo: the codebooks' concept DOI is 10.5281/zenodo.21341360; the vault's DOI is cited in Part 2 of the application and marked [verify] in the manual. Every push of either repository is anchored in the public research-ledger by a tracked pre-push hook, so the order of priors, codings and adjudications rests on an independent timestamp. Code in both is MIT-licensed.

<!-- Notes. ONBOARDING.md §2. Both are citable through Zenodo: the codebooks' concept DOI is 10.5281/zenodo.21341360; the vault's DOI is cited in Part 2 of the application and marked [verify] in the manual. Every push of either repository is anchored in the public research-ledger by a tracked pre-push hook, so the order of priors, codings and adjudications rests on an independent timestamp. Code in both is MIT-licensed. -->

---

<!-- _class: cards3 -->

###### The codebooks · the evidence

## Three layers, one source of truth

- **Data**<br>`data.csv`: plain UTF-8 text, and canonical. Never round-tripped through Excel, which mangles encodings, dates and leading zeros.
- **Schema**<br>`datapackage.json`: field names, types, enums and keys, as a Frictionless Table Schema.
- **Codebook**<br>`codebook.md`: generated from the schema by `build_codebook.py`. Never edited by hand; it goes stale when the data change.

#### Around them: `vocabularies/`, `views/` (generated), `logbook/`, `records/`, `onboarding/` and `scripts/`.

> **Notes.** `ONBOARDING.md` §3.1–3.2. `EDITING-CSV.md` gives three safe ways to edit `data.csv` in VS Code: plain text, Rainbow CSV, Edit CSV. `.gitignore` refuses `*.xlsx` for the reason on the slide. The views and the codebooks publish counts, so they are checked in CI and by the pre-commit hook. Seminar question: why is the generated file the one that goes stale, not the one you edit?

<!-- Notes. ONBOARDING.md §3.1–3.2. EDITING-CSV.md gives three safe ways to edit data.csv in VS Code: plain text, Rainbow CSV, Edit CSV. .gitignore refuses *.xlsx for the reason on the slide. The views and the codebooks publish counts, so they are checked in CI and by the pre-commit hook. Seminar question: why is the generated file the one that goes stale, not the one you edit? -->

---

<!-- _class: cards3 nums -->

###### The codebooks · the evidence

## The only licence for comparison

With enough characteristics, any two forms separate. So the sets a comparison may run on are declared in advance.

- **13**<br>**WP2 · continuity of capital.** Entity shielding, capital lock-in, transferable claims, legal personality, perpetual succession.
- **8**<br>**WP1 · management of loss.** Owner shielding, outcome coupling, loss sharing, risk pooling.
- **12**<br>**none.** Description only, never part of a comparative claim.

##### No claim runs on all 33 characteristics. The set is fixed before the coding it is tested on. Promoting a characteristic into a set is a theoretical claim, not housekeeping.

> **Notes.** `ONBOARDING.md` §3.4; `AGENTS.md`, "Claims, not columns". The problem is Watanabe's ugly duckling theorem: discriminating power is free, so "it lets us tell X from Y" never justifies a new characteristic. The sets live in the vocabulary's `component` and `work_package` columns. Each component has its own generated view; read the second line of a view, which states its filter, before trusting it. The counts here are for `organizational_forms`.

<!-- Notes. ONBOARDING.md §3.4; AGENTS.md, "Claims, not columns". The problem is Watanabe's ugly duckling theorem: discriminating power is free, so "it lets us tell X from Y" never justifies a new characteristic. The sets live in the vocabulary's component and work_package columns. Each component has its own generated view; read the second line of a view, which states its filter, before trusting it. The counts here are for organizational_forms. -->

---

<!-- _class: cards2 -->

###### The codebooks · the evidence

## Conventions a newcomer gets wrong first

- **Missingness is split**<br>`.NR` not recorded · `.IL` illegible · `.NA` not applicable · `.TI` tied · `0` observed absence. No cell is ever blank.
- **P is structure, not a hedge**<br>Half-present within one arrangement. Uncertainty goes in `confidence`; analogy goes in `notes`.
- **Articulated means the tradition said it**<br>In its own idiom, in a primary text. A modern scholar's functional gloss is analyst-imposed.
- **Disagreement is coded, not resolved**<br>A value of "mixed" can hold a scholarly dispute open on purpose.

> **Notes.** `ONBOARDING.md` §3.5 and `AGENTS.md`, "Missing values". Also in §3.5: two-limb characteristics (one limb present and one structurally absent is `P`; one answered and one unevidenced is `.NR`), and dependence, where `applicability_on` records whether a cell exists and `dependence_group` whether it adds evidence; the two are never merged. `.TI`, a tie across a form's instances, entered the schema on 2026-12-03 and is newer than the manual's §3.5. The next slide tests these four.

<!-- Notes. ONBOARDING.md §3.5 and AGENTS.md, "Missing values". Also in §3.5: two-limb characteristics (one limb present and one structurally absent is P; one answered and one unevidenced is .NR), and dependence, where applicability_on records whether a cell exists and dependence_group whether it adds evidence; the two are never merged. .TI, a tie across a form's instances, entered the schema on 2026-12-03 and is newer than the manual's §3.5. The next slide tests these four. -->

---

<!-- _class: paper cards2 -->

###### Try it · 1 of 3

## Code these four cells

- **A**<br>A source describes a fund in detail but never asks whether a member's private creditors could reach it. What value does that characteristic take?
- **B**<br>A child characteristic is `.NA` for a form, yet its parent is coded `P`. What should you suspect?
- **C**<br>You coded `P` with low confidence, and your note argues the feature was really absent. Keep the `P`?
- **D**<br>A modern historian calls an arrangement "functionally a limited liability". Is the cell articulated?

> **Notes.** Give readers five minutes. Each case is a real error from the repository's history, named in `AGENTS.md` or `ONBOARDING.md` §3.5. Ask them to write the value and one sentence of reason for each.

<!-- Notes. Give readers five minutes. Each case is a real error from the repository's history, named in AGENTS.md or ONBOARDING.md §3.5. Ask them to write the value and one sentence of reason for each. -->

---

<!-- _class: ans cards2 -->

###### Answer · 1 of 3

## Silence is not absence

- **A · `.NR`, never `0`**<br>The source does not ask the question, so a `0` would assert an absence the evidence cannot support.
- **B · the parent is probably `0`**<br>Inapplicability runs backwards: a child's `.NA` is evidence about its parent.
- **C · almost always a `0`**<br>A `P` beside low confidence and a note arguing for `0` is how the *waqf* pooling error survived.
- **D · no: analyst-imposed**<br>Articulated needs the tradition's own idiom. CI forbids it beside a `[verify]` citation.

> **Notes.** The cases behind the answers: A, `bazacle_mill` `AP1` and `asiento_averia` `AP1`, both `.NR` because neither source asks whether a member's private creditors could reach the fund (`AGENTS.md`). B, `waqf_khayri` `LR4`, corrected from `P` to `0` on exactly this reasoning. C, `AGENTS.md`, "P means half-present". D, `ONBOARDING.md` §3.5. Seminar question: which of the four would a validator catch, and which only a reader? (Only D is caught by CI, and only when a `[verify]` sits beside it.)

<!-- Notes. The cases behind the answers: A, bazacle_mill AP1 and asiento_averia AP1, both .NR because neither source asks whether a member's private creditors could reach the fund (AGENTS.md). B, waqf_khayri LR4, corrected from P to 0 on exactly this reasoning. C, AGENTS.md, "P means half-present". D, ONBOARDING.md §3.5. Seminar question: which of the four would a validator catch, and which only a reader? (Only D is caught by CI, and only when a [verify] sits beside it.) -->

---

<!-- _class: cards2 ghost2 -->

###### The codebooks · the evidence

## `records/` against `proposed-of/`

- **`records/` · tracked, verbatim**<br>Selection briefs, priors, prompts, proposed rows, rulings. Never reformatted or tidied, because it is evidence. Since 4 December the commit refuses to rewrite it.
- **`proposed*/` · gitignored**<br>Work in flight and superseded drafts. Cite it only as a pointer to open work, resolved when the work is.

#### Never cite a file that is not in the repository.

##### An audit on 8 September 2026 found 47 such citations, nine already broken.

> **Notes.** `ONBOARDING.md` §3.7; `records/README.md`. The append-only rule is enforced by `.githooks/pre-commit`: it refuses to modify, delete or rename a tracked file in `records/` unless a `CORRECTIONS` file staged in the same commit is named. It came after adjudication zips, unpacked by hand on 3 December, overwrote eight committed records (CHANGELOG, Unreleased). Logbooks: six running logs, newest entry at the top, corrected by adding a dated entry, never by erasing (§3.8).

<!-- Notes. ONBOARDING.md §3.7; records/README.md. The append-only rule is enforced by .githooks/pre-commit: it refuses to modify, delete or rename a tracked file in records/ unless a CORRECTIONS file staged in the same commit is named. It came after adjudication zips, unpacked by hand on 3 December, overwrote eight committed records (CHANGELOG, Unreleased). Logbooks: six running logs, newest entry at the top, corrected by adding a dated entry, never by erasing (§3.8). -->

---

<!-- _class: cards2 -->

###### The vault · the claims

## One note, one claim

- **Atomic and argument-shaped**<br>A note argues one thing; if it argues two, split it. Titles are theses: *The sea loan is a contingent claim not a loan.* Every note links to a thematic hub and a project hub.
- **What the frontmatter says**<br>`type`: permanent, moc, source or reference · `tags`: concepts only · `source-session`: the session it came from · `database`: the census it draws on · `status`: stub, seed or developed.

#### Tags name concepts, never provenance or navigation. Tooling, acquisitions and archives tags are quarantined from argument notes.

> **Notes.** `ONBOARDING.md` §4.1–4.4; the vault's `tags.md` is the controlled vocabulary. Hubs are Maps of Content in `mocs/`: project hubs (`MOC - HistorEE`), thematic hubs and regional archive hubs. `scripts/validate_vault.py` checks frontmatter, headings, links and tags; the pre-commit hook (`git config core.hooksPath .githooks`) validates and regenerates `graph/graph.html` and `graph/stats.md`; `scripts/new_note.py` scaffolds a correct note. Boundary test for tags: a claim that digitisation funding conditions what survives into view is an argument, tagged `provenance`, `selection` or `legibility`.

<!-- Notes. ONBOARDING.md §4.1–4.4; the vault's tags.md is the controlled vocabulary. Hubs are Maps of Content in mocs/: project hubs (MOC - HistorEE), thematic hubs and regional archive hubs. scripts/validate_vault.py checks frontmatter, headings, links and tags; the pre-commit hook (git config core.hooksPath .githooks) validates and regenerates graph/graph.html and graph/stats.md; scripts/new_note.py scaffolds a correct note. Boundary test for tags: a claim that digitisation funding conditions what survives into view is an argument, tagged provenance, selection or legibility. -->

---

<!-- _class: dark center -->

###### The fact the blind protocol turns on

## In this vault, a filename is a claim

#### Because titles are theses, a directory listing discloses arguments. It can spend a blind as thoroughly as reading the notes.

> **Notes.** `ONBOARDING.md` §4.5; logbook 4, 2026-08-16. The header of `scripts/make_blind_bundle.py` lists the early leaks this caused: on 2026-08-18, matching `source-session` frontmatter to find quarantined notes returned twelve filenames, and the filenames were the claims. Hence the bundle builder removes material instead of telling the coder what not to read: to avoid a file, the coder has to identify it, and identifying it discloses it.

<!-- Notes. ONBOARDING.md §4.5; logbook 4, 2026-08-16. The header of scripts/make_blind_bundle.py lists the early leaks this caused: on 2026-08-18, matching source-session frontmatter to find quarantined notes returned twelve filenames, and the filenames were the claims. Hence the bundle builder removes material instead of telling the coder what not to read: to avoid a file, the coder has to identify it, and identifying it discloses it. -->

---

<!-- _class: paper cards2 -->

###### Try it · 2 of 3

## Rank these by what they cost the blind

- **A**<br>Count how many vault notes carry a given `source-session` slug.
- **B**<br>List the filenames in `mocs/` to see what the vault covers.
- **C**<br>Check whether Zotero holds a PDF of a source.
- **D**<br>Read a source's table of contents to find its page offset.

#### Cheapest first. Which one looks cheap and isn't?

> **Notes.** Readers should rank all four before advancing. The previous slide holds the key to the trap.

<!-- Notes. Readers should rank all four before advancing. The previous slide holds the key to the trap. -->

---

<!-- _class: ans -->

###### Answer · 2 of 3

## C, A, D … and B costs the most

| Rung | Instrument                               | Spends                               |
|------|------------------------------------------|--------------------------------------|
| 0    | Catalogue metadata (C: is the PDF held?) | Nothing about content                |
| 1    | Counts (A: notes per slug)               | Almost nothing                       |
| 2    | Structure (D: contents, page offset)     | A source's shape, not its claims     |
| 3    | Field values (slugs, tags, dates)        | Metadata without the notes           |
| 4    | Titles and filenames (B)                 | Looks like rung 1, costs like rung 5 |
| 5    | Bodies, abstracts, coded values          | Everything on the topic              |

#### Write the question down before you climb. A count can prove a vault clean; only a title can prove it dirty.

> **Notes.** `ONBOARDING.md` §6.4, "The blind economy". Draft the standing-table row in logbook 4 before reconnaissance, as a budget, and reconcile it after; a row that ends higher than budgeted must say what forced it. Record spend per topic, not as a yes or no. A spent blind never un-spends, and deleting a bundle does not un-spend it either. When the blind is already spent, run an open pass with the spend disclosed: that is worth more than bundle theatre.

<!-- Notes. ONBOARDING.md §6.4, "The blind economy". Draft the standing-table row in logbook 4 before reconnaissance, as a budget, and reconcile it after; a row that ends higher than budgeted must say what forced it. Record spend per topic, not as a yes or no. A spent blind never un-spends, and deleting a bundle does not un-spend it either. When the blind is already spent, run an open pass with the spend disclosed: that is worth more than bundle theatre. -->

---

###### How they talk

## Five channels between the repositories

1. **The vault is the coder's evidence.** Code from the maintainer's sources and notes; an open question in a note means low confidence.
2. **The `database` field links a claim to data.** A note naming a census is anchored in it, and the graph draws the edge.
3. **`source-session` slugs are quarantine handles.** The bundle builder withholds notes by slug, then scrubs every link to them.
4. **Batches write to both trees.** Notes and hub entries in the vault; rows, logbooks and records in the codebooks.
5. **One doctrine, two places.** Both `AGENTS.md` files share terminology and house rules. Change one, check the other.

> **Notes.** `ONBOARDING.md` §5. Channel 3 in detail: `make_blind_bundle.py --withhold-sessions` removes every note with those slugs, then scrubs the MOC entries, Foam link-reference definitions and inline wikilinks that pointed at them. The slug is what lets an operator withhold material without reading it. Channel 4, an example: the 2026-10-07 comanda batch added eleven vault notes, edited three MOCs and added 84 rows across both censuses. Channel 5: the reserved terms (genetic, convergence, hazard against risk), the soft-wrap rule and the no-git rule are identical in both repositories.

<!-- Notes. ONBOARDING.md §5. Channel 3 in detail: make_blind_bundle.py ‑‑withhold-sessions removes every note with those slugs, then scrubs the MOC entries, Foam link-reference definitions and inline wikilinks that pointed at them. The slug is what lets an operator withhold material without reading it. Channel 4, an example: the 2026-10-07 comanda batch added eleven vault notes, edited three MOCs and added 84 rows across both censuses. Channel 5: the reserved terms (genetic, convergence, hazard against risk), the soft-wrap rule and the no-git rule are identical in both repositories. -->

---

<!-- _class: dark center -->

###### The methodological centre

## The same notes inform an open coding and contaminate a blind one

#### A session that has read the vault cannot un-read it. That is why a blind coding needs a bundle, and why the bundle needs slugs.

> **Notes.** `ONBOARDING.md` §5, last paragraph: the tension sits inside channels 1 and 3. Seminar question: if the vault is the coder's best evidence, what is lost by hiding it? (The coder works from the sources alone, so the coding tests whether the vault's claims survive contact with them. That is the point of a blind batch, and why open batches remain the default.)

<!-- Notes. ONBOARDING.md §5, last paragraph: the tension sits inside channels 1 and 3. Seminar question: if the vault is the coder's best evidence, what is lost by hiding it? (The coder works from the sources alone, so the coding tests whether the vault's claims survive contact with them. That is the point of a blind batch, and why open batches remain the default.) -->

---

###### Coding sessions

## Four kinds of session

| Kind                      | What it tests                                   | Results land in                      | Example                          |
|---------------------------|-------------------------------------------------|--------------------------------------|----------------------------------|
| Open batch                | Nothing beyond the coding; no blind to spend    | `data.csv`                           | Crown of Aragon *comanda*, 7 Oct |
| Blind batch               | Whether expectations survive the sources        | `data.csv`, scored against priors    | `shielding-witness`, 5 Sept      |
| Blind re-code             | The coder, not the evidence                     | `recodings.csv`                      | Opus 5.5 re-code, 26 Sept        |
| Primary against secondary | Whether secondary codings survive the documents | `recodings.csv`, with `source_class` | Commenda notarial pilot, 28 Sept |

#### Newly acquired material that no session has read is the cheapest occasion for a genuine blind.

> **Notes.** `ONBOARDING.md` §6.1. The maintainer judged the blind re-code of 26 September only moderately informative: it tested the model's interpretation, not the quality of the evidence. The emphasis has since moved toward open sessions on new material and primary-versus-secondary contrasts. Material the project has already discussed is rarely a genuine blind.

<!-- Notes. ONBOARDING.md §6.1. The maintainer judged the blind re-code of 26 September only moderately informative: it tested the model's interpretation, not the quality of the evidence. The emphasis has since moved toward open sessions on new material and primary-versus-secondary contrasts. Material the project has already discussed is rarely a genuine blind. -->

---

<!-- _class: flow -->

###### Coding sessions

## Two chats, never one

- **Operator · chat A**<br>Reads the vault and the live matrix, chooses the forms, writes the brief and withheld predictions, builds the bundle. Never codes.
- **Hinge · maintainer**<br>Commits the coder's priors before any source opens. Grants the coder only the bundle.
- **Coder · chat B**<br>Works only inside the bundle. Priors first, then sources, then cells. Freezes its record.
- **Application**<br>Once the maintainer lifts the `data.csv` prohibition: rows, regenerated files, `records/`, logbooks.

#### The prompt is the one channel a bundle cannot scrub. Read it back against the withheld predictions.

> **Notes.** `ONBOARDING.md` §6.2. The coder treats every hole in the bundle's vault as a hole the scrubber made, never as evidence, and fixes every cell before computing anything about the matrix. The same read-back applies to loaded skills: on 2026-09-07 a worked example in the coding skill was found to contain the answer to a cell under blind coding. Every pass hands back proposed rows with placeholder ids, a coding record, the priors, the prompt, a logbook draft, a commit message and six plain answers (§6.3).

<!-- Notes. ONBOARDING.md §6.2. The coder treats every hole in the bundle's vault as a hole the scrubber made, never as evidence, and fixes every cell before computing anything about the matrix. The same read-back applies to loaded skills: on 2026-09-07 a worked example in the coding skill was found to contain the answer to a cell under blind coding. Every pass hands back proposed rows with placeholder ids, a coding record, the priors, the prompt, a logbook draft, a commit message and six plain answers (§6.3). -->

---

<!-- _class: cards2 -->

###### Coding sessions

## Why priors are committed, not just written

- **A timestamp nobody can argue with**<br>A file's modification time proves nothing. A commit that precedes another commit is evidence, and every push is also anchored in the public research-ledger.
- **What the audit found**<br>On 8 September 2026: one priors file against four blind batches. Most earlier falsification claims rested on narrative written in the same session as the coding.

#### Since 4 December the coding chat confirms the priors commit by its hash before it opens a source.

> **Notes.** `ONBOARDING.md` §6.2, "The hinge"; CHANGELOG, Unreleased (`CONTRIBUTING.md` §3, ruling 4 of the shirka-shutafut adjudication, after a priors file was committed late). The maintainer copies the coder's priors to `records/PRIORS-<slug>-<date>.md` and commits it before the coder opens a source. Research-ledger anchoring dates from 23 October 2026. Seminar question: why is a report that the priors were pushed not evidence?

<!-- Notes. ONBOARDING.md §6.2, "The hinge"; CHANGELOG, Unreleased (CONTRIBUTING.md §3, ruling 4 of the shirka-shutafut adjudication, after a priors file was committed late). The maintainer copies the coder's priors to records/PRIORS-‹slug›-‹date›.md and commits it before the coder opens a source. Research-ledger anchoring dates from 23 October 2026. Seminar question: why is a report that the priors were pushed not evidence? -->

---

###### Coding sessions

## Application, in order

1. Only after the maintainer lifts the `data.csv` prohibition, in so many words, for a named tree.
2. Verify the destination tree matches what the batch assumed.
3. Schema fixes first if they unblock the batch; then vocabulary rows; then data rows, with ids from the live file, never from arithmetic.
4. Regenerate `codebook.md` and the views.
5. Copy the batch record into `records/` and compare each copy byte for byte.
6. Logbooks, CHANGELOG, commit messages wrapped at 72 characters. Re-run every check.

> **Notes.** `ONBOARDING.md` §6.5. CSVs are written with LF line endings, since Python defaults to CRLF and CI rejects it. Since 4 December, `scripts/import_bundle.py` brings a session's output into `records/` and refuses to overwrite. A re-coding edits nothing in `data.csv`: it goes to `recodings.csv` with adjudication pending, and `data.csv` changes only when the maintainer adjudicates `replaced` (§3.6).

<!-- Notes. ONBOARDING.md §6.5. CSVs are written with LF line endings, since Python defaults to CRLF and CI rejects it. Since 4 December, scripts/import_bundle.py brings a session's output into records/ and refuses to overwrite. A re-coding edits nothing in data.csv: it goes to recodings.csv with adjudication pending, and data.csv changes only when the maintainer adjudicates replaced (§3.6). -->

---

<!-- _class: cards3 -->

###### Coding sessions

## What counts as a result

- **A full row is a failed proposal**<br>A densely filled row reports diligence, not structure.
- **Count `.NR` per component**<br>A row can fill twenty-three cells and leave three components empty. The empty component is the finding.
- **Add forms, not features**<br>Two new forms in one session produced two falsifications; no amount of reasoning produced any.

#### A check that printed nothing and exited 0 has not necessarily passed. Say which form you ran and what it printed.

> **Notes.** `ONBOARDING.md` §6.6 and §3.9. An uncoded row with a reasoned refusal is a result too (`confraternita`, `joint_stock`). Some checks pass on the wrong question: `check_dependence.py` pointed at `data.csv` instead of its directory prints a message and exits 0 having checked nothing, and `frictionless` cannot see `allowed_values`, so values are swept against the vocabulary by hand when rows are added.

<!-- Notes. ONBOARDING.md §6.6 and §3.9. An uncoded row with a reasoned refusal is a result too (confraternita, joint_stock). Some checks pass on the wrong question: check_dependence.py pointed at data.csv instead of its directory prints a message and exits 0 having checked nothing, and frictionless cannot see allowed_values, so values are swept against the vocabulary by hand when rows are added. -->

---

<!-- _class: cards3 -->

###### People

## Who does what

- **The maintainer, always**<br>Every git operation; granting folders; lifting the `data.csv` prohibition; theory calls; adjudicating re-codings.
- **Assistant sessions**<br>Read granted folders, run scripts, draft rows, notes, logbooks and commit messages. Never git. End with a session record in the vault.
- **A collaborating researcher**<br>Coder, reviewer, operator or source provider. Know which one a session puts you in.

> **Notes.** `ONBOARDING.md` §7. Why no git for assistants: the sandbox leaves `index.lock` files that block the maintainer's client. The four researcher roles: a coder enters codings under their own initials; a reviewer fills `reviewed_by` and `review_status` and proposes adjudications; an operator designs a batch and thereby spends the blind on it; a source provider finds, acquires and makes readable the material, often the most consequential of the four. New contributors work on a branch, open a pull request, and merge after review; schema, data and vocabulary changes need CODEOWNERS approval.

<!-- Notes. ONBOARDING.md §7. Why no git for assistants: the sandbox leaves index.lock files that block the maintainer's client. The four researcher roles: a coder enters codings under their own initials; a reviewer fills reviewed_by and review_status and proposes adjudications; an operator designs a batch and thereby spends the blind on it; a source provider finds, acquires and makes readable the material, often the most consequential of the four. New contributors work on a branch, open a pull request, and merge after review; schema, data and vocabulary changes need CODEOWNERS approval. -->

---

<!-- _class: paper cards3 -->

###### Try it · 3 of 3

## Whose job is it?

- **A**<br>Commit the coder's priors.
- **B**<br>Write the blind coder's prompt.
- **C**<br>Move a characteristic from `none` into WP1.
- **D**<br>Run `git status` inside a bundle to check its state.
- **E**<br>Write the session record into the vault.
- **F**<br>Decide that a re-coding replaces the value in `data.csv`.

> **Notes.** For each, name the role: maintainer, operator, coder or assistant session, or nobody. One of the six has no right answer except "nobody".

<!-- Notes. For each, name the role: maintainer, operator, coder or assistant session, or nobody. One of the six has no right answer except "nobody". -->

---

<!-- _class: ans cards3 -->

###### Answer · 3 of 3

## Theory calls and git stay with the maintainer

- **A · maintainer**<br>The hinge between operator and coder.
- **B · operator**<br>Who reads it back against the withheld predictions.
- **C · maintainer**<br>A theory call, justified like a new characteristic.
- **D · nobody**<br>An assistant never runs git; it leaves lock files behind.
- **E · assistant**<br>At the end of every session; the next one reads it.
- **F · maintainer**<br>Adjudicating the re-coding as `replaced`.

> **Notes.** `ONBOARDING.md` §6.2, §3.4, §7 and §3.6. D: the maintainer runs git by hand in VS Code, never inside a bundle, and an assistant never runs it at all, not even `git status`; the sandbox leaves `index.lock` files that block the maintainer's client. E: the record is a report note in the vault, in every environment; the maintainer's claude.ai sessions also write it to the claude.ai project as `claude/<slug>-<date>.md`, which is what gives his next session continuity.

<!-- Notes. ONBOARDING.md §6.2, §3.4, §7 and §3.6. D: the maintainer runs git by hand in VS Code, never inside a bundle, and an assistant never runs it at all, not even git status; the sandbox leaves index.lock files that block the maintainer's client. E: the record is a report note in the vault, in every environment; the maintainer's claude.ai sessions also write it to the claude.ai project as claude/‹slug›-‹date›.md, which is what gives his next session continuity. -->

---

<!-- _class: cards2 -->

###### People

## Public by default

- **Every push is publication**<br>Priors, prompts and withheld predictions committed to `records/` are public, deliberately: that is what makes the blind checkable.
- **So a blind coder must not browse**<br>Not the public GitHub repositories, not the claude.ai project files, any more than the live tree.

#### Unpublished or non-commercial material is not committed until its licence is resolved.

> **Notes.** `ONBOARDING.md` §9.1–9.2. A dataset folder may carry its own overriding `LICENSE`, and a vault note may narrow its terms with a `license:` field. Never write a personal cloud-storage path into `source_ref`: it resolves for nobody else. Where things live: GitHub holds the data and the notes; Google Drive the grant application, decision log, bibliography and deliverables register; Zotero the sources (a source must be there to be cited properly); the vault's report notes the session records (and the claude.ai project, for the maintainer's own Claude sessions).

<!-- Notes. ONBOARDING.md §9.1–9.2. A dataset folder may carry its own overriding LICENSE, and a vault note may narrow its terms with a license: field. Never write a personal cloud-storage path into source_ref: it resolves for nobody else. Where things live: GitHub holds the data and the notes; Google Drive the grant application, decision log, bibliography and deliverables register; Zotero the sources (a source must be there to be cited properly); the vault's report notes the session records (and the claude.ai project, for the maintainer's own Claude sessions). -->

---

###### Your first week

## Eight steps, in this order

1. Clone both repositories into `~/GitHub/`, enable the tracked hooks, install `frictionless`, and run every check green.
2. Read the codebooks' README, CONTRIBUTING, CHARACTER-CODING, AGENTS, EDITING-CSV and `records/README`; the vault's readme, AGENTS, tags and glossary.
3. Read both characteristic vocabularies in full, definitions included.
4. Open three views and one finished batch end to end.
5. Read the vault note on the blind workflow and logbook 4's standing table.
6. **Before step 5:** settle with the maintainer whether you will code blind soon.
7. Work through a walk-through in `onboarding/`, unless step 6 rules it out.
8. Code one form from one source in a scratch copy, and have it reviewed.

> **Notes.** `ONBOARDING.md` §10. Hooks: `git config core.hooksPath .githooks` in each repository (the vault also needs `git config merge.ours.driver true`). Step 2: then the three skills in `.agents/skills/` (`ONBOARDING.md` §8.3). Step 4: the 2026-10-07 comanda batch is recent and open; the 2026-09-05 `shielding-witness` batch is the clearest blind one. Step 5's vault note is *Blind re-coding workflow - operator, coder, application*. Step 6 is placed before step 5 for a reason: reading the vault is irreversible. Step 7 is new since 5 December; the first walk-through covers the Geniza batch.

<!-- Notes. ONBOARDING.md §10. Hooks: git config core.hooksPath .githooks in each repository (the vault also needs git config merge.ours.driver true). Step 2: then the three skills in .agents/skills/ (ONBOARDING.md §8.3). Step 4: the 2026-10-07 comanda batch is recent and open; the 2026-09-05 shielding-witness batch is the clearest blind one. Step 5's vault note is Blind re-coding workflow - operator, coder, application. Step 6 is placed before step 5 for a reason: reading the vault is irreversible. Step 7 is new since 5 December; the first walk-through covers the Geniza batch. -->

---

###### Reference

## Glossary

| Term           | Meaning                                                                                 |
|----------------|-----------------------------------------------------------------------------------------|
| Articulation   | Whether a value is stated by the tradition (articulated) or imposed by the analyst.     |
| Blind bundle   | A working copy built by `make_blind_bundle.py`, from which withheld material is absent. |
| Component      | A declared subset of characteristics licensed for comparison.                           |
| Form           | A coded institutional type (`type_id`).                                                 |
| MOC            | Map of Content: a hub note in the vault.                                                |
| Operator       | The session that selects forms and builds the bundle, spending the blind.               |
| Priors         | Expectations written and committed before any source is opened.                         |
| Slug           | The `source-session` identifier on a vault note, and the name of a batch.               |
| Spent blind    | Material a session has read and can no longer code blind.                               |
| Standing table | The list in logbook 4 of slugs and what each spent.                                     |
| View           | A generated matrix for one component.                                                   |

> **Notes.** `ONBOARDING.md` §11. Reserved terms, shared by both repositories (§4.6): "genetic" only for biological heredity; "convergence" only for strict cladistic convergence, otherwise "parallelism"; "hazard" and "risk" are not interchangeable; institutions are instruments, not populations.

<!-- Notes. ONBOARDING.md §11. Reserved terms, shared by both repositories (§4.6): "genetic" only for biological heredity; "convergence" only for strict cladistic convergence, otherwise "parallelism"; "hazard" and "risk" are not interchangeable; institutions are instruments, not populations. -->

---

<!-- _class: paper -->

###### Before the seminar

## Check yourself

1. Why can a list of vault filenames spend a blind?
2. Why is the coder's priors file committed rather than merely saved?
3. What is a `source-session` slug for?
4. Why must no comparative claim run on all 33 characteristics?
5. When is `.NR` right and `0` wrong?

> **Notes, with short answers.** 1: In this vault titles are theses, so a listing discloses arguments (slide 12). 2: A commit that precedes the coding is evidence; a modification time is not (slide 19). 3: It lets an operator withhold notes, and scrub links to them, without reading them (slide 15). 4: With enough characteristics any two forms separate; only a set declared in advance licenses a comparison (slide 6). 5: When the source does not address the question; `0` asserts an observed absence (slides 7–9).

<!-- Notes, with short answers. 1: In this vault titles are theses, so a listing discloses arguments (slide 12). 2: A commit that precedes the coding is evidence; a modification time is not (slide 19). 3: It lets an operator withhold notes, and scrub links to them, without reading them (slide 15). 4: With enough characteristics any two forms separate; only a set declared in advance licenses a comparison (slide 6). 5: When the source does not address the question; 0 asserts an observed absence (slides 7–9). -->

---

<!-- _class: dark -->

###### Bring to the seminar

## Your three answers, your self-check, and one place where you think the two repositories could still leak into each other

##### Source: `ONBOARDING.md` in HistorEE_codebooks, the canonical manual, with `AGENTS.md`, `CONTRIBUTING.md`, `records/README.md` and `CHANGELOG.md` in the codebooks, and `AGENTS.md` and `tags.md` in the vault. Where this deck and those files disagree, the files win.

> **Notes.** Open the seminar by collecting the leak suggestions: they are the most useful thing a newcomer can give the project, because they have not yet learned what not to see. The companion walk-through, `onboarding/geniza-batch-2026-12-05.md`, shows the whole procedure run once, end to end.

<!-- Notes. Open the seminar by collecting the leak suggestions: they are the most useful thing a newcomer can give the project, because they have not yet learned what not to see. The companion walk-through, onboarding/geniza-batch-2026-12-05.md, shows the whole procedure run once, end to end. -->
