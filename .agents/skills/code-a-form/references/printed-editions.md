# code-a-form: a printed primary edition

Part of the `code-a-form` skill, moved here verbatim from Step 1.5 on 2026-12-05 so that `SKILL.md` stays short. Read it in full before Step 2 whenever a source is a printed edition of primary documents.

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
