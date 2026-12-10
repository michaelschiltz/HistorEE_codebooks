# Kickoff prompt for the blind coding session

Paste the block below into a fresh chat whose working folder is
`~/GitHub/_blind-mutual-pole-2026-09-04`. Grant that folder only — not
`~/GitHub/HistorEE_codebooks` and not `~/GitHub/myfoamrepo`, or the blind is void.

---

I want you to code two institutional forms into the `organizational_forms` dataset of the HistorEE character matrix. Work only inside `~/GitHub/_blind-mutual-pole-2026-09-04`. This is a deliberately prepared copy: it is **not** identical to the live repository or to my Obsidian vault, and you should not go looking for either. `CODING-BRIEF.md` in the bundle root is the short version of everything below; read it too.

## Start here

Read, in this order: `CODING-BRIEF.md`; then `HistorEE_codebooks/CLAUDE.md`, `CHARACTER-CODING.md`, `CONTRIBUTING.md` and `EDITING-CSV.md`; then the six files in `HistorEE_codebooks/logbook/`; then `vocabularies/organizational_form_characteristic.csv` and `organizational_form_type.csv`; then `datasets/organizational_forms/codebook.md` and the nine views under `views/`. Only then open `data.csv`.

If a `code-a-form` skill is available in your session, use it — it is the house procedure for exactly this task.

## The two forms

**`avariz_vakfi`** — the Ottoman *mahalle avarız vakfı*, sometimes *avarız akçesi vakfı* or *avarız-nüzul* waqf: an endowment constituted at the level of a city quarter or village whose revenues met the community's extraordinary levies and, in practice, a range of collective needs — paying the *avarız* and *nüzul* assessments, repairing the quarter's fountain or mosque, burying the destitute, standing surety, and lending at interest to residents.

**`confraternita`** — the lay religious confraternity of Latin Christendom, treated as an organizational form rather than as a mutual-aid fund.

A third form was considered for this batch and dropped for want of sources. Do not try to work out which; it has no bearing on these two.

## Sources

All are in Zotero, in the collection **`HistorEE — mutual pole (entity questions)`**, key `6CCV6QAK`. Use the Zotero MCP tools to read them.

**`avariz_vakfi`** — all Turkish; set `source_lang` accordingly.

| item | key | offset | note |
|---|---|---|---|
| Kıvrım 2019, Ayntab | `GSC5PEAH` | printed = PDF + 33 | 16 pp, printed 34–49 |
| Kars 2020, Istanbul court records | `GAZN2XVN` | printed = PDF + 159 | 28 pp; from *şer'iyye sicilleri*, so actor's-category court evidence |
| Küçük 2025, Kastamonu | `NAQKKKN7` | printed = PDF + 146 | 37 pp, printed 147–183; the fullest accounting source |
| Gürsoy 2019, cash-waqf registers 1491–1828 | `VM4K33C4` | printed = PDF + 94 | 32 pp, printed 95–126; a long series |

**`confraternita`**

| item | key | offset | note |
|---|---|---|---|
| Gazzini 2020 (English) | `D6QT9WDX` | printed = PDF − 1 | **the file is the whole 289-page Hellwege volume**; the chapter is **PDF 166–193** = printed 165–192 |
| Gazzini 2020 (Italian) | `MBFIBZNA` | printed = PDF + 71 | 21 pp, printed 75–92 |
| Klieber 2001, Salzburg | `SR4E4QM7` | printed = PDF + 33 | 37 pp, printed 34–70 |
| Frank, *Bruderschaften als Bank* | `UNWASN6P` | — | **NO ATTACHMENT.** It is the item that would have carried the capital questions. Expect `.NR` there; do not substitute for it. |

Also in the collection and usable as background: Wallis 2018 `DWBZ2FK9`, Schewe 2000 `3DUN35AT` (whole book, printed = PDF − 1), van Leeuwen 2016 `9X5DN2VN` (chapter offprint, printed = PDF + 16).

**Every one of these files was opened on 2026-09-04, its text layer tested and its offset measured against printed folios visible in the extracted text. Each item's Zotero `Extra` field carries the measurement and the evidence for it. Trust the offsets; do not re-derive them.**

## Three ways a term search will lie to you

This project has been bitten by all three. State, in your notes, which variants and which stride you used.

1. **Orthographic variance.** A term absent under one spelling is present under another — *sopracorpo* / *sopraccorpo* / *corpo di compagnia* is the standing example. A presence test is not evidence of absence until it has been run across variants.
2. **Character substitution in OCR.** The string is there but not in the characters you searched: one file renders page 206 as `2o6` and 210 as `2io`; another renders the Roman folio XCII as `XClil`. Never read a folio off OCR without bracketing it against its neighbours.
3. **Sampling stride.** Sampling every *n*th page can align with recto/verso and invent a regularity or hide one. A page-offset break was invented and retracted this way on 2026-09-04. Sample consecutively before declaring anything about pagination.

## Two things to settle before you open a single cell

**1. `confraternita`'s scope is yours to settle and record.** Klieber's material is Salzburg 1600–1950; Gazzini's is medieval Italian. Italian *confraternita* and German *Bruderschaft* may not be one form. If you code them as one row, its sources may separate on tradition rather than on institution and any divergence will be an artefact. Logbook 2 carries a standing instruction of 2026-08-13, taken from Klieber, that the loss-census `confraternity_fund` "cannot be one row for Latin Christendom". Decide, state the decision and its reasoning in the row header, and if you narrow the row say exactly what to.

**2. Declare co-occurrence before you write a row, not after.** Both institutions are already coded in `loss_mitigation_forms` — `avariz_fund` and `avariz_vakfi_kirkcesme`, and `confraternity_fund_it`. Set `cooccurrence_basis=same-institution` on the type rows.

And the sharper form of the same problem: **Küçük 2025 is the source behind `avariz_vakfi_kirkcesme`'s accounting cells and is also your best entity source.** Wherever a cell of yours and a cell of the old row rest on the same page of the same author, the two censuses are not independent evidence and no agreement between them is a finding. Say so in the row header.

## What this bundle withholds, and how far that protects you

Vault notes written by sessions that formed expectations about these forms have been removed and dereferenced. **Three passages of the logbooks were also excised by hand**, each replaced by a banner where it stood; they stated in advance which characteristic values the census lacks and which forms were expected to supply them. The bundle manifest lists them precisely.

Be clear about the limit. The vocabulary still lists every allowed value and the views still show which values the matrix contains, so **you can compute the zero-instance set yourself in about a minute, and nothing stops you.** What has been withheld is not that computable fact but the *instruction* — the claim that particular values are targets, that this batch was chosen to fill them, and which form was expected to supply which.

**If you reach a value because a source took you there, that is a result. If you go looking for a value because you inferred it was wanted, it is not.** Code what the sources say. If you notice a gap and feel the pull toward it, write that in the cell note rather than resisting it silently.

## Deliverables

Into `HistorEE_codebooks/proposed-of/` (gitignored by design): a proposed rows CSV, a proposed type-rows CSV, a `NOTES-…md`, a logbook draft, and a commit message. Follow the shape of previous batches.

**Do not edit `data.csv`. Do not run `git`.** Both are mine.

## Checks — note the two that pass silently

Run all of these before you hand back:

```
python3 scripts/check_vocabularies.py
python3 scripts/check_dependence.py                                  # organizational_forms is the DEFAULT
python3 scripts/check_dependence.py datasets/loss_mitigation_forms
python3 scripts/build_codebook.py --check
python3 scripts/check_softwrap.py
frictionless validate datasets/*/datapackage.json                    # may not be installed; say so if not
```

- **`check_dependence.py` takes a dataset *directory path* positionally and has no argparse.** Any argument it does not recognise — including `--dataset`, which is the flag the other two scripts use — makes it print "no characteristic vocabulary registered" and **exit 0 having checked nothing.**
- **`build_views.py --check` verifies exactly one view**, and it is not one of this dataset's. To check the organizational views you must loop, once per component, and pass `--mechanism all` (this dataset has no mechanism characteristic and the default is not `all`):

```
for c in capital-lock-in entity-shielding legal-personality loss-sharing outcome-coupling \
         owner-shielding perpetual-succession risk-pooling transferable-claims; do
  python3 scripts/build_views.py --dataset organizational_forms --component "$c" --mechanism all --check
done
```

## House rules

- `coder=ai`, `review_status=unreviewed`, `reviewed_by=none`.
- The four missingness states are distinct and mean different things: `.NR` asserts **a source was read and was silent**; `.NA` asserts the characteristic **does not apply**; `0` is a substantive value; and no row at all is none of these. Never use one for another.
- **No cell may carry `high` confidence on a source you have not read in full.** A `[verify]` marker is not a substitute for reading.
- Do not code from general knowledge. If the held sources do not answer a cell, it is `.NR`. An all-`.NR` block is an honest result; a fabricated value is not.
- **Do not repair a vocabulary or schema defect inside the batch that motivated it.** Flag it in the notes and leave it. Likewise, do not promote a characteristic into a component set after seeing that it separates your forms.
- Markdown in the repo is **soft-wrapped**: one physical line per paragraph, blank lines between blocks, no hard wrapping at a column. `check_softwrap.py --fix` exists; check its diff.
- Record what goes wrong. Every batch in this project has earned more from its errors than from its results — falsified expectations, characteristics that would not take the evidence, terms whose absence turned out to be a spelling or an OCR artefact. Record them where they happened rather than fixing them quietly.

## Before you finish

Tell me, plainly: what you coded and on what evidence; what you could not code and why; which of your own expectations were falsified; any characteristic that did not fit the evidence; any dependence or well-formedness problem you noticed and did not repair; and what you would acquire next and what cell it would move.
