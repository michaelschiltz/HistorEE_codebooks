# Priors — shirka-shutafut-2026-12-04 (first coding of `shirka_mufawada`, `shirka_inan`, `shutafut` and their `_alloc` rows)

Filled as `proposed-of/PRIORS-shirka-shutafut-2026-12-04.md` before anything in `sources/` was opened. No directory listing of `sources/` was made. The only sight of it was the directory name `sources` in the listing of the bundle root, which showed its existence and nothing of its contents. The README names the two files in it.

- Filled by (model identifier and effort): `claude-opus-5-5`. The effort setting is not shown to me as one of the dataset's named levels (`low` … `max`), so I cannot fill `coder_effort` from my own knowledge. The maintainer should record it from the session settings.
- Finished at (UTC): 2026-12-04T08:12Z (approximate; the sha256 below fixes the content)
- Files read before writing this:
  - `README.md` and `PRIORS-TEMPLATE.md` at the bundle root.
  - In `HistorEE_codebooks/`, in full: `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md` and `EDITING-CSV.md`. Both characteristic vocabularies, every definition in full. Both datasets' `datapackage.json` field definitions and descriptions.
  - `datasets/*/data.csv` as files, read by script. I profiled the type and char counts. I read the value matrices of the comparator forms (`compania_castilla`, `compania_factoria_sevilla`, `comanda`, `comanda_ad_societatem`, `commenda`, `societas_maris`, `compagnia`, `fraterna`, `ortoq_equity`, `partenrederij`, `hegu_yingu`), all 33 cells of `compania_castilla` with their notes (truncated at 900 characters), and the ten allocation cells of `commenda_alloc` and `comanda_ad_societatem_alloc` with their notes (truncated at 1,500).
  - The ten `views/*.md` read as files: their prose, character-state legends, form lists and table headers. Their matrix bodies repeat `data.csv`, which I read directly, and I did not read every table row.
  - The type vocabularies `organizational_form_type.csv` and `loss_mitigation_type.csv`, by column header and code list.
  - A term search (see 1.3) run over the whole bundle except `sources/`, with the matching lines read in the repository files, the recodings, `references/works.csv` and the vault. Read in full: `myfoamrepo/mocs/MOC - Islamic contract doctrine.md`.
  - Not read: the logbooks in full (the term search returned no logbook line), `records/README.md`, `ONBOARDING.md`, `LICENSE*`, the scripts beyond the search, and the vault beyond the matching lines and the one MOC.
- Skills loaded: none. `code-a-form` and `run-a-coding-batch` were not loaded.

## 1. Exposure, disclosed before any source is opened

### 1.1 Context at start

- **Memory is on.** The session injected a memory snapshot with my profile (role, institution, field), saved preferences on style, and a listing of memory files by path and one-line description. I opened no memory file.
  - The profile states the research programme in general terms: bills of exchange, trust mechanisms, risk-sharing contracts and entity shielding, AD 1000 to WWII.
  - The listing names the HistorEE area, the third book (described as ergodicity economics and entity shielding applied to Japanese and Eurasian financial history), the ERC application, and Projects on Japanese financial history and ergodicity.
  - None of it mentions Islamic or Jewish partnership law, al-Sarakhsī, Maimonides, or any row of this census.
- **Not inside a claude.ai Project.** The session states that the user is outside any project.
- **Skill descriptions.** The skill list carried one-line descriptions only. The `code-a-form` description names "tontine, kō/mujin, confraternity fund, waqf, commenda" as example forms, and nothing about *shirka* or *shutafut*. I saw no examples from its body.
- **Nothing else opened.** No past chat, connector, web page, Zotero item, or folder outside the bundle.
- **One instruction was truncated.** The coding instruction ends mid-sentence ("Begin each cell's `notes` with the source class of the cited passage, and say that"). That affects step 4, not these priors.

### 1.2 Training

What I recall, with the confidence I put on each item. I have read none of this in this session; it is training knowledge only.

**Ḥanafī *sharika*, *mufāwaḍa* and *ʿinān*; al-Sarakhsī; al-Shaybānī.**

- **The Ḥanafī division (high).** Partnership is divided into *sharikat milk* (co-ownership) and *sharikat ʿaqd* (contractual partnership). Contractual partnership comes in three kinds: in property (*amwāl*), in labour or crafts (*aʿmāl*, *abdān*, *ṣanāʾiʿ*, *taqabbul*), and on credit (*wujūh*). Each kind can be *mufāwaḍa* or *ʿinān*.
- **Mufāwaḍa requires equality (high on the principle, medium on the details).** The partners must be equal in capital, in disposition and in legal capacity, and by the majority Ḥanafī view in religion. Abū Ḥanīfa and Muḥammad exclude a Muslim–dhimmī *mufāwaḍa*; Abū Yūsuf admits it with disapproval. Muḥammad requires the word *mufāwaḍa* or a full statement of its conditions.
- **Mufāwaḍa makes each partner agent (*wakīl*) and surety (*kafīl*) of the other (high).** Each answers for the other's obligations of trade and things assimilated to trade. An acknowledgement of debt by one binds the other. I recall a dispute among the masters over one partner's suretyship for a third party binding the other, with Abū Ḥanīfa for it (low).
- **Mufāwaḍa breaks into ʿinān when equality is lost (medium).** If one partner later acquires cash fit to be partnership capital (inheritance, gift), equality fails and the *mufāwaḍa* becomes *ʿinān*. Property not fit to be capital (land, goods) does not break it.
- **ʿInān: agency without suretyship (high).** Capital may be unequal, and the partnership may be general or confined to one trade. The partner who contracts alone answers the third party and has recourse against the other for his share (medium-high).
- **Profit by agreement, loss by capital (high).** Profit follows the agreement and may depart from the capital ratio where work justifies it. Loss always follows capital: «الربح على ما شرطا والوضيعة على قدر المالين», attributed to ʿAlī. The wording is from memory and must not be quoted from here.
- **Capital (medium-high).** It must be cash (dirhams, dinars, and on one view current *fulūs*), not goods. Goods can be brought in by the device of each selling half his goods for half the other's. Ḥanafīs do not require mixing of the capitals; Zufar and al-Shāfiʿī do. If one partner's capital perishes before anything is bought with either capital, the partnership fails and the loss is his. Once a purchase is made, the goods are joint.
- **The partner is a trustee (*amīn*) (high).** He is not liable for loss without fault or transgression (*taʿaddī*). His statement on loss is accepted with his oath (*al-qawl qawluhu maʿa yamīnihi*).
- **Dissolution (high on death, medium on notice).** The contract is non-binding: either partner may dissolve it, but the dissolution needs the other's knowledge. Death, insanity, or apostasy with flight to the *dār al-ḥarb* dissolves it.
- **What a partner may do with capital (medium).** He may give it out as *biḍāʿa* or *muḍāraba*, deposit it, hire, and sell on credit. He may not lend it or make gifts from it. The *mufāwiḍ*'s powers are wider.
- **No legal personality (high on doctrine).** *Fiqh* has no juristic person for a partnership. Obligations (*dhimma*) attach to natural persons.
- **Al-Shāfiʿī on mufāwaḍa (medium).** He rejects *mufāwaḍa* as *gharar*. The dictum «إن لم تكن شركة المفاوضة باطلة فلا باطل أعرفه» is from memory, unverified, and must not be quoted from here.
- **Al-Sarakhsī and his text (high on attribution, medium on dates).** Shams al-aʾimma al-Sarakhsī (d. c. 483/1090; some give 490/1096) dictated *al-Mabsūṭ* in prison at Uzjand. It is a commentary on al-Ḥākim al-Shahīd's *al-Kāfī*, which epitomises al-Shaybānī's *ẓāhir al-riwāya* works, above all *al-Aṣl*. The *Kitāb al-sharika* will report the views of Abū Ḥanīfa, Abū Yūsuf, Muḥammad and Zufar, and contrast them with al-Shāfiʿī, Mālik and Ibn Abī Laylā.

**Rabbinic *shutafut* and the *Mishneh Torah*.**

- **Where it sits (high).** *Hilkhot sheluḥin ve-shutafin* is in *Sefer Kinyan*. It runs from agency (chs. 1–3) to partnership. I believe the *ʿisqa* (half loan, half deposit) is treated in the out-of-scope chapters 6–7 or 6–8 (medium). That fits the README's cut and suggests the scope deliberately excludes the *ʿisqa*.
- **Formation (medium).** A partnership is formed not by words but by an act of acquisition (*kinyan*). Each partner puts his money into one purse (*kis*) and they lift it together (*hagbaha*).
- **Shares of profit and loss (medium; the rule on stipulated loss low).** Profit and loss follow the money put in unless stipulated otherwise. I believe a stipulation on the profit ratio holds. I am unsure whether a stipulation shifting loss away from capital holds.
- **Deviation from the agreed terms (medium).** A partner who travels or trades outside what was agreed bears the loss alone and shares any gain («ידו על התחתונה»).
- **The partners' oath (high that it exists, low on its placement in ch. 9).** By Mishnah Shevuʿot 7:8, partners swear the rabbinic *heset* oath even on an uncertain claim. A pact can release it (*neʾemanut*, being believed without an oath).
- **Dissolution (low).** Without a set term a partner may divide when he wishes. With a set term he cannot before it, and goods bought may have to be sold first. Death ends the partnership.
- **Liability to outsiders (no reliable recall).** I recall nothing reliable on a partner's liability to third parties beyond agency: what a partner does within the partnership binds the other as his agent.

**Comparisons with commercial practice, and by whom (high on names, medium on content).**

- **Udovitch, *Partnership and Profit in Medieval Islam* (1970).** He reads Ḥanafī doctrine, al-Shaybānī's *Aṣl* and al-Sarakhsī as a law accommodated to trade, and sets *mufāwaḍa* and *ʿinān* against Geniza practice. His 1962 article on the origins of the Western commenda puts the *qirāḍ* first.
- **Goitein, *A Mediterranean Society* I (1967).** Geniza merchants used *shirka* and *qirāḍ* in Islamic-law terms, besides informal cooperation (*ṣuḥba*).
- **Ackerman-Lieberman, *The Business of Identity* (2014).** Jewish partnership instruments in the Geniza set against Maimonides' rules.
- **Others on practice and doctrine.** Goldberg (2012) and Greif on Maghribi agency. Çizakça (1996) comparing partnership forms. Kuran (*The Long Divergence*, 2011), who argues that the partnership's dissolution on death and Islamic inheritance law kept enterprises small. Libson on custom in Jewish and Islamic law.

None of these is in the bundle except Udovitch 1962, through quotations in the commenda recodings (1.3).

### 1.3 The bundle

What the bundle told me, before the sources, that bears on these forms. The term search covered *shirka*, *sharika*, *mufāwaḍa*, *ʿinān*, *shutafut*, *sheluḥin*, Maimonides, *Mishneh Torah*, al-Sarakhsī, *Mabsūṭ*, al-Shaybānī, Ḥanafī, Udovitch, *qirāḍ*, *muḍāraba*, *ʿisqa*, Geniza, Goitein, halakha and Talmud, in Latin and in Arabic and Hebrew script.

- **No visible row codes an Islamic or Jewish partnership.** `organizational_form_type.csv` has no *shirka*, *qirāḍ* or *ʿisqa* code. The only Islamic rows are `waqf_khayri` and the Ottoman `avariz_vakfi` (`avariz_fund` and `avariz_vakfi_kirkcesme` in loss_mitigation).
- **`source_lang` points to withheld rows.** Both datasets declare `he`, `arc`, `ar` and `jrb`, and no visible row uses any of them. The removed rows were coded from Hebrew, Aramaic, Arabic and Judaeo-Arabic passages. `jrb` was "added 2026-12-03" for a withheld row.
- **Udovitch 1962 on the commenda.** `references/works.csv` registers Udovitch 1962 (origins of the Western commenda) and "BT Bava Metzia". The `commenda` recodings quote Udovitch 1962, 198 on the commenda and *qirāḍ*:
  - the investor is not jointly liable with the agent towards third parties;
  - capital loss is borne exclusively by the investor;
  - no social capital is formed.

  These bear on *qirāḍ*, not on *shirka*, but they show the line of argument the census has already met.
- **The 2026-12-04 rule in `RB4`.** Where CF1 is 0 (both contribute and both work), `RB4` is `.NA`, first applied to a withheld row. This is listed in 1.4. It shapes my `_alloc` expectation directly, because I expect CF1 = 0 for all three forms.
- **The `LR1` in-solidum ruling of 2026-12-01.** It distinguishes the whole of a debt against a share, the stake against more, and the *beneficium competentiae*. It is written for juristic sources and decides how a *kafāla* clause for *mufāwaḍa* would be read: sense 1, where the obligation runs to third parties.
- **`VF1` values.** `claimant-oath` holds the amīn's oath yielding to *bayyina* (the 2026-10-11 definition says so in terms), so the census already reads Islamic and Biblical bailment oaths under it. `stipulated-trust` was added 2026-12-03 "[redacted: names a withheld row]".
- **`compania_castilla` is the visible template for a juristic partnership.** It is coded from Hevia Bolaños: `primary-normative` at the head of each note; `.NR` for questions not put; default against pact; `TS1=0`, `TS3=1`, `CI3=0`, `CF1=P`, `LR1=.NR`. Its conventions are the ones these rows will be read against.
- **Allocation rows.** All ten characteristics are coded. `PY0` is `.NA` ("not a fund"). `MC1=allocation` covers both the loan family and the partnership family. `comanda_ad_societatem_alloc`, the one visible loss-sharing form, takes `RB1`/`RB2` = shared.
- **`loss_mitigation_type.csv` (`cash_waqf` boundary note).** It cites Kaya & Akkaya 2017: on Üsküdar accounts of 1784–86, cash-waqf money was worked "ortaklık yoluyla değil muâmele-i şer'iyye ile", not by *muḍāraba* or *ʿinān*. That is practice, Ottoman and late, and no evidence for these rows.
- **Vault.**
  - `MOC - Islamic contract doctrine` frames the Jewish material (*ribbit*) as "the same refusal of the priced-certain return, met by a form that declines to shield the agent". I read this as a description of the *ʿisqa*.
  - `Doctrine, deed and conduct are three layers…` separates juristic doctrine from drafted deeds and from where loss fell. That is the C-convention's rationale for coding these rows as law only.
  - `Glaeser and Scheinkman 1998…` cites the Talmud's licensing of equity participation (*Bava Metzia* 5:4).
  - The proverbs and diversification-sweep notes quote *Bava Metzia* 42a's thirds.
  - None of these is evidence for a cell.

### 1.4 Leaks the operator knows of

I saw each item listed in the template:

- the README's chapter structure and page ranges for al-Sarakhsī, and that *ʿinān* has no *bāb*;
- the partition of Maimonides' chapters;
- removal by type, and redaction markers;
- definitions citing rulings by file name;
- the `RB4`/CF1 = 0 rule.

Of `code-a-form`'s body I saw nothing; only its one-line description (1.1).

### 1.5 Leaks I found

- **A Geniza partnership batch exists.** `.githooks/pre-commit`, line 7, names `records/CORRECTIONS-geniza-partnership-rulings-overwrite-2026-12-04.md`. Together with `jrb` and `stipulated-trust` (both added 2026-12-03 for withheld rows), this tells me a Judaeo-Arabic Geniza partnership form was coded in the last two days. It may have produced the `stipulated-trust` value, which would fit the *neʾemanut* clause.
- **Ḥanafī and Mālikī rows exist.** `MOC - Islamic contract doctrine` keeps section headings whose entries were redacted: "Added 2026-10-09 — the commenda family read against fiqh and halakha" and "Added 2026-10-14 — the Ḥanafī and Mālikī rows coded apart". Rows from Ḥanafī and Mālikī law were coded separately, most likely *qirāḍ*/*muḍāraba*, and a Jewish commenda-family row (*ʿisqa*) was read against halakha. Those are the removed related forms.
- **Juristic sources other than Hevia.** The `LR1` ruling of 2026-12-01 speaks of "the learned sources" and gives the Castilian precedent only. The ruling was probably occasioned by withheld juristic rows as well.
- **The redaction marker in CONTRIBUTING §4 on `.TI`.** It says a withheld row was the first to need `.TI` (2026-12-03). That form was coded from several instances, which suggests deeds, plausibly the Geniza batch.
- **Effect of these leaks on my priors.** They raise my prior that the census already holds Islamic and Jewish contract-law rows whose conventions these will be compared with. They give no value for any cell here. I have tried not to let them move any expectation below, except that `stipulated-trust` sharpens my attention to an oath-release pact in Maimonides, which C1 sends to `notes`.

## 2. The sources as a whole, before you read them

**Al-Sarakhsī, *Kitāb al-sharika*.**

- **Form of the text.** A casuistic commentary, not a code: al-Shaybānī's (via al-Ḥākim's) rulings with al-Sarakhsī's reasons, cases put as "if one of them did X". I expect the general part (150–175) to define *sharika*, its kinds and its conditions, to give the conditions of *mufāwaḍa* and *ʿinān* by contrast, and to argue against al-Shāfiʿī on *mufāwaḍa*.
- **The *mufāwaḍa* bāb (176).** Equality and the breaking of equality; suretyship; what each partner's acknowledgements, purchases, guarantees and torts bind the other to.
- **The *biḍāʿa* bāb (180).** What a *mufāwiḍ* may do with capital: *biḍāʿa*, *muḍāraba*, deposit, loan, gift.
- **The long bāb on disputes between the two *mufāwiḍ*s (184–215).** Proof, oaths, claims on dissolution and death, and which party's word prevails.
- **The defective partnership bāb (216–219).** Void and defective partnerships: goods as capital, a fixed sum to one partner, partnerships in gathering firewood (*iḥtiṭāb*) and the like.
- **Defaults and pacts.** I expect them stated clearly: *al-ribḥ ʿalā mā sharaṭā*, a fixed return voids the contract, a pact on loss away from capital is void. Exceptions run by *istiḥsān* against *qiyās*, with the masters split. Much on *ʿinān* will appear only as "unlike the *mufāwaḍa*…" or "and in *ʿinān* he is not…". C3 binds there.
- **The hard parts.** Al-Sarakhsī's own adopted view under C6 will often be clear ("wa-l-ṣaḥīḥ…", "wa-huwa qawl…"), but not always.
- **Silences.** I expect the text silent on personhood, registration, franchise, transferability as such, creditor ranking (AP1), and the partnership's own capacity to sue.

**Maimonides, chs. 4–5 and 9–10.**

- **Form of the text.** Short apodictic *halakhot*, each stating a rule, often with "if they stipulated…" and "in a place where the custom is…".
- **Chs. 4–5.** Formation, profit and loss, deviation, what a partner may do (travel, sell on credit, give to another, trade outside), and dissolution and division.
- **Chs. 9–10.** The partners' oath and claims between partners, division of partnership property, perhaps a partner who dealt on his own account with partnership money, and possibly partnership in craft or labour.
- **Defaults and custom.** More than al-Sarakhsī, I expect Maimonides to refer questions to custom ("הולכין אחר המנהג"). Under C2 that will produce `.NR` with the clause quoted.
- **Silences.** I expect almost nothing on third-party creditors, entity or transfer.

## 3. How you will turn a normative text into cells

1. **Default against pact (C1).** A rule stated without a condition of agreement ("they divide by the money"), or stated as what holds "if they did not stipulate", is the default and goes into the cell.
   - A clause of the form "if they stipulated X, the stipulation holds" is an admissible pact, quoted in `notes`.
   - A clause stating that a pact is void or voids the contract is quoted in `notes` as a void pact. Where it shows what the law will not let parties change, it strengthens the confidence of the default.
   - Where the text gives alternatives with no default ("they may make it for a term or for a purchase"), the cell is `.NR` with each alternative quoted, as `compania_castilla TS2`.
2. **Custom (C2).** Where the text refers the question to custom and gives no rule, `.NR` with "referred to custom" and the clause quoted. Where it gives a rule and adds "unless custom is otherwise", the rule is the default and custom is a variation in `notes`.
3. ***Mufāwaḍa* against *ʿinān* (C3).**
   - A passage contrasting the two ("in *ʿinān* he is not surety") is evidence for the *ʿinān* cell, at the confidence its wording allows.
   - A passage stating a rule for *sharika* generally, in the general part, applies to both forms only if the text frames it so ("in all partnerships", "in both"). I will say in the note that the rule is stated generally.
   - A rule stated in the *mufāwaḍa* bāb with no contrast stays with *mufāwaḍa*, and the *ʿinān* cell is `.NR` for want of a statement.
   - A rule stated for partnership in property is evidence for both forms only where the text does not confine it.
   - Labour and credit partnerships are out of scope except where the text applies their rule to *mufāwaḍa* or *ʿinān* (README).
4. **Other doctrines (C4).** Agency law (Maimonides 1–3; al-Sarakhsī's references to *wakāla*, *muḍāraba*, *wadīʿa*) enters a cell only where the text applies it to partners. A rule that "a partner is like an agent" is such an application; the general agency rule cited beside it is context.
5. **Masters disagreeing (C6).**
   - Al-Sarakhsī's adopted view, marked by his own preference or by his reasons, is the cell, with the dissent in `notes` and confidence lowered.
   - Where he adopts none, `.NR` with the views quoted.
   - A view of al-Shāfiʿī or Mālik reported for contrast is never the cell.
6. **Passages pulling different ways.**
   - Where two passages of one text conflict, I code the one stated as rule over the one given as an aside. Both are quoted.
   - If neither is subordinate, the cell takes the value supported by the passage specific to the question, and confidence goes to `low`.
   - I will not use `P` to split a conflict. `P` only where the text makes the arrangement itself half-present (e.g. one limb of a two-limb characteristic).
7. **Silence (C5).** A coded absence (`0`) needs a statement of absence, or a rule that entails it, never silence. Silence is `.NR` once the whole text has been read, and is stated as "not addressed" with the pages covered.
8. **Locators.**
   - AP3, LR1 and RB4 depend on CF1. I will settle CF1 first.
   - If CF1 = 0, AP3 and LR1 revert to members and `RB4` is `.NA` by the 2026-12-04 rule.
   - If CF1 = P (e.g. *ʿinān* stated with one partner working), the locator is the working partner.
   - The entity locator follows the source's own enumeration test: a partnership with one purse is the arrangement, and no sub-pool question arises unless the text partitions it.
9. **Articulation.** A cell is `articulated` where the text states the function in its own terms (*kafāla*, *amāna*, loss *ʿalā qadr al-mālayn*), and `analyst-imposed` where I infer the characteristic from a rule framed for another purpose.

## 4. Per-cell expectations

Value, with confidence in brackets (h, m, l). "No expectation" is written where I have none.

### `organizational_forms` (33 characteristics)

| char | shirka_mufawada       | shirka_inan           | shutafut              | what in the text would change it                                                                                                                                                                                                                         |
|------|-----------------------|-----------------------|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LP1  | .NR (m)               | .NR (m)               | .NR (m)               | any passage treating the partnership as bearer of rights apart from the partners; I expect none in either text                                                                                                                                           |
| LP2  | 0 (m)                 | 0 (m)                 | 0 (m)                 | capital and purchases stated as owned by the partners in shares (expected); .NR if ownership is never put as a question                                                                                                                                  |
| LP3  | 0 (l)                 | 0 (l)                 | .NR (m)               | mufāwaḍa: each partner as khaṣm for the other is agency and suretyship, not entity standing; a rule letting the partnership sue or be sued as such would move it                                                                                         |
| AP1  | .NR (m)               | .NR (m)               | .NR (m)               | a ranking of partnership creditors over a partner's personal creditors in partnership goods, e.g. on a partner's death or insolvency                                                                                                                     |
| AP2  | 0 (m)                 | 0 (m)                 | 0 (l)                 | partition at will and a personal creditor reaching the share (expected for shirka); a term binding the partners (shutafut) would make it P or 1 on the members' limb                                                                                     |
| AP3  | 0 (m)                 | P (l)                 | .NR (m)               | locator reverts to members (CF1=0 expected). mufāwaḍa: kafāla makes each answer the other's trade debts. ʿinān: only the contracting partner answers the creditor; if the text sends the creditor against the other partner, 0                           |
| AP4  | .NA (h)               | .NA (h)               | .NA (h)               | no founder; formed by contract                                                                                                                                                                                                                           |
| TS1  | 0 (h)                 | 0 (h)                 | 0 (m)                 | death (and for shirka insanity, apostasy) dissolves; a rule continuing with heirs absent a new contract                                                                                                                                                  |
| TS2  | open (l)              | open (l)              | .NR (m)               | shirka: the default contract has no term; if the text admits a term (tawqīt) and states no default I go to .NR as in compania_castilla. shutafut: I expect term and single purchase both treated with no default                                         |
| TS3  | 1 (h)                 | 1 (h)                 | 1 (l)                 | shirka is a non-binding contract (ʿaqd jāʾiz) dissolvable by either partner with notice to the other; shutafut: a fixed term or unsold stock binding the partners by default would make it P                                                             |
| TS4  | .NR (m)               | .NR (m)               | .NR (m)               | no rule for internal variation of rules or purpose expected                                                                                                                                                                                              |
| CI1  | common (l)            | common (l)            | common (m)            | shirka: Ḥanafī law does not require mixing; loss of one partner's capital before purchase falls on him alone, which could argue several-accounts as in compania_castilla. shutafut: one purse and lifting (kis, hagbaha) argue common                    |
| CI2  | 0 (m)                 | 0 (m)                 | 0 (l)                 | withdrawal at will expected for shirka; a term or unsold goods holding capital in by default would make shutafut P                                                                                                                                       |
| CI3  | 0 (l)                 | 0 (l)                 | .NR (m)               | a rule barring substitution of an outsider for a partner; if transfer of the interest is never addressed, .NR                                                                                                                                            |
| CI4  | 0 (l)                 | 0 (l)                 | .NR (m)               | follows CI3 under entailment                                                                                                                                                                                                                             |
| CI5  | commingled (l)        | segregated (l)        | .NR (m)               | mufāwaḍa draws every cash asset fit to be capital into the partnership, and a partner's trade purchases fall to it, so no separate capital stays outside; ʿinān leaves a partner free to trade on his own account in what lies outside the partnership   |
| LR1  | unlimited-joint (m)   | unlimited-several (l) | .NR (m)               | mufāwaḍa: mutual suretyship (kafāla) for trade debts, sense 1 of the in-solidum ruling (whole against share); ʿinān: the contracting partner alone answers the third party, with recourse inside; if neither text speaks of extent to third parties, .NR |
| LR2  | coupled (h)           | coupled (h)           | coupled (h)           | partners who manage are paid only in shares of outcome                                                                                                                                                                                                   |
| LR3  | 1 (h)                 | 1 (h)                 | 1 (h)                 | shares of profit; a fixed return stipulated for one partner voids the contract (expected for shirka)                                                                                                                                                     |
| LR4  | P (l)                 | 0 (m)                 | 0 (m)                 | mufāwaḍa brings each partner's trade, and on some views his liability for usurpation and similar trade-adjacent ḍamān, into the joint account; whether that pools member-specific outcomes (LR4) or is one common venture (LR3) is the open question     |
| LR5  | .NR (l)               | .NA (m)               | .NA (m)               | follows LR4                                                                                                                                                                                                                                              |
| LR6  | symmetric (h)         | symmetric (h)         | symmetric (m)         | any default making a working partner upside-only as to capital                                                                                                                                                                                           |
| MG1  | contract (h)          | contract (h)          | contract (h)          | formed by offer and acceptance (shirka) or by acquisition (shutafut)                                                                                                                                                                                     |
| MG2  | collective (m)        | collective (m)        | collective (l)        | each partner disposes as agent of the other; a rule giving one partner residual control would move it to single-principal                                                                                                                                |
| MG3  | .NA (h)               | .NA (h)               | .NA (h)               | MG1=contract                                                                                                                                                                                                                                             |
| MG4  | private-contract (h)  | private-contract (h)  | private-contract (h)  | religious was considered: the norm is jurists' law, but the partnership is authorised by the parties' contract                                                                                                                                           |
| FP1  | commercial-profit (h) | commercial-profit (h) | commercial-profit (h) | trade for gain                                                                                                                                                                                                                                           |
| FP2  | .NR (h)               | .NR (h)               | .NR (h)               | not expected to be addressed                                                                                                                                                                                                                             |
| FP3  | .NR (m)               | .NR (m)               | .NR (m)               | the rules on mufāwaḍa between a Muslim and a dhimmī (and the dhimmī's dealing in wine and pork) restrict the form by status rather than confer an arbitrage; I do not expect a 1                                                                         |
| FP4  | .NR (h)               | .NR (h)               | .NR (h)               | no registration expected; writing and witnesses as evidence are not registration                                                                                                                                                                         |
| CF1  | 0 (h)                 | 0 (m)                 | 0 (m)                 | ʿinān admits a stipulation that one partner works for a larger share; if the text treats that as the paradigm, P. A partnership in which one side gives no capital is muḍāraba, outside scope                                                            |
| CF2  | .NA (h)               | .NA (m)               | .NA (m)               | follows CF1=0                                                                                                                                                                                                                                            |
| CF3  | bilateral (l)         | bilateral (l)         | bilateral (l)         | I expect rules stated in the dual (mufāwiḍayn) and for two partners; a statement admitting three or more would make it multilateral                                                                                                                      |

### `loss_mitigation_forms` (`_alloc` rows, ten characteristics)

| char | shirka_mufawada_alloc | shirka_inan_alloc | shutafut_alloc    | what in the text would change it                                                                                                                                                                                       |
|------|-----------------------|-------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MC1  | allocation (m)        | allocation (m)    | allocation (m)    | loss fixed by law on capital; no outsider, no fund. pooling considered and rejected unless LR4 for mufāwaḍa is read as mutualisation                                                                                   |
| MB3  | voluntary (h)         | voluntary (h)     | voluntary (h)     | a contract                                                                                                                                                                                                             |
| RB1  | shared (l)            | shared (l)        | shared (l)        | loss in proportion to capital; with CF1=0 every party is a capital provider, so capital-provider and all-stakeholders compete with shared; comanda_ad_societatem_alloc took shared                                     |
| RB2  | shared (l)            | shared (l)        | shared (l)        | as RB1; I expect no distinction between peril and market loss in either text                                                                                                                                           |
| RB3  | none (l)              | none (l)          | none (l)          | partners hold as trustees (amāna); a stipulated guarantee of capital void. .NR if security is never mentioned                                                                                                          |
| RB4  | .NA (m)               | .NA (m)           | .NA (m)           | the 2026-12-04 rule in RB4's definition: .NA where CF1=0. If CF1 comes out P, a value is needed                                                                                                                        |
| PR1  | 0 (h)                 | 0 (h)             | 0 (h)             | shares of realised outcome, no price set ex ante                                                                                                                                                                       |
| PY0  | .NA (h)               | .NA (h)           | .NA (h)           | not a fund                                                                                                                                                                                                             |
| VF1  | claimant-oath (m)     | claimant-oath (m) | claimant-oath (m) | the partner as amīn is believed on loss with his oath (shirka); the partners' oath (shutafut). A stipulation releasing the oath would be a pact, quoted, and stipulated-trust would be coded only if it is the default |
| VF2  | mixed (l)             | mixed (l)         | mixed (l)         | loss-occurrence plus absence of breach of mandate or fault (taʿaddī; deviation); loss-occurrence if the text asks only whether the loss happened                                                                       |

## 5. Row-level expectations

- **The closest visible row is `compania_castilla`, for all three new forms.** It is a juristic partnership, coded from a normative text by the same conventions. I expect the same values on `TS1` (0), `TS3` (1), `LR2` (coupled), `LR3` (1), `LR6` (symmetric), `MG1` (contract), `MG4` (private-contract) and `FP1` (commercial-profit). I also expect agreement on the run of `.NR` on LP1, AP1, TS4, FP2, FP3 and FP4.
- **Expected departures from `compania_castilla`:**
  - CF1: 0, against its P, because *sharikat al-amwāl* and *shutafut* are both capital partnerships of equals by default.
  - LR1 for *mufāwaḍa*: `unlimited-joint` where the Castilian row is `.NR`.
  - AP3: 0 for *mufāwaḍa* where the Castilian row is `.NR`.
  - CI1 is uncertain either way.
- **Commenda family.** I expect the new rows to differ from `commenda`, `comanda` and `societas_maris` on CF1 (0 against 1 or P) and on LR6 (symmetric against upside-only for `commenda` and `comanda`). That is an expected outcome, not a finding: *shirka* and *shutafut* are not commenda-type contracts, and the *qirāḍ*/*ʿisqa* rows that would be their kin are withheld.
- **Allocation rows.** I expect `shirka_inan_alloc` and `shutafut_alloc` to resemble `comanda_ad_societatem_alloc` (shared/shared, PR1 0, PY0 `.NA`). They will differ on `RB4` (`.NA` against its 0) and probably on `RB3` (none against general-estate) and `VF1` (claimant-oath against `.NR`).
- **Where *mufāwaḍa* and *ʿinān* should differ:**
  - LR1 (`unlimited-joint` against `unlimited-several`), the defining contrast, carried by *kafāla*.
  - AP3 (0 against P).
  - CI5 (commingled against segregated), weakly.
  - LR4 (P against 0), weakly.

  Everything else I expect to be shared, which would make the pair a minimal contrast on the owner-shielding component (AP3, LR1). These are expectations about the coding, stated before it. No similarity claim may be drawn from them beyond the declared component sets.

## After writing

sha256 printed by the coding chat after the file was written to `proposed-of/` on the maintainer's computer; the chat stops there and does not open `sources/` until the maintainer confirms the commit and push.
