# NOTES — geniza-partnership-2026-12-03: operator reading of Ackerman-Lieberman, and proposed reading conventions

Written 2026-12-03 (19:40–20:30 JST) by `ai` (`claude-opus-5-5`) as operator, on MS's instruction to digest the secondary material before the coding. Succeeds `records/NOTES-geniza-partnership-operator-2026-12-03.md` and its addendum without rewriting them. **Part A is withheld from the bundle in its entirety.** Part B carries proposals for MS's ruling. Only the ruled text goes to the coder, as a separate `RULINGS-` file, and only after the read-back against the predictions and against Part A.

## Part A — what Ackerman-Lieberman concluded (prior scholarship; withheld)

**Read:**
- *The Business of Identity* (2014, `TAU5WETW`): contents; preface; ch. 2 printed pp. 49–58, 62–70 and 78–119. PDF = printed + 16.
- *A Partnership Culture* (diss. 2007, `7FGJJUSR`): table of contents (vols. I–II); Note on the Documentary Corpus (first page only, as the text layer truncates it); Introduction pp. 5–10 in part. PDF = printed + 23 in vol. I.
- Two pages read earlier in the text-layer check (PDF 60, 450).

Not read: book ch. 2 printed pp. 59–61, 71–77 and 120–155, chs. 3–4 and the appendix; dissertation chs. 1–4 in full and the vol. II discussions.

**1. The corpus and its selection** (diss. Intro §0.2, partly lost to the text layer):
- The dissertation edits 112 documents. They are unpublished legal documents found by three routes: published editions; a term search of the PGP's transcriptions and headers for *shirka*, *muḍāraba*, *muʿāmala*, *ʿisqa* and *shutafut*; and examination of the major collections.
- The only stated exclusion is a state of repair that prevents analysis. He claims this leaves no selection bias beyond survival.
- **For the brief's §5:** the PGP's partnership documents probably descend from this search, so the selection rule is a **term search**. Partnerships drawn up without any of those five words (for instance in a release or a court record using other vocabulary) are under-represented by construction. The 64 untagged documents (S3) are the place to test it.

**2. His typology** (book pp. 78–79, 94–101; diss. ch. 1 §§1.2–1.4):
- Three categories: agency commission (bailment, no joint ownership); "ordinary" partnership; "investment" partnership.
- **Ordinary partnership** is initiated by *qinyan*: lifting a common purse (*al-wasaṭ*), which turns separate property into joint property. Maimonides requires it; Samuel b. Ḥofni, like the Ḥanafīs, grounds partnership in agency and does not.
- **Investment partnership** is initiated by "handing over" funds, with no common purse. In Jewish law it is constructed as half a loan and half a deposit.
- His dissertation sorts the documents the same way: "partnerships with joint active partners" (§1.4.3) against "with one active partner" (§1.4.4).

**3. Loss in investment partnerships** (book p. 94):
- The Geniza investment partnerships "largely follow the model of the *ʿisqa* rather than the Islamic *commenda*/*qirāḍ*", with the active partner liable for the share of losses reckoned a loan.
- **He names one clear exception: TS 16.23 (his doc. 12a\*).**
- This is the finding the `isqa_alloc` dispute turns on. It is now read at its source rather than through the `key_source`.

**4. *Muʿāmala*** (pp. 96–97). He reads it as a partnership no less formal than the *shirka*, but one for which no *qinyan* took place, often because the partners were apart. Goitein read it as informal; Ackerman-Lieberman argues against that reading.

**5. Work partnerships and apprenticeships** (pp. 97–99). These are few. INA D 55.8 records three corpse-washers. Junior partners usually bring a token share of capital.

**6. "Corporate identity"** (pp. 100–101). TS 10 J 7.6 B allocates a share of profit to "the middle". TS 13 J 8.13 records that "a partnership owes" an individual 52⅔ dinars. He calls the ascription of a debt to the partnership "striking", against the Islamic rejection of the corporate person. **This bears directly on the entity cells (`LP2`, `LP3`, `AP1`, `AP2`) and on prediction 6, which was written and committed before this reading.** It is recorded here so that the scoring can say so.

**7. "Limited" and "unlimited" partnerships mean scope, not liability** (pp. 108–112):
- "Unlimited" means all gains of each partner, "even a found item", go to the partnership (ENA NS 17.35; TS 8 J 27.11).
- "Limited" means restricted to specified goods or a shop. "General" against "specified" is a further split.
- The Geniza "unlimited" partnerships do not meet the Ḥanafī *mufāwaḍa*'s requirement of equality (ENA NS 17.35: 200 dinars against 10). The term *mufāwaḍa* is rare (ULC Or 1080 J 290).
- **Nothing here concerns liability to creditors.** A coder who maps "unlimited partnership" onto `LR1` would be making a category error.

**8. Discretion and multiple partnerships** (pp. 112–116). Maimonides restricts outside dealing; some documents forbid other partnerships (Firkovitch II 1700 13 a I, 13 a III), and others permit them (Bodl Ms Heb a 3.16). Some documents give a senior partner the power to approve transactions. Oaths and invocations of divine oversight are common.

**9. The active partner's wage in investment partnerships** (pp. 118–119). Jewish and Islamic law both give the active partner a wage or a larger profit share. Maimonides requires it, to avoid "the dust of usury".

**10. Releases** (diss. PDF 60). Releases often restate the partnership's terms, and ULC Or 1080 J 73 duplicates the entire agreement. Release formularies carry a litany ("neither a partnership (*shirka*) nor a *commenda* (*muḍāraba*)…", diss. PDF 300).

**11. One document read in full in his discussion** (diss. PDF 450, docs. 63–64, TS 8 J 6.9 v + TS NS J 268, July 1231):
- Four partners in a *commenda*. Losses are split evenly; profits go 13/24 to the three active partners and 11/24 to the investor, the extra twelfth being "wages for their work".

**Bearing on the predictions** (committed before this reading; not revised):
- Prediction 2 (`CF2` shared loss) agrees with his §3. If the coding confirms it, that is one witness with him, not two (§5 of the brief).
- Prediction 6 (entity cells never `1` or `P`) is exposed by his §6.
- Prediction 4 (Jewish form) agrees with his thesis.
- Prediction 7 (third-party liability rarely stated) is untouched: nothing read here concerns creditors.

**For the application, not the coding:**
- His claim that the investment partnership is the *ʿisqa* is the Jewish half of the comparison with `qirad`/`mudaraba`.
- His "corporate identity" passage is the census's sharpest open question for this row.
- His typology by discretion is a third axis beside the census's components. It should be cited, not adopted.

## Part B — proposed reading conventions, for MS's ruling

**The risk these conventions must avoid.** Conventions drawn from Ackerman-Lieberman would import his frame into the coding. The coder would then sort documents as he did, and agreement with him would follow by construction. So the proposals below assign **by the census's own structural tests**. They record his markers (purse, *qinyan*, "handing over", scope) as instance fields, never as assignment criteria. The clerks' series (§4 of the brief) is still to be read for drafting conventions once Weiss 1967 and 1970 are in hand; these proposals do not wait for it.

| No. | Convention                                                                                                                                                                                                                                                                                                                                                              | Recommendation                                                                                       |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| C1  | **What is an instance of the form.** A document is assigned to the row if it records, creates, varies or ends an arrangement in which two or more parties share the profit of a joint commercial or productive enterprise, whatever word it uses. Agency appointments and powers of attorney with no stated share of profit are recorded as instances **not assigned**. | **Adopt.**                                                                                           |
| C2  | **Variant, by structure.** Each assigned instance records `capital_from` (both, one, stated per party), `transacts` (both, one, unstated) and `labour_only` (y/n). The variant label is derived from these fields, not from the document's term.                                                                                                                        | **Adopt.** A split is proposed only on the S4 threshold.                                             |
| C3  | **Initiation, recorded not used.** The act of initiation as stated (common purse / *qinyan* / handing over / none stated) goes in an instance field. It decides nothing.                                                                                                                                                                                                | **Adopt.**                                                                                           |
| C4  | **"Unlimited", "limited", "general", "specified" describe the scope of business,** not liability. Recorded as `scope` at instance level. **Never evidence for `LR1`, `AP3` or any liability cell.**                                                                                                                                                                     | **Adopt.** This is the most likely category error in this corpus.                                    |
| C5  | **Loss and profit from the document's own clause only.** A document silent on loss allocation gives `.NR` for that instance. The rule of Jewish or Islamic law (half-loan half-deposit; loss follows capital) is never used to fill a silence.                                                                                                                          | **Adopt.** It is the deed-level counterpart of the 2026-11-18 rule that norms are not practice.      |
| C6  | **Language ascribing property, profit or debt to the partnership as such** (a share to "the middle", a debt owed by "the partnership") is quoted at instance level, with the original and a rendering. It is coded only under the written definitions of `LP2`, `LP3`, `AP1` and `AP2`, and every such cell is flagged for MS.                                          | **Adopt, as worded here.** The wording names no document, so as not to steer the coder to Part A §6. |
| C7  | **Releases.** A release that restates the partnership's terms is coded on the restated terms, as an instance of the partnership it ends, with the release as locator. A release's general litany of possible claims is formulary and is evidence of nothing about any form.                                                                                             | **Adopt.**                                                                                           |
| C8  | **Formulary references to law.** Phrases such as "whether by Jewish law or gentile law" in releases, and the court's or scribe's formulary generally, are recorded as instance fields (`formulary`, `forum`). They are never evidence of the law governing the partnership's terms.                                                                                     | **Adopt.** It bears on prediction 4, so it must be ruled before coding.                              |
| C9  | **Court records and testimony.** Coded only on what the record states the terms were, with the speaker recorded. A party's claim is not the court's finding.                                                                                                                                                                                                            | **Adopt.** S4 already says this.                                                                     |
| C10 | **Multi-fragment and draft documents.** Where the PGP or the edition joins fragments or pairs a draft with a fair copy, they form one instance, and both locators are given. A scribal draft or note counts as the instance only if no fuller text survives.                                                                                                            | **Adopt.**                                                                                           |
| C11 | **Secondary prose is never evidence.** The PGP description, the editor's discussion and any commentary in an edition are finding aids.                                                                                                                                                                                                                                  | **Adopt.** Already the rule (§1 of the brief); restated for the coder.                               |

**To withhold from the bundle**, in addition to §7 of the brief:
- this file;
- the dissertation and *The Business of Identity* (not in the bundle by construction);
- every PGP `footnotes.csv` field except `content` from rows whose `doc_relation` is exactly `Digital Edition` or `Digital Translation`. The export also carries `Discussion` (6,907 rows) and mixed relations, whose citations name the discussing works;
- the dissertation's *Brief Discussions*, if any of their text sits inside a digital edition's or translation's `content` (for instance as an editor's note). To be checked on the dry run by searching the extract for discursive English inside editions.

## Spend reconciled

- **This chat now holds:** Ackerman-Lieberman's typology, his *ʿisqa* conclusion and its one named exception, the "corporate identity" passage, the scope meaning of "unlimited", and one fully read *commenda* (docs. 63–64).
- **Consequences:**
  - The convention reading on the clerks' series is better done by a fresh operator chat. It would then be reading formularies without having been told what Ackerman-Lieberman found in them. That reverses the economy argued this afternoon, because of what this reading spent.
  - The coder is unaffected.
  - The scoring of predictions 2, 4 and 6 must say that the operator read the prior conclusions after committing them.

## Still to acquire

Weiss 1970 (`NGPZBCTH`) and Weiss 1967 (`DF7TY72E`), the guides to the clerks' series. The dissertation needs a fresh text layer (OCRmyPDF `--redo-ocr`, eng + heb) before its vol. I is read in full.
