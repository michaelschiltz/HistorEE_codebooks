# Correction: the date-census reading sheet filled in place

**Recorded by the assistant (`claude-opus-5-5`) on 2026-12-18, at MS's instruction. This file is the corrections file named in `RECORDS_REWRITE_CORRECTIONS` for the one commit that fills the sheet; it changes no other record.**

## What is rewritten, and why

`records/SHEET-date-census-madurell-2026-11-20-filled.md` was committed on 2026-11-20 (`ec848da`) as a byte-identical copy of the blank sheet `records/SHEET-date-census-madurell-2026-11-20.md` (sha256 `9889d9beb1d6fc2cdb022d9d22b2334c3349533ecdfb44e9216615f558abf74a`), to be filled in place after the reading. The commit message says so: "Sheet and an identical copy for filling; pushed before the reading." This followed the eyeball sheet of 2026-11-19, whose blank `-filled` copy (`b148648`) was filled in place the next day (`d170115`).

The append-only rule for `records/` was enforced from 2026-12-04, after the census sheet was set up and before it was read. Filling the placeholder in place is therefore the design fixed before the reading, not a revision of a record. The blank sheet stays as committed and remains the reference for what the reader was shown.

## The reading and its transfer

- MS read the dating clauses of the 108 instances in the printed volume (Madurell Marimón & García Sanz 1973), blind to the instance record, on a reading copy in .docx prepared by the assistant from the blank sheet. Finished 2026-12-18.
- That filled copy is committed beside the sheet as `records/SHEET-date-census-madurell-2026-11-20-filled.docx`, sha256 `ae53b1e6aaa4619a5cc339374724d99aef56461aa09865fcd81983f55e890fe2`.
- The assistant transferred each reading verbatim to its `Reading:` line. Left out: the act notes the assistant had put in the ten multi-act cells, and empty paragraphs. Where a cell held several paragraphs (lines 38, 40, 41), they are joined with "; ", as the sheet's instructions ask. A script checked that every reading paragraph occurs unaltered in the line. No other line of the sheet differs from the blank.
- The filled sheet: sha256 `a94a712a1f87617f968c79f0a5ec1b901ce701b8e85b42c97df2f2e01d73ed4a`.

Nothing has been scored. The instance record was not opened in the session that made the transfer.
