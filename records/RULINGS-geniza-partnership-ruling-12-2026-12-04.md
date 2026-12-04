# Rulings: geniza-partnership-2026-12-03, ruling 12 (the capital-labour boundary)

Ruled by MS on 2026-12-04, item by item, in the chat of pass `geniza-partnership-2026-12-04-secondary` (ai, claude-opus-5-5, recording). The note ruled on is `proposed-of/BOUNDARY-NOTE-geniza-capital-labour-qirad-isqa-2026-12-03.md`, revision 3 of 2026-12-04. Revision 2 is kept as `…-rev2-superseded.md`. The evidence is in two project reports: `claude/geniza-partnership-secondary-check-2026-12-04.md` and `claude/geniza-partnership-image-check-2026-12-04.md`. Each ruling below took the recommendation.

| Ruling | Question                                                                                  | Ruled                                                                                                                                                           |
|--------|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 12.1   | Does `geniza_partnership_capital_labour` (and its `_alloc` row) enter as a distinct form? | **Yes, a distinct deed row**, not folded into `isqa`, `qirad` or `mudaraba`.                                                                                    |
| 12.2   | Does it declare `cooccurs_with` to `qirad`, `mudaraba` or `isqa`?                         | **No link, in either direction**, on the `compania_castilla` / `compania_factoria_sevilla` precedent.                                                           |
| 12.3   | The BOUNDARY paragraph of the key_source of both capital-labour type rows                 | **Adopted as written** for the organizational row; a **one-line pointer** for the `_alloc` row, which is a cross-reference (text below).                        |
| 12.4a  | Forward pointers in `isqa_alloc` and `qirad_alloc`                                        | **Add both**, as pointers only (texts below). No cell changes.                                                                                                  |
| 12.4b  | The note of `isqa` `CF2` (OF-0066)                                                        | **Append a dated clarification**, value unchanged (text below). Logbook 1 line.                                                                                 |
| 12.4c  | The four image-check facts about instance records                                         | **A correction file**: `records/CORRECTIONS-geniza-partnership-instances-2026-12-04.md`. The frozen instance files and the capital-labour rows stay byte-exact. |
| 12.4d  | Is T-S 16.23 (+ T-S 10J5.2) among the 20 held-back documents?                             | **MS checks** against `HOLDBACK-pgpids.txt` and keeps the answer out of every coding chat.                                                                      |

## 12.3 The BOUNDARY paragraph

In `geniza_partnership_capital_labour` (organizational_forms) it **replaces** the existing BOUNDARY paragraph, which reads "BOUNDARY (MS ruling 12, deferred to application): …". `geniza_partnership_capital_labour_alloc` (loss_mitigation_forms) has no BOUNDARY paragraph, and its key_source is a cross-reference to the organizational row. **Ruled on 2026-12-04 as a follow-up to 12.3:** that row gets a one-line pointer, inserted before its closing "Coded 2026-12-03 …" sentence:

> BOUNDARY (MS ruling 12, 2026-12-04): stated in geniza_partnership_capital_labour; no cooccurs_with link to qirad_alloc, mudaraba_alloc or isqa_alloc.

The paragraph for the organizational row:

> BOUNDARY (MS ruling 12, 2026-12-04): a deed row, distinct from the doctrinal rows qirad/mudaraba (one Islamic datum) and isqa, and not linked to them, as compania_factoria_sevilla is not linked to compania_castilla. All six deeds with a legible loss clause (1774, 2180, 2734, 2981, 3168, 3524) put on the working party a larger share of the loss than his share of the capital. Asked as the compania pair was asked (does the clause sit inside the space the law leaves to pact?), each sits outside Islamic law and inside ʿisqa law. Islamic law voids such a term in qirāḍ (qirad CF2: Muw 2029, Mudawwana 3, 647; mudaraba CF2: al-Sarakhsi 22, 28) and in ʿinān, where loss follows capital (Udovitch 1970, 129-131). In ʿisqa law the half-loan puts part of the loss on the manager, and his labour is paid by a wage or by a profit share above his loss share (BT BM 104b, 68b-69a; Gamoran 2008, 132-136). 3524 has the Geonic default, half the profit and a third of the loss. 2180 and 2734 give the worker one qīrāṭ of profit above half against half the loss; 2180 calls it 'the wage of their work'. The clause does not follow the name: deeds called qirāḍ (2180, 3524) and shirka (1774, 2734, 2981) carry it alike, as does 3168, a court deposit that names no form, and 9252 calls itself ʿisqa 'under the rule of' qirāḍ. Forum: every deed was drawn before a Jewish court or witnesses, and a Jewish court drew a qirāḍ only with a loss share on the active partner (Cohen 2017, 57), so the row records the courts' clauses, not merchants' preference. Not established as separations from isqa: CI1 (.TI), TS2, CF1 (ʿisqa capital may come from both parties: Maimonides, Sheluḥin 6:1, per Ackerman-Lieberman 2011, 661 n. 68). Non-independence: isqa_alloc's loss cells rest on Ackerman-Lieberman 2011; 2180, 2734 and 3524 are in his 2007 edition, 2180 and 3524 in his 2012 count, and he reads 2981 with the same figures; 1774 (Gil) and 3168 (Weiss) are independent of him. Clauses checked against the page images on 2026-12-04 (assistant image read).

## 12.4a The pointers

Each is appended to the end of the row's key_source in `vocabularies/loss_mitigation_type.csv`.

**`isqa_alloc`**, after its "DISPUTE HELD OPEN" passage has stood:

> [POINTER 2026-12-04, MS ruling 12, records/RULINGS-geniza-partnership-ruling-12-2026-12-04.md: the deed rows geniza_partnership_capital_labour and geniza_partnership_capital_labour_alloc bear on the dispute held open above. All six of their deeds with a legible loss clause put on the working party a share of the loss above his share of the capital, as ʿisqa law allows and qirāḍ law voids; the deeds were drawn before Jewish courts, which required that term. Not a cooccurs_with link; see their BOUNDARY paragraph. The dispute stays open.]

**`qirad_alloc`**:

> [POINTER 2026-12-04, MS ruling 12, records/RULINGS-geniza-partnership-ruling-12-2026-12-04.md: the "Geniza documents that cut against the doctrinal coding" (Ackerman-Lieberman 2011, 663-664, cited above) are now coded as geniza_partnership_capital_labour and geniza_partnership_capital_labour_alloc. Six legible loss clauses put a loss share on the working party, including two deeds that call themselves qirāḍ (2180, 3524). Not a cooccurs_with link; see their BOUNDARY paragraph.]

## 12.4b The clarification

It is appended to the notes of OF-0066 (`isqa` `CF2`, value P, medium). The value, confidence and source_ref are unchanged, so nothing goes to `recodings.csv`.

> [CLARIFIED 2026-12-04, MS ruling 12, records/RULINGS-geniza-partnership-ruling-12-2026-12-04.md: "about half" is the construction (pelga milveh, BT BM 104b). Where the deed sets no split and no wage, the Geonim and Maimonides put two thirds of the loss on the investor and so a third on the manager (Halakhot Gedolot; Saʿadya, responsum of 929; MT Sheluḥin 6:3; all as reported by Gamoran 2008, 133, 138; MT not checked). Half falls on the manager where he is paid a separate wage (Hai Gaon; Gamoran 2008, 134). P holds on either reading.]

## For the application chat

- Enter the rows by the to-do list in `proposed-of/SESSION-geniza-partnership-application-2026-12-03.md`. The `cooccurs_with` step does not apply (12.2). The forward pointers do (12.4a).
- 12.4b's logbook 1 line goes with the application's write-ups.
- Write the CHANGELOG with what was considered and rejected: the fold into `isqa`, and a `same-institution` link to `isqa`.
