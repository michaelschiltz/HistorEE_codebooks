# Blind bundle: geniza-partnership-2026-12-03

A first coding of a new form for HistorEE_codebooks, from documentary sources: one row in `organizational_forms` and one in `loss_mitigation_forms`. No row of this form exists yet. Six type codes have been removed from the bundle; this README does not name them.

## What is in the bundle

- `HistorEE_codebooks/`: a working copy of the repository, as of 2026-12-03.
  - Read `CLAUDE.md`, `CONTRIBUTING.md` (§3 and §4 above all), `CHARACTER-CODING.md` and `EDITING-CSV.md`. Read `vocabularies/organizational_form_characteristic.csv` and `vocabularies/loss_mitigation_characteristic.csv` with their full definitions.
  - **The rulings for this pass are binding:** `records/RULINGS-geniza-partnership-2026-12-03.md` (scope S0–S8, conventions C1–C11, the deed-level record) and `records/RULINGS-geniza-partnership-amendments-2026-12-03.md` (A1–A12). Where the two differ, the amendments govern.
  - `CHANGELOG.md` has been removed, and some dated logbook sections, records and vault notes have been withheld.
  - Do not run anything that writes into this folder. `build_views.py` writes by default, so use `--check` or read the committed views as files.
- `myfoamrepo/`: a copy of the maintainer's vault. It is context, not evidence for any cell.
- `sources/editions/PGPID-<n>.txt`: the 67 documents to be coded, one file each, extracted from the Princeton Geniza Project dataset (`princetongenizalab/pgp-metadata`, commit `82678cbcd287b94ba0c15e5d237fc52c90c7d0d9`, CC BY-NC 4.0). Each file has a header (shelfmark, URLs, dates, languages), then every digital edition and every digital translation the PGP holds for the document, each headed by its source.
- `sources/core-coded.csv`: one line per document, with the same header fields.
- `sources/images/PGPID-<n>/`: the page images, fetched from the IIIF manifests named in each file's `iiif_urls` when the bundle was built. `sources/images/FETCH-LOG.tsv` says which image came from which URL, and which documents have none.
- `PRIORS-TEMPLATE.md`: to be filled before you open anything in `sources/`.
- `proposed-of/`: where everything you write goes.

## The form to be coded

The form is set by S0 of the rulings: partnership as practised in the legal documents of the Cairo Geniza. The working codes are `geniza_partnership` in `organizational_forms` and `geniza_partnership_alloc` in `loss_mitigation_forms`. **You settle the referent and the period from the documents**, and you propose each type row's name, tradition and period. The alloc row is coded on exactly ten cells (S7): `MC1`, `MB3`, `RB1`–`RB4`, `PR1`, `PY0`, `VF1`, `VF2`.

## The sources

- **The corpus is the PGP's tagging, not a reading of the documents** (S1). Record that as the row's survival and selection rule. Every one of the 67 documents is read and recorded, whether or not it is assigned (S4, C1).
- **Code from the edition, in the original** (S8). The translation is the translator's reading. Where you could not read a passage without the translation, say so in the cell's `notes`.
- **Where a document has two or more editions**, check every passage that carries a cell in each of them. Record any divergence, and apply A8.
- **The translations were found, in an operator test of these conventions on other documents, to diverge from the editions at points that carry a cell.** Check each such passage against the edition and log every divergence you meet in your coding notes.
- **Most of the editions and translations are by scholars who have also published interpretations of these documents.** Those interpretations are not in the bundle. A translator's word choice is a reading, and an editor's note is a finding aid (C11).
- **The header of each file is the PGP's metadata.** Its dates are finding aids (A3): `date_as_given` comes from the document's text. The PGP's inferred dates have been stripped from this copy, as RULINGS §1 requires.
- **Page images.** Use them where A8 requires it, and wherever a reading that carries a cell is in doubt. An instance whose divergent reading no image settles is reported under A8.
- **Cite** a document by PGPID, shelfmark, edition (editor and year) and line, e.g. «PGPID 1234 (T-S 12.345), ed. Editor 1970, ll. 5–7».

## What you do with the documents

1. Read all 67 in full.
2. **Record every document** in `proposed-of/INSTANCES-geniza-partnership-2026-12-03.csv`, with exactly the fields and order of RULINGS-amendments §2. `instance_id` is `PGPID-<n>`.
3. **Record every instance-level reading** in `proposed-of/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv` (`instance_id,char_id,state,quote,locator,notes`), for every characteristic of either row that a document answers. Quote the original, with a rendering.
4. **Derive each form-level cell from the instance files** (S5): the modal state across the instances that state it, with the counts in `notes`, and A8's two counts where A8 applies. A characteristic no instance answers is `.NR`.
5. **Code all 33 characteristics** of `organizational_form_characteristic.csv` for `geniza_partnership`, and the ten cells of S7 for `geniza_partnership_alloc`, as proposed row fragments. Propose both type rows.
6. **Flag every cell that C6 and A11 cover**, whatever its value.

## Known exposure in this bundle

Other rows' notes, the vocabularies' definitions, the logbooks, the records and the vault mention forms withheld from this bundle, and some state their values. `CHARACTER-CODING.md` does so at lines 23 and 40. None of this is evidence for this form. Do not use it, and record in your priors any such passage you read.
