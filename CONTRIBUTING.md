# Contributing — the coding manual

This is *not boilerplate*. It is the coding protocol for the project. In a multi-member team the codebook is only  as trustworthy as the discipline behind it, so every contributor reads this before touching data.

## 1. Golden rules

1. **The CSV is canonical.** Never edit data in Excel and paste back — you will silently mangle encodings, dates, and leading zeros. Edit `data.csv` as text, or through a script. See `EDITING-CSV.md` for concrete VS Code workflows (plain text, Rainbow CSV, Edit CSV).
2. **Never hand-edit `codebook.md`.** It is generated. Edit `datapackage.json` and run `python scripts/build_codebook.py`.
3. **Each dataset is its own package.** Distinct corpora (different period, region, or source type — e.g. medieval Japanese registers vs. early modern Armenian ledgers) get their own folder under `datasets/`, each with its own `datapackage.json`, `data.csv`, and generated `codebook.md`. Do not merge unrelated corpora into one schema just because they share this repo; `build_codebook.py` regenerates every dataset folder it finds, so adding a new one is just adding a new folder. Start from `datasets/_template/` (§3) rather than copying an existing dataset — a real corpus carries fields specific to it that a new one should not inherit by accident.
4. **No blank cells.** Absence is coded, never empty. See §4.
5. **One decision, one commit.** Commit messages record *why*, not just *what*.
6. **Sign your commits** (`git commit -S`). Attribution must be cryptographic, not merely a name string.

## 2. Roles and attribution

Contributors and roles are declared in `CITATION.cff`. Every observation carries a `coder` field naming the person who entered it. Interpretive decisions that are contestable additionally carry an `authority` note in the codebook. `git blame` is the backstop: it shows who changed which line, when, in which commit.

| Role       | Responsibility                                                  |
|------------|-----------------------------------------------------------------|
| Maintainer | Owns the schema; approves merges to `main`; cuts releases.      |
| Coder      | Enters and normalises data; documents decisions in the logbook. |
| Reviewer   | Second pair of eyes on every PR touching data or schema.        |

**Coding with an AI agent.** The rules here bind an agent exactly as they bind a person. An agent additionally follows `AGENTS.md`, and the procedures for coding a form and running a batch are the skills it lists in `.agents/skills/` (`code-a-form`, `run-a-coding-batch`). Whatever agent or tool you use, it codes from those same files: never from a private copy, a rewritten prompt or a model-specific variant, because a second model counts as a second rater only if it followed the same procedure. Record the agent's `coder_model` and `coder_effort` on every row it codes, and the environment it ran in when a bundle is built for it (`make_blind_bundle.py --coder-environment`).

## 3. The workflow

1. Branch from `main` (`git switch -c coding/<dataset>-<yourname>`).
2. **New dataset?** Scaffold it from the template rather than writing `datapackage.json` from scratch:

   ```sh
   cp -r datasets/_template datasets/<dataset_name>
   ```

Fill in every `REPLACE_...` placeholder, and keep or delete each `TEMPLATE —` field depending on whether that pattern applies (full instructions in `datasets/_template/README.md`). The mandatory fields — `record_id`, `source_ref`, `source_lang`, `confidence`, `coder`, `notes` — are not optional patterns; every dataset carries them. For reference, here is an excerpt of the template showing the two kinds of field (the real, validated version lives at `datasets/_template/datapackage.json` — treat this as illustration, not the source of truth):

   ```jsonc
   {
     "schema": {
       "fields": [
         // mandatory — every dataset keeps this as-is
         { "name": "coder", "type": "string", "title": "Coder",
           "constraints": { "required": true } },

         // optional pattern — keep only if this dataset has monetary
         // amounts; rename example_amount_original -> amount_original, etc.
         { "name": "example_amount_original", "type": "number",
           "title": "TEMPLATE — Amount (as written)",
           "description": "OPTIONAL PATTERN, delete if not applicable — ..." }
       ]
     }
   }
   ```

3. Make changes. Regenerate the codebook if you touched the schema: `python scripts/build_codebook.py datasets/<dataset_name>`.
4. Run validation locally: `frictionless validate datasets/<dataset>/datapackage.json`.
5. Open a pull request using the template. CI re-runs validation.
6. A reviewer approves. Only then does it merge to `main`.
7. `main` is protected: no direct pushes, no unreviewed data.

### Where a batch's paperwork goes

Two directories, and the line between them is what the deposit is allowed to cite.

**`records/` is tracked and preserved verbatim.** It holds the artefacts of a completed batch that the tracked record reasons from: selection briefs, coding notes, the priors written before a source was opened, the prompts handed to a blind coding chat, the rows as proposed, and anything preserving content deleted from the census. **Nothing in it is ever reformatted, re-wrapped or re-aligned** — `check_softwrap.py` and `check_tables.py` both exclude it, on the same ground that excludes the verbatim `LICENSE-DATA.md`. Reformatting evidence is the wrong instinct. **The rule attaches at a file's first commit.** A file the session writes into `records/` itself (an operator brief, rulings, a corrections ledger, a collation) has its tables aligned before it is first committed, with `python scripts/check_tables.py --fix --new-record <file>`; the script reads the Git index and refuses any file already tracked, so nothing committed can be re-aligned through it. Anything carried out of a blind bundle (the coder's notes, priors, prompt, proposed rows, instance files) goes in exactly as received: its bytes are the evidence of what the coding chat produced, and the `cmp` against the bundle copy at application catches a copy that was touched. The 143 ragged tables already committed stay as they are. Adopted by MS on 2026-11-21.

**`records/` is append-only, and the commit enforces it** (since 2026-12-04): the pre-commit hook refuses a modification, deletion or rename of a tracked file there, and runs `check_counts.py` on what is staged whenever `records/` is touched. Bring a session's zip or folder in with `python scripts/import_bundle.py`, which refuses to overwrite, and never extract one into `records/` by hand. A deliberate exception (a new `records/CORRECTIONS-*.md` named in `RECORDS_REWRITE_CORRECTIONS`) is committed from a terminal: a graphical client such as VS Code cannot set the variable, and the hook refuses the commit there. Write a manifest with `python scripts/write_manifest.py`, declaring every entry the deposit will not hold, as `uncommitted` or `withheld`, with its reason. `records/README.md`, "Getting files in".

**`proposed*/` stays ignored** and holds work in flight and drafts superseded by the thing they became: open `PATCH-` proposals, `COMMIT-MSG-` files whose text Git already holds, `LOGBOOK-DRAFT-` files whose content is in the logbooks.

**A batch that codes from primary documents keeps the instance level.** A row codes a form, and it compresses what is found only deed by deed: which documents disagree, on what, and whether two cells move together across them. So every batch that reads documents in full delivers two files beside its rows, and both go into `records/` at application. `INSTANCES-<slug>-<date>.csv` has one row per document read, assigned to the form or not: its locator (edition number, printed page, archival reference), date, notary or scribe, the editor's rubric, parties and roles, the assignment and the reason for it. `INSTANCE-CHARS-<slug>-<date>.csv` (`instance_id,char_id,state,quote,locator,notes`) has one row per instance and characteristic that the document answers, with the quotation that carries the state; a characteristic the document is silent on needs no row. The batch is registered as a pass in `PASSES` in `scripts/check_counts.py` (`corpus` may be `None` where no census was built), so C1–C4 check it, never as a standalone record. A batch coded from studies alone is exempt. Adopted by MS on 2026-11-19, after the Seville batch, whose instance file carried clause fields but no per-characteristic states and had to be registered as standalone.

**The citation rule.** A logbook entry, a `key_source` or a cell note may cite `records/` as **evidence**; it may cite `proposed-of/` only as a **pointer to open work**, and that pointer must be resolved when the work is. **Never cite a file that is not in the repository.** On 2026-09-08 the tracked record was found citing the ignored folder 47 times, nine of them at files an earlier tidy had already removed — one from a coded cell in `data.csv`. See `records/README.md`.

**A priors file is worth writing only if it is committed before the coding it will be scored against.** An mtime proves nothing; a commit that precedes another commit does.

**And commit order is evidence only to someone who can check it.** Since 2026-10-23 every push of this repository is anchored in the public ledger [`michaelschiltz/research-ledger`](https://github.com/michaelschiltz/research-ledger) (archived at Zenodo, concept DOI [10.5281/zenodo.24275780](https://doi.org/10.5281/zenodo.24275780)): a `pre-push` hook records each pushed commit id with an OpenTimestamps proof, and nothing of the content. So a priors commit is **pushed** before the coding chat opens a source, and the batch's coding notes name its ledger entry (`entries/<year>/<file>.txt`). **Never force-push.** An anchored commit missing from the published history reads as a rewrite, which is exactly what the ledger exists to expose; amend or rebase only what has not been pushed.

**The coding chat confirms the priors commit itself, by its hash, before it opens a source** (ruled 2026-12-04, ruling 4 of `records/RULINGS-shirka-shutafut-adjudication-2026-12-04.md`). A report that the priors were pushed is not evidence. On 2026-12-04 the import of the shirka-shutafut priors failed unnoticed, because `python` is not on the maintainer's machine and `python3` is, and the coding chat opened its sources on «Everything was pushed» with nothing committed (`records/CORRECTIONS-shirka-shutafut-priors-ordering-2026-12-04.md`). Before opening `sources/`, the coding chat sees either the `git log` line of the priors commit, pasted by the maintainer, together with the priors' sha256 printed from `records/`, which must match the hash the chat printed when it wrote them; or, where it can read the live tree, the file in `.git/index` with the matching blob hash. Without one of the two it waits.

**The prompt on record is the prompt given** (ruled 2026-12-10). With its priors, the coding chat prints the sha256 of the prompt exactly as it received it, and the copy committed to `records/PROMPT-…` must carry that hash; where the operator's copy differs, the given one goes in under a successor name and a `CORRECTIONS-` file says which. On 2026-12-10 the tracked chartered-corporation prompt of 2026-09-06 proved not to be the one its coder read (`records/CORRECTIONS-chartered-corporation-prompt-v2-2026-12-10.md`).

**A batch is closed when its bundle is.** After the batch is committed and pushed, every file the bundle holds that the repository does not, including the builder's manifest and logs beside it, is brought into `records/` or set aside with a reason, and only then is the bundle deleted, with the maintainer's word; a holdback's bundle stays until its replication. On 2026-12-10, 21 spent bundles held the only copies of twelve manifests, two prompts and a coding record (`records/NOTES-bundle-rescue-2026-12-10.md`).

**Documents with public images become Zotero source items** (ruled 2026-12-10): one item per document, with the images, the texts exactly as the coder read them, the holder's rights statement and a citation key a cell can cite. Images whose holder forbids copying are not downloaded, and a holdback's documents go in only after its replication. The procedure is in the `run-a-coding-batch` skill, `references/application.md`, step 12.

### Reading a printed primary edition

These rules were learned on the comanda pass. It was coded on 2026-10-27 from the PDF text layer of Madurell Marimón & García Sanz 1973, and corrected on 2026-11-03 from a full reading of the page images (`records/CORRECTIONS-madurell-translation-2026-11-03.md`).

**The text layer is evidence that a clause is present, never that it is absent.** A clause the layer shows is there. A clause the layer does not show may have been dropped at a line break, split off with a table, scrambled into garbage, or cut by the scribe's own abbreviation. So every coded absence that rests on a primary edition is checked against the page image: every `.NR`, every "not stated", every assignment to a neither row for want of a clause.

**Comparing `pdftotext` with Zotero's rendering checks layout, not OCR.** Both read the same embedded layer, so only the page image, or a second OCR, can catch the layer's recognition errors.

**A second Tesseract run is not an independent witness.** The layers in this repository's editions were themselves made by Tesseract, through OCRmyPDF. On a Venetian page the layer and a best-model re-run shared 23 wrong words of 362 (`records/OCR-TEST-madurell-venetian-2026-11-03.md`). Use disagreement between two runs to send a line to the image; never use agreement to clear one. Of the engines tried, the `Latin` script model from `tessdata_best`, on a 300–400 dpi rendering, read both editions best.

**Measure the layer before coding.** The operator checks about ten pages against the images and records the errors by class in the selection brief:

- numerals;
- characters;
- structure (table splits, scrambled prose);
- truncation;
- headings.

Where numerals fail, every numeral field gets an image check.

**Before blaming the OCR, check the text a field was filled from.** In the comanda pass, 56 of 115 instance amounts were wrong (doc 204 read 1 lb for 851 lb), and the full amount stood in the coder's own source text in 54 of them: the field extraction had kept only the number word next to the unit. A wrong verbatim field filled by script is as likely an extraction error as a recognition error, and only the source text tells them apart. [Corrected 2026-11-03: this paragraph first blamed the 56 amounts on the text layer; `records/OCR-TEST-madurell-venetian-2026-11-03.md`.]

**Code from the layer, then check against the image only these:**

- every quotation that carries a cell value;
- every coded absence;
- every numeral, date and name field the record keeps verbatim;
- every page the layer shows as structurally garbled.

Flag candidates by script first: amounts that begin with a unit word or carry too few number words, line-end hyphens, years outside the edition's range, and known OCR forms (*ete*, *hee*, *huie*, *hine*, *hoe*). Where a second OCR engine is available, compare its output with the layer and send the lines where the two disagree to the image.

**Settle the assignment conventions before the coding, by reading at least one notary's series in full.** The conventions are how to read an abbreviated clause, an entry incorporating an earlier instrument, a salvage clause, and an errand. Record them as rulings before any row exists. In the comanda pass the convention chosen during coding sent abbreviated acts to the neither row. The full series showed that every written-out clause named the investor, and the corrected convention decided 60 of the 202 comanda acts. The OCR and extraction errors decided none.

**Never take parties or roles from an editor's regest or heading.** Headings are editorial: Madurell's reverse the roles in docs 226 and 252, and the coding followed one of them.

**Settle which *in solidum* a juristic source means before it carries `LR1`.** Ruled by MS on 2026-12-01 (logbook 1). The phrase is set against three alternatives: a share of the debt (*pro virili*, *pro rata*), the stake put in, and condemnation *in id quod facere potest*, the *beneficium competentiae*, which leaves the debtor enough to live on and caps nothing. The first decides `unlimited-joint` against `unlimited-several`, the second `limited` against the unlimited values, and both only where the obligation runs to third parties; between partners they are `CF2`'s question. The third is never `LR1` evidence. A cell resting on an *in solidum* phrase says in its note which sense it reads. The rule and its sources are in `LR1`'s definition in `vocabularies/organizational_form_characteristic.csv`.

### What each class of evidence can carry

Ruled by MS on 2026-11-18, before the Carrera de Indias batch (logbook 5, 2026-11-18). The classes are those of `source_class` (logbook 1, 2026-09-27), judged by the cited passage, not by the publication that contains it. These rules say which cells each class may carry.

- **A deed read in full in an edition is `primary-transactional`, wherever it is printed.** A documentary appendix to a study counts: Martínez Gijón 1970 prints ten Seville deeds of 1516–1550 in full. Such a deed can carry any value, a coded absence included, subject to the image check above.
- **A clause quoted inside a study is `secondary`, however verbatim.** It can carry a present value, with the quotation in `notes`. It can never carry a coded absence: the author chose what to quote, so a study's silence about a clause says nothing about the deed. This holds even where the author reports having read the whole series, unless the deeds themselves are printed.
- **A regest or catalogue entry is a finding aid, not evidence for a clause cell.** It can show that an instrument of the kind it names existed at a date. It cannot show what the deed said, and the rule above still applies: never take parties or roles from an editor's regest or heading.
- **Ordinances, codes and doctrine are `primary-normative`, and are never coded as practice.** Where a normative text and the deeds disagree, both readings enter the record and the disagreement is not resolved. The cell carries the reading its characteristic asks about; the other is quoted in `notes` with its class, and the conflict is stated there. Where the vocabulary has a value for a disputed state, as `bazacle_mill FP1=mixed` does, use it.
- **An editor's normalised text is quoted as printed.** A deed from an edition counts as primary for its content, but a quotation reproduces the editor's text: Martínez Gijón modernises spelling and accents: his deeds open «Sepan cuantos esta carta vieren cómo». `notes` cite the edition and document number with the archival reference beside it, e.g. "ed. Martínez Gijón 1970, doc. 3 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1542, fols. 294r–295r)". This keeps the archival trail without claiming that the manuscript was read.

## 4. Coding conventions (the parts referees test)

**Missingness is disaggregated.** Never leave a cell blank. Any field may carry one of three inline tokens, which the schema's `missingValues` treats as missing rather than as a value. Two more are declared only in `organizational_forms` and `loss_mitigation_forms`: `.TI`, for the `value` of a form coded from instances (see "Variation across a form's instances" below), and `.NV`, for a `value` the source answers in terms no allowed value fits (below the table):

| Token | Meaning                            |
|-------|------------------------------------|
| `.NR` | not recorded in the source         |
| `.IL` | present but illegible / damaged    |
| `.NA` | not applicable to this record type |
| `.TI` | tied across a form's instances     |
| `.NV` | no fitting value in the vocabulary |

Conflating these is the single most common way a historical dataset gets discredited. They are three different epistemic states (five where `.TI` and `.NV` are declared), and a blank cell tells you none of them. A cell not yet coded has no row at all; no token means "not yet coded" (ruling 1 of `records/RULINGS-instrument-gaps-2026-12-09.md`, which corrected the datapackages' old wording for `.NR`).

**The tradition's own term sits beside the analyst's code, at form level.** Each type row in `vocabularies/<dataset>_type.csv` carries `term`, the term in its own script as the key source writes it (無尽, قراض, עיסקא, *comanda*), and `term_romanised`. They are filled from the cited source, never from memory, and are `.NR` until entered. A term that varies across a form's instances goes in the row's notes in the batch record; a cell's own idiom stays where it was, in an `articulated` quotation. Ruling 4 of `records/RULINGS-instrument-gaps-2026-12-09.md`. Added 2026-12-09 with every row `.NR`: the columns exist, the terms are still to be entered.

**`.NV` is not silence and not inapplicability.** Use it where the source addresses the question and none of the characteristic's allowed values fits what it says: two values at once (`partenrederij MG4`, both customary and private-contract), a state the value set cannot name (`RB3` before `real-estate`), a composite the characteristic admits only one of (`CN2`'s two-part tariff). The cell carries its real `source_ref`, `source_lang` and `source_read`, and `notes` state what the source says and why no value fits. `confidence` is the confidence that no allowed value fits. A child whose applicability depends on a `.NV` parent stays `.NR`, never `.NA`, because the parent's state is unknown in the vocabulary's terms. `.NV` flags the characteristic, not the form: where the same misfit recurs across forms it is evidence for a well-formedness or comparative-concept repair under `CHARACTER-CODING.md` tests 1 and 3, never for forcing the nearest value. Introduced by ruling 1 of `records/RULINGS-instrument-gaps-2026-12-09.md` (logbook 1, 2026-12-09 (iv)); it settles the question logbook 6 left open on 2026-08-08.

A fourth state — the source recording an actual zero — is **not** a fourth token. `0` is a datum, and writing a special string for it would make it indistinguishable from the other three. Where a field could plausibly be either a real zero or an unrecorded absence (typically amounts), pair the literal `0` with a companion `missingness` field (the `example_missingness` pattern in the template) coded `observed` / `not_recorded` / `illegible` / `not_applicable` / `explicit_zero`. `clearing_records` shows both mechanisms in the same two rows — inline tokens on `amount_original` and `payee`, and the field pair on a real zero:

```csv
record_id,amount_original,amount_unit,missingness,payee,notes
CR-0004,.IL,monme,illegible,.NR,Amount illegible (water damage); counterparty not recorded in source.
CR-0006,0,monme,explicit_zero,Kōnoike-ya,Source records a nil settlement (offsetting entry) — a real zero, not missing.
```

**Variation across a form's instances.** A row codes a form, and its instances can disagree. A state found in a minority of instances does not make a cell `P`, which is half-presence within one arrangement: code the modal state, give each instance's state in `notes`, lower `confidence`, and where the minority is a coherent drafting variant propose a split (ruling 2 of 2026-10-07, `records/RULINGS-commenda-pilot-definitional-2026-10-07.md`). **A tie is answered, not silent, and is never `.NR`.** Where the instances that answer a cell have no single modal state, first test the split; failing a split, the cell takes the token `.TI` (tied across instances), which entered the schema on 2026-12-03 with the first batch that needed it, `geniza-partnership-2026-12-03` (ruled by MS, `records/RULINGS-tie-across-instances-2026-11-19.md`; ruling 2 of `records/RULINGS-geniza-partnership-2026-12-03.md`).

**A cell review is a check of the cell against its source.** `review_status` = `source-checked` means that the reviewer, whose initials go in `reviewed_by`, read every passage `source_ref` cites in the printed source or its page image (not a text layer or a translation), confirmed the value, `confidence` and `articulation`, checked every quotation in `notes` against the page, and, for a coded absence, read the whole of each instance the cell rests on. `coding-checked` is only for a source the reviewer cannot read. A dispute marks the cell `disputed` until the maintainer rules it; a changed value is edited in place with a `[REVIEWED <date> by <initials>: …]` note. An eyeball check, a translation review, a ruling on a single clause and a review by the coder of the same cell are not reviews. The status records verification, not independence; a reviewer who also ruled on the batch says so in the logbook. Ruled by MS, `records/RULINGS-cell-review-definition-2026-11-20.md`.

**Uncertainty is explicit.** The `confidence` field is coded `high` / `medium`/ `low`, defined in the codebook. Do not launder uncertainty into prose.

**Every cited work resolves.** A work named in a `source_ref` has a row in `references/works.csv` pointing at the Zotero item actually read; a work cited for the first time gets its row in the same commit. `scripts/check_citations.py` enforces registration in CI and checks the rows against the library with `--zotero`. See `references/README.md`.

**Units are normalised transparently.** Any monetary amount carries both its original figure/unit *and* a normalised value, with the `normalization_method` naming the conversion applied. For Tokugawa material this means the *sanka* (三貨) gold/silver/copper problem is made auditable per row, not buried in a footnote:

```csv
record_id,amount_original,amount_unit,amount_monme_silver,normalization_method,confidence,notes
CR-0001,120,monme,120,identity_silver,high,Silver-denominated; no conversion needed.
CR-0002,15,ryo,900,ryo_to_monme@60_official1700,medium,Gold ryō remittance at the official 60-monme rate.
CR-0003,15,ryo,915,ryo_to_monme@61_market_est,low,Same transaction at an estimated market rate — retained to show sensitivity.
```

`normalization_method` names the exact rate and its vintage, so a reader can trace the number back to a decision rather than a black box. Where a rate is contested, keep both conversions as separate rows (as above) instead of silently picking a winner — the discarded alternative stays auditable, just flagged with lower `confidence`.

**Source language is preserved.** Original term, romanisation, and gloss are kept as separate fields. Where a term's referent shifts across periods, record the shift in the logbook rather than smoothing it over.

**Original script.** A cell whose source is written in a non-Latin script quotes the clause it rests on in that script, inline in `notes`: the original first, then a transliteration where it helps the reader (for classical Chinese and *kanbun*, a 書き下し reading usually helps more than a romanisation), then the translation. Copy the original as the edition prints it — 舊字體 as 舊字體, unvoiced kana as unvoiced, vocalised Arabic as vocalised — and do not normalise it towards modern usage; say in the note if the text came from an e-text rather than the printed page. Text is Unicode NFC, never NFKC. A character with no Unicode code point is described (IDS, or a GlyphWiki reference), never put in the Private Use Area. Arabic copied out of a PDF often arrives in presentation forms (U+FB50–FDFF, U+FE70–FEFF), which look right and do not match a search: re-key or convert them. Aramaic is quoted in the script of the edition used — square script for the Talmud.

The quotation is repeated in every cell it supports. Storage is free, and a cell must be checkable on its own by a reader who has filtered the deposit to one `(type_id, char_id)`; there is no separate quotations table. The price of duplication is drift — one copy corrected after a re-reading, the others not — and `scripts/check_quotations.py` reports any two copies of one passage that differ. It does not say which copy is right: resolve it from the page.

An `articulated` cell with no character of its source's script is reported by the same script. Where the source printed only a transliteration (common for Ottoman documents quoted in modern Turkish scholarship, and for Arabic in Islamicist secondary literature), there is no original to quote and none may be reconstructed: write "original not printed in <source>" in the note, and the cell is exempt. A transliteration is not reversible, so never back-convert one into the script.

**Controlled vocabularies are enforced, and they hold what the schema cannot.** A Table Schema states what is true of a *column*. The vocabulary states what is true of a *cell given another cell*: which values `value` may take depends on that row's `char_id`, and whether the cell exists at all depends on `applicability_on`. Frictionless has no way to express a conditional constraint, so `vocabularies/*.csv` is not a convenience duplicate of `datapackage.json` — it carries constraints the Table Schema is structurally incapable of carrying.

That fixes where each kind of controlled value belongs:

| Kind                                                                                                            | Authority                                                                             | Enforced by                                |
|-----------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|--------------------------------------------|
| Conditional — `allowed_values` per characteristic                                                               | vocabulary                                                                            | `check_vocabularies.py`                    |
| Open, growing census — `type_id`, `char_id`                                                                     | vocabulary (deliberately **not** enum-constrained, so adding a form touches one file) | `check_vocabularies.py`, referentially     |
| Small closed schematic set with no vocabulary file — `confidence`, `articulation`, `source_lang`, `missingness` | `datapackage.json` enum                                                               | `frictionless validate`                    |
| Small closed set carried in **both** — `instrument_type`, `amount_unit`                                         | duplicated on purpose                                                                 | agreement check in `check_vocabularies.py` |

The last row is the only deliberate duplication. It is kept so that an outside consumer running plain `frictionless validate` on the published deposit gets the same enforcement we do; the agreement check is what stops the two copies drifting. **Register any new such pair in `ENUM_VOCAB` in `check_vocabularies.py`** — an unregistered duplicate is precisely what drifts unnoticed.

Do not create a vocabulary file for a value that already has an enum and needs no definition, and do not add an enum for a value that has a vocabulary. Never both, except by the rule above.

## 5. Extending the schema

Schema growth is **additive**. Add a field; do not repurpose an existing one. Bump the data-package `version` (semantic versioning) and record the change in `CHANGELOG.md`. Additive change never breaks a downstream consumer.

That is the rule for *how* to grow the schema. For **whether** a new characteristic is warranted at all, see `CHARACTER-CODING.md`. The short form: discriminating power is free — given enough characteristics any two forms separate — so "it lets us tell X from Y" is not a justification. A characteristic earns its place by repairing a conflation (one characteristic silently asking two questions), not by adding resolution. Characteristics are paid for in forms, and this dataset is overdrawn: **add forms, not features.**

Run `python scripts/check_vocabularies.py` and `python scripts/check_dependence.py` alongside `frictionless validate` before opening a PR. It checks the `applicability_on` / `dependence_group` / `dependence_scope` columns against the codings, which the Table Schema cannot see.

Two generated artefacts also go stale silently, and both have a `--check` mode that verifies the committed file matches the generator without writing anything:

```sh
python scripts/build_codebook.py --check          # every dataset's codebook.md
python scripts/build_views.py --component <c> --check   # a committed view
```

CI runs both checks on every push; the view check only since 2026-08-31, after `views/loss_mitigation_forms--risk-pooling.tex` had sat seventeen forms behind its own `.md` sibling from 9 to 30 August 2026 while every other check passed. Since 2026-12-02 the same checks also run **before every commit** that touches `datasets/`, `vocabularies/`, `views/` or a `build_` script, from the tracked hook `.githooks/pre-commit`, so a hand-edited or stale generated file is refused before it enters history rather than reported after the push. VS Code opens `datasets/*/codebook.md` and `views/` read-only (`.vscode/settings.json`). Enable the hooks once per clone with `git config core.hooksPath .githooks`; Git then ignores `.git/hooks/`, which is why the research-ledger `pre-push` hook is tracked in `.githooks/` too. The hook checks the working tree, not the index: stage regenerated files together with their inputs.
