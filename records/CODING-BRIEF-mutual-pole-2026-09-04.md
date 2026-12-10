# Coding brief — two forms, blind pass

**Read this first. Then read `HistorEE_codebooks/CLAUDE.md`, `CHARACTER-CODING.md`, `CONTRIBUTING.md` and the logbooks, as the protocol requires.**

You are coding into **`organizational_forms`**. Everything you need is in this bundle. Do not go looking for the live repository or the vault; this copy is deliberately not identical to them, and §4 below says how.

## 1. The two forms

**`avariz_vakfi`** — the Ottoman *mahalle avarız vakfı*: an endowment constituted at the level of a city quarter or village whose revenues met the community's extraordinary levies and a range of collective needs.

**`confraternita`** — the Latin-Christendom lay religious confraternity, treated as an organizational form.

A third form was considered for this batch and dropped for want of sources. Do not try to reconstruct which; it has no bearing on these two.

## 2. Sources, and what has already been checked so they need not be re-checked

All are in Zotero, collection **`HistorEE — mutual pole (entity questions)`** (key `6CCV6QAK`). Every file has been opened, its text layer tested and its page offset measured against printed folios on 2026-09-04, and each item's `Extra` field carries the measurement and the evidence for it. **Trust those offsets and do not re-derive them; do check any folio you read off OCR against its neighbours, for the reason each item states.**

**`avariz_vakfi`** — Kıvrım 2019 `GSC5PEAH` (Ayntab), Kars 2020 `GAZN2XVN` (Istanbul court records), Küçük 2025 `NAQKKKN7` (Kastamonu, the fullest accounting source), Gürsoy 2019 `VM4K33C4` (cash-waqf registers 1491–1828, a long series). All Turkish; set `source_lang` accordingly.

**`confraternita`** — Gazzini 2020 `D6QT9WDX` (chapter at PDF 166–193 of a 289-page volume — the file is the whole volume), Gazzini 2020 `MBFIBZNA` (Italian), Klieber 2001 `SR4E4QM7` (Salzburg). Frank, *Bruderschaften als Bank* `UNWASN6P`, has **no attachment**; it is the item that would have carried the capital questions, and its absence is why you should expect `.NR` there rather than reaching for a substitute.

## 3. Two things to settle before you open a cell

**(a) `confraternita`'s scope is not settled, and it is yours to settle and record.** Klieber's material is Salzburg 1600–1950; Gazzini's is medieval Italian. Italian *confraternita* and German *Bruderschaft* may not be one form. If you code them as one row, the row's own sources may separate on tradition rather than on institution, and the divergence will be an artefact. Logbook 2 already carries a standing instruction of 2026-08-13, taken from Klieber, that the loss-census `confraternity_fund` "cannot be one row for Latin Christendom". Decide, state the decision in the row header with its reasoning, and if you narrow the row say what you narrowed it to.

**(b) Co-occurrence must be declared before you write a row, not after.** Both institutions are already in `loss_mitigation_forms` — `avariz_fund` and `avariz_vakfi_kirkcesme`, and `confraternity_fund_it`. Set `cooccurrence_basis=same-institution` on the type rows.

**And the sharper form of the same problem:** Küçük 2025 is the source behind `avariz_vakfi_kirkcesme`'s accounting cells *and* the best entity source for your new row. Wherever a cell of yours and a cell of the old row rest on the same page of the same author, **the two censuses are not independent evidence, and no agreement between them is a finding.** Say so in the row header.

## 4. What this bundle withholds, and what it does not

The vault notes written by sessions that formed expectations about these forms have been removed and dereferenced by `make_blind_bundle.py`. **In addition, three passages of the logbooks were excised by hand**, each replaced by a banner where it stood. They stated, in advance, which characteristic values the census lacks and which forms were expected to supply them. The bundle manifest lists them precisely.

**Be clear about how far that protects you.** The vocabulary still lists every allowed value, and the views still show which values the matrix contains, so **you can compute the zero-instance set yourself in about a minute.** Nothing stops you. What has been withheld is not that computable fact but the *instruction* — the claim that particular values are targets, that this batch was chosen to fill them, and which form was expected to supply which.

The distinction matters and it is the whole point of the exercise. **If you work out unaided that a value has no instance and your reading of a source leads you to it, that is a result. If you go looking for a value because you inferred it was wanted, that is not.** Code what the sources say. Where you notice a gap and find yourself tempted toward it, say so in the cell note rather than resisting it silently.

## 5. What to produce

Rows into `proposed-of/` — proposed CSV, type rows, notes, a logbook draft and a commit message — in the shape the previous batches used. **Do not edit `data.csv`. Do not run `git`.** Both are MS's.

Before you hand back: `frictionless validate` on all three datasets; `check_dependence.py` **with no argument** for `organizational_forms` and `check_dependence.py datasets/loss_mitigation_forms` for the other — note that this script takes a directory path positionally and **exits 0 on any argument it does not recognise**, so `--dataset` silently checks nothing; `check_vocabularies.py`; `build_codebook.py --check`; and for the views, `build_views.py --dataset organizational_forms --component <c> --mechanism all --check` **once per component**, because a bare `--check` verifies exactly one view and it is not one of this dataset's.

## 6. Record what goes wrong

Every batch in this project has earned more from its errors than from its results. Wrong readings, falsified expectations, characteristics that would not take the evidence, terms whose absence turned out to be a spelling or an OCR artefact — record them where they happened rather than fixing them quietly. Do not repair a vocabulary defect inside the batch that motivated it; flag it and leave it.
