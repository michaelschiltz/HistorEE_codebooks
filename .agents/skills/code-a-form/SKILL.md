---
name: "code-a-form"
description: "Code a new institutional form into the HistorEE_codebooks matrix from uploaded literature. Use when adding a form to loss_mitigation_forms or organizational_forms, extracting codings from sources, proposing data.csv rows, or when the user uploads literature about a specific institution (tontine, kō/mujin, confraternity fund, waqf, commenda, etc.) and asks for codings."
metadata:
  version: "2026-12-09.1"
  canonical: "HistorEE_codebooks/.agents/skills/code-a-form"
---

# Coding a form into HistorEE_codebooks

This is the protocol for turning uploaded literature about one institutional form into proposed matrix rows. The repository is `HistorEE_codebooks` (the maintainer's clone is `~/GitHub/HistorEE_codebooks`; yours may sit elsewhere). If you cannot read it, ask for access before doing anything else.

**Environment.** This procedure is written for any coding agent and names operations, not tools. If `references/env-<your environment>.md` exists in this skill's folder (`env-claude-ai.md`, `env-claude-code.md`, …), read it for the concrete tool calls. It changes how you do a step, never what the step is; where the two seem to disagree, this file wins.

**The deliverable is a proposal, never a commit.** You do not write `data.csv`, you do not run `git`, and you do not resolve theory questions. You produce a CSV fragment, a list of cells you declined to code, and a list of decisions the maintainer must make. When you read primary documents in full, you also produce the deed-level record (Step 3 (d)).

## Step 0 — Establish whether you are inside a blind bundle

Do this before Step 1, because it changes what every later instruction means. If you are working in a bundle (`_blind-<slug>-<date>` beside the repos, or similar), then:

- **The bundle's vault has been scrubbed, and an absence in it is a hole the scrubber made — never evidence.** `make_blind_bundle.py --withhold-sessions` removes whole notes. It then strips the MOC entries, Foam link-reference definitions and inline `[[wikilinks]]` that pointed at them. Read banners as banners. Do not reconstruct what is missing, do not infer from the shape of the hole, and do not treat "the vault says nothing about X" as a finding.
- **Do not go looking outside the bundle.** That rules out the live repo, the real vault, the standing spent-blind table and the operator's own selection brief. The brief is read only after the tree is granted, and by then the quarantine has attached.
- **Fix every cell before you compute anything about the matrix.** Whether a value is new, whether it fills a zero-instance value, whether it agrees with a neighbour: each of these is evidence only if the cell was written first. Say in your deliverable that this ordering held.
- **Nothing you run may write inside the bundle.** A bundle is a snapshot of a state that cannot be recovered once part of it is overwritten, because its `data.csv` is scrubbed and its generated files are not. The `--check` warning at Step 1.3 describes how this gets broken.

If you are *not* in a bundle, say so plainly at the top of the deliverable, name what you can see, and let the maintainer decide whether that is acceptable for this batch. The blind economy is set out in the **`run-a-coding-batch`** skill.

## Step 1 — Orient before reading a single source

Do this first, every time. Skipping it is the failure this protocol exists to prevent.

1. Read `AGENTS.md`, `CONTRIBUTING.md` §3 ("Reading a printed primary edition") and §4 (missingness), and `CHARACTER-CODING.md` (the five tests, the declared component sets).
2. Read the characteristic vocabulary for the target dataset: `vocabularies/loss_mitigation_characteristic.csv` or `vocabularies/organizational_form_characteristic.csv`. The `allowed_values`, `component`, `work_package` and `applicability_on` columns are binding. **Read the `locator` and the whole `definition`, not just the values.** A definition may carry a standing prohibition, and a prohibition is discharged only at the row count it was audited for.
3. **Read the current comparative view for each component the form will touch.** This step makes the coding comparative rather than merely self-consistent. A form coded in isolation will be locally impeccable and will reveal nothing, because the matrix earns its keep only where forms come apart.

   **`build_views.py` WRITES BY DEFAULT, AND INSIDE A BUNDLE THAT IS A DEFECT.** Running it regenerates the committed view from whatever `data.csv` sits beside it. A bundle's `data.csv` is the scrubbed copy, so the bundle's view is silently replaced by one describing fewer forms than the bundle shipped with. That happened on 2026-09-07. The file had to be restored from the live tree, which had moved on by then, so the bundle could not be returned to its own state. **Read the committed views as files, or use `--check`:**

   ```sh
   python3 scripts/build_views.py --dataset organizational_forms --component risk-pooling --mechanism all --check
   ```

   **A `--` in a component view means "no row on this characteristic".** It covers only three or four characteristics and can never tell you a form is uncoded. Count in `data.csv`.
4. Check the vault available to you for existing notes on this form or tradition. Inside a bundle that is the bundle's vault and nothing else. **Code from the maintainer's own sources and vault notes where they exist**, not from general knowledge. Where a vault note flags a question as open, the coding inherits `low` confidence and says so. Prefer a term sweep to browsing filenames. **In this vault a filename is a claim** (`logbook/4`, 2026-08-16), so a directory listing is not the cheap orienting move it looks like.

## Step 1.5 — Find the source, and prove it is readable

Do this before opening anything. Each of these cost a session once.

**Zotero first, and do not assume a collection exists.** Much of the core material belongs to no collection at all. Search by the institution's own terms in the source language (頼母子, 無尽, 講; *avarız*, *tanomoshi*, *bodemerij*) **and** by author. A search assembled around an instrument returns mostly the instrument.

**Count the form's own terms before reading for that form.** Take the terms unique to the association (its name, place, year, the title of the document it survives in) and count them across every candidate source first. The count does three things:

- it confirms which source actually covers the form;
- it predicts how many cells the form can support;
- it locates the passage.

A form whose own terms appear twice will not yield twenty cells however long the article is. Knowing that before you read is what stops you filling cells from a neighbour's passage.

**Term-count the prompt's and the brief's own premises in the same sweep, rather than inheriting them.** A scope instruction can rest on a fact about a *different* work by the same author. On 2026-09-07 the batch was told that Harris "discusses the VOC at length" and must exclude it. Measured in the book actually supplied, `VOC` returned 2 hits and `Dutch East India` 2: the claim is true of *Going the Distance*, not of *Industrializing English Law*. It cost nothing because the instruction was an exclusion. The same error on an *inclusion* would send a session hunting for passages that are not there. Counting a premise is rung 1 and free; inheriting it is not.

**A short citation that names more than one held work is a defect.** Before coding from "Author Year", list the *store* as well as the catalogue and count the candidates; the one nobody thought of is usually there. Resolve it from internal evidence: what the cell notes actually say, what period the row claims, what the work's own span is. Record the resolution and the evidence against it. An author citing himself uses his own convention, which may not be yours.

**Duplicates are common, and the attachment is usually on the worse record.** Items are routinely entered twice, and the copy carrying the PDF is often the badly-typed one: a `webpage` or a `thesis` against a clean `journalArticle` with no children. Check every candidate's children before concluding an item is unusable, and note the pair for the maintainer to merge.

**An attachment count is not a source, and neither is a "scanned image" verdict.** Zotero's reader reports *"No text layer on this page — it is a scanned image"* for PDFs that carry a perfectly good embedded OCR layer in a CID-keyed font. The diagnostic is `pdftotext` failing with *Missing language pack for '<Registry>-<Ordering>' mapping* (e.g. `Adobe-Japan1`). Install `poppler-data` and try again. **Only OCR after that fails.** A false verdict costs an OCR pass and substitutes fresh errors for the ones the vendor layer already has.

**A recovered layer is not a transcription.** Vendor OCR of a letterpress scan corrupts characters, worst in vertical setting and inside tables. Prose survives well enough to read; **numbers often do not**. Render the page and read any figure that will enter a cell (`pdftoppm -r 200 -png`). One levy in the kō batch extracted as 澱三五貫文 and read from the image as 置銭五貫文.

**Measure the page offset yourself and record it, even when you were handed one.** Write it as `printed = pdf ± n`. Verify it against pages whose printed numbers are visible (running heads on both rectos and versos), plus structural checks against the table of contents, so that `source_ref` cites the printed page and a reviewer can find it. Taking an offset on trust cannot catch a transcription error in the record you were handed. **Check the edition too.** A copyright page saying "first published in printed format" plus a later © year is an electronic reissue of the original typesetting, and its pagination is the one the literature cites; a reset paperback is not. For a chapter in an edited volume the container is the trap: the book is one PDF, the chapter has its own authorship and pagination, and neither is recoverable from the file.

**A printed primary edition** (a notarial register, a statute book, a collection of deeds in an edition) has its own procedure: the text layer, the page image, and why the layer is never evidence of an absence. Read `references/printed-editions.md` in full before Step 2.

**A file that is not in Zotero**, such as a loose PDF in a cloud folder, is the weaker arrangement and has rules of its own. Read `references/sources-outside-zotero.md` before you use one.

## Step 2 — Read the sources, then code

Code only from the uploaded literature and the vault. If you find yourself writing a value you cannot point to a page for, that cell is `.NR`.

### Missingness is the whole discipline

`.NR` not recorded in the source · `.IL` illegible · `.NA` not applicable · `.TI` tied across instances · `.NV` no fitting value in the vocabulary · `0` an observed absence. Different epistemic states, never collapsed.

**Where the source answers but no allowed value fits, the cell is `.NV`, not `.NR`.** State in `notes` what the source says and why no value fits; never force the nearest value (`CONTRIBUTING.md` §4).

**A source that does not address a question yields `.NR`, never `0`.** This is the single most common way to wreck the dataset. `bazacle_mill AP1` and `asiento_averia AP1` are `.NR` because neither author asks the question, not because the answer is no.

**An absence read off an OCR text layer is a claim about the layer, not the source.** Before a primary-edition `.NR`, "not stated" or neither-row assignment enters the deliverable, read the page image (Step 1.5, *A printed primary edition*).

**Inapplicability runs backwards.** If a child characteristic is `.NA`, that is evidence about the parent's value; the correction of `waqf_khayri LR4` from `P` to `0` rests on exactly this. When `value` is `.NA`, propagate `.NA` through `confidence`, `articulation`, `source_ref` and `source_lang`.

**`P` means half-present, not "I'm unsure."** Uncertainty belongs in `confidence`; functional analogy belongs in `notes`. A `P` sitting beside `low` confidence and a note arguing for `0` is almost always a `0`. **And `P` is structural half-presence within one arrangement, never heterogeneity across instances or across time.** A row whose value changes over its own claimed period should be split, not given a `P`.

**`articulated` means the tradition said it**, in its own idiom, in a primary text or in a secondary work quoting the clause verbatim. A modern scholar's functional description is `analyst-imposed`. `articulated` may never sit beside a `[verify]` citation, and CI enforces this. **One quoted constitutive clause can carry several `articulated` cells at once, and it is the strongest evidence a row will get.** The 1766 canal-act preamble names juridical personhood, perpetual succession, capacity to sue and capacity to hold land in four consecutive phrases, and `chartered_corporation_england` takes `LP1`, `LP2`, `LP3` and `TS1` from it.

**A term of art from a source in another script is written in that script beside its transliteration, wherever it carries weight.** That means four places:

- **The clause carrying a value**, in `INSTANCE-CHARS-` and in the cell's `notes`, as the edition prints it, with a rendering.
- **The type row.** The term by which the documents name the arrangement goes in the type row's `name` or `key_source` (身股 *shengu*, 乾股 *gangu*, 頼母子 *tanomoshi*).
- **A proposed vocabulary value.** Any value named after a source term gets the formula as the source writes it, with a rendering and a locator (edition and page, or document number), never the transliteration alone.
- **Answers 3–6.** Any term you raise there.

A transliteration alone cannot be checked against the source, and a definition named after a term the reader cannot find in the documents has nothing to anchor it. **Missed on 2026-12-03:** a pass quoted every clause in its original script at deed level, yet the new vocabulary value it proposed and its type row reached the vocabulary in transliteration only, and two further terms entered without script.

### Characteristics with two limbs

**Read the definition for a conjunction before you code, and say in the note which limb the value rests on.** Several characteristics ask a compound question, and a value taken on one limb alone is a different claim from the one the column records:

- `FP2`: holds an exclusive right or franchise **as property**. The chartered corporation held the franchise and did *not* hold it as property ("Incorporation itself was not considered a protectable property right"), which is a clean `P`. Read as "holds a monopoly" alone it would be `1`, and that is the prediction that failed.
- `AP2`: members **and their creditors** cannot force partition or withdrawal. Its whole increment over `CI2` is the creditor limb. A source answering only the members' limb gives `.NR` here, not `P`; carrying the `CI2` datum across would make `AP2` report `CI2` and nothing else.
- `FP4`: **registered** and legible to political authority. Constitution by a public instrument is not a register; a form can be maximally legible and carry no returns at all.

**One limb satisfied and one structurally absent within one arrangement is `P`. One limb answered and one unevidenced is `.NR`.** Do not average them, and never let a rich limb carry a silent one.

### When the source denies the question rather than answering it

This is distinct from silence, and it produces a `.NR` that is a **result** rather than a gap. Where the source shows that the distinction the characteristic asks about was itself unsettled in the period, or meant something else, code `.NR`, cite the pages, and say in the note that the value set has no cell that fits. Harris 2000 on limited liability is the worked case: *"it should not be assumed that the seventeenth or eighteenth centuries functioned under the modern perception of limitation of liability as a binary legal feature that a corporation or an era has or lacks"*. So `AP3` and `LR1` are `.NR`, and both `0` and `1` would assert a determinacy the source denies.

**Before recording that as a vocabulary gap, run the split test and report it.** A value that changes across the row's claimed period is normally a signal to split the row, not to code `.NR`. So ask explicitly: *would a phase split give this cell a value in each phase?* If yes, the finding is a period problem and belongs in the adjudications as a split proposal. If no, because the attribute turns on the individual instrument at every date, say so: that is what makes the `.NR` a claim about the form rather than an evasion. **Skipping this test is how a coder dresses up a hard cell as a discovery.**

### Success is not coverage

**Judge your own output by its `.NR` count, not by how many cells you filled.** Given a monograph and an empty column the temptation is to fill it. Resist. Discriminating power is free: with enough characteristics any two forms separate, so a densely filled row reports your diligence rather than the form's structure. A proposal that codes every cell is a failed proposal.

**Count the `.NR` by component, not only by total.** Twenty-three substantive cells out of thirty-two looks dense and can still leave three declared components entirely empty. That is what `chartered_corporation_england` did to `entity-shielding`, `owner-shielding` and `outcome-coupling`. Report per-component coverage in the deliverable. A component that learned nothing is the finding, and a raw fraction hides it.

**Do not fill a column by inference from the column next door.** A source rich on members' liability to creditors may be silent on creditors' priority in entity assets. Measure which questions it actually asks, with a term count on the relevant nouns and the contexts read, before assuming a component is covered.

### Umbrellas and scope

**A type row whose extension contains other coded rows is a defect, not a hierarchy.** In this census an umbrella carries **zero** cells; the ten cell-less type codes are all umbrellas or parents, and one carrying cells is the anomaly. If the form you are coding sits above or below an existing row, stop and put it to the maintainer before coding. The options are to narrow, to retire, or to declare an umbrella with a prohibition against any similarity claim putting it on the same footing as its own children. **An uncoded row with a reasoned refusal is a result**: `confraternita`, `joint_stock`.

**Where the source's own taxonomy separates a neighbouring form on characteristics this census codes, surface it as a separate row rather than folding it in.** Harris treats the *regulated* corporation as an equally chartered business corporation, and by his own account it separates from the joint-stock corporation on `CI1` and `LR3`. Excluding it is therefore a scope call the coder must put to the maintainer. A neighbour the source already distinguishes is the cheapest acquisition a batch can name.

### Add forms, not features

Do not propose a new characteristic to capture something the sources show. The default answer is no. A characteristic earns its place only by **repairing a conflation** (one characteristic silently asking two questions, in Sereno's sense), never by adding resolution. If you believe you have found such a conflation, say so in the adjudications section with the two codings that collide as evidence, and leave it there. Proposing the repair in the same batch as the coding that motivates it is retrospective selection and violates the falsifiability commitment.

**A new value with no form to take it is not a repair either.** A column that already carries a zero-instance value gets worse, not better, when given a second: the `AP4` lesson. Name the acquisition that would give the value an instance, and leave the value unproposed until it has one.

Where the existing `allowed_values` have no cell that fits, record `.NR` and flag it. Do not force the nearest wrong value.

## Step 3 — Produce the deliverable

Three parts, always, and a fourth when the batch reads primary documents in full.

### (a) The row fragment

Emit a CSV fragment with the dataset's exact columns and **placeholder record IDs** (`LM-XXXX-01`, `LM-XXXX-02`, …). Never assign real IDs: parallel threads coding different forms will collide, and `frictionless` will not catch it because uniqueness passes within each fragment. The maintainer assigns IDs at merge.

Also emit the proposed row(s) for `vocabularies/<dataset>_type.csv` if the form is new to the census, with `term` (the tradition's own term in its own script, as the key source writes it) and `term_romanised` (its romanisation, the source's or a standard system named in `notes`); `.NR` where the source gives none.

Every row carries `coder=ai`. Every row carries either a real short citation in `source_ref` or `[verify]`.

**Write CSVs with `lineterminator='\n'`.** Python's `csv.writer` defaults to CRLF, `.gitattributes` requires LF, and `check_vocabularies.py` fails on it. It is cheap to prevent, and it is the first thing that breaks a fragment that is otherwise correct.

### (b) Cells declined, and why

An explicit list. For each characteristic you did not code, give one line saying whether the source is silent (`.NR`), the cell is inapplicable and why (`.NA`), or the vocabulary has no fitting value. This section is as much the deliverable as the fragment is. For a primary edition, say against each primary-edition `.NR` whether the page image was read.

### (c) Adjudications for the maintainer

The extraction is the easy part; the calls are not. List every point where you had to decide, with the alternative reading stated fairly. Where scholars disagree, **record the disagreement as a coding, not a verdict**: `bazacle_mill FP1=mixed` deliberately holds open the dispute between Harris and Le Bris, Goetzmann and Pouget. **Where a source you have read contradicts a cell coded from another source, say so even if you may not touch that cell**: the wrong there is the silence, not the value.

**And say plainly when an independent source turns out not to bear on the dispute it was acquired for.** Independence is necessary but not sufficient: a witness who does not testify on the disputed point neither corroborates nor refutes. Harris 2000 was acquired as the corrective to a census leaning on Hansmann, Kraakman and Squire, and it is independent of them by measurement (0 hits on all three names). **But it never asks the creditor-ranking question**, so `AP1` is `.NR` and the row cannot move the dispute at all. Report that as a result, with the measurement, and name which standing hazard on which other row is therefore **not** discharged. A hazard is discharged by evidence, never by an acquisition.

Flag in particular:

- any value that would license a comparative claim;
- any characteristic imported from one tradition and applied to another (comparative-concept hygiene);
- any coding that would turn a source's silence into an asserted absence;
- any reading convention you applied that the maintainer has not ruled on.

### (d) The deed-level record, when you read documents

When you read primary documents in full, read `references/deed-level-record.md` and deliver the record it describes.

## Step 4 — Verify without touching the repo

Copy `data.csv` to a scratch location, append the fragment with real IDs assigned temporarily, and run:

```sh
python3 -m frictionless validate datasets/<dataset>/datapackage.json
python3 scripts/check_dependence.py datasets/<dataset>
```

Sweep `value` against `allowed_values` by hand, because `frictionless` cannot see the vocabulary.

Report the results. Then compute what changed and say what it is worth:

- which characteristic gained variance;
- which cell now separates forms that previously collided;
- which facet still has none;
- separately, whether the row contributed any **new value-instance** at all or merely a new case.

A row can add twenty-three substantive cells and no new state. **That is the finding**, and it is more valuable than the rows.

## Reserved terminology

- **`genetic`** is reserved for biological heredity. Never use it for the descent of institutions.
- **`convergence`** means strict cladistic convergence: independent arrival from *different* ancestral conditions. Where a shared ancestral condition is plausible, the word is **parallelism**.
- **`hazard` and `risk` are not interchangeable.** A hazard is a peril conceived as an event that may befall: no distribution, not priceable. A risk is a peril conceived as a quantified distribution: priceable, transferable to a party with no stake. Much of the secondary literature (Harris 2023 included) writes "risk" for both. Do not inherit that usage.
- **Units are instruments, not populations.** Institutions are transmitted as texts and drafting practices. Never describe a legal tradition as a population with a heritable disposition, and object when a source does.

## Hard limits

- **Do not run `git`** in either repository. An agent's sandbox may be unable to write to `.git` and can leave `index.lock` files that block the maintainer's client, and the history is the maintainer's in any case. Verification uses `frictionless`, `check_dependence.py`, `build_views.py --check` and `validate_vault.py`, none of which touch `.git`. This limit is never lifted.
- **Do not edit `data.csv`, `codebook.md`, or `datapackage.json`.** `codebook.md` is generated; the others are the maintainer's to merge. **This holds until the maintainer lifts it in so many words**, such as "write it into the csv" or "apply it to the live repo". When he does, the batch moves into a different protocol, the **`run-a-coding-batch`** skill. It covers verifying the destination against the bundle, commit order, regenerating the generated files, the logbook entries and the CHANGELOG. Ask which tree and how far before starting.
- **Do not delete or rename files.** A licence to *recode* a cell is not a licence to remove it. Where no value is correct, propose the removal and say what it forces.
- **Do not bulk-convert `coder=ai` to initials.** If adoption needs recording, propose an additive `verified_by` column.
- **Verify citations before entering them.** Resolve DOIs through CrossRef rather than from memory, which has been wrong in this repo's history. Mark anything unresolved as unverified. A correct DOI does not certify the file attached to it, and a cloud path is not a citation.
- **Do not go looking through the maintainer's drives.** Read a folder only after he has granted it, and only the folder he named.

## The standing instruction

The maintainer is a financial historian, not a specialist in classification theory or phylogenetic systematics, and has said so. That places the burden on you. Do not make coding-ontology decisions silently, and do not assume a methodological consequence will be noticed. State the objection, give the recommendation, then do what is decided.

Being right and unhelpful is a failure. Being agreeable and wrong is a worse one.