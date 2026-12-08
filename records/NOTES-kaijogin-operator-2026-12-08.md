# Operator brief — `kaijogin-2026-12-08` (first coding of `kaijogin`, blind)

Operator chat `kaijogin-operator-2026-12-08` (Chat A), ai, claude-opus-5-5, in the claude.ai Project "Ergodicity economics and history". The same chat as the session `estado-da-india-sweep-2026-12-06` and its continuation of 2026-12-07; it is spent on this form and is never its coder. Budget: `records/BUDGET-kaijogin-operator-2026-12-08.md`. Withheld predictions: `records/PREDICTIONS-kaijogin-operator-2026-12-08.md` (not in the bundle). Value tables: `records/VALUE-TABLES-kaijogin-operator-2026-12-08.txt`. Sources: `records/MANIFEST-kaijogin-sources-2026-12-08.sha256`.

## 1. What the pass is for

A first coding of one new loss-allocation form, the Japanese sea loan of the Nagasaki trade, under the deeds' own term *kaijōgin* (海上銀), from the surviving deeds and two secondary authors. The form's place against the European sea-loan rows (`sea_loan`, `bottomry`, `respondentia`, `bodemerij_amsterdam`) is the question Oka 2021 says nobody has asked (p. 101 n. 56). Those four rows are withheld from the coder, so that agreement between `kaijogin` and them, where it occurs, is not a copy. The predictions are scored at application.

## 2. Rulings by MS (2026-12-08)

The operator proposed seven rulings on 2026-12-08 at 00:01 JST (R1–R7 in the chat). MS approved them at 13:37 JST with the words "Ok, let's go!", together with the scope, the withholding of the sea-loan rows, and this chat as operator. They go to the coder as conventions C1–C9 of the bundle README, worded so as not to state a document's reading:

| Ruling | As proposed                                                                                                 | As given to the coder                                                                                                                                                                                                | What it spends                                                                         |
|--------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| R1     | 「海上之儀は不存候」 means the lender carries the risk of the sea                                           | C1, as proposed, with its authority (Oka 2021, 91 and n. 28, after Kawashima)                                                                                                                                        | clause reading for the deeds that carry it; `RB1`/`RB4` for those deeds are near-given |
| R2     | Instances by loan, not by deed; a chain gives two instances                                                 | C2, as proposed                                                                                                                                                                                                      | structure only                                                                         |
| R3     | A rescheduled debt after default is `neither`, "risk clause reversed", linked to its parent (Carvalho 1633) | C3: a document that acknowledges, reschedules, settles or guarantees an earlier obligation is an instance of what its own clauses provide, not of the obligation it refers to; record the link. No document is named | the convention; not the reading of any document                                        |
| R4     | *Kakoi* and the fleet clause recorded at instance level                                                     | C4: every clause that conditions repayment on the voyage (its timing, the ship or ships, the outcome) is quoted at instance level before any form-level cell                                                         | that such clauses exist                                                                |
| R5     | Editors' and museums' titles are not evidence of the type                                                   | C5, as proposed, without the example                                                                                                                                                                                 | nothing beyond the rule                                                                |
| R6     | Matsutake's text layer locates, never supplies a quotation or numeral                                       | C6, with the measured error classes (§5)                                                                                                                                                                             | the layer's error profile (rung 2)                                                     |
| R7     | Oka 2021's Table 3.2 is not a source for amounts or dates                                                   | C7: a figure from any of Oka's tables is checked against her text or the document, and a disagreement is recorded                                                                                                    | that Oka's tables are fallible                                                         |

Added by the operator, within the scope MS approved: C8 (original script and translation, CONTRIBUTING §4) and C9 (translations are not witnesses of clauses).

## 3. Scope

- **One type, `kaijogin`, in `loss_mitigation_forms`.** It is coded on eleven characteristics: the ten every allocation row codes (`MC1 MB3 RB1 RB2 RB3 RB4 PR1 PY0 VF1 VF2`) and `LS3`. `LS3` is added because the liability of a borrower beyond any security is the question the sea-loan family is distinguished on; the README gives no reason.
- **Out of scope as forms:** *kotozutegin* (言伝銀, silver entrusted for purchase), the Macao *armação*, and lending by Macao's Misericórdia. Instances of entrusted silver are recorded and assigned `other-contract`.
- **The instance universe** is every loan whose text is in the bundle:
  - Matsutake 1989 (1)–(2): 40 numbered documents, of which 9 Japanese and 14 Chinese loan deeds are candidates; the 13 Portuguese documents are Japanese translations and are recorded `translation-only` (C9); the 3 factory records and 1 Jesuit document are recorded and not assigned;
  - the seven Fukuoka City Museum documents (eight images);
  - the Portuguese texts printed in Oka 2001 (its documents (1)–(6));
  - bonds Oka 2021 describes without printing their text are recorded `described-only` and not assigned.
- **Not in the bundle and not acquired:** Shiba 1933 and 1937, Matsutake 1988 (book) and 1989 (『海運経営実体論』 3), Nakamura 1966 and 1988, Okamoto 1935 (held; its vertical layer is scrambled and it is left for a second pass), the Suetsugu bonds' apographs.

## 4. Sources and their classes

| File (in `sources/`)                              | Work                                                                                                      | Class                                                                                          |
|---------------------------------------------------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| `MATSUTAKE-1989-1-keiei-to-keizai-69-2.pdf`       | 松竹秀雄「朱印船時代とそれ以後の長崎の海外貿易」(1), 『經營と經濟』 69(2): 165–199 (1989)                 | deeds printed in it: primary-transactional where printed whole; commentary: secondary          |
| `MATSUTAKE-1989-2-keiei-to-keizai-69-3.pdf`       | the same, (2), 69(3): 115–153                                                                             | as above                                                                                       |
| `fukuoka/FUKUOKA-2003B00122.jpg` … `-00139-2.jpg` | Fukuoka City Museum, 嶋井家文書, seven documents, museum numbers 2003B00122, 124, 131, 132, 137, 138, 139 | primary-transactional; the witness where it exists                                             |
| `OKA-2001-BPJS-2.pdf`                             | Oka 2001, *BPJS* 2: 37–56                                                                                 | Portuguese texts printed from the apographs: primary-transactional where whole; else secondary |
| `OKA-2021-ch3-ch4.pdf`, `OKA-2021-ch6-s4-s5.pdf`  | Oka 2021, *The Namban Trade* (Brill), printed pp. 86–147 and 186–198                                      | secondary                                                                                      |

The README gives each Fukuoka document's number, the museum's date and its URL, and not the museum's title (C5).

## 5. The text layer (measured 2026-12-07)

Nine deed blocks of Matsutake 1989, about 1,350 characters, read against the page images: 31 faults (≈2.3%), six touching a numeral in five deeds. Purposive sample, not a citable rate. Error classes: a single digit before 割 dropped; era-year numerals displaced in signature lines; boxed deed text reordered across lines; look-alike kanji (躰, 舡, 筭, 憑, 與, 魏, 艘) and small-kana confusions; the seal ㊞ read as "11" or "@"; figures yield garbage. Full record: claude.ai Project doc `claude/matsutake-1989-text-layer-measure-2026-12-07.md`; its "found in passing" section is operator knowledge and is not given to the coder. Consequence, C6: every quotation, numeral, date and name is read off the page image.

## 6. Non-independence, declared before the rows

1. **The Fukuoka images and Matsutake's transcriptions are two witnesses of the same Shimai documents**, not two instances.
2. **Matsutake 1989 rests on Shiba 1933 and 1937** for readings, identifications and the translations of the Portuguese bonds; **Oka 2021 rests on Shiba and on Matsutake** for the bond list. On what they share they are one witness.
3. **Oka 2001 and Oka 2021 are one author**; the book revises the article (the debtor on the officers' bonds is the city, not the officer). One witness.
4. **Oka 2001's Portuguese texts come from the Historiographical Institute's apographs**, not from the originals.
5. **The independent witnesses are the documents.** A value that rests only on Oka, or only on Matsutake's commentary, rests on one witness.

## 7. Co-occurrence

None declared with any loss row before the coding. The relation of `kaijogin` to the European sea-loan rows is the object of the test and is settled at application against the scored predictions, as a boundary question (`boundary_basis`), not as `cooccurs_with`. The coder may propose `cooccurs_with` among visible rows; any proposal naming a withheld row cannot occur.

## 8. What the bundle withholds

- **Types:** `sea_loan`, `bottomry`, `respondentia`, `bodemerij_amsterdam` (`--withhold-types`): their rows, recodings, type rows and the views that tabulate them.
- **Logbook sections** (`--withhold-dates`, matched as substrings of headings): `2026-08-13 (iv)` (the pre-registered re-coding), `2026-08-16` (the maritime rows, `MC1` does not partition, the run of 08-13 (iv), an OCR method), `2026-08-17` (the Amsterdam bodemerijen), `2026-12-06` (Costa & Albuquerque on the three `MC1` cells). The appendix `4-appendix-blind-recoding-2026-08-16.csv` goes with the date.
- **Standing row:** `estado-da-india-sweep-2026-12-06` (`--withhold-sessions`).
- **The vault is not shipped.** 81 vault files name the sea-loan family; it is context, not evidence; redacting it is not proportionate. `--vault` is pointed at a path that does not exist.
- **By default or by hand after the build:** `CHANGELOG.md`; `records/` except its README; `scripts/check_counts.py`; every residual mention of the withheld rows that states a value or the reasoning behind one, in visible rows' notes, vocabulary definitions and type rows, doctrine files, onboarding files and the logbooks; the quoted vault title that states the sea loan is a contingent claim. Redactions are listed by place and count in the README.
- **Skills:** the `code-a-form` skill is barred in the coding chat (its only relevant line names *bodemerij* among search terms; the README and the repository's files carry the protocol), as for `shirka-shutafut`.

## 9. The build

Run by MS from `~/GitHub/HistorEE_codebooks`, after the operator records are committed:

```
python3 scripts/make_blind_bundle.py \
  --out ~/GitHub/_blind-kaijogin-2026-12-08 \
  --codebooks . --vault ../_no-vault-kaijogin \
  --withhold-dates "2026-08-13 (iv),2026-08-16,2026-08-17,2026-12-06" \
  --withhold-sessions estado-da-india-sweep-2026-12-06 \
  --withhold-types sea_loan,bottomry,respondentia,bodemerij_amsterdam \
  --coder-environment claude.ai
```

Then the operator is granted the bundle folder, hand-redacts, copies the sources from `~/Downloads/kaijogin-sources-2026-12-08/` into `sources/`, writes the README, the priors template and the prompt, reads all three back against the predictions file and against `.agents/skills/`, and writes the bundle manifest.

## 10. The coder

A fresh claude.ai chat outside the Project, memory off, granted only `~/GitHub/_blind-kaijogin-2026-12-08`. It fills the priors and stops; MS imports and commits them; the coder checks the commit by hash before opening `sources/` (CONTRIBUTING §3, ruling of 2026-12-04).

## 11. Standing row (to be filed at application)

Drafted here, reconciled in the addendum: slug `kaijogin-operator-2026-12-08`; spent, in addition to the `estado-da-india-sweep-2026-12-06` row: the full rows and type rows of `sea_loan`, `bottomry`, `respondentia`, `bodemerij_amsterdam` and `marine_insurance`; the loss census's value tables; the logbook headings matching sea-loan terms and the lines of two 2026-08-18 sections; the shirka-shutafut operator records as models; the `code-a-form` skill and the doctrine files by term sweep. Prejudices: any blind coding by this chat of `kaijogin`, `kotozutegin`, the sea-loan family, on every characteristic.
