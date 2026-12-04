# NOTES — shirka-shutafut-2026-12-04: operator brief for a blind first coding of the Ḥanafī *shirka* (*mufāwaḍa*, *ʿinān*) and the Jewish *shutafut* as normative rows

Operator `shirka-shutafut-operator-2026-12-04`, ai, `claude-opus-5-5`, effort `high` (as stated by MS). Written 2026-12-04, before any bundle exists. Withheld predictions in `records/PREDICTIONS-shirka-shutafut-operator-2026-12-04.md`; R6 (`isqa` `MG4`) was run first in this chat as a separate open pass, `records/NOTES-isqa-mg4-2026-12-04.md`.

## 0. Why this batch

`claude/geniza-partnership-application-2026-12-04.md`: the census codes Geniza partnership as practised, but its only normative neighbours are commenda-family rows (`qirad`, `mudaraba`, `isqa`). The BOUNDARY text of ruling 12 argues from the Ḥanafī *ʿinān* in prose, with no row to stand on. These rows are the yardsticks the Geniza practice is to be read against, coded blind to it (`claude/historee-next-steps-2026-12-03.md` §2).

## 1. Scope, as ruled by MS on 2026-12-04

| Item          | Ruling                                                                                                                                                                                                                                                                   |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ḥanafī rows   | **Two**: `shirka_mufawada` and `shirka_inan`, from al-Sarakhsī, *al-Mabsūṭ* 11, *Kitāb al-sharika*, printed 150–219. Partnerships in labour (*abdān*, *aʿmāl*, *ṣanāʾiʿ*) and in credit (*wujūh*) are out of scope as forms; their rules enter `notes` where they differ |
| Mālikī shirka | **Not in this batch.** Queued; it would share `qirad`'s witness (the *Mudawwana*)                                                                                                                                                                                        |
| `_alloc` rows | **Yes**, one per form: `shirka_mufawada_alloc`, `shirka_inan_alloc`, `shutafut_alloc`, on the allocation family's ten characteristics (`MC1 MB3 RB1 RB2 RB3 RB4 PR1 PY0 VF1 VF2`)                                                                                        |
| Maimonides    | **One row**, `shutafut`, from *Hilkhot sheluḥin ve-shutafin* chs. 4–5 and 9–10; chs. 1–3 (agency) carried as context, evidence only where applied to partners; **chs. 6–8 (*ʿisqa*) withheld**                                                                           |
| Effort        | `high`                                                                                                                                                                                                                                                                   |

**Convention (base case, `compania_castilla`, `mudaraba`, `qirad`):** primary-normative throughout; the cell codes the rule that holds absent a pact; admissible and void pacts are quoted in `notes`.

## 2. What this operator session spent

Budget drafted before reconnaissance and reconciled at the scope stop and after the downloads: `records/BUDGET-shirka-shutafut-operator-2026-12-04.md`. In sum:

- **Before reconnaissance, by instruction:** the three project docs, the loaded skills, `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md`.
- **Census:** the `MG4` column in full; `OF-0024`, `OF-0060` and the `mudaraba`/`qirad` `MG4` cells in full; the `isqa` type row and its `source_ref` distribution; both characteristic vocabularies (allowed values, components, applicability; full definitions of 20 characteristics); the zero- and one-instance tables of both datasets at 1080 and 841 rows; the char ids (not values) of six `_alloc` rows; the `cooccurs_with` and `cooccurrence_basis` columns of nine type rows; the geniza type rows' `tradition` and `period`.
- **Standing table:** 12 rows in full (geniza ×5, `mudaraba-qirad`, `latin-hanafi`, `comanda-adjudications`, `commenda-followups`, `source-editions-survey`, `mutual-pole-scheme`, `opus55-recode-mutual-pole-scheme`), the slug and session columns of all.
- **Records:** `records/INSTANCES-geniza-partnership-2026-12-03.csv` `date_standard` column (about 30 strings displayed with their notes and one Hebrew epithet); by accident, ~60 words of ruling 12's BOUNDARY text via a grep; the compania_castilla prompt, bundle README and priors template in full, the first 25 lines of its predictions, the section headings of two operator briefs.
- **Sources:** Gamoran 2008 at 22–24, 36–38, 132–136, glossary and index (R6). *Mabsūṭ* 11, 150–219, fetched whole into the browser from Shāmila; only headings, printed page numbers and per-page counts of five terms displayed. *Hilkhot sheluḥin ve-shutafin*, per-chapter counts of nine terms (Sefaria, Torat Emet 363).
- **Vault:** term counts (13 terms) and `source-session` slugs of matching notes. No title, no body.
- **After the scope ruling:** both source texts fetched whole and downloaded with MS's permission; only page and *halakha* markers, sizes and hashes displayed.

**Prejudices:** any blind coding by this chat of the five rows' forms, of `isqa`, `qirad`, `mudaraba`, either geniza row, `waqf_khayri`, and of `MG4` generally. **Clean:** the wording of both sources; every vault note.

## 3. The sources measured

**al-Sarakhsī, *al-Mabsūṭ*, vol. 11, *Kitāb al-sharika*, printed pp. 150–219.** Maṭbaʿat al-Saʿāda (Cairo), reproduced by Dār al-Maʿrifa (Beirut): the printing `mudaraba` cites for vol. 22.

- **Text:** Shāmila book 5423, sequential pages 2375–2444, "paginated as printed" (ترقيم الكتاب موافق للمطبوع). Arabic Wikisource's vol. 11 (revid 281310) ends at p. 121 and lacks the chapter, so the 2026-10-14 route does not reach it.
- **Not measured against page images.** No scan of the printing was found in this session; the October pass coded vol. 22 from an e-text on the same terms. Recorded as a limit, not cleared (§4, C5).
- **Structure.** General opening 150–175, covering all four kinds; *bāb sharikat al-mufāwaḍa* 176; *bāb biḍāʿat al-mufāwiḍ* 180; *bāb khuṣūmat al-mufāwiḍayn fīmā baynahumā* 184–215; *bāb al-sharika al-fāsida* 216–219.
- **Counts.** *mufāwaḍa* 252 hits on 46 pp.; *ʿinān* 85 on 31 pp. (151–217, no *bāb* of its own: treated by contrast throughout); labour-partnership terms 22 on 9 pp.; *wujūh* 13 on 9 pp.; *muḍāraba* 55 on 15 pp. (155–212).

**Maimonides, *Mishneh Torah*, *Hilkhot sheluḥin ve-shutafin*.**

- **Text:** Sefaria, version "Torat Emet 363" (unvocalised e-text). Not checked against a printed edition. A second e-text (Mechon Mamre, after Yemenite manuscripts) would let disagreement send a line to a printed page.
- **Structure, by term counts per chapter:**

| Ch. | Halakhot | *shaliaḥ* | *shutaf* | *ʿisqa* | custom (*minhag*) | stipulation |
|-----|----------|-----------|----------|---------|-------------------|-------------|
| 1   | 9        | 30        | 0        | 0       | 0                 | 2           |
| 2   | 9        | 16        | 1        | 0       | 0                 | 2           |
| 3   | 11       | 10        | 6        | 0       | 0                 | 0           |
| 4   | 5        | 0         | 14       | 1       | 0                 | 7           |
| 5   | 11       | 0         | 13       | 3       | 1                 | 5           |
| 6   | 5        | 0         | 7        | 41      | 0                 | 21          |
| 7   | 7        | 0         | 1        | 22      | 0                 | 2           |
| 8   | 7        | 0         | 3        | 12      | 8                 | 3           |
| 9   | 9        | 2         | 16       | 1       | 0                 | 0           |
| 10  | 6        | 1         | 25       | 1       | 0                 | 3           |

**Unit of record (instance files).** Al-Sarakhsī: one row per printed page, 150–219 (70), as a series of *masāʾil*; Maimonides: one row per *halakha* of chs. 1–5 and 9–10 (60). As in the Castilian pass, the units are parts of one statement of law, not independent instances.

## 4. Reading conventions — ruled by MS on 2026-12-04, all as recommended

| #  | Convention                                                                                                                                       | Ruling                                                                                                                                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1 | **Default and pact**                                                                                                                             | As ruled for `compania_castilla`: code the rule absent a pact; quote admissible and void pacts in `notes`.                                                                                                                                                                                               |
| C2 | **Referred to custom.** Where the text gives no rule and sends the question to custom (*minhag ha-medina*, *ʿurf*, *ʿāda*)                       | **`.NR`**, note "referred to custom", the clause quoted. A reference to custom is not a default rule, and practice is not coded from a normative text. Maimonides refers once in chs. 4–5, 9–10 (5:1).                                                                                                   |
| C3 | **ʿInān without a bāb.** Al-Sarakhsī treats *ʿinān* by contrast with *mufāwaḍa* throughout                                                       | Evidence for `shirka_inan` is any passage that states its rule or contrasts it with *mufāwaḍa*. A *mufāwaḍa* rule is not carried to *ʿinān* by silence; silence on *ʿinān* is `.NR`.                                                                                                                     |
| C4 | **Other doctrines inside the source.** Vol. 11 states muḍāraba doctrine (55 hits); chs. 1–3 state agency law; Maimonides cites talmudic disputes | Evidence for a cell only where the text applies it to the form coded. Muḍāraba rules are never evidence; the coder notes where they appear and leaves them.                                                                                                                                              |
| C5 | **E-texts without images**                                                                                                                       | Quote as the e-text prints, cite printed page (al-Sarakhsī) and chapter:halakha (Maimonides), and state in `notes` "e-text, not checked against a printed page". **No coded absence rests on an e-text silence without the whole chapter read** (here: the whole of 150–219, the whole of each chapter). |
| C6 | **Schools and authorities.** Al-Sarakhsī reports Abū Ḥanīfa, Abū Yūsuf and al-Shaybānī, and the Shāfiʿī view                                     | Code the view al-Sarakhsī adopts for the school; a dissent among the Ḥanafī masters goes to `notes`, with the cell's confidence lowered. Where he adopts none, `.NR`, the views quoted.                                                                                                                  |
| C7 | **Maimonides' term**                                                                                                                             | *shutafut*/*shutafin* as the text spells it, in Hebrew script with transliteration, in the type row and every quoting cell.                                                                                                                                                                              |

## 5. Non-independence, declared before any row exists

1. **`mudaraba` and the two Ḥanafī rows are one witness on shared doctrine**: one author, one work, one upstream (al-Shaybānī via al-Ḥākim's *Kāfī*). No agreement between them on agency, the partner's or agent's trust (*amāna*), or a partner's powers is a finding.
2. **The two Ḥanafī rows are one witness between themselves.** Their separations are within one text and one jurist's system; they are evidence that the school distinguishes the two contracts, not that two traditions differ.
3. **`shutafut` and `isqa` share an author** wherever `isqa` rests on Maimonides (`isqa` cells citing Ackerman-Lieberman 2011, 662–664 "(BT Bava Metzia 104b; Maimonides)"). One witness on shared doctrine.
4. **`shutafut` and the geniza rows are not independent, in both directions.** Maimonides codified in Fusṭāṭ c. 1180; Cohen (2015, 2017, 2019, all held) argues his commercial law took in the merchants' custom. Of the 31 coded Geniza deeds, 8 are dated from 1180 and could have been drafted under the code (14 earlier, 9 undated). An agreement is evidence of reception or of codified practice, never a parallel.
5. **The Ḥanafī rows against the geniza rows test a published hypothesis**: Udovitch reads Geniza practice as Ḥanafī-like ("Theory and Practice", 1970; *Partnership and Profit*, 1970). Not a non-independence, but the expectation the coder must not hold. Udovitch stays out of the bundle; *Partnership and Profit* rests largely on al-Sarakhsī and al-Shaybānī, so it would also be the same witness again.
6. **The mirror case.** Neither source is a witness to practice. A cell they leave silent cannot corroborate or contradict a geniza cell.

## 6. Co-occurrence, declared before any row exists (ruled by MS on 2026-12-04, as recommended)

- `shirka_mufawada` ↔ `shirka_inan`: **not `same-institution`** (ruled). Al-Sarakhsī treats them as two contracts with different legal effects; declaring them one institution would make every comparison between them a within-institution variant. Leave `.NR`, and record the shared-witness relation in both type rows' `key_source`.
- Each form ↔ its `_alloc` row: `same-institution`, on the census's precedent.
- **No `cooccurs_with` to `mudaraba`, `qirad`, `isqa` or the geniza rows**, as ruling 12 did for the geniza rows: a shared author is non-independence, not co-occurrence. Stated in prose in the type rows' `key_source`. The reverse declarations, on rows withheld from the coder, are written at application.

## 7. The census against this batch

From the value tables (`records/VALUE-TABLES-shirka-shutafut-operator-2026-12-04.txt`, 1080 and 841 rows). Values with **no instance** that these rows could plausibly fill: `LR4` = P (mufāwaḍa's liability for the other partner's non-trade debts is the candidate); `LR1` = none; `TS4` = 1; `LR6` = downside-only. With **one instance**: `MG2` founder-fixed, `CF2` = 1, `VF1` documentary and stipulated-trust. Everything else the operator expects is a common value. **The batch is likely to add new signatures rather than new value-instances**, and to add most where it separates *mufāwaḍa* from *ʿinān* inside WP1.

## 8. The bundle — specified, not built

To be run by MS (the script calls `git` read-only; this session runs none):

```sh
cd ~/GitHub/HistorEE_codebooks && python3 scripts/make_blind_bundle.py \
  --out ~/GitHub/_blind-shirka-shutafut-2026-12-04 \
  --codebooks . --vault ../myfoamrepo \
  --withhold-types isqa,isqa_alloc,qirad,qirad_alloc,mudaraba,mudaraba_alloc,geniza_partnership_joint,geniza_partnership_joint_alloc,geniza_partnership_capital_labour,geniza_partnership_capital_labour_alloc \
  --withhold-dates 2026-08-18,2026-10-11,2026-10-12,2026-10-13,2026-10-14,2026-10-27,2026-12-03,2026-12-04 \
  --withhold-sessions SLUGS
```

`SLUGS` (34, ruled by MS on 2026-12-04), by slug only, no title read: european-archives-survey,croatian-archives-survey,geniza-archives-survey,source-editions-survey,comanda-crown-of-aragon-2026-10-07,comanda-adjudications-2026-10-11,commenda-italian-recode-2026-10-12,mudaraba-qirad-2026-10-14,fraterna-compagnia-acquisition,opus55-recode-mutual-pole-scheme,commenda-primary-coding,commenda-pilot-application,commenda-followups-2026-10-13,latin-hanafi-mixing-tests-2026-10-13,geniza-partnership-operator-2026-12-03,geniza-partnership-operator-2-2026-12-03,geniza-partnership-application-2026-12-03,geniza-partnership-2026-12-04-secondary,geniza-partnership-application-2026-12-04,comanda-commenda-retrieval-report-2026-10-09,italian-archives-survey,entity-census-scheme,spanish-archives-survey,stora-kux-literature-check,silk-road-archives-survey,chinese-archives-survey,south-asian-archives-survey,archive-survey-synthesis,isqa-qirad-commenda,ron-harris-tradeoffs,allocation-anchors-blind-coding,referee-round-5,islamic-east-partnership-check,part-2-wp1-editing

- **19 from the standing table whose rows name a withheld form**: the first 14 above and the five geniza slugs.
- **9 from the standing table whose vault notes mention a withheld form**: `comanda-commenda-retrieval-report-2026-10-09` to `archive-survey-synthesis`.
- **6 not in the standing table, withheld by ruling**: `isqa-qirad-commenda` (14 notes), `ron-harris-tradeoffs`, `allocation-anchors-blind-coding`, `referee-round-5`, `islamic-east-partnership-check` (names *shirka*), `part-2-wp1-editing` (names *mufāwaḍa*).
- **Left to the residual review:** 22 lighter non-table slugs (1–3 mentions each) and the unslugged notes (≤9 files). **28 vault slugs with notes on the withheld forms have no standing-table row**; flagged, none invented.

**After the build, by hand, before the bundle ships** (by this chat, given the bundle folder and delete permission):

1. **`records/`**: remove everything but `records/README.md`. The coding chat needs no record; the geniza holdback rule bars the instance files and bundle README; and `records/` holds the mudaraba-qirad rulings, the R6 notes and every geniza file.
2. **Vocabulary definitions** naming a withheld form's value: `VF1` (8), `AP3` (4), `LS3` (2), `AP4` (2), `LR1` (2), `LR4` (2), `LR6` (2), `AP1`, `MG2`, `RB4` (1 each). Redact the instance, keep the rule; each redaction listed in the bundle README by characteristic, not by content.
3. **Doctrine files:** `CHARACTER-CODING.md` (3: the `MG4`-for-ʿisqa sentence; the `LR2`/`LR6` worked case), `CONTRIBUTING.md` (2), `ONBOARDING.md` (3). Same rule.
4. **Visible rows' notes** naming withheld forms: 27 cells in `organizational_forms`, 5 in `loss_mitigation_forms`; 11 type rows; `references/works.csv` (18). A note that names a withheld form is kept; one that states its value is redacted.
5. **The residual-mention list** the script writes to the manifest, read line by line.
6. **Sources**, downloaded with MS's permission through his Chrome on 2026-12-04 and held in the ignored working folder until the bundle exists:
   - `MABSUT-11-sharika-shamela-5423.txt`, 452,013 bytes, sha256 `4c802af6e6b1c17f81d9d747ae4bf75f12a0a52a0876c31654f4a8fafbbbd00f`: 70 printed pages `[11:150]`–`[11:219]`, contiguous, 261 paragraphs. Shāmila states no licence.
   - `HILKHOT-SHELUHIN-torat-emet.txt`, 72,838 bytes, sha256 `427775cb24a0b1bd4a6bcc50ec2442f82a31b873f51f0407f39d9fba07ac315c`: 60 *halakhot* (1:9, 2:9, 3:11, 4:5, 5:11, 9:9, 10:6). Sefaria gives the version's licence as CC-BY-NC.
   - Both NFC. Neither was read by the operator beyond these counts. No second Hebrew e-text (not requested).
7. `PRIORS-TEMPLATE.md`, `README.md`, `proposed-of/`.

**Leaks this bundle cannot remove, to be disclosed in the priors template §1.4:**

- **The `code-a-form` skill** names the geniza pass's terms in Hebrew script (*shirka*, *qirāḍ*, *shutafut*) as "the term by which the documents name the arrangement", the geniza `VF1` value with its formula, and that *mufāwaḍa* and *shutafut* entered the vocabulary without script. **Recommendation: the coding chat does not load `code-a-form`**; the bundle README carries the protocol steps it needs. Alternatively MS accepts a skill edit replacing those examples before the coding opens.
- **The coding chat's own context.** A chat inside the claude.ai Project, or with memory on, receives the project's memory listing (geniza, HistorEE). **Recommendation: run the coding chat outside the Project, in an incognito or memory-off chat**, as `residual-default-retest-coding` was.
- **Type codes in `cooccurs_with`** of visible rows (`commenda` names `qirad;isqa`): names, not values; and `check_vocabularies.py` will report the dangling references inside the bundle. Disclosed in the README.

**Manifests.** Two, both written with `scripts/write_manifest.py`. (1) `records/MANIFEST-shirka-shutafut-sources-2026-12-04.sha256`, written 2026-12-04 over the two source files, both declared `uncommitted` (Shāmila: no licence stated; Torat Emet via Sefaria: CC-BY-NC). (2) `records/MANIFEST-shirka-shutafut-bundle-2026-12-04.sha256`, after the hand review, over the bundle's `README.md`, `PRIORS-TEMPLATE.md` and `sources/`, the sources declared `uncommitted` as in (1). Nothing `withheld`: no holdback in this batch.

## 9. Read-back

Run on the prompt and README drafts, on `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md` and the two loaded skills, against the predictions: `records/READBACK-shirka-shutafut-operator-2026-12-04.md`.

## 10. For MS

**Ruled on 2026-12-04:** scope (§1); C1–C7 (§4); co-occurrence (§6); the six non-table slugs withheld; `code-a-form` barred in the coding chat; the two downloads. **Taken as settled, unless MS objects:** the bundle carries no `records/` beyond its README; the coding chat runs outside the Project, memory off.

**Open:**

1. Commit the brief, predictions, read-back and priors template before the bundle ships (they go in through `import_bundle.py`; names checked against `records/`).
2. Run the bundle command (§8), which calls `git` and so is MS's to run.
3. Grant this chat the bundle folder, with delete permission there, for the hand redactions (§8, items 1–5), the sources and the README's redaction list. Then the manifest, and the prompt goes to a fresh chat.

## 11. Standing-table row, for `logbook/4` (to be filed when the batch is applied)

| slug                                  | session                                                     | what it spent                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|---------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `shirka-shutafut-operator-2026-12-04` | 2026-12-04, operator (also R6, `isqa-mg4-2026-12-04`, open) | Budget drafted before reconnaissance, reconciled at the scope stop: over on two lines (the `MG4` column and the mudaraba/qirad notes, read to decide R6; the geniza `INSTANCES-` dates, read to count post-1180 deeds), and ~60 words of ruling 12 by accident. **Spent:** the census's value tables at 1080/841 rows; 20 full definitions; 12 standing rows; the `MG4` column and four `MG4` cells in full; Gamoran 2008 at 22–24, 36–38, 132–136; the structure and term counts of *Mabsūṭ* 11, 150–219 and of *Hilkhot sheluḥin ve-shutafin* 1–10; vault counts and slugs. **Prejudices:** any blind coding by this chat of `shirka_mufawada`, `shirka_inan`, `shutafut` and their `_alloc` rows, of `isqa`, `qirad`, `mudaraba`, the geniza rows and `waqf_khayri`, and of `MG4` anywhere. **Clean:** the wording of both sources; every vault note. Brief at `records/NOTES-shirka-shutafut-operator-2026-12-04.md`; budget at `records/BUDGET-shirka-shutafut-operator-2026-12-04.md`. |
