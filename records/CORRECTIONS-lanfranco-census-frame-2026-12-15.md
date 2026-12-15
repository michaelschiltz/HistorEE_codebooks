# Corrections: the Lanfranco census frame left out 96 acts, 2026-12-15

Found by ai on 2026-12-15, after both coding sessions were committed, while checking a problem the tomo II coder reported and did not repair (`NOTES-lanfranco-census-coding-T2-2026-12-14.md`, answer 5: acts 1168, 1169, 1171, 1172, 1173 and 1631 have *accomendacio* regests but are not bundle items). The error is the operator's, in the frame of `SELECTION-lanfranco-census-2026-12-14.md` §3. The coders' records are not affected in any row.

## What went wrong

The frame was built in three steps: `frame.py` and `fill.py` locate each act and take the first four lines of its regest; a step that cut each regest at its date wrote `acts3.json`; `classify.py` sorts the cut regests. **The cutting step was not shipped** with `SCRIPTS-lanfranco-census-2026-12-14/`, only its output. Nor was the step that wrote the spans in `frame.json`.

Both are reconstructed in `SCRIPTS-lanfranco-census-supplement-2026-12-15/`:

- **The cut** (`cut.py`): keep the text up to the first year-like token `1[12]dd.`, or the first 250 characters if there is none. Run on the 2026-12-14 regests it reproduces the `reg` field of `acts3.json` for all 1,764 located acts.
- **The spans** (`build_supplement.py`): from the act's PDF page to the PDF page of the next located act of the same tomo. This reproduces all 354 spans of `frame.json`.
- **The text layers**, re-made on 2026-12-15 with `pdftotext -raw` (poppler 22.02.0) from the same PDFs (Zotero 7QVXYALL, attachments UV8CCHVA and WSKV3S4C), give `fill.py`'s regests for all 1,764 acts, byte for byte.

**The fault.** For acts 1100–1299 the act number is itself year-like, so the cut stopped after it. For 197 acts (all of 1100–1299 that were located; 1170, 1183 and 1255 were check items) the text `classify.py` read was the bare number, "1168.". Nothing in it matched *accomendacio* or *societas*, so these acts reached no class at all: not the frame, and not the receipts or "other" counted in the brief. That is why the brief's tallies did not show the loss.

**A second, smaller fault: rule order.** `classify.py` tests the receipt pattern before the constitution pattern. Act 1631 ("contrae una accomendacio con Guglielmo delle Isole e gli rilascia quitanza di una somma dovutagli") was classed as a receipt. It is the only act in the cartulary whose regest both says the contract is made and records a receipt.

**Why nothing caught it.** The brief's random check drew 10 regests from the frame, so it could only test what the frame held. No count of frame acts per hundred act numbers or per year was made. Such a count shows an empty run from 1100 to 1299, in the middle of the 1216 sailing season.

## The repaired frame

`cut.py --fixed` applies the same cut after the leading act number. `classify_fixed.py` is `classify.py` with one rule added ahead of the others: a regest that says the contract is made (*contrae*, *contraggono*) is a constitution even if it also records a receipt.

|                          | 2026-12-14 | repaired |
|--------------------------|------------|----------|
| constitution (the frame) | 354        | 450      |
| receipt                  | 11         | 12       |
| debt acknowledgement     | 8          | 8        |
| settlement or accounts   | 2          | 2        |
| other                    | 3          | 3        |

- **No act of the 2026-12-14 frame changes class or drops out.**
- **Added:** 96 acts. Ninety-five are in 1103–1293, all dated 13 September to 20 November 1216; one of them, 1260, is a societas. The 96th is 1631 (20 October 1225).
- **Receipts:** 1237 and 1286 enter as receipts (*quitanza* of an accomendacio), correctly outside the frame.
- **Unchanged, correctly:** 119, 406 and 478 (a debt or the ownership of a sum held in accomendacio) stay outside under the debt-acknowledgement rule.

The list is `supplement.json` in the scripts folder.

**No `act.txt` of the first bundle was cut wrong.** `build_texts.py` used the cut regests as anchors to segment the text layer. The only items whose neighbours lie in 1100–1299 are the check items 1170, 1183 and 1255, and their `act.txt` holds whole pages.

## What this changes

- **The records stand as coded.** `INSTANCES-lanfranco-census-T1-2026-12-14.csv` and `-T2-2026-12-14.csv` code every item they were given. Nothing in them is wrong because of the frame.
- **The census is not complete.** It lacks 96 of 450 partnership acts (21%). The missing acts are concentrated in one register and one season, the autumn 1216 voyages to Outremer, Sicily, Ceuta and Sardinia. The 1216–1217 register is under-represented by a factor of about three to four.
- **Not to be scored on the two tomi alone.** The six answers in the tomo II notes, the rulings' figures (`RULINGS-lanfranco-census-2026-12-15.md`) and any scoring under HistorEE_models `predictions/2026-12-14-lanfranco-census.md` rest on the incomplete frame. They are not to be scored until the supplement is coded. The pre-registered analysis "reads the coder's instance file"; it will read three: T1, T2 and T2S.
- **The supplement.** The 96 acts go to a blind supplement bundle, `_blind-lanfranco-supplement-2026-12-15`, under the same README rules and the earlier coders' conventions (`SELECTION-lanfranco-census-supplement-2026-12-15.md`). Its record will be `INSTANCES-lanfranco-census-T2S-2026-12-15.csv`, registered in `scripts/check_counts.py` as pending until it is committed.

## For future frames

This is not repaired in this batch; it is proposed for `make_blind_bundle.py` and the run-a-coding-batch skill:

- **Density check.** Count frame acts per hundred act numbers and per year, and stop on any empty run of located acts.
- **Ship every step.** Ship every step that writes an intermediate file, not only the file.
- **Classify the full text.** Classify the regest as it stands, or after removing the act number, never on a field derived by a pattern that the act number can match.
