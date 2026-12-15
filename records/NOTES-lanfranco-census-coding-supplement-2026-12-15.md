# Notes: Lanfranco census, tomo II supplement (96 items), coding session 2026-12-15

Bundle: `_blind-lanfranco-supplement-2026-12-15`. Priors committed before any source was opened (repository commit `ca48eeef…`, priors sha256 `952a4d7b…d32b4`, matched before `sources/` was opened). Rules: this bundle's `README.md`; conventions: `CONVENTIONS.md` (session 1, twelve conventions; session 2, eleven). Output: `INSTANCES-lanfranco-census-T2S-2026-12-15.csv`, 96 rows.

## What the bundle turned out to be

95 of the 96 items are a nearly continuous run of the 1216 register, 13 September to 20 November 1216 (acts 1103–1293, printed pp. 85–160, the edition's "II, 2", fos. 49–70). The remaining item is act 1631 (20 October 1225, p. 296–297). All 96 are *accomendaciones* or one *societas* (1260). No item is a receipt, sale, loan or other non-partnership. No item is a continuation, and no two items are the same act.

## How I read

- **Order.** For every act I read the text layer (`act.txt`, own section only), then the act on the page image(s). I read every page on which a sampled act falls: 59 images, of which p. 93 holds no sampled act. Regests and editors' notes were not used as evidence of roles, terms or destinations. Editors' notes on interlinear additions, postillas and cancellations are reported in `notes` as facts about the manuscript, after checking that the note number stands at that place on the image.
- **Image check.** `image_checked = y` on all 96 rows. Every `not-stated` and `no-clause` was read on the page image: all LN1 and PC codes (96 each), and 49 OG1 and 5 OG2 codes. For PC, I read the whole act on the image for any peril, risk, guarantee, *salvum*, *dampnum*, *culpa*, *sana eunte nave* or *maiore parte* clause. None occurs in any of the 96 acts. A text-layer search for the same words agrees: the only hits are names (*Clavari*, *Barbavaria*).
- **Locators.** `p. <printed page>, l. <line>` (multi-line `ll. a–b`; across a page break `p. x, l. a – p. y, l. b`). Lines are counted as in session 1: from the first line below the running head, counting regest lines and marker lines (`6].`, `4].`, `[II, 2. fo. 55r.].`), excluding footnotes and the sheet signature (*Lanfranco (II) 7.*). For each page I counted on the image the first and last line of each sampled act's portion, and recorded where an act crosses a page. The text layer's own line breaks match the printed lines one for one. I aligned each act's text-layer lines to those counts after removing footnotes, running heads and stray markers, and checked that every segment's length equals the image count. All 96 acts (116 page segments) matched. Each locator was then derived from the line on which the quoted words begin (and end). FORM's locator is appended to `FORM_quote` in square brackets, as in session 1.
- **Where the text layer and page differ in line structure.** Marker run into the first line of the act: 1107, 1113. Marker moved into the middle of the act along with the previous page's footnotes: 1176. In all three the marker is counted where it stands on the page. *Ultramare* misread *ramare*: 1194.
- **Quotes** are taken from the text layer's lines within the located span, then corrected to the image. That means joining hyphenated line breaks, dropping footnote numbers and folio markers, and correcting the layer's misreadings: *luerari* → *lucrari*, *porlo/poito/portò* → *porto*, *implicali* → *implicari*, *iu tuam* → *in tuam*, *lui certi* → *tui certi*, *ei lucrari* → *et lucrari*, *liveram/riverain* → *riveram*, and others. Numerals were typed from the image (1187 *.LXXVII½.*, 1192 *.LX.*, 1260 *.XX.*). Editorial supplements in round brackets and the edition's *Sic!* readings are kept as printed: 1188 *de(bent)*, 1213 *(nuntii)*, 1214 *(cum)*, 1152 *tototo*, 1159 *potestatestatem*, 1171 *implicari implicari*.
- **`date_as_read`** gives the act's own dating clause. Where the act says only *predicto (loco,) die (et hora)*, the regest date follows in brackets as a finding aid, not as evidence. The regest of 1118 has no date, and the brackets say so.
- **`printed_pages`** are as read on the images, not as listed in `act.txt`. `act.txt` names one page too many for ten acts, which in fact end on the first page: 1114, 1120, 1123, 1129, 1149, 1160, 1182, 1240, 1290, plus 1200, which ends at p. 121, l. 7. All are recorded in `notes`.
- **Parties.** `investing_party` and `trading_party` are given in Latin, nominative, from the act. Where the acknowledgement is made to someone other than the owner of the capital (a husband, a wife, a brother), both are named: 1107, 1202, 1204, 1210, 1214. Where the investor declares that part of the capital belongs to a third person, that is noted: wife (1109, 1118), sister (1260), brother-in-law (1185, 1200), a monastery (1269), nephews (1179). In 1200 the act names Johannes Burdonus as the party addressed, with the money Johannes Castanea's; the regest's counterparty is Castanea and was not used.

## Conventions I adopted where the README and CONVENTIONS.md leave a choice

1. **The short form: no return clause.** 27 surviving acts in the 1216 register have no return clause. They have the destination with *ad quartam proficui* and then, as the case may be, the pro libra clause (full or abbreviated), the licence and the closing penalty. Tomo II conv. 6 covers entries with only *ad quartam proficui*. I extend it to these: FORM `none`, flagged `abbreviated`. LN1 is `not-stated` and PC `no-clause`. For these rows `FORM_quote` gives the destination-and-profit clause where the return clause would stand, and `LN1_quote` the closing penalty (*Que omnia promitto … sub pena dupli*), the only promise in the act. With act 1631 (convention 10) FORM `none` covers 28 rows. The pattern is regular, not accidental:
   - every surviving short-form act puts *ad quartam proficui* in the destination sentence;
   - every act with a return clause puts the quarter in *unde extracto capitali quartam proficui debeo habere* instead;
   - in two short-form entries the return clause has been added interlinearly (1113 *in potestatem tuam vel uxoris tue redigendi*; 1220 *Capitale … reducere*, with *promitto … proficui*).

   I read this as a house abbreviation, not a different contract. See answer 4.
2. **An interlinear return in gerund form** (1113 *redigendi*) counts as `bring-back`.
3. **A declaration that part of the capital belongs to a third person** (the investor's wife, sister, brother-in-law, nephews, a monastery) does not bear on OG1. Only the trading party's own goods count.
4. **A declaration that the trading party carries goods of his own** (*Et confiteor quod porto lib. … meas proprias / mihi proprias*: 1187, 1192) is `alongside`. Both acts also have a pro libra clause.
5. **Exchange-rate clauses** (*que sunt mutuate ad rationem bisantiorum …*, 1195; *mutuate in communi ad rationem unius uncie auri … solvende in Siciliam*, 1212; *mutuate ad rationem bis. .IIII. miliarensium per libram*, 1292) are read as converting the capital into overseas money. They are not loans and not promises to pay, so FORM is not `debt`. They decide OG1 only when joined to *cum meis* or a pro libra clause (1212 has one).
6. **Delivery to the investor's agent overseas** (1173: *quas promitto ibi dare … Idoni Turgio*; only if Ido is not found does the agent trade and bring back) is FORM `other`. The *dare* has no term and its object is the delivery of the coin to the investor's own man, not repayment, so it is not `debt`, and LN1 is `not-stated`. The alternative reading is `bring-back`.
7. **A payment order out of the proceeds** (1293: *Pretii quorum debeo dare pro te Tunesim Armanno … bis. .V½. mundos. Residuum debeo portare negotiatum*) is not a promise to repay the capital. FORM is `bring-back` on the full return clause.
8. ***Simul sunt implicite et separatim debent implicari*** with no *cum aliis que porto* and no pro libra (1172) is `not-stated`. It does not say with whose goods the capital is invested.
9. ***navis in qua vado*** (1259, 1265: *in Maritimam et inde quo navis in qua vado ierit*) counts as a ship named under session-1 conv. 8, so OG2 is `sea`, although the Maremma alone would be `not-stated`. 1269 is `sea` on the ship share (tomo II conv. 2). The Maremma acts with no ship (1240, 1253, 1260) are `not-stated`.
10. **An unfinished, wholly cancelled act** (1631, breaking off at *promittens…*) is coded on what is written: FORM `none`, LN1/OG1/OG2 `not-stated`, PC `no-clause`. It is flagged `abbreviated` because no flag exists for an unfinished act. It is not flagged `not-a-partnership`, because what is written is an acknowledgement *in acommendatione*. That it is also a quittance is said in `notes`.
11. **Paired and repeated acts are not duplicates** (session-1 conv. 11). Reciprocal pairs with roles reversed: 1141/1142, 1151/1152, 1212/1213. 1164/1165 give the same description and valuation of cloth to two different agents. 1259/1265 have the same parties, sum and destination, five days apart, with 1265 adding a licence to load on another ship.
12. **A *societas* with both sides contributing** (1260: *Cum quibus nomine societatis ponimus lib. .XX. pariter nostras*) is `joint-stock`. *in societate* with only the investor contributing (1120) is `not-stated` (tomo II conv. 5). In 1260 two parties acknowledge and Segnorandus carries; both are named as trading party.
13. **Investor-side licence clauses** (no lending to a *magnus homo* or *homo potens*, 1211, 1212), **food-and-clothing expense bars** (1113, 1240) and **procurations added to the act** (1176, 1205) are reported in `notes` and decide nothing.

## What was hard

- **Locators.** The text layer is good for letters and line breaks, but markers and footnotes are displaced in it. Locating reliably meant counting every page on the image and checking each act's segment length against the count.
- **FORM in the short-form acts.** The codebook's `none` is the only state that fits what is written, but it records an abbreviation as a substantive silence (answer 4).
- **OG1** was the variable needing most judgment, as predicted. The cases: *Simul debent implicari etcetera* against the full clause; *in reditu* and *separatim* variants; *cum meis* (1202, 1290); declarations of own goods; third-party shares of capital; 1172.

## Acts I am unsure of, and why

- **1172 (OG1):** *Simul sunt implicite et separatim debent implicari* (the last two words interlinear) implies a joint investment with something. Given the formula family, probably the agent's own goods, but the act does not say so. Coded `not-stated`; `alongside` is the alternative.
- **1173 (FORM):** `other` against `bring-back` (convention 6).
- **1259, 1265 (OG2):** `sea` rests on reading *navis in qua vado* as a ship named.
- **1202 (OG1, flags):** `alongside` rests on *impliciti cum meis in tarida nova*. The pro libra clause itself is abbreviated (*etcetera*) and the act is flagged `abbreviated`, though the state does not depend on the abbreviation.
- **1220 (FORM):** the return clause is interlinear and defective (*Capitale vero cum toto proficuo in potestatem reducere*, sic). Coded `bring-back`.
- **1631:** see convention 10.
- **1260 (trading party):** both acknowledging parties are bound *in solidum* and contribute, but only Segnorandus carries.

## The six answers

**1. What was coded, and on what evidence.**
- All 96 items, from the act text read on the page images, with deciding words quoted and located to page and line.
- **LN1** `not-stated` 96. No act allocates loss or peril, promises to pay the capital, or guarantees it.
- **FORM** `bring-back` 67 (*Capitale vero cum toto proficuo … in tuam vel tui certi nuntii potestatem reducere et consignare promitto* and variants), `none` 28 (27 short-form entries and the unfinished 1631), `other` 1 (1173), `debt` 0, `explicit-peril` 0.
- **PC** `no-clause` 96; PCT and PCP blank throughout.
- **OG1** `alongside` 46: the pro libra clause in full or in its *in reditu*, *separatim* and *simul sunt implicite* variants, *cum meis* (1202), *simul cum aliis que porto* (1290), and declarations of own goods (1187, 1192). `joint-stock` 1 (1260). `not-stated` 49: 38 with the abbreviated clause (*Simul debent implicari etcetera*, or *Simul debent implicari.* in 1271), 11 with no clause. `both` 0, `none-carried` 0.
- **OG2** `sea` 90 (Outremer, Sicily, Ceuta/Bougie, Tunis, Sardinia/Bonifacio, *postquam de portu Janue exiero* in 1131, ships named or ship shares in 1113, 1202, 1259, 1265, 1269), `not-stated` 5 (1109 *quo iero*; 1240, 1253, 1260 Maremma with no ship; 1631), `land` 1 (1120, draper's shop *in terra ista*).
- **Flags:** `abbreviated` 54 (28 FORM `none` + 26 with the abbreviated pro libra clause only); `not-a-partnership` 0; `duplicate` 0. `continuation_of` empty throughout.

**2. What could not be coded, and why.**
- Nothing is illegible: no `.IL` state was used.
- PCT and PCP are blank on all rows because PC is `no-clause` on all rows.
- 1631 is unfinished, so its FORM, OG1 and OG2 record that nothing was written, not what was agreed.
- For every absence the page image was read:
  - LN1 `not-stated` and PC `no-clause`: all 96 acts read on the image.
  - OG1 `not-stated`: all 49 read on the image. In 38 the clause is abbreviated (`abbreviated`); in 11 there is no sharing clause (1113, 1120, 1172, 1173, 1195, 1196, 1205, 1269, 1292, 1293, 1631).
  - OG2 `not-stated`: all 5 read on the image.
  - FORM `none`: all 28 read on the image. The return clause is absent on the page, not only in the text layer.

**3. Which of my priors were falsified.**
- **Spread of the items.** I expected them scattered across the cartulary. They are a single run of September–November 1216 plus one 1225 act. This falsifies the assumption on which every share in my priors rested.
- **Partnerships.** I expected about 90 of 96 and about 6 non-partnerships. All 96 are partnership contracts.
- **LN1.** I expected investor 4%, agent 6%, shared 2%. All three are 0; `not-stated` is 100%.
- **FORM.** I expected explicit-peril 11% and debt 3%; both are 0. I expected `none` at 7%, concentrated in 1225–1226; it is 29%, in 1216. `bring-back` at 70% is close to my 78% and is the commonest formula, as predicted.
- **PC.** I expected `yes` 2% and `no` 9%; both are 0.
- **OG1.** `alongside` 48% against 30%; `not-stated` 51% against 63%; `joint-stock` 1% against 5%. The direction I conditioned on a tilt toward 1210 acts was right, though the tilt was toward 1216.
- **Where the abbreviated pro libra clause sits.** I placed it in the 1225–1226 register. It is already pervasive in 1216: 38 of 96 acts.
- **OG2.** `sea` 94% against 62%; `not-stated` 5% against 32%; `land` 1% against 6%.
- **Continuations.** I expected 0–3; there are none.
- **Peril formulas.** I expected a few; there are none. Sea loans were expected among the items; none is in the bundle, although the same pages carry several sea loans (*cambium maritimum*) excluded by the regest filter.
- **Confirmed:** `bring-back` with a closing *sub pena dupli* as the commonest formula; OG1 as the variable needing most judgment; women as investors (23 of the 96 acts); the quarter of profit; gratuitous accomendaciones (1105, 1168); ship shares as capital (1269); text-layer garbling of numerals.

**4. Any state that did not fit the evidence.**
- **FORM `none` for the short form.** It records the notary's omission of the house return clause as if the contract said nothing about the capital's return. Two short-form entries had the return clause added interlinearly (1113, 1220), which supports reading the omission as abbreviation. A reader who expands the short form, as one might expand *Simul debent implicari etcetera*, would recode those 27 rows `bring-back`. I kept to the README ("code what is written") and flagged them.
- **LN1 `not-stated`** cannot distinguish silence in a full bring-back act from silence because the clause was left to a formula.
- **FORM for 1173**, a delivery mandate to the investor's agent overseas, fits no state; it is coded `other`.
- **The flag vocabulary** has nothing for an unfinished, cancelled act (1631).
- **OG2's strict mainland rule** codes the Maremma grain voyages (1240, 1253, 1260) `not-stated`. In 1259 and 1265 the same Maremma ventures are `sea` only because the ship is mentioned.

**5. Problems noticed and not repaired.**
- **`act.txt` errors** (the bundle's files were left unchanged):
  - page lists name one page too many for ten acts (convention list above);
  - the text runs on into act 1170 (inside 1169) and into the cancelled act 1183 (inside 1182);
  - markers are merged or moved (1107, 1113, 1176);
  - *ramare* for *Ultramare* (1194).
- **Regest errors, not used:** 1118 has no date; 1200 names Giovanni Castagna as counterparty where the act names Johannes Burdonus; 1201 has *Carignano* for the act's *Calignano*.
- **Coverage.** The bundle covers a run with gaps. Acts on the same pages whose regests also name an *accomendacio* are not in it: 1255 (p. 142); 1630, 1632 and 1634 (pp. 296–297). I assume they were in the earlier pass but have not checked, since I was confined to this folder. If they were also missed, the supplement is incomplete.
- **Pairs not resolved.** I have not established whether 1164 and 1165 describe two lots of identical cloth or one lot acknowledged twice. Nor have I established whether 1259 and 1265 are two ventures or a redraft.
- **No closing penalty** in 1176 and 1214, and in 1187 the penalty is interlinear. None of this changes a code, so it is reported, not repaired.
- **Residual locator risk.** The locators depend on my line counts. Each act's span was checked against independently counted start and end lines on the image, but a count error repeated at both ends of a segment would not be caught.

**6. What I would read next.**
- The register itself (the edition's "II, 2", fos. 49–70), to see whether the short-form entries were left for later completion: space left blank, marginal *etcetera*, a different hand or ink for the interlinear return clauses in 1113 and 1220.
- The sea loans interleaved with these acts on the same pages: 1102, 1111, 1126, 1128, 1130, 1140, 1143, 1144, 1146, 1150, 1157, 1175, 1208. The same people appear in them. Ansaldus de Lavania lends in 1150 and 1175 and invests in 1112, 1127, 1153 and 1172. Henrigatius de Saona lends in 1143 and is a party to the pair 1141/1142. Ingo Tornellus borrows in 1208 and is the agent in 1209 and 1210. They are where this register allocates sea risk (*sana eunte nave vel maiore parte rerum illius navis*). For a study of who bears loss, the accomendaciones of September 1216 cannot be read apart from them.
- The earlier pass's rows for 1255, 1630, 1632 and 1634, to confirm coverage and see how they treated the short form.
- Doehaerd, *Relations*, II, nos. 353–354, where 1165 and 1164 are published, for the cloth lots of Guizardus.
