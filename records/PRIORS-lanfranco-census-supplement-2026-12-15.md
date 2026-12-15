# Priors: Lanfranco partnership census, supplement

Written 2026-12-15, before opening `sources/`, from `README.md` and `CONVENTIONS.md` alone. No act, regest, page image or act number in `sources/` has been read.

**Exposure before writing.** I listed the bundle's top level and counted the entries directly under `sources/` (97, i.e. consistent with 96 `LF-*` folders plus `pages/`). No names were printed and no file in `sources/` was opened.

**Basis for the shares below.** The README says what the selection guarantees (every item has a regest naming an *accomendacio* or *societas*; no check items). CONVENTIONS says how often each kind of clause turned up in the earlier passes. The main unknown is how the supplement's 96 items are spread over the cartulary's years. The 1210 acts mostly carry the full bring-back clause with a closing *sub pena dupli*. The 1225–1226 register mostly has the abbreviated *Simul debent implicari etcetera* and some bare *ad quartam proficui* entries. My shares assume roughly the same spread as tomo II as a whole, and I say where a different spread would move them. The script error is unexplained. If it is keyed to garbled act numbers in the text layer (README: "4'5." for 455), the missed items should be scattered rather than clustered by year.

## 1. Partnership contracts among the 96

Point estimate **90** (plausible range 85–94). The regest filter is close to a partnership filter, but tomo I showed that regest-selected items include non-partnerships: sea loans, quittances or deposits that name an earlier *accomendacio*, debts. I expect about 6 flagged `not-a-partnership`, mostly receipts or quittances for an earlier *accomendacio* and perhaps one or two sea loans. I expect 0–2 `duplicate` flags. A script error could double-select an act whose number is garbled two ways.

## 2. Expected share of acts in each state (of all 96 items; blanks for non-partnerships excluded)

**LN1**
- investor: 4%
- agent: 6% (debt-form promises to pay the capital at a term, plus guarantee clauses such as *salvum in terra*, *ab omnibus periculis salvas*)
- shared: 2%
- not-stated: 88% (bring-back acts with only a general penalty; fault-only clauses; abbreviated entries)
- .IL: ≈0, unless a damaged page falls in the sample

**FORM**
- debt: 3%
- bring-back: 78%
- explicit-peril: 11% (guarantees, investor-peril and shared-peril clauses, fault-only clauses, sea loans)
- other: 1%
- none: 7% (abbreviated entries with only *ad quartam proficui*, concentrated in the 1225–1226 register)

**PC**
- yes: 2% (essentially sea loans and *maiore parte rerum* clauses)
- no: 9%
- no-clause: 89%

(Consistency check: FORM `explicit-peril` ≈ PC `yes` + `no`. Every act with a loss or peril clause should be explicit-peril.)

**OG1**
- joint-stock: 5% (true *societates*; acts where part of the traded sum is declared the agent's)
- alongside: 30% (the full pro libra clause and its variants; capital invested *cum meis*)
- both: 1%
- none-carried: 1%
- not-stated: 63%. Most of these will be abbreviated *Simul debent implicari etcetera* entries flagged `abbreviated`, plus *in societate* acts where only the investor contributes. If the supplement leans to the 1210 acts rather than 1225–1226, `alongside` should rise and `not-stated` fall sharply.

**OG2**
- sea: 62% (overseas and island destinations, named ships, ship shares as capital, *postquam de portu Janue exiero*)
- land: 6% (*in terra ista* shop or craft work, inland fairs, *Alamania*-type inland destinations)
- not-stated: 32%. The strict mainland rule (Provence, Montpellier, Marseille, Pisa, Naples, the Principato, the Riviera, the Maremma with no ship named) and open destinations (*quo iero*) both push acts here.

## 3. Commonest formula

**`bring-back`**: an acknowledgement in the agent's first person of capital received *in accomendacione*, to be carried to a destination and traded, with capital and profit to be brought back *in potestatem … reducere et consignare*, profit shared (often the quarter to the agent), and a closing *Que omnia promitto … attendere et observare, sub pena dupli*. CONVENTIONS calls the closing penalty relevant to "nearly every 1210 act", and the README's reading convention exists to classify exactly this pattern. Even the 1225–1226 abbreviated entries, where a return clause is written at all, are likely to keep the return verb and abbreviate the rest.

## 4. Hardest variable

**OG1.** Four reasons:
- The *etcetera* convention makes the state depend on how much the notary wrote, not on the venture. Telling *Simul debent implicari etcetera* (not-stated, abbreviated) from the full clause needs the image, because the text layer splits words.
- *in societate* can be a true joint fund (`joint-stock`) or a label for an investor-only *accomendacio* (`not-stated`). That reading turns on who contributed, which may be stated only through garbled amounts.
- Carriers other than the acknowledging party (tomo II conv. 9) change whose own goods count.
- Licence to trade *sicut de aliis que porto* without the pro libra clause is `not-stated`. It is easy to over-read it as `alongside`.

**Second hardest: LN1/FORM.** The README's line between a promise whose object is the capital (*dare/solvere … capitale*) and a general penalty over a bring-back clause must be drawn on the verb and its object, clause by clause. Variants such as *dare et consignare* with or without a term (tomo I conv. 2 vs tomo II conv. 7) sit right on that line.

**Laborious rather than hard:** every `not-stated` and `no-clause` must be read on the image. On my shares above, that means nearly every row.

## 5. Other expectations

- **Drafting.** Mostly first-person acknowledgements by the trading party (*confiteor me accepisse* / *portare debeo*), with Genoese pounds as the money of account. Profit shares will mostly be the quarter to the agent, with some gratuitous *accomendaciones* (*gratis*).
- **Destinations.** Sardinia, Sicily, Ceuta, Bougie, Tunis, Outremer, Provence and Montpellier. Capital given wholly or partly as ship shares (*loca navis*, *octena taride*).
- **Women.** Some women as investors, and sureties for the agent's performance, which are not guarantees of the capital.
- **Continuations.** Possibly 0–3 items drafted *Item …* / *similiter* / *ut supra* under an earlier act. None appeared in either earlier pass. A script that missed acts could plausibly have missed short secondary entries, so `continuation_of` may be used here for the first time.
- **Text layer.** Act texts will run on into the next regest. Numerals and fractions will be unusable from the layer. In some items `act.txt` may name the wrong page because the act number is broken.
- **Peril formulas.** Expect few, mostly *ad risicum et fortunam* of the investor, or a *salvum in terra*-type guarantee. I do not expect a clause distinguishing total from partial loss outside a sea loan.
