# Notes: own-goods coding pass, 2026-12-14

Coder: Claude (blind pass). I worked only inside `~/GitHub/_blind-own-goods-2026-12-14`. I did not use Zotero, any other repository, the notes vault, memory, a claude.ai Project or web search. The chat came with the user's memory and project skills already loaded; I used none of them.

- Prompt as received: `proposed-of/PROMPT-as-received.md`, sha256 `4d41a5e9fa41e6ffae62cf5349c35ebbd2d7c4396996696bcfae5b22f678ec4d`. It is byte-identical to the bundle's `PROMPT-own-goods-coding-2026-12-14.md`.
- Priors: `proposed-of/PRIORS-own-goods-2026-12-14.md`, sha256 `e50b9f6c4996deef979043113ac4a1a950cca84fd56c0b493f5ab3c4e342aa71`. These were written before `sources/` was opened, and match the commit line the maintainer pasted (`b4fcfd9`).
- Instances: `proposed-of/INSTANCES-own-goods-2026-12-14.csv`, 91 rows with the header from `templates/`. I saved it after every ten acts.

## How I read

1. For each act I read `act.txt`. Where it holds the text layer of whole pages, I isolated the act named in its first lines. For the Geniza documents I read the edition, and the translation where the file has one.
2. I read the page image for every act except two, OG-12 and OG-73, whose images do not carry the act (see answer 5). For Geniza documents I rendered `images.pdf` and read the manuscript at reduced resolution. I cropped at higher resolution where the deciding words had to be checked (OG-46, OG-59, OG-75).
3. Quotes come from the page image wherever the text layer was garbled: the Cassinese numerals, the Venetian openings, the Barcelona two-column pages, OG-66. Quotes are in the edition's language. Square brackets are the editors'. I write `[...]` for my own omissions.
4. **Locators** give the printed page and the line counted from the first line of the act's own text on that page, leaving out the running head, the act number and the editors' regest. For Geniza documents they give the line of the edition named in the locator. I counted lines by eye on the images, so a locator may be off by a line or two. The page is always right.
5. I coded from the act, not from the headings. In three Barcelona and Marseille acts the editors' heading names a destination (Alexandria, Acre) that the Latin lacks. I coded those on the Latin alone (OG-30, OG-66, OG-76) and say so in the notes.

### Rulings I applied across acts

- **OG1, `alongside` vs `not-stated` with pro-rata clauses.** I coded `alongside` only where the act says the other goods or money are the trader's: "de suis", "cum rebus nostris", "comuni nostro", "comunibus implicitis meis", "res meas", "de mi soldada". A per libram or pro-rata clause over other goods the trader carries, which are not said to be his, stays `not-stated`, with the clause quoted and the `ambiguous` flag (OG-54, OG-55, OG-75). The README lists per libram reckoning as an example of `alongside`. If the maintainer reads that example as enough on its own, these three move to `alongside`.
- **OG1, societas held by the trader with the same or other partners** (Genoa: OG-04, OG-14, OG-90). The trader carries a commenda "ultra societatem quam habet cum eis" or "cum quibus habet societatem", and either invests separately with expenses per libram or puts his profit into the societas. I coded `alongside`, flagged `ambiguous`. None of these acts says what the trader put into the societas.
- **OG1, `joint-stock`.** I used this only where the trader's own money is counted into the capital under the act ("et de suis lib. ...", "de meo L l.", Masʿūd's ten dinars in the purse, Natan'el's fifteen). OG-72 is a salaried factor whose salary is pooled 1:1 with the principal's money in a joint 30,000 mrs. venture. I coded it `joint-stock`, flagged.
- **OG1, `none-carried`.** I used this only where the act says the trader puts in nothing of his own (OG-03, OG-26, OG-48) or has no share in the stock (OG-46). A clause that only bars trade for others is not enough.
- **OG2, `sea`.** I coded sea where the act names a ship, a port of arrival ("fecerit portum") or an overseas destination: Acre, Syria, Alexandria, Ceuta, Tunis, Bougie, Sicily, Cyprus, Constantinople, Romania, Beirut, the Indies. For Venetian colleganze, "per terram et per aquam" alone is a formula and does not decide. I coded `sea` where the act also names the muda (the convoy) or puts the capital "in periculo maris et gentis". The Venetian notaries change that risk clause for land business (OG-44, "ignis et latronum"). OG-61 rests on the risk clause alone and is flagged `risk-clause-only`.
- **OG2, `not-stated`.** I used this for destinations on the mainland coast that are reached from the place of contract by sea or by land (Naples, Montpellier, the Genoese Riviera), and for general "per terram et per mare" permissions (flag `terrain-formula`).
- **OG2, `land`.** I used this for a shop, workshop, money-changer's table or "salvas in terra infra Massiliam", for "negociandi in terra", for trade in Venice under fire-and-thieves risk, and for overland journeys from Barcelona into Aragon and Catalonia (OG-23, OG-67).

## Tallies

| OG1 | n | share |
|---|---|---|
| joint-stock | 13 | 14% |
| alongside | 16 | 18% |
| both | 0 | 0% |
| none-carried | 4 | 4% |
| not-stated | 58 | 64% |
| .IL | 0 | 0% |

| OG2 | n | share |
|---|---|---|
| sea | 52 | 57% |
| land | 22 | 24% |
| not-stated | 17 | 19% |

By edition (OG1):

| Edition | n | joint-stock | alongside | none-carried | not-stated |
|---|---|---|---|---|---|
| Genoa (Cassinese 20, Scriba 3) | 23 | 7 | 6 | 0 | 10 |
| Barcelona | 19 | 0 | 7 | 0 | 12 |
| Marseille | 16 | 1 | 1 | 0 | 14 |
| Venice | 15 | 0 | 0 | 1 | 14 |
| Cairo Geniza | 11 | 4 | 1 | 1 | 5 |
| Seville | 7 | 1 | 1 | 2 | 3 |

Five rows carry `not-a-partnership`: OG-19 and OG-80 are powers of attorney; OG-79 is a sea loan on a pledge; OG-86 is a court settlement of a qirāḍ; OG-87 is a deposit-like "accomendatio" with no profit share. OG-21 and OG-57 are commissions and are coded as such.

## Acts I am unsure of, and why

- **OG-04, OG-14, OG-90**: the societas pattern described above. Whether a societas the trader holds counts as goods of his own decides between `alongside` and `not-stated`.
- **OG-05**: the comanda is merged into the receiver's own trading stock ("comune meum quod rego") with profit pro rata. I coded `alongside`. `joint-stock` is arguable, because the investor's money joins a common fund.
- **OG-11, OG-32**: the header names a multi-entry document without an act number. I coded entry [1]. In OG-32 entry [1] is `not-stated` (it refers to an instrument not printed here), while entry [2] of the same document is `alongside`.
- **OG-27**: in "cum lb. centum de suis" it is unclear whether "suis" is the son's or the father's. Either way it is the trading side's own money.
- **OG-30**: "comunibus implicitis meis" could be a common lot bought for several commendators.
- **OG-46**: Hebrew deed with a third of each line lost. The none-carried statement is legible, but a separate flax venture later in the deed may involve Ephraim's own share.
- **OG-60**: Gomir answers for half of any shipping loss "de son propri cabal" even when a shipment holds none of his capital. That is a liability, not a stated contribution, so I coded `not-stated`.
- **OG-62**: "et ierit cum suis" may mean his goods or his companions.
- **OG-72**: a salaried factor's pooled salary. I coded `joint-stock`, but the main relationship is employment.
- **OG-75**: damaged word before "ʿalā sāʾir mā maʿī min al-biḍāʿa". I coded `not-stated` under the per-libram ruling.
- **OG-20, OG-81**: "[et de suis]" and "[de suis]" are editorial restorations. I coded `joint-stock`, flagged `editorial-supplement`.
- **OG-07**: I coded it with both qirāḍs on the deed (83 and 19 dinars). Its short twin OG-56 records only the shares, so I coded OG-56 `not-stated` on its own text.

## The six answers

### 1. What was coded, and on what evidence

All 91 acts were coded on both variables. Every state other than `not-stated` has a verbatim quote and a locator. Several `not-stated` rows also quote the near-miss clause that a reader might take as deciding. 89 acts were checked against the page image. The two that were not are listed under answer 2.

Evidence by state:
- **joint-stock (13).** "Et de suis lib. ..." in Cassinese societates: OG-20, 25, 39, 71, 81, 84, 91. Marseille: "in qua conpanhia ego debeo adjungere de meo L l." (OG-22). Geniza: own dinars added to the capital (OG-17, 53, 59, 64). Seville: pooled salary (OG-72).
- **alongside (16).** Commenda invested with the receivers' own goods or common stock: OG-05, 11, 15, 30, 41, 66, 68, 76. A societas carried alongside: OG-04, 14, 90. "De suis portat" or "cum suis": OG-27, 62, 63. The factor's own salary goods sold with the principal's: OG-70. The traders' own loads on the same caravan: OG-07.
- **none-carried (4).** OG-03, 26, 46, 48.

### 2. What could not be coded, and why (image read or not)

No act was left uncoded. The 58 `not-stated` codings for OG1 are claims about the act. For 56 of them the page image was read and the act contains no clause on the trader's own goods. Many are plain commenda or colleganza forms.

Absences that are weaker than a plain silence:
- **OG-12 and OG-73: image not read.** The supplied page images do not carry the act. OG-12's are the front matter of vol. II; OG-73's carry acts 471-473. These two `not-stated` codings rest on the text layer only (`image_checked` = n, flag `image-mismatch`).
- **Lacunae where the deciding clause could have stood, image read**: OG-33 (opening torn away), OG-38 (Blancard: "le reste manque"), OG-53 (left half of each line lost), OG-18 and OG-83 (manuscript gaps).
- **Abbreviated register entries, image read**: OG-02, OG-15, OG-32, OG-74. Clauses are left to "etc." or to an earlier instrument.
- **Blancard's notulae in general** (Marseille, 14 `not-stated`): he abridges the formulae to "etc.", so silence there is weaker than in the Venetian full charters.

No state was coded `.IL`. Every deciding passage I needed was legible on the images, at the resolution supplied.

For OG2, 17 rows are `not-stated`. All were read on the image except OG-12 and OG-73, which are coded `sea` from the text layer.

### 3. Which of my own priors were falsified

- **joint-stock ~25%**: falsified, 14%. I expected the bilateral Venetian colleganza to supply joint-stock. None of the 15 Venetian acts is bilateral; one (OG-26) is explicitly none-carried ("ego nichil iactavi").
- **alongside ~10%**: falsified, 18%. Mainly the Barcelona comandas "implicatas in comuni nostro" or "simul cum rebus nostris", which I had not anticipated.
- **both ~3%**: falsified, 0.
- **.IL ~2%**: falsified, 0.
- **none-carried ~2%**: roughly right, 4%, and concentrated in Seville as predicted.
- **not-stated ~58%**: roughly right, 64%.
- **Barcelona as the highest `not-stated` share**: falsified. Barcelona has the most `alongside` codings (7 of 19). Venice (14 of 15) and Marseille (14 of 16) have the highest `not-stated` shares.
- **Geniza: more alongside or both than the Latin acts**: falsified. The Geniza documents are mostly shirka contracts with both parties' money in one capital (joint-stock, 4 of 11). Only one is `alongside`.
- **Genoa with the most joint-stock, Cassinese with the per libram alongside cases**: confirmed.
- **Sea ~70%**: falsified, 57%. Land is 24% against my 15%, because of shop societates in Genoa and Marseille and the Geniza shop partnerships.
- **3-8 acts not partnerships**: confirmed (5).
- **One or two acts not findable on their pages**: confirmed in kind. Two acts (OG-12, OG-73) have images that do not carry them. All acts were found in the text.

### 4. Any state that did not fit the evidence

- **OG2, "by land and sea" permissions** (OG-05, OG-46, OG-66, OG-76). The vocabulary has no state for "both permitted, no voyage named". I used `not-stated` with flag `terrain-formula`, though the act does mention sea and land.
- **OG2, acts that name only a sea-risk clause** (OG-61), or sea only as the peril of possible shipments (OG-60). Neither "names a voyage", but neither is silent either. I coded `sea` with a flag.
- **OG1, the societas held by the trader** (OG-04, 14, 90). This is neither clearly his own goods nor clearly someone else's. An `alongside-societas` state, or a note column, would separate it.
- **OG1, a trader's liability from his own means without a contribution** (OG-60's half-loss "de son propri cabal"; OG-85's credit "de sos béns propris"). These fit none of the states. I coded `not-stated`.
- **OG1, a salaried factor's salary invested jointly** (OG-72) and **a factor's own goods sold with the principal's** (OG-70). These fit `joint-stock` and `alongside` formally, but the trading relationship is employment, not partnership.
- **OG1, a ship owned by the trader** (OG-09, "in tarida mea"). This is not "goods, money, or a share in a ship's cargo", so I coded `not-stated` and flagged `own-ship`.

### 5. Any problem noticed and not repaired

- **OG-69 and OG-77 are the same act** (Blancard notula 41): identical `act.txt` text and byte-identical page images. Both are coded identically and flagged `duplicate`. The bundle therefore holds 90 distinct acts.
- **OG-12**: the page images are front matter of vol. II, not act 467.
- **OG-73**: the page images (pp. 11-12) carry acts 471-473, not act 475.
- **The Marseille headers sometimes give the page of Blancard's French regest, not the Latin**: OG-34 (Latin on p. 180, not 179), OG-52 (p. 353, not 352), OG-78 (p. 333, not 332). The images supplied include the right page in each case.
- **OG-11 and OG-32**: the headers name multi-entry documents without saying which entry. OG-15's header does say. I coded entry [1] in both.
- **Text-layer errors that change readings**:
  - OG-23: 1478 for 1473.
  - OG-39: "x" for ".L." (three times).
  - OG-55: "lxi" for ".LXI ½".
  - OG-91: ".xn" for ".XII ½".
  - OG-61: a stray "[" before "februarii".
  - OG-66: a two-column page scrambled beyond use.
  - OG-08 and OG-47: openings scrambled.
- **OG-64**: Gil's edition reads the year as 4846 AM (1086), the PGP header says 1086, but Zsom's translation reads 4852 (1092). I gave the edition's year.
- **No English translation in the file** for OG-07, OG-17, OG-46, OG-59 and OG-75. I read the Judaeo-Arabic and Hebrew myself, so these codings carry my own translation risk.
- **Geniza image reading**: OG-07's manuscript was read at reduced resolution only (flag `image-partial`).
- **OG-48**: `act.txt` for doc. 8 also contains the end of doc. 7 and the start of doc. 9. OG-03 (doc. 9) contains the end of doc. 8. This caused no harm but should be cleaned.

### 6. What I would read next

- **The companion acts that would settle the ambiguous rows:**
  - Cassinese 954 (same trader and voyage as OG-55, with "et de suis").
  - The societas contracts behind OG-04, OG-14 and OG-90, to see whether the traders contributed.
  - Barcelona doc. 116 and doc. 99 entries [2]-[27] (the "comuni nostro" formula).
  - Doc. 174 [2] and doc. 250 (the same day as OG-50, with Blanch's own money in the comune).
  - Seville doc. 8's earlier deed for Pero Hernández de Carmona (behind OG-19).
- **The correct page images** for Venice acts 467 and 475.
- **Translations or a second reader** for the five untranslated Geniza documents, especially OG-46 lines 23-30 and OG-75 line 18.
- **Blancard's text against the cartulary** for notulae where his "etc." might hide a clause on the receiver's goods.
- **A decision from the maintainer** on the per-libram ruling (OG-54, 55, 75) and the societas ruling (OG-04, 14, 90). Together these six rows decide whether `alongside` is 16 or anywhere from 13 to 19.
