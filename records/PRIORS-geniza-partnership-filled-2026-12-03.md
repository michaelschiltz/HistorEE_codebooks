# Priors — geniza-partnership-2026-12-03 (first coding of `geniza_partnership` and `geniza_partnership_alloc`)

Filled as a copy of `PRIORS-TEMPLATE.md` before anything in `sources/` was opened.

- Filled by (model identifier and effort): `claude-opus-5-5`. Effort asked by the maintainer: `high`. The coding chat cannot set or verify its own effort setting, so `high` is recorded as asked, not as verified.
- Finished at (UTC): 2026-12-03T11:58Z (approximately; `date -u` read 11:56:24Z while writing)
- Files read before writing this: `README.md`; `PRIORS-TEMPLATE.md`; `HistorEE_codebooks/CLAUDE.md`; `HistorEE_codebooks/CONTRIBUTING.md` (all); `HistorEE_codebooks/CHARACTER-CODING.md` (all, lines 23 and 40 included); `HistorEE_codebooks/EDITING-CSV.md`; `HistorEE_codebooks/records/RULINGS-geniza-partnership-2026-12-03.md`; `HistorEE_codebooks/records/RULINGS-geniza-partnership-amendments-2026-12-03.md`; `HistorEE_codebooks/vocabularies/organizational_form_characteristic.csv` (all 33 definitions in full); `HistorEE_codebooks/vocabularies/loss_mitigation_characteristic.csv` (all 26 definitions in full); every committed view in `HistorEE_codebooks/views/` (the nine `organizational_forms--*.md` and `loss_mitigation_forms--risk-pooling.md`); the header lines only of `datasets/organizational_forms/data.csv`, `datasets/loss_mitigation_forms/data.csv`, `vocabularies/organizational_form_type.csv` and `vocabularies/loss_mitigation_type.csv`. Nothing in `myfoamrepo/` was opened beyond a top-level `ls`. No logbook, no other record, no `references/works.csv`, no `ONBOARDING.md` was opened.
- Skills loaded: none. (`run-a-coding-batch` not loaded, as instructed; `code-a-form` not yet loaded.)

Listings and searches run, declared: (i) `ls -la` of the bundle root, which shows `sources/` as a directory and nothing inside it; (ii) a `find` over the bundle that pruned `sources/`, `myfoamrepo/` and `.git`, i.e. a file-name listing of `HistorEE_codebooks/`; (iii) `ls` of `HistorEE_codebooks/`, `vocabularies/`, `views/`, `scripts/`, and of the top level of `myfoamrepo/`; (iv) a case-insensitive `grep -ril` over `HistorEE_codebooks/` and `myfoamrepo/` for the strings geniza, isqa, iska, qirad, mudaraba, muḍāraba, goitein, udovitch, ackerman-lieberman, shirka, mufawada, fustat, judaeo, gaon, maimonides, "ben ezra", printing file counts, and for geniza, goitein, ackerman-lieberman, fustat, judaeo, gaon and maimonides the matching file names. No matching line was printed. **No listing of `sources/` or of any directory inside it has been made.**

## 1. Exposure, disclosed before any source is opened

### 1.1 Context at start

The chat is not inside a claude.ai Project. At start the context held: the maintainer's prompt; an automatically injected memory snapshot (profile, stated preferences and a list of memory-file names with one-line descriptions). None of it concerns the Cairo Geniza, partnership in Jewish or Islamic law, or this pass; the nearest items are the descriptions "HistorEE — applying ergodicity economics to historiographical debates" and "entity-shielding applied to Japanese and Eurasian financial history". No memory file was opened. Also in context: the list of available skills, where the `code-a-form` description names "tontine, kō/mujin, confraternity fund, waqf, commenda" as example forms. No past-chat search, connector, web search, Zotero, Undermind, Elicit or Drive call was made. The only folder access requested was to this bundle.

### 1.2 Training

What I recall, with the confidence I place on it. None of it was looked up.

**The Cairo Geniza and its legal documents.**

- The cache is the genizah of the Ben Ezra synagogue in Fustat (Old Cairo), with material mostly of the 10th–13th centuries and a long tail later. High.
- Legal documents of the Rabbanite community were drawn up by court clerks of the Jewish court (bet din) of Fustat. They are in Hebrew script, mostly in Judaeo-Arabic, with Hebrew and Aramaic formulary. They include deeds (sheṭarot), court records (maʿaseh bet din), depositions and testimonies, releases/quittances, powers of attorney (harshaʾa), and accounts. High.
- Formulary features I expect: dating by the Era of Documents (Seleucid) and often also the Creation era, an act of acquisition (qinyan, "we acquired from him") validating the declaration, a clause of "every kind of right" / reinforcement, a clause that the deed is not like a mere asmakhta or formulary, invalidation of any secret protest (mesirat modaʿa), and a guarantee clause (aḥrayut) charging the obligor's property. High on the existence of such clauses in Jewish deeds generally; medium that each appears in these documents.
- Some Arabic-script documents of Islamic courts survive among Geniza material, and Jews also used qāḍī courts. Medium.
- Many documents are fragmentary and many are drafts, notes or court-notebook entries. High.

**Partnership and commercial agency in medieval Jewish law.**

- Talmudic and Gaonic law know partnership (shutafut / shuttafut). Partners pool capital, and the default division of profit and loss follows the capital, with stipulation allowed. Medium.
- The ʿisqa (Bava Meṣiʿa 104b): an investment handed to a working party. In Talmudic law half is a loan (at the worker's risk) and half a deposit (at the investor's risk). To avoid interest (ribbit), the worker must be paid for his labour or take a larger share of profit than of loss. Medium-high.
- Gaonic and later practice adapted Islamic forms, partly through custom (minhag ha-soḥarim, "the custom of the merchants"). Medium.
- Oaths: a partner or bailee could be required to swear as to his dealings (the partner's oath, shevuʿat ha-shutafin; the bailee's oath). Medium.

**Partnership and commercial agency in medieval Islamic law.**

- Shirka (partnership, sharikat al-ʿaqd): ʿinān (limited mutual agency, capital from each, profit by agreement or capital share, loss by capital) and mufāwaḍa (unlimited, equal capital, mutual agency and suretyship; Ḥanafī and Mālikī acceptance, Shāfiʿī rejection). High on the categories; medium on the school details.
- Qirāḍ / muḍāraba (commenda): the investor supplies capital, the agent labour. Profit is divided by agreed share. Loss of capital falls on the investor, and the agent loses his labour, absent his fault or breach of conditions. The agent is an amīn (trustee) whose word on loss is accepted on oath. High.
- Sharikat al-abdān / aʿmāl (labour or craft partnership) and sharikat al-wujūh (credit partnership). Medium.
- Partnership in Islamic law is not a legal person. It is dissolved by death or by either partner's withdrawal (a revocable mutual agency). Medium-high.

**Modern scholarship on partnership in the Geniza documents.**

- S. D. Goitein, *A Mediterranean Society* vol. 1 (1967), chapter on the organization of commerce. Business cooperation took three forms: informal cooperation/friendship (ṣuḥba, mutual services), formal partnership (shirka) and commenda (qirāḍ / muqāraḍa). Partnerships were usually small, short-term and often between relatives, with the profit division following capital or agreement. Jews in the Geniza largely followed Islamic commercial forms, and Jewish law was adapted through custom. High on the tripartite scheme; medium on the rest.
- A. L. Udovitch, *Partnership and Profit in Medieval Islam* (1970). Ḥanafī law (Sarakhsī's *Mabsūṭ*) for ʿinān, mufāwaḍa and qirāḍ. Islamic law already supplied a commenda before the Italian one, and the Islamic form is the likely ancestor of the commenda; Udovitch argued that. He used Geniza evidence for practice. High.
- Phillip Ackerman-Lieberman, *The Business of Identity* (2014). Against Goitein, he argued that Geniza Jews structured partnerships in Jewish legal forms (shutafut, ʿisqa), drafted in Jewish courts, and that the choice of legal form was a choice of identity. He distinguished formal partnerships in the court documents from the informal cooperation in the letters. Medium-high on the thesis; low on the details.
- Gideon Libson, on custom in Gaonic and Islamic law: Jewish law absorbed Islamic commercial practice through custom (minhag) in Gaonic times, including in partnership and commenda. Medium.
- Avner Greif, on the Maghribi traders: agency relations sustained by a multilateral reputation mechanism rather than courts. Jessica Goldberg, *Trade and Institutions in the Medieval Mediterranean* (2012), recast the Maghribi merchants' business associations on the letters. Edwards and Ogilvie criticised Greif, arguing that the letters show formal legal enforcement. High on the debate; low that it bears on these legal documents.
- Moshe Gil, editions and studies (e.g. *Documents of the Jewish Pious Foundations*, and work on Jewish merchants). Medium that he edited relevant documents; no recalled conclusion about partnership.
- Others whose names I associate with editing Geniza legal documents or with the PGP: Mordechai A. Friedman (marriage contracts), Menahem Ben-Sasson, Marina Rustow, Oded Zinger, Amir Ashur, Eve Krakowski, Alan Elbaum. Medium on names; no recalled conclusion about partnership, except as stated above.

### 1.3 The bundle

What the bundle tells me before the sources, by file:

- **`README.md` and the two RULINGS files** fix the form (S0), the corpus (S1: PGP legal documents tagged partnership, commenda, qirad, investment, "muslim partners" or "non-jewish partners", with a digital edition, before 1300; 87, 20 held back, 67 here), the ten alloc cells (S7) and the instance fields.
- The amendments' examples imply these about the documents' content. They are inferences of mine, not statements of value:
  - some documents name funds held for a non-party (A2: "holder of funds for another", `non-party`);
  - some court records give both parties' statements with no finding (A6);
  - some provide for profit "after the capital is restored" (A9);
  - some refer to custom or to the practice of other persons (A12);
  - some use scope words such as "unlimited", "limited", "general", "specified" (C4);
  - some contain language ascribing property, profit or debt to the partnership as such, including "for the account of" or "this deed" (C6, A11);
  - some refer to "Jewish law or gentile law" (C8);
  - some are certified copies made by a court, and some are several acts on one sheet (A7);
  - some contain struck-through words in the edition (A7).
- **S7** places the alloc row in the frame of "the commenda family's `_alloc` rows". That is a framing expectation built into the scope: the operator treats this form as related to the commenda family.
- **`CLAUDE.md` and `CONTRIBUTING.md` §3–4**: `.NR` versus `0`; `P` as structural; the class rules (a deed read in full is primary-transactional and may carry a coded absence, subject to the image check); the tie token `.TI` exists in doctrine; quote the original script as printed.
- **The views (35 organizational forms; 30 pooling forms in loss_mitigation).** Every form with a labour partner carries `LR3=1`. The commenda family (commenda, societas_maris, comanda, comanda_ad_societatem, ortoq_equity) mostly carry `LP1–LP3=0` or `.NR`, `AP1=0` or `.NR`, `CI2=1` or `.NR`, `LR4=0`, `TS2=single-venture`, `CF2=0`, and `LR6` upside-only (commenda, comanda, ortoq_equity) or symmetric (societas_maris, comanda_ad_societatem). The views do not show any `_alloc` row, because the loss-mitigation view filters `MC1=pooling`. Neither view lists `qirad` or `isqa`, which suggests to me (an inference, not something read) that they are among the six withheld type codes, with `qirad_alloc` and `isqa_alloc` probably also among them.

### 1.4 Leaks the operator knows of

- **`CHARACTER-CODING.md` line 23** states that `LR2` returned `coupled` for the *muḍāraba*, the *commenda* and the *ʿisqa*. **Line 40** states that `MG4=religious` was coded for the *ʿisqa* "for consistency with `waqf_khayri`", and calls that the prohibited move. Read; disclosed.
- **Leaks in the vocabularies' definitions, all read in full while reading the definitions as instructed:**
  - `AP1`: "isqa 0 -> .NR".
  - `AP3`: commenda, qirad, isqa and ortoq_equity reasoned about the principal's capital. "The isqa's investor holds half the advance as a debt", so the isqa row keeps its AP3 value.
  - `AP4`: "isqa 0 -> .NA".
  - `LR1`: the same isqa sentence as AP3.
  - `LR4`: isqa and qirad are both listed among the 17 forms at `0`.
  - `LR6`: "a qirad agent holding a call and an isqa manager holding a debt", i.e. qirad upside-only and the isqa manager as debtor.
  - `MG2`: "isqa and compagnia already take single-principal for a managing party".
  - `VF1`: qirad_alloc and isqa_alloc are both `claimant-oath`, qirad_alloc on al-Sarakhsī, *al-Mabsūṭ* 22, medium; isqa_alloc on Mishnah Bava Meṣiʿa 7:8, the paid bailee's oath, low. The four commenda-family alloc rows "now agree on claimant-oath".
  - `LS3`: "LS3 is NOT coded for commenda_alloc, qirad_alloc, isqa_alloc or societas_maris".
- **None of this is evidence for this form, and I will not use it.** It is a description of other rows. It does shape my expectations. I record below (§4) where a prior coincides with a leaked value, so the coincidence can be discounted.
- **Other rows' notes, logbooks, records, vault: not read.** The `grep` in the header shows the files that mention Geniza, Goitein or Ackerman-Lieberman, which I did **not** open:
  - logbook 2, 4 and 5;
  - `RULINGS-commenda-followups-2026-10-13.md`;
  - `references/works.csv`;
  - `ONBOARDING.md`;
  - `TYPE-CENSUS-commenda-primary-2026-09-28.csv` (gaon);
  - about 20 vault notes and MOCs, among them "Diversification runs across bottoms not across partners", "Sweep 2026-11-24 - medieval and early modern statements of diversification", "Doctrine as survival technology literature" and "MOC - Source editions".

  Their file names alone say that the maintainer's notes discuss Goitein and Ackerman-Lieberman in connection with diversification and source editions. I do not know what they say.
- **Do the rulings carry an expectation?** I read most of them as neutral on values. Three framings do carry some expectation, though not of a specific value:
  - S7 ties the alloc row to the commenda family, which presumes `MC1=allocation` and invites the commenda-family values.
  - C6 and A11 create a flag specifically for entity-like language. That signals that the operators saw such language in documents of this corpus, which raises my estimate that some instance will quote property or debt ascribed to "the partnership".
  - C4 signals that scope words like "unlimited" appear, i.e. probably mufāwaḍa-style vocabulary or its Hebrew/Aramaic equivalent.

  None of the three states a value.
- **The source files name editors, translators and source works.** Not yet seen. I expect names such as Goitein, Gil, Ackerman-Lieberman, Friedman and Ashur, and I will treat their translations as readings (C11).

### 1.5 Leaks you found

- The memory snapshot in context names the maintainer's research programme ("risk-sharing contracts, entity-shielding structures"). That says nothing about these documents.
- `HistorEE_codebooks/records/` file names show prior passes on the commenda family (Genoese, Venetian, Catalan comanda, Castilian compañía, Seville). The S7 frame is inherited from them.
- The vault file names in §1.4 indicate the maintainer holds a view on "diversification runs across bottoms not across partners", which may bear on `LR4`. Not opened.
- Nothing else found.

## 2. The corpus as a whole, before you read it

**Kinds.** Of 67 legal documents tagged partnership/commenda/qirad/investment/Muslim or non-Jewish partners, I expect roughly:

| Kind | Share |
|---|---|
| founding contracts (partnership deeds, ʿisqa/qirāḍ deeds, including workshop or shop partnerships) | 25–35% |
| releases and quittances ending a partnership, often restating capital and the division | 15–25% |
| court records: testimony, depositions, claims between partners or with heirs, settlements | 20–30% |
| accounts | under 10% |
| drafts, notes | 5–10% |
| other: powers of attorney to collect a partner's share, wills, deeds of sale or gift that mention a partnership share, deathbed declarations | 10–15% |

Several will be two or more acts on one sheet.

**Languages and formulary.**
- Judaeo-Arabic with Hebrew and Aramaic formulary in most (≥80%).
- A few wholly Hebrew or Aramaic.
- A handful in Arabic script: Islamic-court documents or documents with Muslim partners, tagged "muslim partners" or "non-jewish partners".
- Dated by the Era of Documents in Fustat, mostly 11th–12th centuries, with some 13th. A minority will be undated or have the date in a lacuna.

**Assignment under C1, A9 and A10.** I expect about 35–45 of the 67 to be assigned. The rest are powers of attorney, documents that only presuppose a partnership without stating its profit division (A10), damaged fragments with no surviving provision, and documents where a profit entitlement is held by a non-participant. My central guess is **40 assigned (60%)**, with a wide interval (30–50).

**Variants.** Most will be two-party (`P2`). I expect a mix:
- both contributing capital and one or both transacting (ʿinān-like or shutafut);
- one contributing capital and the other transacting (qirāḍ- or ʿisqa-like);
- a smaller number of three-or-more-party arrangements;
- some workshop partnerships where one supplies equipment or a shop and another labour.

## 3. How you will turn documents into cells

**Assignment (C1, A9, A10).** I assign on structure: two or more parties sharing the profit of a joint commercial or productive enterprise, as the surviving text states it. The document's word for the arrangement (shirka, ʿisqa, qirāḍ, shutafut, "commenda") is recorded in `notes` and decides nothing. A document whose surviving text provides for a division of profit is assigned even with the shares lost (A9). A document that only presupposes an arrangement, or names an entitlement held by a non-participant, is not assigned, with the reference quoted (A10). Powers of attorney with no stated profit share are not assigned.

**Court records (C9, A6).** I code only what the record states the terms were, with the speaker. A one-sided claim gives no state. Where both parties' statements are given and no finding, points of agreement count as stated and points of disagreement give `disputed` in the structure field and no state, with both versions quoted. A court's own finding or a settlement the parties accept counts as stated terms.

**Releases (C7).** A release that restates terms is coded on the restated terms. Its catalogue of possible claims is formulary and evidence of nothing.

**Formulary and forum (C8).** The qinyan, the aḥrayut guarantee clause, references to "Jewish or gentile law", and the court before which a document was drawn go to `formulary` and `forum`. They are never evidence of the law governing the terms, and so never evidence for `MG4=religious`. I will flag to the maintainer whether an aḥrayut charge on all the obligor's property is formulary (C8) or security (`RB3`). My present reading: it is a clause of the document, and so may carry `RB3` where it secures the partnership obligation, but it is also formulary. I will not decide this silently.

**Loss and silences (C5, A12).** Loss division only from the document's own clause. Silence is `.NR` at instance level, never filled from halakha or fiqh. A clause by reference to custom is quoted and gives no state.

**Editions (A8).** For each passage that carries a cell, I compare every edition. Where they diverge on a word, figure or sigil, I check the page image in `sources/images/`, or fetch it from the document's own IIIF URL where it is absent. If the image settles the reading, the instance counts. If not, it is excluded from the modal count, and the cell gives counts with and without it. Translations are checked against the edition at every cell-carrying passage, and divergences are logged.

**Form-level derivation (S5).** For each characteristic: the modal state over the instances that state it, with the full distribution in `notes`. A characteristic no instance answers is `.NR`. A minority state is never turned into `P`; `P` only where an instance's arrangement is itself half-present. On a tie: first test a split (S4: ≥3 instances per variant, coherent); failing that, `P` where the characteristic allows it (S5), otherwise reported to MS. I note that S5 (tie → `P`) conflicts with CONTRIBUTING §4 (tie → `.TI`, never `P`), and that `P` for a tie conflicts with CLAUDE.md "P is a structural state, not a hedge". I will raise that before applying S5's `P` to any tie, and propose `.TI` with a note.

**Locators.** `AP3`, `LR1`, `CF2` and `RB4` read at the labour-party where CF1 is 1 or P, and at members otherwise. Since instances will mix variants, a form-level locator may differ across instances. I will report that as a well-formedness problem rather than paper over it.

**Entity language (C6, A11).** I will quote every designation of the arrangement or its fund, and every phrase marking property as a party's own. `LP2`, `LP3`, `AP1` and `AP2` are coded only under their written definitions, and all four, plus any other cell resting on such language, are flagged for MS.

## 4. Per-cell expectations

`geniza_partnership` (organizational_forms). Where a prior coincides with a value leaked for qirad or isqa (§1.4), it is marked **[leak-coincident]**.

| Cell | Expected value | Confidence | What would change it |
|---|---|---|---|
| LP1 | `.NR` | medium | Explicit treatment of the partnership as a party distinct from the partners → 0/P. 0 if a document shows the partners and not the partnership as bound, and a definition-level reading supports that. |
| LP2 | `.NR`; `P` possible | low | Property described as "the partnership's" (māl al-shirka, "property of the partnership") as distinct from the partners' → P, flagged (C6). |
| LP3 | `.NR` | medium | Suit brought by or against "the partnership" → P. |
| AP1 | `.NR` | high | A clause ranking partnership creditors before a partner's personal creditors. |
| AP2 | `.NR` | medium | A clause barring a partner or his creditors from forcing division during the term → P or 1. |
| AP3 | `.NR` | medium | A clause on third-party creditors' reach to the working partner's estate. |
| AP4 | `.NA` | high | Nothing; no founder endowment. |
| TS1 | `.NR`; 0 possible | low | Documents dissolving on a partner's death, or continuing with heirs. |
| TS2 | `fixed-term` | low-medium | Terms of one or two years → fixed-term. Single-voyage or single-consignment documents modal → single-venture. |
| TS3 | `.NR`; 0 possible | low | A clause that neither may withdraw before the term → 0; a clause allowing exit at will → 1. |
| TS4 | `.NR` | high | — |
| CI1 | `common` | medium | Explicit separate accounts → several-accounts. One-sided capital modal → none. |
| CI2 | `.NR`; P possible | low | Clauses barring withdrawal of capital before term. |
| CI3 | `.NR` | medium | A clause barring a partner from bringing in another, or assigning his share → 0; a sale of a share → P/1. |
| CI4 | `.NR` | high | — |
| CI5 | no expectation | — | Clauses permitting or forbidding mixing with the working party's own goods. |
| LR1 | `.NR` | medium | Third-party liability clauses. |
| LR2 | `coupled` | medium | **[leak-coincident]** A fixed return to a decision-maker → attenuated. |
| LR3 | `1` | high | Fixed-return clauses modal → 0/P. |
| LR4 | `0` | medium | **[leak-coincident]** A clause pooling profits or losses of separate ventures → 1. |
| LR5 | `.NA` (follows LR4=0) | medium | LR4 ≠ 0. |
| LR6 | `symmetric`; if one-sided capital is modal, `upside-only` | low | **[leak-coincident for upside-only]** The modal variant decides this. An ʿisqa half-loan stated in terms makes the working party a partial debtor, and the coding would need a note. |
| MG1 | `contract` | high | — |
| MG2 | `collective`; single-principal possible | low | **[leak-coincident for single-principal]** Who manages, per document. |
| MG3 | `.NA` (MG1 not membership) | high | — |
| MG4 | `private-contract` | medium | C8 bars formulary and forum as evidence. Only a document stating that the arrangement's authority comes from religious law in its terms (not by formulary) would move it, and C8 likely blocks even that. **[the isqa MG4=religious leak points the other way, and I record that my prior is set against it partly because CHARACTER-CODING line 40 calls it the prohibited move]** |
| FP1 | `commercial-profit` | high | — |
| FP2 | `.NR` | medium | A shop or franchise held exclusively → P. |
| FP3 | `.NR` | low | Interfaith partnerships where a document states that a partner acts in a capacity the other cannot (e.g. trading on the Sabbath, access to a market). |
| FP4 | `.NR` | medium | Registration with a political authority stated in the document. |
| CF1 | `P` | low | Pure one-sided capital modal → 1; both capital and both labour modal → 0. |
| CF2 | `0`; `.NR` likely given C5 | low | **[leak-coincident]** A clause placing loss of the investor's capital on the working party in terms (ʿisqa half-loan, "capital guaranteed") → P or 1. |
| CF3 | `bilateral` | high | Three-or-more-party arrangements modal. |

`geniza_partnership_alloc` (loss_mitigation_forms):

| Cell | Expected value | Confidence | What would change it |
|---|---|---|---|
| MC1 | `allocation` | high | — |
| MB3 | `voluntary` | high | — |
| RB1 (peril-risk bearer) | `shared` (both-capital modal); `capital-provider` if one-sided capital is modal | low | Explicit peril clauses: "at the risk of", sea and road. |
| RB2 (market-risk bearer) | `shared` | low | As RB1. |
| RB3 (security) | `general-estate` (aḥrayut charge on all property) or `none` | low | Whether the aḥrayut clause counts as security or formulary (flagged above). |
| RB4 (discharge on total loss) | `.NR` | low | A clause discharging the working partner if the goods are lost → 1. |
| PR1 | `0` | medium | A fixed premium or fixed return for bearing peril → 1/P. |
| PY0 | no expectation; `.NA` or `.NR` likely | — | Uncertain how the commenda-family alloc rows answer it. |
| VF1 | `claimant-oath` | medium | **[leak-coincident]** Documents establishing loss by witnesses or court → official-adjudication or communal-attestation; by accounts → documentary. |
| VF2 | `loss-occurrence` or `mixed` | low | What the oath or verification covers: the loss, the conduct, or the account. |

## 5. Row-level expectations

I expect `geniza_partnership` to resemble, on the WP1 sets:
- most closely the rows I infer are withheld (qirad, isqa);
- among the rows I can see, `comanda_ad_societatem` and `societas_maris` (the loss-sharing variants, LR6 symmetric) where both parties contribute capital, and `commenda` / `comanda` where one does.

On WP2 I expect it to sit with the commenda family: `LP1–LP3` `0`/`.NR`, `AP1` `.NR`, `AP4` `.NA`, entity cells mostly unrecorded. It should sit away from the compagnia, the Antwerp compagnie and the chartered forms.

**Split under S4.** I expect the instances to divide into a both-capital variant and a one-sided-capital (capital-labour) variant, each likely with ≥3 instances. Whether each is coherent enough to propose a split is the open question. My prior that I will propose a split is about 0.5. If it is proposed, I expect the split to fall on CF1, LR6, RB1 and RB2 and not on the WP2 cells.

**Overall.** I expect the row to be dominated by `.NR` on WP2 and on the liability cells (AP3, LR1). The substantive information will be in LR2, LR3, CF1–CF3, TS2, the RB cells and the verification cells.
