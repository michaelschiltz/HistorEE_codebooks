# Coding notes: geniza-partnership-2026-12-03 (blind first coding of `geniza_partnership` and `geniza_partnership_alloc`)

Coded by `ai`. Model `claude-opus-5-5`. Effort `high` as the maintainer asked; the coding chat cannot see or set its own effort, so this is recorded, not verified. Done in one chat, 2026-12-03, inside `~/GitHub/_blind-geniza-partnership-2026-12-03` only.

## The record of the pass

- **Priors.** `proposed-of/PRIORS-geniza-partnership-2026-12-03.md`, sha256 `ed0ce755f5dc6cdcb137976c412808c6db9ffbc080e099111e24e22358dace0c`. The maintainer committed and pushed it as `records/PRIORS-geniza-partnership-filled-2026-12-03.md` and told the chat so before any source was opened. The chat cannot see the research-ledger entry and does not name it; the maintainer should add it here at application.
- **Deliverables in `proposed-of/`.**
  - `INSTANCES-geniza-partnership-2026-12-03.csv`: 67 rows, fields as RULINGS-amendments §2.
  - `INSTANCE-CHARS-geniza-partnership-2026-12-03.csv`: 483 rows.
  - `proposed-rows-geniza-partnership-2026-12-03-organizational_forms.csv`: 33 cells.
  - `proposed-rows-geniza-partnership-2026-12-03-loss_mitigation_forms.csv`: 10 cells.
  - The two `proposed-type-rows-...` files.
  - This file, `LOGBOOK-DRAFT-geniza-partnership-2026-12-03.md` and `COMMIT-MSG-geniza-partnership-2026-12-03.txt`.
  - `scripts/`:
    - `show.py` prints a document: edition 1 with numbered lines, every further edition as a word-level diff against edition 1, then every translation.
    - `recs/r<PGPID>.py`: one hand-written reading record per document.
    - `build.py` writes the two instance files from those records.
    - `code.py` derives the cells.
    - `types.py` writes the type rows.
- **Placeholder IDs.** OF-XXXX-01 to -33 and LM-XXXX-01 to -10.

### How the documents were read

- **Coverage.** All 67 were read in full. For each document, edition 1 was read line by line in the original. Every further edition was read through `show.py`'s word-level diff against edition 1, so every word in which it differs was read. Every translation was read in full.
- **Line numbers.** They count the text lines of each edition as printed, per side, from the first line of text; side headings and fragment headings are not counted. Where a file prints fragments separately, lines are counted per fragment.
- **`translation_used` is `n` throughout.** No reading of a cell-carrying passage depended on a translation. Translations were read to log divergences.
- **`scribe` is `.NR` throughout.** No document names its clerk as writer. A1 reads "the clerk who wrote the document where the document names him or he signs it". The signatories of a testimony are witnesses, and the chat could not tell from an edition which of them wrote the text. The signatories are recorded in `forum`. If MS reads A1 as "the first signatory", the field can be filled from `forum` mechanically.
- **Dates.** `date_standard` is the chat's own conversion: Seleucid year minus 311 (or 312, by month), Anno Mundi minus 3760, Hijri by the usual table. Precision is to year and season, not the day. Wherever the header's finding-aid date differs from the text (2127, 2180, 3802, 1774), the text is followed and the difference noted.

### Image checks (A8)

Two images were checked, at the passages where editions diverge on a reading that carries a cell:

- **PGPID 1103, recto l. 15.** Ed. 1 has אלמעאמל[ין, "with the counterparties"; ed. 2 has אלמעאמל[ה, "in the dealing". The image is abraded after אלמעאמל and does not settle it. 1103 is excluded from the RB1 count, which with it counted would be 13 instead of 12 `shared`. RB2 is not affected, since both readings give shared market loss.
- **PGPID 3430, recto l. 10.** Ed. 1 has אכתיארי "my choice"; ed. 2 has אכתיא[רה "his choice". The image appears to read אכתיארה, but the last letter is not certain, so it is excluded from MG2. Under either reading it is single-principal.

Two images of PGPID 2981 (T-S 10J27.3, leaves 1r and 2r) were also viewed, to place the "keys of the shop" note. They hold other texts on the same shelfmark: a betrothal deed, and a deed for Abraham b. Nathan. The leaf carrying the edited text was not located, and the instance's MG2 stays low. No other image was read.

This falls short of CONTRIBUTING §3's image check of every coded absence. That rule is written for OCR text layers of printed editions; these are scholars' digital transcriptions. Even so, no form-level `.NR` here has been checked against images, and the chat cannot read twelfth-century documentary hands from a 2000-pixel image with the reliability a coded absence needs. Each `.NR` rests on silence in the transcription of every assigned instance.

### Exposure after the priors (disclosed; not used as evidence)

- **Format checks.** To check the row and type-row formats, the chat read four `data.csv` cells each of `commenda_alloc` and `comanda_alloc` (MC1, RB1, PY0, VF1) and two of `compania_factoria_sevilla` (LP1, LP2). It also read the `key_source` of the `comanda`, `compania_factoria_sevilla` and `comanda_alloc` type rows.
- **What those rows told it.** They gave the siblings' PY0 (`.NA`), VF1 (`claimant-oath`) and RB1 (`capital-provider`). They also gave the ruling that the Catalan general obligation of goods is RB3 security (`comanda_alloc` RB3 `general-estate`), and the Seville row's LP2 `0` reasoning.
- **What the chat did with it.**
  - PY0 here is `.NA` on the same structural ground; the exposure is noted in that cell.
  - LP2 considered and rejected the Seville reasoning.
  - RB3 was not decided by the comanda ruling: the C8 question is put to MS instead.
- **A script run.** The chat ran `scripts/check_vocabularies.py` (read-only), whose errors named `qirad_alloc` and `isqa_alloc` as codes missing from the bundle. That confirms the priors' inference about the withheld rows; it gives no values.

## 1. What was coded, and on what evidence

- **Assignment.** 31 of 67 documents are assigned, forming 30 instances: PGPID 1421 is a dated note of the same arrangement as 2180 (C10).
  - Kinds among the assigned: 18 founding contracts, 4 drafts or notebook entries, 3 court records (3168, 3524, 5353), one release restating terms (1111), one declaration converting a joint purchase into a qirāḍ (2180, "other"), and four sheets combining acts (3084 and 8872 founding contract + release; 3445 draft + court record; 9290 other + founding contract).
  - The not-assigned are mainly releases that restate no terms (13), court records without terms (11), powers of attorney, wage and apprenticeship contracts, deposits and settlements.
- **Profit sharing.** Every instance gives the deciding party a share of the outcome: LR2 `coupled` 30/30, LR3 `1` in 28/30. The two `P`s pair a share with a fixed sum: a half-dinar in 2717, two dinars per boiling in 5335.
- **Loss.** Wherever a clause states both directions, loss follows gain: LR6 `symmetric`, 16 of 16. The working party in the capital-labour instances bears a defined share of the investor's capital loss: CF2 `P` in 6 of 6 that state it (1774, 2180, 2734, 2981, 3168, 3524), and RB4 `0` in the four that bear on it. This was not expected (see §3).
- **Allocation cells.**
  - Peril and market loss are borne by both sides (RB1 and RB2 `shared`).
  - Nothing prices peril (PR1 `0`).
  - The mechanism is allocation by contract (MC1).
  - The arrangement rests on private agreement (MG1 `contract`, MG4 `private-contract`).
  - The purpose is commercial (FP1).
- **Structure, where the instances divide.** CF1 is `0` by a hair (8 against 7 `P` and 5 `1`). MG2 is `single-principal` (15 against 8). TS2 is `fixed-term` (9 against 7 single-venture and 2 open). CI1 is `common`. CF3 is `bilateral`. These are the cells the split in §4 is about.
- **Cells resting on one to four instances, all `low`.**
  - AP3 `0` (1111: the partners assume the shop's debts beyond the known sum).
  - TS3 and CI2 `P` (2 of 4: exit before term at a stated price).
  - LR4 `1` (3 of 30: separate localities, journeys or agency business pooled and halved).
  - FP2 `1` (2719, a tax-farm concession).
  - FP4 `P` (3084, partners registered with a concession).
  - RB3 `real-estate` (5335).
  - VF1 `claimant-oath` and VF2 `mixed` (3524).

  Under S5 each of these is the mode of the instances that state it, because silent instances do not vote. MS may prefer to treat a value carried by 1 to 3 of 30 instances differently; the rulings do not provide for it, so it is flagged rather than decided.

## 2. What could not be coded, and why

The surviving part of a document is stated as `damage` in the instance file (16 none, 34 partial, 17 heavy over all 67; among the 31 assigned, 10 none, 14 partial, 7 heavy). No form-level absence below was checked against a page image (see the image checks above).

- **LP1, LP3, TS1, TS4, CI3, CI4, LR1, FP3 `.NR`.** No instance addresses the question. The question is one of default law, and C5 bars filling it.
  - Of the 30 instances, 10 survive without damage (1111, 2180, 2513, 2717, 2719, 2734, 2981, 3524, 5353, 9290). For these the silence is a silence of a complete deed.
  - The other 20 are partial or heavily damaged, and a clause on these points could stand in what is lost.
- **LP2, AP1, AP2 `.NR`, flagged C6/A11.** These have language but no state; see the cells.
- **LR5 `.NR`.** LR4 is 1 at the form level, but no instance says how the pooled outcomes move together.
- **CI5 `.TI`.** A 2:2 tie; S5 sends a tie on a nominal cell to MS.
- **CF2 `.NA`, by dependence.** At instance level it is `P` in 6 of 6; see §5.
- **AP4, MG3 `.NA`; PY0 `.NA`.** Structural inapplicability.
- **Undeterminable at instance level, because the relevant text is lost.**
  - Who contributed capital: 2405, 3084, 3096, 3430, 3451, 6430, 7842, 15739 (part).
  - The loss clause: 2094 (foot lost), 2601 (line ends), 3084 (right side), 4286 (subject in lacuna), 5351 (l. 16), 15739 (subject lost); coded `.IL` or not recorded.
  - Who works: 15739, 6430, 7842.
- **Images.** No page image was read for any of these absences except the two A8 passages.

## 3. Which of the chat's own priors were falsified

Quoted verbatim from the committed priors file.

- **Assigned count.** Priors: "My central guess is **40 assigned (60%)**, with a wide interval (30–50)." Result: 31 documents, 30 instances. Inside the interval, at its floor; the central guess was wrong.
- **Kinds.** Priors: "court records: testimony, depositions, claims between partners or with heirs, settlements | 20–30%". 14 of 67 (21%) are court records, inside the range. But only 3 court records are assigned: court records rarely restate terms.
- **Languages.** Priors: "A handful in Arabic script". One (31585), and it is not assigned.
- **CF2.** Priors: "| CF2 | `0`; `.NR` likely given C5 | low | **[leak-coincident]** A clause placing loss of the investor's capital on the working party in terms (ʿisqa half-loan, "capital guaranteed") → P or 1. |" **Falsified.** Six of six instances that state it put a defined share of the capital loss on the working party: half in 2180 and 2734, a third in 2981, 5/12 in 3168, a computed share in 3524, half of the total in 1774. Several also give the working party the larger share of profit and call the excess "the wage of their work" (2180, 2734, 3451). The prior followed the leaked qirāḍ/commenda pattern, not the documents. At form level CF2 is `.NA` by dependence (§5).
- **LR4.** Priors: "| LR4 | `0` | medium | **[leak-coincident]** A clause pooling profits or losses of separate ventures → 1. |" **Falsified** (low): three instances pool separate ventures' outcomes, and no instance states the contrary.
- **LR6.** Priors: "| LR6 | `symmetric`; if one-sided capital is modal, `upside-only` | low |". Held: symmetric. The leaked upside-only (qirāḍ) did not appear in any instance.
- **MG2.** Priors: "| MG2 | `collective`; single-principal possible | low |". **Falsified:** single-principal, 15 to 8.
- **CF1.** Priors: "| CF1 | `P` | low |". **Falsified,** narrowly: 0 by 8 to 7, with 12 of 20 asymmetric across `1` and `P`.
- **AP3.** Priors: "| AP3 | `.NR` | medium |". Falsified on one instance (0, low).
- **TS3.** Priors: "| TS3 | `.NR`; 0 possible | low |". Falsified: P (2 of 4).
- **CI2.** Priors: "| CI2 | `.NR`; P possible | low |". Held in the weak form: P.
- **FP2.** Priors: "| FP2 | `.NR` | medium |". Falsified on one instance (1, low).
- **FP4.** Priors: "| FP4 | `.NR` | medium |". Falsified on one instance (P, low).
- **RB3.** Priors: "| RB3 (security) | `general-estate` (aḥrayut charge on all property) or `none` | low |". Falsified as stated: real-estate on one instance. General-estate appears only through 15739's aḥrayut clause, which is flagged.
- **RB4.** Priors: "| RB4 (discharge on total loss) | `.NR` | low |". Falsified: 0 on four instances.
- **Held.** LR2, LR3, CI1, TS2, MG1, MG4, FP1, MC1, MB3, PR1, RB1, RB2, LP1-LP3, AP1, AP2, AP4, TS1, TS4, CI3, CI4, LR1, LR5, VF1, VF2 came out as the priors expected, or within the alternatives they named.
- **Split.** Priors: "My prior that I will propose a split is about 0.5. If it is proposed, I expect the split to fall on CF1, LR6, RB1 and RB2 and not on the WP2 cells." A split is proposed. It falls on CF1, CF2, MG2, CI1 and TS2. It does **not** fall on LR6, RB1 or RB2, which are the same in both variants, so that part of the prior is falsified.

## 4. Characteristics that did not fit the evidence, including at instance level

- **The form is two variants (S4 split proposed).**
  - **Variant A: both partners contribute and work.** CF1 0; 8 instances: 1103, 2601, 2719, 4286, 5353, 7252, 8872, 9290.
  - **Variant B: capital-labour.** CF1 1 or P; 12 instances: 1774, 2094, 2180, 2513, 2717, 2734, 2981, 3168, 3524, 5335, 5351, 9252.
  - **Unplaceable.** The other 10 cannot be placed because the contributions are lost or one-sided.
  - **Coherence.**
    - MG2: A collective 7 of 8; B single-principal 11 of 12.
    - CF2: B `P` 6 of 6, and it applies only in B.
    - CI1: A common 5 of 8; B common 6, none 6, a tie.
    - TS2: A fixed-term 4 of 5; B single-venture 5 of 8.
    - LR4: A `1` in 3; B none.
    - RB4: B `0` in 4; A none.
  - **Unchanged across the split.** LR2, LR3, LR6, RB1, RB2, PR1, MG1, MG4 and FP1.
  - **What the split would give.**
    - A: CF1 0, CF2 .NA, MG2 collective, CI1 common, TS2 fixed-term, LR4 1.
    - B: CF1 P (7 of 12; 1 in 5), CF2 P, MG2 single-principal, CI1 tie, TS2 single-venture, RB4 0.
  - **Rule.** The split criterion is the structure fields (C2), never the document's word: B includes deeds that call themselves shirka (1774, 2094, 2513, 2734, 2981), qirāḍ (2180, 3524) and ʿisqa under the rule of qirāḍ (9252).
- **CF1's modal-by-state rule hides the asymmetry.** 1 and P are both "asymmetric", but S5 counts them apart, so 8 symmetric instances outvote 12 asymmetric ones. This is a property of S5 on an ordered ternary, not of the evidence.
- **VF1's value set does not hold the neʾemanut clause.** Five instances make one party's word decisive by stipulation, as "two valid witnesses", often waiving the oath:
  - the investor (1774);
  - each partner (2601);
  - the managing partner (4286);
  - the worker on profit (2734);
  - a trust clause stated by one party only (3445).

  claimant-oath requires an oath or liability to one; none of the five values names a stipulated trust in either party. These instances were left without a VF1 state.
- **RB1's value set does not hold a holder rule.** In 8872, peril of roads and seas falls on whichever partner holds the funds, in a partnership where both supply capital and labour. The value set names roles (capital-provider, labour-provider); the chat coded `labour-provider` at instance level as the nearest. A value such as `holder` would be the repair, if more instances show it.
- **TS2 has no value for a horizon set by an internal condition.** 4286 runs "until our capitals are recovered"; coded `open` at instance level.
- **CI3.** 2719's bar on sub-partnership is not assignment; recorded, not coded.
- **AP1.** 5335's protection of the investors' capital from the managing brothers' personal creditors and from the sultan is a partition in members' favour, which AP1's definition sends to the note.
- **C4 scope words** were not used as liability evidence (5353 מתפאוצאן).
- **Visible only at instance level.**
  - Profit is often reckoned "after the capital is restored": 2513, 3168, 3451, 5351, 7252, 4286.
  - Working partners take an extra qīrāṭ as "the wage of their work", so that the profit share exceeds the loss share: 2180, 2734, 3451.
  - Family partnerships set unequal daily draws: 4286, 7842.
  - A deed names one arrangement by two legal systems' terms (9252: "by the law of ʿisqa, under the rule of qirāḍ").

## 5. Dependence and well-formedness problems noticed and not repaired

- **CF2 against CF1.** CF2's `applicability_on` CF1 makes CF2 `.NA` because the form-level CF1 is 0. The six instance-level `P`s therefore drop out of the row. The row's loss-sharing component (WP1: CF2, LR3) reads as if no working party ever bears capital loss, which the documents contradict. Not repaired. The split (§4) removes it.
- **The labour-party locator on AP3, LR1 and RB4.** These read at the labour-party where CF1 is 1 or P, and fall back to members where CF1 is 0. AP3 is coded at members from one instance (1111, CF1 not settled). RB4 `0` rests on four variant-B instances while the form-level CF1 is A's.
- **LR4 `1` with LR5 `.NR`.** This is well-formed, but LR4 rests on 3 of 30, all variant A.
- **CI5 `.TI`.** The token is not yet in the schema's `missingValues`, and the vocabulary sweep rejects it. It must be entered at application, or MS rules the tie otherwise.
- **S5 against CONTRIBUTING §4 on ties.** S5 says code `P` where allowed; CONTRIBUTING and CLAUDE.md say a tie is `.TI` and never `P`. No tie arose on a ternary cell, so the conflict did not have to be resolved here. It stands for the next batch.
- **RB3 and C8.** Whether an aḥrayut clause charging the whole estate is formulary (C8) or RB3 security decides between `real-estate` (1 instance) and a 1:1 tie. Flagged, not decided.
- **`source_lang`.** Judaeo-Arabic has no code in the enum (ISO 639-3 `jrb`). The cells carry `ar` with a note. Adding `jrb` would be the honest repair.

**Cells flagged for MS under C6 and A11:** LP2, LP3, AP1, AP2 in `organizational_forms`. Every assigned instance's designation of the arrangement or its fund is quoted at instance level under LP2 (state `.NR`), with property marked as a party's own quoted beside it where the deed does so (2513, 3084, 3524, 5335).

## 6. What to acquire next, and which cell it would move

- **The 20 held-back documents (S2).** Every low cell resting on 1 to 4 instances (AP3, TS3, CI2, CI5, LR4, FP2, FP4, RB3, RB4, VF1, VF2) and the split test.
- **Page images, read by someone who reads the hands.** For the A8 passages (1103 l. 15; 3430 l. 10), and for the lacunae that carry loss clauses: 2094 foot, 4286, 5351 l. 16, 15739 l. 16. These would move LR6 `.IL` instances and CF2.
- **The leaf of T-S 10J27.3 that carries PGPID 2981.** MG2 for that instance.
- **Goitein's source for the fuller 4286 text** (whether NS 325.11 was read or restored). LR3's ratio and LR6 in 4286.
- **Court records of disputes between partners over loss.** VF1 and VF2, now resting on one instance.
- **The Arabic-script deeds of partnership** tagged "muslim partners" or "non-jewish partners" that have editions. FP3 and MG4, which no instance here answers outside the Jewish courts' formulary.

## Divergences between editions, and between edition and translation

Logged as met. "Cell" names the cell or field the passage bears on.

### Between editions

| PGPID | Locus | Readings | Bears on | Disposition |
|---|---|---|---|---|
| 1103 | l. 8 | ed. 1 נתרכין / ed. 2 נתרבין | assignment, CI1 | l. 5 שרכה settles assignment; no effect |
| 1103 | l. 15 | ed. 1 אלמעאמל[ין כאנת] [ביננא] / ed. 2 אלמעאמל[ה] | RB1 (RB2 not affected) | A8: image abraded; excluded from RB1 |
| 1103 | after l. 19 | ed. 2 appends a passage on a widow's maintenance and a will | none | recorded |
| 2094 | NS J6, 8J4.11 | ed. 2 prints only 8J4.12 | all terms | terms rest on ed. 1 alone |
| 2127 | opening | ed. 1 lacks 8J4.8; ed. 2 prints it with the date | date | date from ed. 2 |
| 3084 | recto l. 3; l. 11; verso ll. 5, 6, 9 | ראס / בא / .א[; אק[אמה ראס אלמאל (restored) / אק[ / את[; אלמועטם / אלמעמול; נקצתה / . . תה; אשרט / אשרכו | LR3 restoration only | LR3 not affected (shares in all); not counted beyond that |
| 3430 | l. 10 | ed. 1 אכתיארי / ed. 2 אכתיא[רה / ed. 3 אכתיאר [ | MG2 | A8: image not certain; excluded |
| 3445 | verso ll. 7-9 | ed. 1 marks [[עלי אן לה תלת]] etc. as struck; ed. 2 prints עלי אן לה תלתי unmarked | LR3 fraction | the fraction is disputed under A6 anyway; LR3 = 1 not affected |
| 4286 | throughout | ed. 2 prints a far fuller text than ed. 1's lacunae (father's capital, draws, wedding, 2:1 shares, loss clause) | LR3 ratio, LR6 | LR6 `.IL`; ratio not used |
| 5351 | l. 16 | ed. 1 אן / ed. 2 או | CF2, LR6 | both `.IL` |
| 7252 | both | ed. 1 prints T-S 8J22.16, ed. 2 T-S 12.525; no overlap | all terms | terms rest on Weiss alone |
| 7959 | recto/verso | ed. 1 the recto release; ed. 2 a formulary for a power of attorney on the verso | none | different texts, recorded |
| 9294 | region | ed. 2 includes neighbouring notebook entries | none | recorded |

Minor orthographic or sigla differences without a cell (2111, 2126, 2367, 2417, 2511, 2601, 2717, 2718, 3096, 3168, 3173, 3423, 3439, 3451, 3524, 5335) are noted in each instance's `notes`.

### Between edition and translation

| PGPID | Locus | Edition | Translation | Bears on |
|---|---|---|---|---|
| 1103 | l. 15 | אלמעאמלין "counterparties" | "the work[ers" | RB1/RB2 locus |
| 1111 | l. 19 | אלמעאמלין | "(our) working-partners" | structure (implies partners) |
| 1774 | l. 2-3, l. 13 | 4846 AM; אעמל[הא] "that I work it" | 4852 [1092]; "we might invest it" | date; transacts/CF1 |
| 2094 | NS J6 l. 14 | לא כל פקד ולא כל צבר "no deferred payment, no credit" | "neither for any loss nor with any forbearance" | restrictions |
| 2126 | l. 14 | צחבה חסון "with/carried by Ḥassūn" | "a formal friend (ṣuḥba)" | none |
| 2432 | l. 5 | סאל ... ען שרכתה "asked about his partnership" | "invited Saʿāda to his partnership" | assignment (none here) |
| 2511 | l. 11 | אלמודע "the deposit" | "the declaration which their father swore" | none |
| 2513 | l. 15 | דון אבו סהל "not Abū Sahl's" | "aside from (the capital of) Abū Sahl" | CF1, capital_from |
| 2513 | ll. 32-33 | לא יכפי "not conceal" | "does not satisfy" | restrictions |
| 2719 | ll. 10-12 | loss clause present | translation 1 omits it (translation 2 has it) | LR6, RB1, RB2, LR4 |
| 2734 | l. 6 | ברהן "against a pledge" | "except Barhun" | restrictions |
| 3173 | l. 12 | תוסטא בינהמא גמאעה "a group mediated" | "a power of attorney" | none |
| 3439, 7968 | | חואלה "assignment of debt" | "bill of exchange" | none |
| 3524 | | consistent | | |
| 6683 | l. 7 | שראב "potions/syrups" | "medicine" | none |
| 7842 | l. 7 | נואיב "charges, levies" | "difficulties" | RB1 (read from edition) |
| 7959 | l. 5 | אצחבתה איאהא "I sent it with him" | "with which I partnered with him" | assignment (none here) |
| 8101 | l. 18 | אלמטבך "the (sugar) works" | "the kitchen" | none |
| 8946 | l. 5 | מפאוצה "a discussion" | "a partnership (mufāwaḍa)" | assignment: followed, it would have assigned a non-partnership |
| 9294 | l. 10 | דרהמין ונצף | "two dinars and a half" | none |
| 15739 | l. 17 | ברשותו שלר מ[...] "in the domain of R. M[...]" | "with the permission of m(aster) M[anṣūr" | exit |
| 5353 | l. 23 | the interlinear "if one dirham remained, it would be ours together" | "and we owe him a dirham" | LR6, LR4 |

The operator's warning is borne out: translations diverge from the editions at cell-carrying points in 1103, 1774, 2513, 2719 and 5353, and in 8946 at the point of assignment itself.

## Borderline assignments flagged for MS

| PGPID | Status | Why |
|---|---|---|
| 3200 | not assigned | common purse, both trade; text breaks off before any profit clause (A9 not met) |
| 4143 | not assigned | the profit passage is a biblical promise and a fixed sum |
| 8366 | not assigned | renewal with stated capitals; profit clause lost |
| 35686 | not assigned | "between us in halves" without its subject |
| 5353 | assigned | rests on a witness's report of the partners' words |
