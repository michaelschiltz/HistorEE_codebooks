# Notes: Lanfranco partnership census, coding, tomo II

Session 2 (tomo II: acts ≥ 917 and the 13 check items among them), 2026-12-15. The session-1 notes (`NOTES-lanfranco-census-coding-2026-12-14.md`) are a committed record and were not changed. As the prompt asked, this file finishes them: the tomo II record first, then the six answers the README asks for, computed over both tomi.

## Session record

- **Prompt.** Saved as `proposed-of/PROMPT-lanfranco-census-T2-as-received-2026-12-14.md`, sha256 `0c3c6263c8fda33e6171f7fefaf842485f379a3533a23311bec1ed96dfd7c83e`. I wrote the text into the file from the message as it reached me, ending it with one final newline. Whether the original also ended with a newline cannot be checked from here, so the hash is the hash of that file, not a proof of byte-identity. The file name carries the prompt's date (2026-12-14), but the session ran on 2026-12-15.
- **Before the folder was connected.** My first look found only the session's own empty working directory. I opened nothing on the maintainer's computer until this folder was connected.
- **Committed records read, not changed.** `README.md` (sha256 `4a0705f4…54f8`), the priors (`2e41edac…c419`, which matches the session-1 record), the session-1 notes (now `db0f6098…ea78`; the session-1 notes themselves explain why this differs from the hash printed at the end of session 1) and the T1 CSV (`04680d21…0b77`, which matches). I did not check these hashes against the repository, since that would need git or the repository.
- **Scope.** All 193 items with act number ≥ 917: 180 regest items and 13 check items.
- **Saving.** The T2 CSV was written into `proposed-of/` after 30, 50, 70, 90, 110, 130, 151, 175 and 193 rows. Three intervals exceeded the twenty acts the prompt asks for: the first (30 rows), 130→151 (21) and 151→175 (24).
- **Sources used.** Only this folder: `README.md`, `PRIORS-TEMPLATE.md`, `templates/`, `sources/` and the three committed records in `proposed-of/`. To check whether the abbreviated pro libra clause occurs in tomo I (it does not; convention 1 below), I also searched the tomo I `act.txt` files. No other folder, repository, note collection or web page was opened, and nothing was searched on the web.
- **Tools.** Tesseract on the maintainer's machine ran at about 45 s a page. I therefore copied the 148 tomo II page images and the 193 `act.txt` files read-only into the session's cloud workspace, and ran the OCR (for line numbers) and the quote matching there. Nothing from that scratch space is part of the hand-back.

## How I read

- **Order.** I read every act first in the text layer. I joined soft-hyphenated words and set the recurring formulas apart (the return clause, the quarter-profit clause, the pro libra clause, the licence and the closing penalty), so that any non-standard clause stood out. Then I read every act on its page image(s). Each of the 148 tomo II page images in the bundle was opened at least once, along with enlarged crops where the print is damaged or skewed (1645; 1772–1773). `image_checked = y` on all 193 rows.
- **Evidence.** As in session 1, the regests and the editors' notes were not used as evidence of roles, terms or destinations. Editors' notes on cancellation, postillas and interlinear additions are reported in `notes` as facts about the manuscript, after checking on the image which act each one is keyed to.
- **Quotes.** I built quotes from the text layer, corrected against the image: misread letters fixed, numerals read on the image and capitalised (.LXXXXV.), and letter-spaced words closed up. The deciding words of every quote were checked on the image. A small letter-level slip in a non-deciding word of a long quote cannot be ruled out. Bracketed restorations and '(sic)' forms are kept as printed.
- **Locators.** `p. <printed page>, l. <line>` marks the line where the quote begins, with `ll.` where it runs on. Lines are counted as in session 1: from the first line below the running head, counting regest lines and marker lines ('6].', '[II, 1. fo. …]') and excluding footnotes. Each locator was found by matching the quote's opening (or closing, for `ll.`) against the OCR lines of the act's own span. Before matching, I dropped OCR noise lines (stray marks, bleed-through, split running heads) on pp. 11, 38, 57, 142, 143, 185, 227, 266, 270, 275, 344, 356 and 360, and checked that no page had a dropped or merged print line. I set the following locators by hand from the image: p. 270 (1561, 1562), which is skewed with defective OCR; p. 300 (1641), damaged at the left margin; and pp. 301–302 (1645), where the heading is damaged. FORM's locator sits in square brackets at the end of `FORM_quote`, as in session 1.
- **`printed_pages`** gives the pages the act actually occupies. For 31 items the bundle's list includes a page the act does not reach, and `notes` says so.
- **`date_as_read`** gives the act's own dating clause. Where the act says only 'predicto die', the regest date follows in brackets as a finding aid.

## Conventions I adopted in tomo II (in addition to session 1's twelve, which I followed)

1. **The abbreviated pro libra clause.** In the 1225–1226 register the notary usually writes only *Simul debent implicari etcetera*, sometimes *Simul debent implicari.* (1574, 1650) or *Simul debent implicari in reditu etcetera* (1722). The README says to code an abbreviated entry as written, and what is written does not say that the trading party's own goods travel with the capital. So OG1 is `not-stated` and the row is flagged `abbreviated`. This applies to 103 tomo II partnership rows (101 in 1225–1226, 2 in 1216). Where the full clause is written (*Simul debent implicari et pro libra … cum aliis que porto*, or its variants *in reditu*, *separatim … communiter expendere*, *communiter lucrari pro libra*), OG1 is `alongside`, as in session 1. The clause never appears in tomo I, so this convention is new. A reader who expands *etcetera* to the full house formula would code those 103 rows `alongside`, and the effect is large (see answer 1).
2. **Ship shares as capital.** Where the capital is, or includes, a share of a named ship (an *octena taride*, *loca navis*, a *quinta galee*, a *quarterium navis*), OG2 is `sea` under session-1 convention 8 (a ship named), even when the destination alone would be `not-stated` (Provence: 1389, 1427, 1507; the Principato: 1557). See 1379, 1455, 1460, 1529 and 1642.
3. **Mainland destinations** with no ship and no *postquam de portu Janue exiero* stay `not-stated` (session-1 convention 8): Naples, Pisa, Provence and Arles, Montpellier, Marseille, the Maremma, the Principato and the Riviera (1071, 1495). *in Alamania* (1440) is coded `land` as an inland destination, like the inland fairs in tomo I.
4. **Capital invested in the agent's own goods** (*implicitas in nave et in alia mea implicita*, 1553; *que sunt implicite in mea implicita*, 1634) is `alongside`, like *implicitas cum meis* (act 863 in tomo I).
5. ***in societate* with only the investor contributing** (1314, 1473, 1495, 1672, 1675, 1728) is OG1 `not-stated`, as in tomo I (441, 472). The true societates (969, 1440, 1642) are `joint-stock`.
6. **Return clause missing.** An entry with only *ad quartam proficui* and no return clause has FORM `none` and is flagged `abbreviated` (1032, 1033, 1094, 1095, 1097), as act 262 in tomo I.
7. ***dare et consignare* with no term and with profit as its object** (969) is read as an accounting duty (`bring-back`), not a promise to pay. It differs from act 383 in tomo I, where the promise is at a term.
8. **A surety for the agent's performance** (1610: his stepmother as *principalis debitrix* that he will observe 'predicta omnia') guarantees the act's terms, not the capital against loss, so LN1 stays `not-stated`.
9. **A carrier other than the person acknowledging.** Where the person acknowledging has the capital carried by another (1412, sent by Obertus de Gavio; 1668, carried by Obertus de Molino), the carrier is taken as the trading party. In 1412 the pool clause names the carrier's goods (*cum aliis rebus quas ipse portat*), so it is coded `alongside`.
10. **Internal 'Item'.** A second capital acknowledged inside the same act (1389, 1556) is part of that act, not a continuation. No tomo II item is drafted *Item*, *similiter*, *eodem modo* or *ut supra* under an earlier act, so `continuation_of` is empty throughout.
11. **Illegible check items** (1772, 1773). LN1 and OG1 are coded `.IL`. FORM, PC and OG2 have no illegible state and are left blank. The items are not flagged `not-a-partnership`, since that is not known.

## What the check items turned out to be (tomo II)

Of the 13 check items, 5 are partnerships, 6 are not, and 2 cannot be decided.

| Kind | Acts |
|---|---|
| Partnerships | 1094 (Outremer), 1170 (shop), 1183 (Outremer), 1255 (Corsica and Sardinia), 1645 (Bougie) |
| Debt for goods | 1013 |
| Dowry quittance and antefactum | 1327, 1781 |
| Forward sale of barley | 1424 |
| Quittance of a legacy | 1685 |
| Exchange loan on Milan | 1740 |
| Illegible (water-damaged Appendix, p. 357) | 1772, 1773 |

All 13 were found on the image by their printed headings. Three of the headings are defective in print: 1424 is printed '1224.', 1645 has the agent's name lost, and 1772 and 1773 have dots for the regest. The editors cannot say whether 1773 is one document or two.

## What was hard

- **The abbreviated clause** (convention 1). This was the one judgement in tomo II that moves a whole column. Its effect is reported both ways below.
- **Damaged and skewed print.** p. 270 is skewed, and the text layer is jumbled there. The left margin of 1641 (p. 300) is damaged. 1645 and 1772–1773 are partly lost.
- **Footnote attribution.** The editors' notes are numbered by page and often sit under the next act (on p. 56 under 1036, which belong to 1034–1035; on p. 253 under 1520, which belong to 1519). The marginal voiding clause printed under 1579 belongs to 1577. Each cancellation reported in `notes` (18 items) was checked against the reference mark in the act.
- **Dates.** Some dating clauses disagree with the regest: 1389 reads '.xiiii°.' (regest 15 May); 1411 reads '.xxviii°.' (regest 29 May); and the regest of 1585 gives 9 September for an act among those of 29–30 September. The act's own reading is given.

## Acts I am unsure of

- **969:** FORM `bring-back` on *dare et consignare* with no term (convention 7). The traders' *salvare et custodire* is a duty of care.
- **971:** a promise to take whatever the nephew hands over *in societatem*. Capital unspecified; OG2 `not-stated`, because the Ceuta voyage is the investor's.
- **1016:** ten pounds at the agent's fortune, ten at the investor's, the first ten being a gratuitous loan. LN1 `shared`, FORM `explicit-peril`, OG1 `alongside` (the loaned half is the agent's own money). One row covers what is really two contracts.
- **1071:** *ad fortunam tuam atque meam* with no shares: LN1 `shared`, though the shares are unstated.
- **1412, 1668:** the trading party is a carrier (convention 9).
- **1419:** called *in accomendatione*, but there is no trade, only *reddere* at a year: flagged `not-a-partnership`, LN1 `agent`, FORM `debt`.
- **1440:** *in Alamania* coded `land`. The act does not say *per terram*.
- **1455:** capital in a fifth of a galley the agent is building. OG1 `not-stated`: whether he owns the other shares is not said.
- **1495, 1071:** Riviera trade coded OG2 `not-stated`. 1495's *in terra ista* would point to `land`.
- **1550:** *in accomendatione et in custodia*, kept *separatim*: OG1 `not-stated`.
- **1553, 1634:** OG1 `alongside` on investment in the agent's own goods (convention 4).
- **1389, 1427, 1507, 1557:** OG2 `sea` only because a ship share is part of the capital (convention 2).
- **1772, 1773:** undecidable.
- **The 103 rows under convention 1.**

## Tomo II tallies

Of the 180 regest items, 179 are partnerships (1419 is not). Of the 13 check items, 5 are partnerships. So 184 partnerships are coded: 35 from the 1216–1217 register (acts 917–1327) and 149 from the 1225–1226 register (acts 1336–1763).

| Variable | Counts (n = 184) |
|---|---|
| LN1 | not-stated 182, shared 2 |
| FORM | bring-back 177, none 5, explicit-peril 2 |
| PC | no-clause 182, no 2 |
| OG1 | not-stated 127, alongside 54, joint-stock 3 |
| OG2 | sea 144, not-stated 31, land 9 |

OG1 by register: in 1216–1217, alongside 20, not-stated 14, joint-stock 1 (only 2 rows under convention 1). In 1225–1226, not-stated 113, alongside 34, joint-stock 2 (101 rows under convention 1). If *etcetera* is expanded, tomo II OG1 becomes alongside 157, not-stated 24, joint-stock 3.

Eleven tomo II partnerships are gratuitous (*gratis*). By my count of the `investing_party` field, a woman is among the investors in 61 of the 184.

## The six answers (both tomi)

### 1. What was coded, and on what evidence

All 389 items: 196 in tomo I, 193 in tomo II. 359 are partnership contracts. Of the 354 regest items, 352 are partnerships (307 and 1419 are not); of the 35 check items, 7 are (642, 793, 1094, 1170, 1183, 1255, 1645). 28 items are not partnerships, and 2 (1772, 1773) cannot be decided. The evidence is the Latin acts as read on the page images, with every deciding passage quoted and located by printed page and line. The regests and the editors' notes were used only to find acts and to report facts about the manuscript.

| Variable | Counts, both tomi (n = 359) |
|---|---|
| LN1 | not-stated 345 (96%), agent 7 (2%), shared 6 (2%), investor 1 (0.3%) |
| FORM | bring-back 335 (93%), explicit-peril 14 (4%), none 6 (2%), other 2 (1%), debt 2 (1%) |
| PC | no-clause 345 (96%), no 14 (4%), yes 0 |
| OG1 | alongside 182 (51%), not-stated 166 (46%), joint-stock 9 (3%), both 2 (1%), none-carried 0 |
| OG2 | sea 273 (76%), not-stated 53 (15%), land 33 (9%) |

With *etcetera* expanded (convention 1), OG1 is alongside 285 (79%), not-stated 63 (18%), joint-stock 9, both 2.

The two sea loans in tomo I (649, 838) are the only items with PC `yes` (PCT investor, PCP agent). Both are flagged `not-a-partnership`, so neither enters these counts.

In substance, the census shows Lanfranco's partnerships as overwhelmingly bring-back *accomendaciones*, almost all for a quarter of the profit. They leave the loss of the capital unallocated in words, and almost all go overseas: Ceuta, Bougie, Tunis, Sicily, Sardinia, Outremer. Express peril or guarantee clauses (14), debt forms (2) and true societates with joint stock (11, counting `both`) are rare. The joint-stock societates are from 1203, except three in tomo II (969, 1440, 1642). In tomo II only 1016 and 1071 allocate peril, both in 1216.

### 2. What could not be coded, and why

Every row was read on the image (`image_checked = y` on all 389), so every absence below is a claim about the act, not about the text layer. In session 1, the opening or closing lines of eleven tomo I acts lay on pages that were not opened. The session-1 notes record that none of those lines decides a state.

- **LN1 `not-stated` (345) and PC `no-clause` (345).** No loss or peril clause, read on the image in every case.
- **OG1 `not-stated` (166).** For 63 rows the act says nothing on the point, read on the image. For 103 tomo II rows the clause is written but abbreviated to *etcetera* (convention 1). This is an absence of writing in the register as edited, not of legibility.
- **OG2 `not-stated` (53).** Open destinations, or mainland destinations with no ship named (convention 8), read on the image.
- **`.IL` (2 items, 1772 and 1773).** The deciding passages are illegible on the image, from water damage that the editors report. Whether these are partnerships cannot be decided. FORM, PC and OG2 are blank for them.
- **Blank variables for the 28 non-partnerships.** Not applicable, read on the image. Three are coded on what they say: 307, and the sea loans 649 and 838 in tomo I. In tomo II, 1419 is coded LN1 `agent` and FORM `debt`.
- **Amounts lost in lacunae** (1302, 1584, 1652, 1645; the agent's name in 1645). No variable depends on them.

### 3. Which of my own priors were falsified

- **Partnership count, regest items.** Predicted 330–345 (central 338); found 352. Falsified: the regests are more reliable than I assumed, and only 307 and 1419 are mislabelled.
- **Partnership count, check items.** Predicted about 12 (range 6–30); found 7, with 2 undecidable. Inside the range at its low end, below the central estimate. Consistent with the 'random with respect to act type' reading.
- **LN1.** Predicted investor 15%, agent 8%, shared 4%, not-stated 73%; found 0.3%, 2%, 2% and 96%. Falsified, investor most of all.
- **FORM.** Predicted bring-back 60%, explicit-peril 15%, debt 8%, other 7%, none 10%; found 93%, 4%, 1%, 1% and 2%. Bring-back being the commonest is confirmed; the shares are falsified.
- **PC.** Predicted yes 3%, no 15%, no-clause 82%; found yes 0% among partnerships, no 4%, no-clause 96%. Falsified.
- **OG1.** Predicted joint-stock 28%, alongside 14%, both 3%, none-carried 2%, not-stated 53%; found 3%, 51% (79% with *etcetera* expanded), 1%, 0% and 46% (18%). Falsified. The not-stated share is close to my prior only because of convention 1. Societates are about 3%, not the 30% I expected.
- **OG2.** Predicted sea 75%, land 13%, not-stated 12%; found 76%, 9% and 15%. Roughly confirmed.
- **Hardest variable: OG1.** Confirmed, but for a different reason. The `joint-stock` / `alongside` line hardly arose. The difficulty was the abbreviated clause in tomo II and the many silences that had to be read on the image.
- **Continuations at 10–15%.** Found 0. Falsified.
- **`.IL` under 2%, mostly in tomo I.** Found 2 of 389 items (0.5%), both in tomo II. The rate holds; the location is falsified.
- **Destinations.** Predicted a minority to the Champagne fairs. There are none in tomo II, and one German venture (1440). The overseas destinations are as expected, though weighted to Ceuta, Bougie, Tunis and Sicily in 1225.
- **Profit splits.** The quarter in accomendaciones is confirmed. In the societates, profit is halved, but the capital ratio is 1:1 (969, 1440) or 2:1 (1642), not uniformly 2:1.
- **Women and family investors.** Confirmed: a woman is among the investors in about a third of the tomo II partnerships (61 of 184 by my count).

### 4. Any state that did not fit the evidence

- **No `.IL` state for FORM, PC or OG2.** 1772 and 1773 are left blank on those variables.
- **No LN1 state for fault-based liability.** In tomo I, 326 and 338 were coded `not-stated` with FORM `explicit-peril`.
- **LN1 `shared` for a peril put on both parties without shares** (1071). The table speaks of pro rata or fixed shares, and neither is stated.
- **No OG1 state for a pooling clause abbreviated to *etcetera*** (convention 1). The README's `abbreviated` flag carries the doubt, but the state must still be one of the five.
- **`joint-stock` versus a *societas* to which only the investor contributes** (convention 5). The word *societas* does not make the stock joint.
- **One row for a mixed act.** 1016 combines a half accomendacio and a half gratuitous loan in one act. In tomo I, FORM had to take one state for guarantee clauses (session-1 convention 1).
- **OG2 when the only sea evidence is a ship share in the capital** (convention 2).
- **Trading party when a carrier other than the person acknowledging trades** (1412, 1668).

### 5. Any problem noticed and not repaired

- **The bundle's selection.** On bundle pages I saw at least six acts whose regests name an *accomendacio* contracted but which are not bundle items: 1168, 1169, 1171, 1172 and 1173 (pp. 109–110) and 1631 (p. 296, wholly cancelled by the notary). The README says the 354 regest items are acts whose regest names an accomendacio or a societas contracted. It does not say they are all such acts. I opened only the pages in the bundle, so there may be more. Any reading of these counts as a census of Lanfranco's partnerships depends on this.
- **Comparability between the tomi depends on convention 1.** The abbreviated clause occurs only in tomo II, and almost only in 1225–1226. The OG1 shift between the tomi is therefore partly a drafting effect and partly a coding effect.
- **Saving every twenty acts.** Three intervals exceeded twenty acts (see Session record).
- **The prompt file's final newline** cannot be shown to match the original (see Session record).
- **The session-1 notes record** that after the tomo I hand-back the coder opened the HistorEE_codebooks repository and saw the file names of the bundle's selection, manifest and scripts records. This session inherits that knowledge only through those notes; I opened nothing outside this folder. The tomo II pass is blind to the extent described there and here.
- **The README says the notes are 'started in the first session, finished in the second'.** As the prompt asked, I wrote a new file, so the notes for this census are now two files.
- **Quotes** were built from the text layer and checked on the image at the deciding words (see How I read).
- **31 tomo II items** have bundle page ranges that include a page the act does not reach.

### 6. What I would read next

- **The register itself.** The Lanfranco cartulary in the Archivio di Stato di Genova, *Notai antichi*, at the folios the edition cites (registers II, 1 and II, 2). This would show whether *Simul debent implicari etcetera* is the notary's abbreviation or the editors'; convention 1 turns on that. It would also show whether fo. 3r of register II, 1 (acts 1772–1773) yields more under ultraviolet or a better image than the print.
- **H. C. Krueger and R. L. Reynolds' introduction** to *Notai liguri del sec. XII e del XIII* VI, on Lanfranco's abbreviations, the two registers and the Appendix.
- **The bundle's selection record**, to settle the first problem in answer 5. That is the maintainer's call, since it lies outside this folder.
- **R. Doehaerd, *Les relations commerciales entre Gênes, la Belgique et l'Outremont*** (nos. 411, 414 and 415 are cited by the editors for 1441, 1521 and 1577), for the northern links of the 1225 *accomendaciones*.
- **The other volumes of *Notai liguri*** (e.g. Giovanni di Guiberto, 1200–1211), to see whether the full pro libra clause and the 1225 *ad quartam proficui* entries without a return clause are Lanfranco's habits or Genoese ones.
