# NOTES — geniza-partnership-2026-12-03: operator brief for a blind first coding of partnership as practised in the Geniza legal documents, from the Princeton Geniza Project's digital editions

Written 2026-12-03 by `ai` (`claude-opus-5-5`) as operator. Selection and reconnaissance only: no row proposed, no cell coded, `data.csv` untouched, no `git` run. This chat must not code. The coding goes to a fresh chat inside a blind bundle, which is **not yet built**: it waits on MS's rulings in §1 and on the convention reading in §4. To be committed with the predictions file (`records/PREDICTIONS-geniza-partnership-operator-2026-12-03.md`).

## 0. Why this batch, and how it changed during reconnaissance

The Islamic-Mediterranean strand of the application is now Geniza-centred and documentary, under Lieberman. Its rows in the census are not: `qirad` (Mālikī texts), `mudaraba` (al-Sarakhsī) and `isqa` (BT Bava Metzia 104b, Maimonides) are all normative. **No Geniza deed stands behind any cell, and the census has no partnership in the strict sense (*shirka*, *shutafut*) beside the commenda family.** The `isqa_alloc` `key_source` already records the consequence: a dispute "held open as a coding" between Ackerman-Lieberman 2011 (Geniza investment partnerships share profits and losses: *ʿisqa*-shaped, Jewish law governing) and Udovitch and Goitein (*qirāḍ* in practice), which, it says, only the Geniza documents can settle.

The batch was planned on 2026-12-03 as a norm-against-practice pair: Ḥanafī *shirka* (*mufāwaḍa*, *ʿinān*) from Udovitch 1970 against Geniza practice from Ackerman-Lieberman 2014. **Reconnaissance changed it.**

- **Neither book is held with text.** Udovitch 1970 (`RPV4XSBG`) is a linked-URL stub. Ackerman-Lieberman 2014 (`TAU5WETW`) has no attachment. The `qirad` `key_source` already says "NOT HELD WITH TEXT and wanted" of Udovitch.
- **The deeds themselves are open.** The Princeton Geniza Project (PGP) publishes its metadata, with the full text of its digital editions and translations, as a CC BY-NC 4.0 dataset on GitHub (`princetongenizalab/pgp-metadata`). It holds 87 partnership documents in digital edition, dated 987–1239 (§3).

**So the deed row comes first and the normative rows second.** This is the order of the Castilian pair (Seville deeds on 2026-11-19, Hevia on 2026-12-01). The normative batch (Ḥanafī *shirka* from al-Sarakhsī, *al-Mabsūṭ* 11, *Kitāb al-sharika* [page markers to verify in Chrome, as on 2026-10-14]; Jewish *shutafut* from Maimonides, *Hilkhot sheluḥin ve-shutafin*) is a separate brief, coded blind to this row's values.

## 1. Scope — for MS to rule (recommendation stated on each)

| No. | Decision               | Recommendation                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-----|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S0  | The form               | **A new row in `organizational_forms`: partnership as practised in the Geniza legal documents**, Fustat and the Jewish communities of Egypt and their correspondents, 987–1239 (the dated range of the core corpus). Working code `geniza_partnership`. Tradition "Jewish (Geniza; Fustat), under Jewish and Islamic law". The coder settles the referent from the documents; the code and name are MS's to confirm.                     |
| S1  | Corpus                 | **The 87 core documents**: PGP `type` = Legal document; tagged `partnership`, `commenda`, `qirad`, `investment`, `muslim partners` or `non-jewish partners`; with a digital edition; dated or inferred before 1300 (§3).                                                                                                                                                                                                                 |
| S2  | Holdback               | **Hold back 20 of the 87 by a committed seeded draw** for an independent replication by a second coder later (an error-rate measurement for WP4, `human-independent` or `model-independent` × `random-seeded`). 67 are coded. *Alternative:* code all 87 and forgo the measurement.                                                                                                                                                      |
| S3  | Out of scope, recorded | **The 18 undated tagged documents** (no inferred date; period unknown). **The 37 tagged documents of 1500 and after** (Ottoman and later Cairo; a different period and probably a different row). **The 64 untagged edited legal documents before 1300** whose PGP description names partnership, commenda, *qirāḍ* or *ʿisqa*: **parked as a robustness set** for the selection rule (§5), not coded now.                               |
| S4  | Assignment             | **By structure, not by drafting term** (the census's standing rule, 2026-10-11 and 2026-10-12 (iii)). Every document read is an instance, assigned or not. **One row, with the variant recorded per instance.** A split (e.g. two-sided capital partnership against investor–agent arrangement) is proposed only where each variant has at least three instances and is coherent (ruling 2 of 2026-10-07; MS's threshold of 2026-12-02). |
| S5  | Form-level value       | **The modal state across instances**, with counts in `notes` (ruling 2 of 2026-10-07; tie rule of 2026-11-19). Unlike Hevia, the deeds are pacts, not a statement of law, so "default against pact" does not arise.                                                                                                                                                                                                                      |
| S6  | The comparison rows    | **Withhold `isqa`, `qirad`, `mudaraba` and their `_alloc` rows from the bundle** (`--withhold-types`). The comparison (the `isqa_alloc` dispute above all) is made at application with this row frozen, as with Seville against Castile.                                                                                                                                                                                                 |
| S7  | Loss census            | **Also propose `geniza_partnership_alloc` in `loss_mitigation_forms`** on the commenda family's ten cells (`MC1`, `MB3`, `RB1`–`RB4`, `PR1`, `PY0`, `VF1`, `VF2`), on the comanda precedent (2026-10-07), so that the row is comparable cell for cell with `isqa_alloc` and `qirad_alloc`.                                                                                                                                               |
| S8  | Language of evidence   | **Code from the edition**, in the original (Judaeo-Arabic, Hebrew, Aramaic). The PGP translation is an aid and the translator's reading. Every cell-bearing quotation gives the original with an English rendering; where the coder could not read a passage without the translation, the cell says so.                                                                                                                                  |

**Evidence class** (CONTRIBUTING §3, 2026-11-18). A PGP digital edition read in full is a deed read in full in an edition: **`primary-transactional`**, able to carry any value. The PGP description, tags and inferred date are a **finding aid** (a regest) and are never evidence of roles or of a clause, exactly as the comanda edition's headings were not (2026-11-03). A translation carries nothing the edition does not.

## 2. What this operator session spent

**Budget declared before reconnaissance** (14:50 JST), copied here unchanged:

| Question                                                                                                             | Highest rung planned                                                                             | Why nothing lower                                           |
|----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| Q1 Holdings: Udovitch 1970, Ackerman-Lieberman 2014/2011/2012/2015, Goitein *MS* I — held, with PDFs, text layers?   | 0                                                                                                | —                                                           |
| Q2 Structure: page offsets; ToC; does Ackerman-Lieberman 2014 print contracts in full; which chapters treat *shirka* | 2                                                                                                | evidence class depends on whether deeds are printed in full |
| Q3 Vault exposure on *shirka*, *mufāwaḍa*, *ʿinān*, *shutafut*, Geniza partnership, Udovitch, Ackerman               | 1 (counts) + 3 (slugs)                                                                           | the withholds are decided from slugs                        |
| Q4 Prior spends (standing table, logbook 4)                                                                          | 5 on the table only                                                                              | to cite rather than re-spend                                |
| Q5 Census: zero- and one-instance values; vocabulary                                                                 | 5 on census values (operator only)                                                               | standard brief content                                      |
| Q6 Non-independence: `key_source` of `mudaraba`, `qirad`, `isqa` and the `_alloc` rows                               | 5 on `key_source` only                                                                           | one-author-twice declaration                                |
| Not planned                                                                                                          | bodies of vault notes; abstracts; pages of Udovitch or Ackerman-Lieberman beyond ToC and offsets | —                                                           |

**Reconciled after:**

| Question                              | Rung reached                                 | Note                                                                                                                                                                                                                                                                                                                                                                                                              |
|---------------------------------------|----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Q1                                    | 0                                            | As planned. Result in §0.                                                                                                                                                                                                                                                                                                                                                                                         |
| Q2                                    | 0                                            | Not reached: neither book is held with text, so there was nothing to measure.                                                                                                                                                                                                                                                                                                                                     |
| **Q2′, not budgeted: the PGP corpus** | **1 and 3**                                  | Counts over the PGP export: tags, document types, dates, languages, `has_transcription`/`has_translation`, editors and translators of the digital editions (`footnotes.csv` `source` field), and keyword counts over the PGP's one-line descriptions. **No edition, translation or description was read.** Forced by Q2's result: without a held edition, the question became where the deeds can be read at all. |
| Q3                                    | 1 and 3, **plus one off-topic title (4)**    | Counts and slugs as planned. One shell command printed a filename by mistake: *A blind is a property of the channel, not of the dataset* — methodological, nothing on the topic.                                                                                                                                                                                                                                  |
| Q4                                    | 5 on the table                               | As planned. No prior session spent Geniza deeds; `mudaraba-qirad-2026-10-14` was open and its blind already spent by earlier sessions.                                                                                                                                                                                                                                                                            |
| Q5                                    | 5                                            | As planned (§6).                                                                                                                                                                                                                                                                                                                                                                                                  |
| Q6                                    | **5 on `key_source`, and it carried values** | The `key_source` fields are not value-free: `commenda`'s states its `AP3` and `LR1` recodings, and **`isqa_alloc`'s states the Ackerman-Lieberman/Udovitch dispute in substance**. Also read: the abstract of Ackerman-Lieberman 2011 (`ZJ24ZN53`), returned by the Zotero metadata call unasked. Both are the substance of predictions 2 and 4.                                                                  |

**Spent, by topic.** The Ackerman-Lieberman reading of Geniza investment partnerships (loss sharing; Jewish law governing), at the level of the `isqa_alloc` `key_source` and one abstract. The `commenda` `AP3`/`LR1` history. The census's zero- and one-instance tables. The partner-liability doctrine of 2026-12-01/02 (project docs read at the start of this chat).

**Clean.** Every Geniza edition and translation. The vault's notes on the topic (counts and slugs only). The live values of `isqa`, `qirad`, `mudaraba` (not read in `data.csv`).

**Prejudices:** any blind coding or blind re-scoring of the Geniza row by this chat; any blind coding by this chat of `isqa_alloc` `RB1`–`RB4`/`PR1` or `CF2` on any Jewish or Islamic row. It does not prejudice the coding chat. The standing-table row is in §10.

## 3. The corpus measured

**Princeton Geniza Project datasets**, `princetongenizalab/pgp-metadata`, commit `82678cbcd287b94ba0c15e5d237fc52c90c7d0d9` (2026-12-03), CC BY-NC 4.0; Zenodo DOI 10.5281/zenodo.15839055 for the v1.0.0 release. 36,585 documents. `documents.csv` (metadata, tags, dates, IIIF URLs) and `footnotes.csv` (scholarship links, **with the full text of digital editions and translations** in `content`, and the editor in `source`).

**Selection, step by step:**

| Step                                                                                                                | Count              |
|---------------------------------------------------------------------------------------------------------------------|--------------------|
| Legal documents tagged `partnership`, `commenda`, `qirad`, `investment`, `muslim partners` or `non-jewish partners` | 176                |
| of which with a digital edition                                                                                     | 147                |
| of which dated or inferred before 1300 (**core**)                                                                   | **87** (987–1239)  |
| core documents with a digital translation                                                                           | 68                 |
| core documents with an Ackerman-Lieberman edition (his 2007 Princeton dissertation, *A Partnership Culture*)        | 65                 |
| core documents edited by others only (Goitein's unpublished editions, Weiss, Dudley, Cohen, Khan, *India Book*)     | 22                 |
| Weiss editions of documents by the court clerk Hillel b. Eli (Fustat, late 11th c. [dates to verify])               | 7                  |
| Weiss editions of documents by the court clerk Ḥalfon b. Manasse (Fustat, early 12th c. [dates to verify])          | 5                  |
| tagged, edited, undated                                                                                             | 18                 |
| tagged, edited, 1500 and after                                                                                      | 37                 |
| untagged edited legal documents before 1300 whose description names the forms                                       | 64 (18 translated) |

**Languages of the tagged legal documents** (PGP `languages_primary`): Judaeo-Arabic 100, Hebrew 53, mixed with Aramaic 9, other or unstated 14.

**No text layer to measure.** The PGP editions are keyed by scholars, not OCR, so the 2026-11-03 text-layer rule does not apply. The editions carry their editors' sigla for damage and conjecture, and an edition "may reflect changes since original publication" (PGP README). **What stands in for the image check:** the coder records, per instance, the edition used and any siglum on a passage that carries a cell. Where a document has two editions, the coder checks the cell-bearing passage in both. The fragment images are on the PGP's IIIF URLs, for a reader of the hands; they are not a routine check.

**Licence.** The PGP data are CC BY-NC 4.0 and the census is CC BY 4.0. **The extract of editions and translations stays in the bundle and in gitignored `proposed-of/`, never in `records/`.** `records/` cites PGPIDs and shelfmarks and quotes the short passages that carry a cell, with attribution to the editor and the PGP. To confirm with MS.

## 4. Reading conventions — to settle before the bundle is built

**The house rule:** settle assignment conventions on one scribe's full series before any row exists (2026-11-03). The Geniza analogue of a notary's series is a court clerk's.

**Proposed next step:** the operator (a follow-up chat, or this one on MS's word) reads **the 12 Weiss-edited documents of Hillel b. Eli and Ḥalfon b. Manasse** in full, and puts the following to MS as rulings, each with a recommendation:

1. **Assignment.** How a two-sided capital partnership is told from an investor–agent arrangement when the document is a summary record (*ḥiṣṣa*, accounts, a court's minute) rather than the founding contract.
2. **Names are not structure.** Arabic contract names (*qirāḍ*, *shirka*, *mufāwaḍa*, *ʿinān*) and Hebrew ones (*ʿisqa*, *shutafut*) in a Jewish deed: recorded per instance, never decisive for assignment.
3. **Releases, dissolutions and settlements.** Instances of the form that answer only what they state (`TS2`, the division of profit and loss at the end, `LR` cells), not founding contracts with missing clauses. **An absence in a release is never a coded absence for the form.**
4. **Court records narrating a partnership** (testimony, suits): instances, coded only on what the record states the partnership's terms were, with the speaker recorded, since a party's claim is not the court's finding.
5. **The PGP description and tags are finding aids** and are never evidence of roles. The coder reads the edition before the description.

**This spends the blind for whoever reads them, so the reader must not be the coder.** It also tells the coder something about the evidence (how clerks wrote). The spend is recorded per topic: "clause drafting: spent; cell values: clean".

## 5. Non-independence, declared before the rows

- **One editor, two witnesses that are one.** 65 of the 87 core documents carry Ackerman-Lieberman's edition, and his 2011 article and 2014 book read the same documents. **Agreement between the coded row and his conclusions is not independent evidence of anything.** Where it is weakest, it is circular: he chose which documents counted as partnerships.
- **The selection rule is the PGP tag, and it is probably largely his.** 65 of the 87 tagged core documents carry his edition; whether the `partnership` tag was applied when his dissertation's corpus entered the PGP is inferred from that overlap, not verified. If it was, the row describes the partnerships his reading recognised. **Two checks are declared now:** (a) the instance file records each document's editor, so the 22 non-Ackerman-Lieberman documents can be compared with the 65 at application (prediction 11); (b) the 64 untagged documents (S3) are the robustness set for the tag.
- **The Geniza is a selection of its own.** Survival in a synagogue depository, not a notary's register. That rule is stated in the type row.
- **Against the normative rows.** Jewish deeds drawn by Jewish court clerks under Jewish law share their legal background with `isqa` (Maimonides, BT Bava Metzia). Agreement with `isqa` is parallelism under one law, not convergence. Agreement with `qirad` or `mudaraba` is the contested question (§0), and is evidence only if the deed invokes the Islamic form or follows its rule against the Jewish one.
- **Against the Latin rows** (`commenda`, `societas_maris`, `compagnia`). Independent in drafting; the transmission question is the project's, not this batch's.

## 6. The census against this batch

**`organizational_forms`:** 48 type rows, 38 coded; 33 characteristics. Zero-instance values: `AP4=P`, `AP4=0`, `TS4=1`, `LR1=none`, `LR2=attenuated`, `LR3=P`, `LR4=P`, `LR5=synchronising`, `LR5=na`, `LR6=downside-only`, `MG3=P`. One-instance: `AP1=P`, `MG2=founder-fixed`, `FP1=pious-charitable`, `FP1=mutual-provision`, `CF2=1`. **Reachable from deeds, on structure:** `LR3=P` (partial profit-and-loss sharing), `CF2=1` from one to more instances, and `LR4=P` if any partnership pools separate ventures.

**Cells that are not a blind test:** `FP1` (`commercial-profit`, near-certain); `CF3` (`bilateral`, near-certain for most deeds).

**What the batch is for:** `CF2`, `LR3`, `CI1`, `TS2` at deed level against the normative rows, and `MG4`, which for a deed drawn before a Jewish court is a definitional question (`religious` against `private-contract`) that the census has not yet faced on documentary evidence.

## 7. The bundle — specified, not built

**Sources** (made from the PGP export at the pinned commit by a script in `proposed-of/`, after the rulings):
- `sources/geniza-core-<n>.csv`: one row per coded document — PGPID, shelfmark, PGP URL, IIIF URL, date as given and as inferred, languages, editor(s), and **the full digital edition(s) and translation(s)**. Descriptions and tags dropped.
- `sources/editions/<pgpid>.md`: the same, one file per document, for reading.
- `sources/HOLDBACK.sha256`: the hash of the held-back list only, so that the 20 can be proved untouched.

**Withheld:**
- **Types:** `isqa`, `qirad`, `mudaraba` (`organizational_forms`); `isqa_alloc`, `qirad_alloc`, `mudaraba_alloc` (`loss_mitigation_forms`).
- **Sessions** (vault slugs carrying notes on *qirāḍ*, *ʿisqa*, *muḍāraba* or the Geniza): `isqa-qirad-commenda` (14 notes on *qirāḍ*, 14 on *ʿisqa*), `allocation-anchors-blind-coding`, `mudaraba-qirad-2026-10-14`, `latin-hanafi-mixing-tests-2026-10-13`, `comanda-commenda-retrieval-report-2026-10-09`, `islamic-east-partnership-check`, `geniza-archives-survey`, `ron-harris-tradeoffs`, `referee-round-5`, `part-2-wp1-editing`, `source-editions-survey`. To check on the dry run that nothing the coder needs goes with them.
- **Dates (logbook sections):** `2026-08-18`, `2026-10-13`, `2026-10-14`, and any further date the dry run's residual check shows stating an `isqa`, `qirad` or `mudaraba` value.
- **By hand, after the script:** `records/*mudaraba-qirad*`, `records/RULINGS-latin-hanafi-mixing-tests-2026-10-13.md`, the allocation-anchors records, and this batch's own operator files.
- **Residual check** outside `sources/`: *Ackerman*, *Udovitch*, *Goitein*, *Geniza*, `isqa`, `qirad`, `mudaraba`, *ʿisqa*, *qirāḍ*. Vault notes without a `source-session` slug (8 on *qirāḍ*, 7 on *ʿisqa*) are not reached by `--withhold-sessions` and must be checked there.

**Command:** a build script on the castilla model (`proposed-of/build-bundle-geniza-partnership-<date>.sh`), written after the rulings and run on MS's Mac.

## 8. Read-back (so far)

- **`CHARACTER-CODING.md`** says that a characteristic "returned `coupled` for the *muḍāraba*, the *commenda* and the *ʿisqa* alike" (line 23). That is `LR2` of two withheld rows. **A disclosed, unremovable leak**, since the bundle ships the doctrine files. It bears on the comparison rows, not on this row's values.
- **`ONBOARDING.md`** names the Geniza as the documentary corpus of the Islamic strand (lines 318, 370). No values.
- **`code-a-form` has not been read back yet**, nor has the prompt, which is not written. Both before the build.

## 9. For MS

1. **Rule S0–S8** (§1).
2. **Say who does the convention reading** (§4): a fresh operator chat, or this one. **Not the coding chat.**
3. **Confirm the licence handling** (§3): extract in the bundle and `proposed-of/` only.
4. **Commit this brief and the predictions file** before the coding chat opens any source.
5. **Not needed for coding, needed at application:** Ackerman-Lieberman 2014 and Udovitch 1970 with text. Both are wanted for the comparison and the credit to prior scholarship.
6. **Tell Lieberman.** The 65 editions are his dissertation's. Showing him the protocol before the coding gives the batch a reader who knows the documents, and gives the application a joint product. Your call whether that is before or after the coding.

## 10. Standing-table row, for `logbook/4` (to be filed when the batch is applied)

`geniza-partnership-operator-2026-12-03` · 2026-12-03 · spent: the `isqa_alloc` `key_source` (Ackerman-Lieberman 2011 against Udovitch/Goitein, in substance); the abstract of Ackerman-Lieberman 2011; the `key_source` of `commenda`, `qirad`, `mudaraba`, `isqa`; the census's zero- and one-instance tables; PGP metadata counts (tags, dates, editors, description keywords; no edition, translation or description read); the partner-liability doctrine of 2026-12-01/02 · prejudices: blind coding or re-scoring of the Geniza row by this chat; blind coding by this chat of `CF2` or of the `RB` cells on any Jewish or Islamic row · clean: every Geniza edition and translation; vault notes on the topic (counts and slugs only); live values of `isqa`, `qirad`, `mudaraba`.
