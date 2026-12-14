# Operator brief: the Lanfranco partnership census (lanfranco-census, 2026-12-14)

## 1. Purpose

A blind deed-level census of every partnership act in one Genoese notary's cartulary: Lanfranco (1202–1226), ed. Krueger & Reynolds, *Notai liguri del sec. XII e del XIII* VI, Genova 1951–1953, tomi I–II (Zotero 7QVXYALL). It replicates, out of sample, the exploratory finding of the own-goods record test (HistorEE_models `predictions/2026-12-14-own-goods-record-test-SCORED.md`). The questions and their scoring are fixed in HistorEE_models `predictions/2026-12-14-lanfranco-census.md`, committed and pushed in `69367fc` before this brief, the bundle or the coding chat existed. Nothing in `data.csv` is coded or changed by this batch.

## 2. Rulings (MS, 2026-12-14, "recommendations accepted")

1. **LN1 reading convention (option A).** A promise to *pay* the capital at a term (*dare* or *solvere promittit capitale*, with or without a penalty) or an express guarantee (*salvum in terra*, *super me*) is `agent`. A duty to *bring back* or to account (*reducere*, *portare et reducere*, *in potestatem … reducere et consignare*, *cum toto proficuo quod Deus dederit*) is not `agent`. It is `not-stated` unless a peril clause allocates the loss.
   - This is the first pass's convention (`NOTES-commenda-primary-coding-2026-09-28.md`, decision point 5), so the census stays comparable with the first test.
   - Option B, under which only explicit allocations count, was declined: it departs from the first test's definition and risks too few acts for Q1.
   - The operator added, before the bundle shipped, that a general closing penalty (*Que omnia promitto tibi attendere et observare, sub pena dupli*) secures all terms and is not a promise to pay the capital. It was found on the measured pages.
2. **FORM**, an extra field recording the formula: `debt | bring-back | explicit-peril | other | none`. It is not used in any scored question. It lets the scoring file measure how much of a land–sea gap the debt formula carries, which is the genre reading.
3. **Continuations** (*Item*, *similiter*, *eodem modo*, *ut supra*) are coded by reference to the act they continue, as in the first pass (decision point 2). The bundle gives each act the preceding act for reference.

## 3. Frame

- **Source of the frame.** The editors' Italian regests, extracted from the text layers by `SCRIPTS-lanfranco-census-2026-12-14/frame.py` and `fill.py`, run over `pdftotext -raw` of each tomo.
  - 1,764 of 1,799 act numbers were located: 1,675 by pattern and 89 by an OCR-tolerant match.
  - 35 numbers remain unlocated, each with the pages it falls between.
- **Rule** (`classify.py`). An act whose regest names an *accomendacio* or a *societas* (despaced match) and describes its constitution: "contrae", "contraggono", "stipulano un contratto di società", "costituisce una società", "ricevuto in accomendacio" and the like.
  - Left out by the rule: receipts (11), debt acknowledgements (8), settlements (2) and others (3).
  - The frame is **354 acts, 14 of them societates.**
  - A random check of 10 regests found all ten to be partnership contracts.
- **Check items.** The 35 unlocated numbers go in as check items. The coder finds each act on its page images and codes it, or flags it `not-a-partnership`. So the census is complete apart from acts whose regest misnames them.
- **Ids.** `LF-<act number>`, in act order. There are no groups and no key: this is a census, and nothing is withheld from the coder but the predictions.

## 4. Sources and the reading

- **The PDFs.** The Società's biblioteca digitale (2011), downloaded by MS on 2026-12-14.
  - Tomo I: 417 pp., acts 1–916, printed page = PDF − 14.
  - Tomo II: 367 pp., acts 917–1799, printed page = PDF + 2.
  - Tomo III: the index, not used.
- **The bundle.** Per item, `act.txt` holds the text layer from the act's regest to the next, followed by the preceding act for reference. 330 distinct page images (110 dpi grey) are stored once, under their printed page.
- **Text layer, measured against the images** (tomo I printed pp. 203 and 348, tomo II p. 57):
  - words split by spaces, heavily in tomo I;
  - numerals, fractions and Roman numerals garbled (".clI½." → ".cuV2.", ".IIII." → ".mi.");
  - act numbers broken ("4'5." for 455);
  - names misread, in the regests too ("Cista" for *Gisla*, act 1037).

  Letters are otherwise reliable and the structure is preserved. The classes that oblige an image check are numerals and every absence. The README requires the image before `not-stated` or `no-clause`.
- **The editors' regests are not evidence.** The README says so.
- **The deed-level record.** One wide `INSTANCES-` file per tomo, with state, quote and locator for each variable, on the own-goods precedent. No separate `INSTANCE-CHARS-` file: the variables are not `data.csv` characteristics. `check_counts.py` will register the files as standalone.

## 5. Declarations

- **Same model family.** The coder is expected to be of the same model family as the operator and as ai's forecasts.
- **Blind.** The coder is blind to the predictions file, the first test, the vault and the codebooks.
- **Read-back clean.** README, prompt and priors template were read back against the predictions file: no hypothesis, prediction, model or first-test term appears in them or in any `act.txt`. The skills shipped with the coding environment were not read back for this batch; the coding chat runs in the bundle folder alone.
- **Two sessions under one prompt.** Tomo I, then tomo II. The priors are committed once, before the first session opens a source.
- **The census is out of sample in its acts, not in its tradition** (the Genoese notaries Giovanni Scriba and Cassinese set earlier forecasts and the first test's finding).

## 6. What this operator session spent (standing table, `logbook/4`)

- **Budget, declared before reconnaissance:**
  - the frame from the regests (rung 3: the regests name forms and often destinations);
  - page and act boundaries and offsets (rung 2);
  - the text-layer measurement (rung 2, about ten pages against images);
  - the reading conventions (rung 5 on clause drafting only, one short series);
  - nothing on any act's loss rule, terrain or own capital as values.
- **Reconciled:**
  - **Frame:** as budgeted. The regests were classified by pattern, and their destinations were visible to the operator.
  - **Text-layer measurement:** three pages against their images, not ten.
  - **Clause drafting: spent.** Acts 454, 780, 781, 1036 (tail) and 1037 were read in full on the measured pages, and the first pass's notes on its loss convention.
  - **Cell values: clean** in the sense that no act was coded and no count of any variable was made. But the operator now knows that the standard Lanfranco commenda carries the bring-back formula and a *per libram* clause.
- **Earlier spend on Lanfranco** (`claude/replication-holdings-check-2026-12-14.md`): structure only.
- **Prejudices:** blind coding of Lanfranco's clause drafting by this session. **Clean** for the coding chat.

## 7. Files

- **Bundle:** `~/GitHub/_blind-lanfranco-2026-12-14` (724 files, 137 MB). Manifest `MANIFEST-lanfranco-census-bundle-2026-12-14.sha256`.
- **Copies of the bundle's documents:** `BUNDLE-README-lanfranco-census-2026-12-14.md`, `PROMPT-lanfranco-census-2026-12-14.md` (sha256 d0fe0176…), `PRIORS-TEMPLATE-lanfranco-census-2026-12-14.md` and `BUNDLE-lanfranco-census-INSTANCES-header-2026-12-14.csv`.
- **Scripts and intermediate files:** `SCRIPTS-lanfranco-census-2026-12-14/`. Nothing is withheld.
