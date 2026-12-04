# Coding notes — shirka-shutafut-2026-12-04

Blind first coding of `shirka_mufawada`, `shirka_inan` and `shutafut` in `organizational_forms`, and of `shirka_mufawada_alloc`, `shirka_inan_alloc` and `shutafut_alloc` in `loss_mitigation_forms`.

## Record of the pass

- **Coding chat.** `claude-opus-5-5`. `coder_effort` is recorded as `high` on every row on the maintainer's instruction ("Work at effort `high`"). The chat cannot see its own effort setting as a named level, so the value is taken from the instruction, not observed.
- **Priors.** `PRIORS-shirka-shutafut-2026-12-04.md`, sha256 `0641113f6ecf81ad3891b6f1191fe184d20f9f41aee9b5cdb965f56d0dce7455`. The maintainer stated it was committed and pushed before the sources were opened ("Everything was pushed.", 2026-12-04 17:16 JST). The research-ledger entry was not given to the coding chat; the maintainer should name it here at application.
- **Order of work.** I filled the priors before opening `sources/` and never listed the directory. After the maintainer's confirmation I staged both sources, read them in full, recorded the units, and then coded.
- **Exposure after the priors, before the sources.** The maintainer pasted the operator chat's commit message. It says the README and template had named "the two VF1 values" before redaction. The priors were already fixed by hash. I did not let the remark steer `VF1`: all three `_alloc` rows take `claimant-oath`, which is what the priors predicted.
- **How the texts were read.**
  - Both e-texts were read in full, from unvocalised reading copies made by stripping the vowel marks; the content is otherwise the same.
  - Every quotation was then pulled from the vocalised e-text by script, matched with vowel marks optional. Each fragment matched exactly once, and its locator (printed page or halakha) was computed from the e-text, not typed.
  - Text is NFC, and the Arabic has no presentation forms.
  - The Maimonides e-text is vocalised, although the bundle README and the file's own header call it unvocalised. Quotations keep its vowels.
- **Deliverables, all in `proposed-of/`:**
  - `proposed-rows-shirka-shutafut-2026-12-04-organizational_forms.csv`: 99 rows, `OF-XXXX-01`–`99`.
  - `proposed-rows-shirka-shutafut-2026-12-04-loss_mitigation_forms.csv`: 30 rows, `LM-XXXX-01`–`30`.
  - `proposed-type-rows-shirka-shutafut-2026-12-04-organizational_forms.csv` and `proposed-type-rows-shirka-shutafut-2026-12-04-loss_mitigation_forms.csv`: three rows each.
  - `INSTANCES-shirka-shutafut-2026-12-04.csv`: 130 units, 70 printed pages and 60 halakhot, of which 47 bear on a row.
  - `INSTANCE-CHARS-shirka-shutafut-2026-12-04.csv`: 162 unit-level readings.
  - This file, `LOGBOOK-DRAFT-shirka-shutafut-2026-12-04.md` and `COMMIT-MSG-shirka-shutafut-2026-12-04.txt`.
- **Citations.** `references/works.csv` has no row for either source. Rows for «al-Sarakhsī, Mabsūṭ 11» and «Maimonides, Sheluḥin ve-shutafin» must be added at application, or `check_citations.py` will fail. Neither text is in the library as read: both are third-party e-texts, not deposited.

## 1. What was coded, and on what evidence

All 33 characteristics for each form and all ten allocation characteristics for each `_alloc` row carry a value or a token. Every cell is `primary-normative`.

**Al-Sarakhsī.** *Al-Mabsūṭ* 11, *Kitāb al-sharika*, pp. 150–219, read as the Shāmila e-text (book 5423), not checked against a printed page. *Mufāwaḍa* is coded from:
- the general part (pp. 151–176);
- the *bāb* of *mufāwaḍa* and its incidents (pp. 176–215).

*ʿInān*, which has no *bāb* of its own, is coded only from:
- passages that state its rule, chiefly the deed and its rules on pp. 155–175;
- passages that set it against *mufāwaḍa* (pp. 155, 174, 178, 184, 200–204, 211).

No *mufāwaḍa* rule was carried to *ʿinān* by silence (C3).

**Maimonides.** *Hilkhot sheluḥin ve-shutafin*, read as the Torat Emet e-text (Sefaria), not checked against a printed edition. Coded from chs. 4–5 and 9–10, plus two agency *halakhot* that apply their rule to partners in terms:
- 2:9, "וְכֵן הַדִּין בְּכָל טַעֲנָה שֶׁיִּטְעֹן הַשֻּׁתָּף";
- 3:3, "אֶחָד מִן הָאַחִים שֶׁלֹּא חָלְקוּ אוֹ מִן הַשֻּׁתָּפִין".

The defining contrast in the census falls where the texts put it. *Mufāwaḍa* contains suretyship (*kafāla*) as well as agency, and *ʿinān* agency alone. That gives:
- `LR1`: `unlimited-joint` for *mufāwaḍa* (high, p. 182) against `unlimited-several` for *ʿinān* (medium, pp. 174, 201, 204);
- `AP3`: 0 for *mufāwaḍa* (high) against P for *ʿinān* (medium).

The two *shirka* forms otherwise code alike, except in confidence, and so do their `_alloc` rows.

All three forms share the following values:
- `CF1` 0, so `CF2` and `RB4` are `.NA`;
- `TS1` 0;
- `LR2` coupled, `LR3` 1, `LR4` 0, `LR6` symmetric;
- `MG1` contract, `MG2` collective, `MG4` private-contract, `FP1` commercial-profit;
- `_alloc`: allocation; voluntary; shared/shared; `PR1` 0; `VF1` `claimant-oath`; `VF2` `loss-occurrence`.

*Shutafut* departs from the two *shirka* forms on these cells:
- `CI1`: common (one purse lifted together) against several-accounts (unmixed capital stays its owner's until spent);
- `TS3` and `CI2`: P against 1 and 0. Revocable at will by default, but blocked while goods with a known time of sale are unsold or a journey is pending (4:4, 4:5);
- `CF3`: multilateral (the 4:3 paradigm has three partners) against bilateral (low);
- `LR1`: `.NR`.

## 2. What could not be coded, and why

The whole of the relevant text was read for every absence below: all of pp. 150–219 for the *shirka* forms, and all of chs. 1–5 and 9–10 for *shutafut* (C5). No absence rests on an unread passage. None has been checked against page images, which CONTRIBUTING requires for every coded absence resting on a primary edition. This pass had e-texts only (§6).

| cell                         | form(s)                   | token | why                                                                                                                                                           |
|------------------------------|---------------------------|-------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LP1                          | all three                 | .NR   | personhood never asked; the *mufāwaḍa* «like one person» passages (pp. 174, 190, 214) are a unity of the two partners for trade, not a person apart from them |
| AP1                          | all three                 | .NR   | no ranking of partnership creditors against personal creditors                                                                                                |
| AP2                          | shutafut                  | .NR   | members' limb partial (4:4), creditors' limb not addressed: could be P or 0                                                                                   |
| TS4                          | all three                 | .NR   | no internal variation of rules or purpose                                                                                                                     |
| CI3, CI4                     | all three                 | .NR   | alienation of the interest never asked; the nearest passages limit a partner's agency over the capital or end the partnership at death                        |
| LR1                          | shutafut                  | .NR   | two cases (partners answerable for one another or not) with no default (4:4); both unlimited                                                                  |
| FP2, FP3, FP4                | all three                 | .NR   | not addressed; status restrictions (Muslim–dhimmī, free–slave, idolater) are restrictions, not arbitrage; a deed recommended as evidence is not registration  |
| RB3                          | all three `_alloc`        | .NR   | no security for contributions; the void stipulation of liability on a trustee partner is a guarantee, not a security                                          |
| AP4, LR5, MG3, CF2, RB4, PY0 | all three (as applicable) | .NA   | no founder; LR4 = 0; MG1 = contract; CF1 = 0; CF1 = 0 under the 2026-12-04 rule; not a fund                                                                   |

No cell was sent to `.NR` as "referred to custom" (C2). Al-Sarakhsī refers bullion to local custom (p. 160) and gifts to custom (p. 193), and Maimonides refers credit sale to custom (5:1). Neither question is a characteristic.

## 3. Priors falsified

The priors table is quoted verbatim, line by line (only the column padding collapsed), for every cell where the coded value differs from the expected one. Each row gives the priors line, then the value coded.

- **LP3.** `shutafut` prior .NR (m), coded **0**. Priors line, verbatim: «| LP3 | 0 (l) | 0 (l) | .NR (m) | mufāwaḍa: each partner as khaṣm for the other is agency and suretyship, not entity standing; a rule letting the partnership sue or be sued as such would move it |». Why: 3:3 (agency chapter, applied to partners) says who sues: a partner, for the whole, by his share. I read that answer as 0, low.
- **AP2.** `shutafut` prior 0 (l), coded **.NR**. Priors line, verbatim: «| AP2 | 0 (m) | 0 (m) | 0 (l) | partition at will and a personal creditor reaching the share (expected for shirka); a term binding the partners (shutafut) would make it P or 1 on the members' limb |». Why: The members' limb is only partial (division at will, but blocked while goods with a known time of sale are unsold), and the creditors' limb is not addressed, so the value cannot be fixed.
- **AP3.** `shutafut` prior .NR (m), coded **0**. Priors line, verbatim: «| AP3 | 0 (m) | P (l) | .NR (m) | locator reverts to members (CF1=0 expected). mufāwaḍa: kafāla makes each answer the other's trade debts. ʿinān: only the contracting partner answers the creditor; if the text sends the creditor against the other partner, 0 |». Why: 4:4 makes a partnership debt payable by each partner from his own after division, his share or the whole; nothing caps it at the contribution.
- **TS2.** `shutafut` prior .NR (m), coded **open**. Priors line, verbatim: «| TS2 | open (l) | open (l) | .NR (m) | shirka: the default contract has no term; if the text admits a term (tawqīt) and states no default I go to .NR as in compania_castilla. shutafut: I expect term and single purchase both treated with no default |». Why: Maimonides states the default in terms: «נִשְׁתַּתְּפוּ סְתָם וְלֹא קָבְעוּ לָהֶם זְמַן».
- **TS3.** `shutafut` prior 1 (l), coded **P**. Priors line, verbatim: «| TS3 | 1 (h) | 1 (h) | 1 (l) | shirka is a non-binding contract (ʿaqd jāʾiz) dissolvable by either partner with notice to the other; shutafut: a fixed term or unsold stock binding the partners by default would make it P |». Why: The default is division at will, but either partner may block it until goods with a known time of sale are sold (4:4), and money given for a journey cannot be recalled before return (4:5). Those limits hold without a pact.
- **CI1.** `shirka_mufawada` prior common (l), coded **several-accounts**; `shirka_inan` prior common (l), coded **several-accounts**. Priors line, verbatim: «| CI1 | common (l) | common (l) | common (m) | shirka: Ḥanafī law does not require mixing; loss of one partner's capital before purchase falls on him alone, which could argue several-accounts as in compania_castilla. shutafut: one purse and lifting (kis, hagbaha) argue common |». Why: Unmixed capital stays its owner's until spent, and its loss falls on its owner (pp. 163, 177); purchased goods are held in ownership halves. My priors named this alternative and chose against it.
- **CI2.** `shutafut` prior 0 (l), coded **P**. Priors line, verbatim: «| CI2 | 0 (m) | 0 (m) | 0 (l) | withdrawal at will expected for shirka; a term or unsold goods holding capital in by default would make shutafut P |». Why: As TS3: capital is held in while goods with a known time of sale are unsold or a journey is pending (4:4, 4:5).
- **CI3.** `shirka_mufawada` prior 0 (l), coded **.NR**; `shirka_inan` prior 0 (l), coded **.NR**. Priors line, verbatim: «| CI3 | 0 (l) | 0 (l) | .NR (m) | a rule barring substitution of an outsider for a partner; if transfer of the interest is never addressed, .NR |». Why: The text never asks whether a partner may alienate his interest. My priors named .NR as the outcome if it was never addressed.
- **CI4.** `shirka_mufawada` prior 0 (l), coded **.NR**; `shirka_inan` prior 0 (l), coded **.NR**. Priors line, verbatim: «| CI4 | 0 (l) | 0 (l) | .NR (m) | follows CI3 under entailment |». Why: Follows CI3.
- **CI5.** `shirka_mufawada` prior commingled (l), coded **segregated**; `shutafut` prior .NR (m), coded **segregated**. Priors line, verbatim: «| CI5 | commingled (l) | segregated (l) | .NR (m) | mufāwaḍa draws every cash asset fit to be capital into the partnership, and a partner's trade purchases fall to it, so no separate capital stays outside; ʿinān leaves a partner free to trade on his own account in what lies outside the partnership |». Why: Mufāwaḍa: what lies outside the partnership (inheritances, gifts, one's own inherited property) is held apart, «each is a stranger to the other» (p. 201). Shutafut: 5:2 and 5:3 keep a partner's own money and goods apart.
- **LR4.** `shirka_mufawada` prior P (l), coded **0**. Priors line, verbatim: «| LR4 | P (l) | 0 (m) | 0 (m) | mufāwaḍa brings each partner's trade, and on some views his liability for usurpation and similar trade-adjacent ḍamān, into the joint account; whether that pools member-specific outcomes (LR4) or is one common venture (LR3) is the open question |». Why: Member-specific liabilities are either not shared (dower, wounds, maintenance, inheritance) or shared externally only, with the ultimate incidence on the actor (p. 204).
- **LR5.** `shirka_mufawada` prior .NR (l), coded **.NA**. Priors line, verbatim: «| LR5 | .NR (l) | .NA (m) | .NA (m) | follows LR4 |». Why: Follows LR4 = 0.
- **CF3.** `shutafut` prior bilateral (l), coded **multilateral**. Priors line, verbatim: «| CF3 | bilateral (l) | bilateral (l) | bilateral (l) | I expect rules stated in the dual (mufāwiḍayn) and for two partners; a statement admitting three or more would make it multilateral |». Why: 4:3's paradigm has three partners.
- **RB3.** `shirka_mufawada_alloc` prior none (l), coded **.NR**; `shirka_inan_alloc` prior none (l), coded **.NR**; `shutafut_alloc` prior none (l), coded **.NR**. Priors line, verbatim: «| RB3 | none (l) | none (l) | none (l) | partners hold as trustees (amāna); a stipulated guarantee of capital void. .NR if security is never mentioned |». Why: No security is mentioned. My priors named .NR as the outcome if security was never mentioned.
- **VF2.** `shirka_mufawada_alloc` prior mixed (l), coded **loss-occurrence**; `shirka_inan_alloc` prior mixed (l), coded **loss-occurrence**; `shutafut_alloc` prior mixed (l), coded **loss-occurrence**. Priors line, verbatim: «| VF2 | mixed (l) | mixed (l) | mixed (l) | loss-occurrence plus absence of breach of mandate or fault (taʿaddī; deviation); loss-occurrence if the text asks only whether the loss happened |». Why: What is sworn is that the goods perished (p. 168) or the money diminished (2:9, 10:5). Fault is a separate liability, not an object verified before the loss is borne.

Falsified priors in the prose of §1.2, quoted verbatim:

- «Profit and loss follow the money put in unless stipulated otherwise. I believe a stipulation on the profit ratio holds. I am unsure whether a stipulation shifting loss away from capital holds.» (*Shutafut*.) Falsified on the default. Where all the partners dealt with the money, gain and loss are divided «בְּשָׁוֶה לְפִי מִנְיָנָם וְלֹא לְפִי הַמָּעוֹת», by head and not by money. By money applies only where the coins lay unspent and changed in value (4:3). A stipulated loss ratio departing from the profit ratio does hold («שֶׁכָּל תְּנַאי שֶׁבְּמָמוֹן קַיָּם»).
- «The dictum «إن لم تكن شركة المفاوضة باطلة فلا باطل أعرفه» is from memory, unverified, and must not be quoted from here.» The wording was wrong. Al-Sarakhsī reports al-Shāfiʿī as «إنْ كَانَ فِي الدُّنْيَا عَقْدٌ فَاسِدٌ فَهُوَ الْمُفَاوَضَةُ» (p. 153).
- «Loss always follows capital: «الربح على ما شرطا والوضيعة على قدر المالين», attributed to ʿAlī. The wording is from memory and must not be quoted from here.» The rule held; the wording did not. The text has «الرِّبْحُ عَلَى مَا اشْتَرَطَا، وَالْوَضِيعَةُ عَلَى الْمَالِ» (p. 156; ʿAlī and al-Shaʿbī again, p. 176).
- «By Mishnah Shevuʿot 7:8, partners swear the rabbinic *heset* oath even on an uncertain claim.» Partly wrong. 9:1 has partners swearing «מִדִּבְרֵיהֶם בְּטַעֲנַת סָפֵק», a rabbinic oath on a claim of doubt (*shevuʿat ha-shutafin*). The *heset* oath appears separately, as one choice open to the claimant (10:1).

Row-level priors (§5):

- «CI5 (commingled against segregated), weakly. LR4 (P against 0), weakly.» Both falsified: the two *shirka* forms code alike on `CI5` (segregated) and `LR4` (0).
- «Everything else I expect to be shared, which would make the pair a minimal contrast on the owner-shielding component (AP3, LR1).» Held. The pair differs on `LR1` and `AP3`, and otherwise only in confidence (`CF1`, `CI5`, `LR4`).
- «I expect `shirka_inan_alloc` and `shutafut_alloc` to resemble `comanda_ad_societatem_alloc` (shared/shared, PR1 0, PY0 `.NA`). They will differ on `RB4` (`.NA` against its 0) and probably on `RB3` (none against general-estate) and `VF1` (claimant-oath against `.NR`).» Held on everything but `RB3`, which is `.NR`, not none.

## 4. Characteristics that did not fit the evidence

- **`RB1`/`RB2` with CF1 = 0.** The value set names parties by role (`capital-provider`, `labour-provider`) or by breadth (`shared`, `all-stakeholders`). Where every partner provides capital and works, `capital-provider`, `shared` and `all-stakeholders` are all true at once. I took `shared` to follow `comanda_ad_societatem_alloc`. The pair also cannot express what the texts make the operative fact: loss falls by capital in *shirka* and by head in *shutafut* (4:3). That difference has no column and sits in notes.
- **`CI1`.** `several-accounts` is defined as «distinct accounts or ownership halves within it». It fits *shirka*'s rule that unmixed capital stays its owner's until spent. But the same words would describe any undivided co-ownership in shares, which `partenrederij` codes `common`. The value set does not separate capital held apart until spent from one stock held in undivided shares.
- **`CI5` for *mufāwaḍa*.** The question presupposes other trading capital in the conducting partner's hands. *Mufāwaḍa* forbids that: cash received from outside vitiates the form, and every purchase falls to the partnership. `segregated` (low) describes the non-cash property that may stay outside; the characteristic barely applies.
- **`LR1` `unlimited-several` for *ʿinān*.** The ruled senses of *in solidum* set the whole of a debt against a pro-rata share. *ʿInān* liability is neither: the contracting partner answers for the whole debt, and his co-partner is not answerable to the creditor at all. `unlimited-several` is the nearest value. The vocabulary has no value for liability that follows the contract rather than membership.
- **`AP3` on the members locator.** The fallback assumes members «are then alike and give the question one answer». In *ʿinān* they are alike ex ante, but exposure follows who contracted. I coded P (structural, within the arrangement) and stated 0 as the rejected alternative.
- **Status restrictions on entry.** *Mufāwaḍa* is barred between Muslim and dhimmī (Abū Ḥanīfa, Muḥammad), between free and slave, and between minors. Maimonides bars partnership with an idolater. `MG3` applies only where MG1 is membership, and `FP3` asks about arbitrage, so no characteristic carries a contract form restricted by the parties' status. All three cells are `.NR` with the restriction in notes.
- **`LP1` and «ka-shakhṣ wāḥid».** Al-Sarakhsī says three times that the two *mufāwiḍ*s are «like one person», or «have become one person», in trade, while the partnership stands. `LP1` asks about a person distinct from the members, and the text describes the members' unity. I coded `.NR`, not P, so as not to read a functional unity as personality. This is the cell most likely to be disputed.
- **`TS2`.** No text states a default duration. `open` is read, low for the *shirka* forms, from the absence of a term in the paradigm deed and from the dissolution rules. Maimonides states the default in terms («נִשְׁתַּתְּפוּ סְתָם וְלֹא קָבְעוּ לָהֶם זְמַן»), so `open` there is medium.

## 5. Dependence and well-formedness problems noticed and not repaired

1. **`AP2` asks two questions, and the census answers the two-limb case inconsistently.** `compania_castilla` codes 0 where both limbs fail. The commenda secondary pass kept `.NR` where one limb was answered and one unevidenced (OF-R0091). Here the members' limb fails outright for both *shirka* forms (dissolution at will), and I coded 0 on the ground that one failing limb decides the conjunction. For *shutafut* the members' limb is only partial, so I coded `.NR`. A ruling is needed on whether one failing limb suffices. This is CHARACTER-CODING test 1: the characteristic is a conjunction.
2. **`TS3` and `CI2` rest on the same passages for *shutafut*** (4:4, 4:5), and both are P. `CI2` sits in `capital-immobility` with `AP2`; `TS3` is in no group. For a contract form whose capital comes back only on dissolution, the two record one fact. The same holds for the *shirka* forms (`TS3` 1, `CI2` 0, from p. 209 and p. 202). This is a candidate dependence, not asserted.
3. **`agent-loss-exposure` under the CF1 = 0 fallback.** For *mufāwaḍa*, `AP3` 0, `LR1` `unlimited-joint` and `LR6` symmetric follow from one fact, mutual suretyship, and `CF2` is `.NA`. Those cells add no independent evidence for the group. *ʿInān* separates `AP3` (P) from `LR1` (unlimited-several) only through the locator problem in §4.
4. **`RB4` `.NA` is applied by hand** from `CF1` in the other dataset, as its definition says. `check_dependence.py` cannot see it.
5. **`LP3` 0 is read from who sues**, as `compania_castilla` reads P from who is sued. The characteristic does not say whether a rule that partners sue in their own persons is evidence of absence or merely of the form's agency. I coded 0, low, and say so.

## 6. What to acquire next, and which cell it would move

- **Page images of *al-Mabsūṭ* 11** (Saʿāda edition, pp. 150–219). Every quotation and every coded absence needs them (CONTRIBUTING, "Reading a printed primary edition"). They would also settle the tension between p. 178, where inheritance of cash vitiates *mufāwaḍa*, and p. 185, where the inherited property «كَانَ ذَلِكَ لَهُ خَاصَّةً، وَتَبْقَى الْمُفَاوَضَةُ بَيْنَهُمَا», which may be an e-text or a transmission problem. Cells: all; no value is expected to move unless a quotation is wrong.
- **A printed edition of *Hilkhot sheluḥin ve-shutafin*.** Same use for *shutafut*; it would also confirm whether the e-text's vocalisation is the edition's.
- **Al-Shaybānī's *al-Aṣl*, *Kitāb al-sharika*.** The text al-Sarakhsī's chapter rests on, through al-Ḥākim's *al-Kāfī*. It could move `TS2` (low), `CF3` (low) and `CI3`/`CI4` (`.NR`) if it states a term, a rule for three or more partners, or a rule on alienating the interest.
- **A later systematic Ḥanafī statement** of the same doctrine. This is an exploration, not a claim about its content. It could move `AP1` and `CI3` if such a work ranks creditors or treats transfer, and `LR1`'s uncoded edge on one partner's suretyship for a third party (Abū Ḥanīfa against his companions, pp. 180, 195–196).
- **Maimonides chs. 6–8**, out of scope here. They would let MS decide whether the ʿisqa-type configuration of 5:3 («הַנּוֹתֵן מָעוֹת לַחֲבֵרוֹ לִקַּח בָּהֶן פֵּרוֹת לְמַחֲצִית שָׂכָר») belongs to *shutafut* or to a withheld form. That bears on `CI5` for *shutafut*, which rests partly on 5:3.
