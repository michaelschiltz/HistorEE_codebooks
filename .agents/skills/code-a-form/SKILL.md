---
name: "code-a-form"
description: "Code a new institutional form into the HistorEE_codebooks matrix from uploaded literature. Use when adding a form to loss_mitigation_forms or organizational_forms, extracting codings from sources, proposing data.csv rows, or when the user uploads literature about a specific institution (tontine, kō/mujin, confraternity fund, waqf, commenda, etc.) and asks for codings."
metadata:
  version: "2026-12-05"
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

### A printed primary edition: the layer, the image, and absence

`CONTRIBUTING.md` §3 holds the doctrine; this section is the practice. The evidence comes from two records:

- The comanda pass coded Madurell Marimón & García Sanz 1973 from the text layer on 2026-10-27. A full reading of the page images on 2026-11-03 corrected it in 1,103 fields and 63 form assignments (`records/CORRECTIONS-madurell-translation-2026-11-03.md`).
- An OCR test the same day (`records/OCR-TEST-madurell-venetian-2026-11-03.md`) measured the layers against image transcriptions.

**The text layer is evidence that a clause is present, never that it is absent.** A clause the layer shows is there. A clause the layer does not show may have been:

- dropped with a line tail;
- lost in a whole block (on one Madurell page the layer drops 40 words, which are doc 110's risk clause);
- split off with a table;
- scrambled into garbage;
- cut by the scribe's own abbreviation.

Every coded absence resting on the edition is therefore checked against the page image before the deliverable is frozen. That covers every `.NR`, every "not stated", and every assignment to a neither row for want of a clause.

**Know what made the layer, and do not mistake a correlated check for an independent one.** Run `pdfinfo` first. The layers in this repository's editions were made by OCRmyPDF with Tesseract. `pdftotext` and Zotero's rendering read the same layer, so comparing them checks layout only. A fresh Tesseract run is a second opinion from the same school: on a Venetian page the layer and a best-model re-run shared 23 wrong words of 362. Use disagreement between two runs to send a line to the image. Never use agreement to clear one.

**Measure the layer before you code**, unless the operator's brief already has. Read about ten pages against their images, or against an existing image-based transcription, and count errors by class:

- numerals;
- characters;
- structure (dropped blocks, line tails, table splits, scrambled prose);
- headings.

On Madurell the layer scored 92–97 % word recall on three test pages, with every number word present, and 81.6 % on the page with the dropped block. On the 150 ppi Venetian scan it scored 89 %.

**Before blaming the OCR for a wrong field, check the text the field was filled from.** On 2026-10-27, 56 of 115 comanda amounts were recorded wrong (doc 204 read 1 lb for 851 lb). The full amount stood in the coder's own source text in 54 of them: a field extraction had kept only the number word next to the unit. A verbatim field filled by script (amount, date, party, destination) is as likely an extraction error as a recognition error. Check every script-filled field against its source text by script before the deliverable is frozen, and say in the notes how many were checked.

**Code from the layer, then read the image for exactly these:**

- every quotation that carries a cell value;
- every coded absence;
- every numeral, date and name field the record keeps verbatim;
- every page the layer shows as garbled.

Say in the coding notes which of them were checked, and on which pages.

**Narrow the image work by script.** Flag:

- amounts that begin with a unit word or carry too few number words;
- line-end hyphens;
- years outside the edition's range;
- known OCR forms (*ete*, *hee*, *huie*, *hine*, *hoe*, *el* for *et*, *l* for *t*), never trusting an `ocr_flag` of "none".

Where a re-OCR is worth running, use the `Latin` script model from `tessdata_best` (the maintainer keeps the best models in `~/tessdata_best`; Homebrew's `tesseract-lang` is the fast set) on a 300–400 dpi rendering, with `--oem 1 --psm 6`. It read both editions best: 96.7–98.4 % on Madurell, and 94.8 % against the layer's 89 % on the Venetian page. From Madurell's counts the targeted image checks come to roughly a fifth to a third of the pages, as an estimate, not a timing. They read the coder's own source and spend no blind.

**Settle the reading conventions before the first row, on a full series.** How an abbreviated clause ("Et ad risicum etc."), an incorporating "simile" entry, a salvage clause or an errand is assigned decides more than any OCR or extraction error. In Madurell the corrected convention decided 60 of the 202 comanda acts, and the OCR and extraction errors decided none.

Read at least one notary's (or one scribe's, one register's) series in full first. Check whether the written-out clauses agree, and put the convention to the maintainer as a ruling before coding. A convention settled while coding is a reading of the scribe's pen, not of the contract.

**Never take parties or roles from an editor's regest or heading.** Headings are editorial. Madurell's reverse investor and agent in docs 226 and 252, and the 2026-10-27 coding followed one of them. Take roles from the operative words of the act (who confesses receipt, whose risk, whose comanda).

### When the file is not in Zotero

Digital copies, **books especially**, are often kept loose in a cloud folder rather than attached to an item. That is workable but it is the weaker arrangement, and not merely for convenience:

- `source_ref` has to carry journal, volume, printed pages and a resolvable identifier, and a filename carries none of them. This repo requires citations to be verified before entry.
- Author-and-term search is how a source gets found at all. A loose file is findable only if someone remembers it exists.
- Edited volumes cannot record a chapter's own authorship or page range without an item for the chapter.
- The container warning and the measured page offset have nowhere to live.

**Preferred, and it is cheap:** create the Zotero item for its *metadata*, then attach the file as a **linked file** (Attach → *Attach Link to File…*) rather than a stored copy, so nothing is duplicated or synced. If even that is a nuisance, create the item and put the cloud path in `Extra`. For an edited volume, create the chapter as a `bookSection` with its own page range, and put the container warning and offset in `Extra`.

**If instead you are simply told where the file is**, that works, but say back what you need and record the weaker provenance:

1. author, year, and the exact filename;
2. the printed page range being cited;
3. read the folder only after the maintainer has granted it, and do not go looking.

Then log in `logbook/5` that the source was located outside Zotero, and treat its citation as **unverified** until the metadata is confirmed, exactly as with a `[verify]` reference. Never write a cloud path into `source_ref`: it will not resolve for anyone but the maintainer, and the dataset is published CC-BY.

**Before counting two sources as agreeing, check whether the later cites the earlier.** Different authors, provinces and archives can still be one claim and its copy. Check the shared upstream too: two rows resting on the same borrowed category are not two witnesses to it. Check the author as well: **one scholar's two works are one witness**, however far apart their titles look. Measure it rather than assuming. A name-count across the full text settles it, and so does reading the two contexts where a surname turns out to be a different person.

## Step 2 — Read the sources, then code

Code only from the uploaded literature and the vault. If you find yourself writing a value you cannot point to a page for, that cell is `.NR`.

### Missingness is the whole discipline

`.NR` not recorded in the source · `.IL` illegible · `.NA` not applicable · `0` an observed absence. Four different epistemic states, never collapsed.

**A source that does not address a question yields `.NR`, never `0`.** This is the single most common way to wreck the dataset. `bazacle_mill AP1` and `asiento_averia AP1` are `.NR` because neither author asks the question, not because the answer is no.

**An absence read off an OCR text layer is a claim about the layer, not the source.** Before a primary-edition `.NR`, "not stated" or neither-row assignment enters the deliverable, read the page image (Step 1.5, *A printed primary edition*).

**Inapplicability runs backwards.** If a child characteristic is `.NA`, that is evidence about the parent's value; the correction of `waqf_khayri LR4` from `P` to `0` rests on exactly this. When `value` is `.NA`, propagate `.NA` through `confidence`, `articulation`, `source_ref` and `source_lang`.

**`P` means half-present, not "I'm unsure."** Uncertainty belongs in `confidence`; functional analogy belongs in `notes`. A `P` sitting beside `low` confidence and a note arguing for `0` is almost always a `0`. **And `P` is structural half-presence within one arrangement, never heterogeneity across instances or across time.** A row whose value changes over its own claimed period should be split, not given a `P`.

**`articulated` means the tradition said it**, in its own idiom, in a primary text or in a secondary work quoting the clause verbatim. A modern scholar's functional description is `analyst-imposed`. `articulated` may never sit beside a `[verify]` citation, and CI enforces this. **One quoted constitutive clause can carry several `articulated` cells at once, and it is the strongest evidence a row will get.** The 1766 canal-act preamble names juridical personhood, perpetual succession, capacity to sue and capacity to hold land in four consecutive phrases, and `chartered_corporation_england` takes `LP1`, `LP2`, `LP3` and `TS1` from it.

**A term of art from a source in another script is written in that script beside its transliteration, wherever it carries weight.** That means four places:

- **The clause carrying a value**, in `INSTANCE-CHARS-` and in the cell's `notes`, as the edition prints it, with a rendering.
- **The type row.** The term by which the documents name the arrangement goes in the type row's `name` or `key_source` (*shirka* שרכה, *qirāḍ* קראץ, *shutafut* שותפות).
- **A proposed vocabulary value.** Any value named after a source term gets the formula as the source writes it, with a locator: `stipulated-trust`, נאמן כשני עדים כשרים, "trusted as two valid witnesses" (PGPID 1774, 2601, 4286).
- **Answers 3–6.** Any term you raise there.

A transliteration alone cannot be checked against the source, and a definition named after a term the reader cannot find in the documents has nothing to anchor it. **Missed on 2026-12-03:** the geniza pass quoted every clause in Hebrew script at deed level. Yet the new `VF1` value and the type row reached the vocabulary in transliteration only, and two further terms (*mufāwaḍa*, *shutafut*) entered without script.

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

Also emit the proposed row(s) for `vocabularies/<dataset>_type.csv` if the form is new to the census.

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

If the batch reads primary documents in full (an edition, an appendix of deeds, a register), the rows are not the whole deliverable. Write two more files, and code the cells from them, not the other way round:

- `INSTANCES-<slug>-<date>.csv`: one row per document read, **assigned to the form or not**, with its locator (edition number, printed page, archival reference), date, notary or scribe, the editor's rubric, parties and roles, the assignment and the reason for it. A rejected document is a result: it shows where the scope line runs.
- `INSTANCE-CHARS-<slug>-<date>.csv`, columns `instance_id,char_id,state,quote,locator,notes`: one row per instance and characteristic the document answers. `state` is a value from the characteristic's `allowed_values`; `quote` is the clause that carries it, checked against the page image; `locator` is document and page. A characteristic the document is silent on needs no row.

**Then derive each form-level cell from the instance files and say how.** Give the count in `notes` ("2 of 3: docs 3, 9 = 0; doc 8 = P"), take the modal state under ruling 2 of 2026-10-07, and where the instances tie, test the split before coding `.TI` (`CONTRIBUTING.md` §4). Report under answer 4 or 5 anything visible only at deed level, such as two characteristics that do not move together across the documents: `check_dependence.py` cannot see it. Why: what goes beyond a study that reads the deeds for the type lives at this level, and a row compresses it (`CONTRIBUTING.md` §3, adopted by MS on 2026-11-19 after the Seville batch, whose instance file carried clause fields but no per-characteristic states).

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