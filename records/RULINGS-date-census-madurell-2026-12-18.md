# Rulings: date census of the Madurell instance record (2026-12-18)

**Ruled by MS on 2026-12-18, 02:13–02:16 JST: lines 17 and 64 one by one, every other flagged line by group on the assistant's recommendations, all of which were accepted. Recorded by the assistant (`claude-opus-5-5`).** Set by the escalation rule of `records/PROTOCOL-eyeball-madurell-2026-11-19.md`, triggered in `records/RULINGS-eyeball-madurell-2026-11-20.md`. Blank sheet and key pushed 2026-11-20 (`ec848da`); filled sheet `records/SHEET-date-census-madurell-2026-11-20-filled.md` (sha256 `a94a712a1f87617f968c79f0a5ec1b901ce701b8e85b42c97df2f2e01d73ed4a`) and the reading copy MS filled (`records/SHEET-date-census-madurell-2026-11-20-filled.docx`) pushed in `c056253` before anything was scored, research-ledger entry `20261217T170257Z-historee_codebooks-c0562536d77d`; the in-place fill is recorded in `records/CORRECTIONS-date-census-filled-sheet-2026-12-18.md`. Line-level results: `records/SCORED-date-census-madurell-2026-12-18.csv`.

## Result

| Class                            | Lines | Of which                                                                                        |
|----------------------------------|-------|-------------------------------------------------------------------------------------------------|
| Content error (the record)       | 27    | 15 dated acts coded `.NR`; 11 clauses cut at or within the year; 1 clause cut with a stray word |
| Reader's slip (the record right) | 8     | 7 bracketed years, 3 read as 8; 1 numeral                                                       |
| No error, flagged                | 41    | 35 form only; 4 another or fuller clause of the same act; 2 entry date disclosed                |
| Match, automatic                 | 32    |                                                                                                 |

- **Content-error rate of the date field over the 108 census lines: 27, 25.0%**, 95% interval 17.8–34.0% (Beta(1 + k, 1 + n − k), flat prior).
- **Over all 118 instances**, with the four date errors of the eyeball sample (the census replaces the sample for this field): **31, 26.3%**, 19.2–34.9%.
- **No date element was misread.** Every content error is a clause the extraction did not take, or cut off.

## The two failures

1. **Dated acts coded `.NR`: 15 lines** (1, 2, 4–8, 10, 11, 13–17, 91). Fourteen of them are docs. 1–45 (1236–1280, the head of the edition). Not one of the 19 instances from those documents had its date right: with doc. 16 from the eyeball sample, 15 were coded `.NR`, and the other four (docs. 6, 15, 21, 30) were cut before the year. Line 91 is doc. 220. Line 17 (doc. 45) is dated only in part, «[mutilado] octuagesimo.»; MS ruled that his reading stands, because it records that the original is damaged.
2. **Clauses cut: 12 lines.** At or within the year, at a printed line break: lines 3, 9, 12, 18, 19, 21, 34, 49, 60, 63, 64, the failure the eyeball check found (docs. 15, 84, 162). Line 46 (doc. 114) is cut mid-word, «anno a Nativ», with «fortunam» from elsewhere in the act appended.

## The reader's slips

- **Bracketed years, 3 read as 8: 7 lines** (37, 43, 47, 58, 65, 93, 103): 1849, 1851, 1863, 1876, 1894, 1484 and 1478 for the editor's 1349, 1351, 1363, 1376, 1394, 1434 and 1473. The same misreading occurs inside lines 40 and 41, whose clauses agree with the record.
- **Line 26 (doc. 70):** «.II0. kalendas octobris» for the print's .IIIº.; the act names Michaelmas, 29 September, which is III kalendas octobris, and 29 September 1299 was a Tuesday, as «Die martis» says.
- **Line 64 (doc. 154)**, within a content-error line: the reading's day .XIII. is a slip for XI. 11 March 1394 was a Wednesday, as «Die mercurii» says; 13 March was a Friday. MS: "you are right" (02:13 JST).

## No error

- **Form only, 35 lines:** the ordinal (the reader typed 0 for the superscript), punctuation and spacing, or the record giving the formula «Actum est hoc» where the reading gives the date that follows it.
- **Another or fuller clause of the same act, 4 lines:** 40 and 41 (the record gives one of several dating clauses), 74 (the record's clause is fuller), 95 (the record gives the closing clause, the reading the opening date line; both complete).
- **Lines 83 and 89** (docs. 204 [2] and 217 [2]): the second act of the entry carries no date of its own. The record gives the entry's date and says so in the value («entry date; act [2] carries none of its own»); MS read «None» and «None (?)». Ruled no error: the record discloses what it did.

## Correction

**One successor, `records/instances-2026-12-18.csv`, replaces `records/instances-2026-11-03.csv`**, as the rulings of 2026-11-20 require, changing 28 cells and nothing else: the 27 dates, and doc. 193's parties (`to: .NR` → `to: Franciscum Salavert et Guillelmum Geraldi, mercatores cives Barchinone`, eyeball line 6). Every change is listed in `records/CORRECTIONS-date-census-madurell-2026-12-18.csv`.

- **Values come from MS's readings**, with one change of notation: the 0 he typed for the superscript ordinal is written º, as the record writes it elsewhere. Wording, numerals and brackets stay as he read them.
- **Where the record's clause was cut** and the reading gives the same clause, the record's words before the reading's first word are kept («Actum est hoc», «Barchinone») and the reading completes it. **Lines 49 and 64**, where the record had the closing clause and the reading the opening date line, take the reading; line 64 with XI for XIII under the ruling above.
- **No cell changes.** `date_as_read` is a verbatim field, read by no script but `scripts/eyeball_sample.py`; the instance-chars file, `data.csv` and the vocabularies are untouched. `scripts/eyeball_sample.py` keeps reading `records/instances-2026-11-03.csv`, so the two scored sheets stay reproducible.

