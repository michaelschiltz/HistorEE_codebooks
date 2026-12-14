# Priors: Lanfranco partnership census

Written 2026-12-14, before opening `sources/`, from `README.md`, `PRIORS-TEMPLATE.md` and general knowledge of Genoese notarial practice c. 1150–1250 (Giovanni Scriba, Oberto Scriba, Guglielmo Cassinese). No act of this bundle has been read.

## 1. How many items are partnership contracts

- **Regest-named items (354):** I expect **330–345** to be partnership contracts (central estimate **338**, about 95%). The rest are acts the regest mislabels or that are not contracts of partnership: sea loans or *cambium* drafted with *accomendacio* language, receipts or quittances closing an earlier *accomendacio* (*confitemur … recepisse … de accomendacione*), procurations, and a few duplicates.
- **Check items (35):** I expect **about 12** to turn out to be partnerships, with a wide range (**6–30**). The low end holds if the lost act numbers are random with respect to act type: partnerships are about 20% of the cartulary (354 / 1,799), which gives 7. The high end holds if the 35 were chosen because they looked like partnerships. The README does not say which, so the prior is wide.

## 2. Expected shares (of acts coded as partnerships)

**LN1, who bears the loss**
| investor | agent | shared | not-stated |
|---|---|---|---|
| 15% | 8% | 4% | 73% |
`.IL`: under 2%, mostly in tomo I.

**FORM, return of the capital**
| debt | bring-back | explicit-peril | other | none |
|---|---|---|---|---|
| 8% | 60% | 15% | 7% | 10% |

**PC, total vs partial loss**
| yes | no | no-clause |
|---|---|---|
| 3% | 15% | 82% |

**OG1, trading party's own capital**
| joint-stock | alongside | both | none-carried | not-stated |
|---|---|---|---|---|
| 28% | 14% | 3% | 2% | 53% |
`joint-stock` tracks the share of *societates*. I expect about 30% *societates* against about 70% *accomendaciones*.

**OG2, terrain**
| sea | land | not-stated |
|---|---|---|
| 75% | 13% | 12% |

## 3. The commonest formula

I expect **`bring-back`** to be commonest. The standard Genoese *accomendacio* and *societas* of this period end with the trading party promising to carry the capital *causa negociandi* and, on return, put capital and profit *in potestatem … reducere* (or *ponere*, *consignare*), sharing profit at one quarter for an *accomendacio* and by halves for a *societas*. Under this formula, loss falls on the investor by operation of the contract rather than by express words. Peril clauses (*ad risicum et fortunam*, *risicum maris et gentium*) are spreading in Genoa by 1200 but are not yet the norm. The closing *sub pena dupli* makes many bring-back acts look like debts on a fast reading, and the README's convention is there to stop that.

## 4. The hardest variable

**OG1.** I expect two difficulties:
- The line between `joint-stock` and `alongside` depends on whether the trading party's goods are inside the traded capital or merely in the same voyage. The deciding words (*cum aliis rebus suis*, *per libram*, *de suo*) are short, formulaic and easy to miss in a split-word text layer.
- `not-stated` for OG1 requires reading the whole act on the image. Silence on this point will be the commonest outcome, so it is the most image-checking.

A second hard area is the **LN1 / FORM boundary**:
- Bring-back acts with a closing general penalty must not be coded as debts.
- Debt-form acts with a peril clause count as `explicit-peril` for FORM (the README says "whatever else it says"). For LN1, though, the promise to pay points to `agent` and the peril clause may point to `investor`, so the two can pull apart. I will code LN1 from the peril clause where one allocates loss, and record the tension in `notes`.
- Sea loans (*salvum eunte ligno*) will put the same strain on any item that turns out not to be a partnership.

## 5. Other expectations

- **Destinations:** mostly overseas, including Sicily, Sardinia, Corsica, Provence and Montpellier, Ceuta, Bougie and Tunis, Alexandria, Syria/Outremer and *Romania*. A minority go overland to the fairs of Champagne (*in Franciam*, *ad nundinas*) or stay in Genoa (shop or workshop *societates*).
- Many acts give the agent licence to go *quo voluerit* or to *mittere* the capital onward by others; some name a ship (*lignum*, *navis*, *galea*) or its *patronus*.
- **Continuations:** a sizeable minority (perhaps 10–15%), in runs of *Item* acts on the same day for the same voyage or traveller.
- **Investors:** a noticeable share are women and family members, and many acts cluster around a few merchant families.
- **Amounts:** in Genoese pounds and shillings, sometimes in goods valued in money; the garbled numerals mean amounts will need the image, though no variable here depends on them.
- **Editorial notes:** some acts will carry notes on cancellation or erasure marking the contract as discharged; these are not evidence for coding.
- **Profit splits:** one quarter to the agent in *accomendaciones*, halves in *societates* with a 2:1 capital ratio, with variant splits rare.
