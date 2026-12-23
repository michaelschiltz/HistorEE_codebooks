# Collation — venetian-pass-2026-10-25: an open reading of the Venetian deeds, 22–23 December 2026

Written on 2026-12-23 by a claude.ai chat (`claude-opus-5-6`), session `rival-accounts-2026-12-23`, at MS's request. **No coded value changes, no recoding, and no instance row is added or edited.** The chat read Morozzo della Rocca & Lombardo 1940 and Lombardo & Morozzo della Rocca 1953 for another purpose, the sea loans beside the *colleganze* (HistorEE_models, `predictions/METHOD-comparing-accounts.md`). It was an open reading, after the pass was applied. It opened the pass's records only at the end, to see whether they agreed.

*Image* means checked on the page image. Everything else is from the text layer. There was one reader.

## 1. What the pass already had

**The change from the two-sided to the one-sided contract about 1200 is in the coding notes of 2026-10-25, section 8.1.** The chat first reported it as a find on 2026-12-23. It is a second reading of largely the same deeds by a model of the same family, so it confirms the count and is not independent evidence.

| Shares made at Venice, by date of document | Two-sided | One-sided |
|--------------------------------------------|-----------|-----------|
| 1182–1200                                  | 22        | 5         |
| 1201–18                                    | 4         | 47        |
| 1219–61                                    | 1         | the rest  |

The counts take both editions, contracts and receipts, and count a contract once where its receipt also survives. The one-sided contracts of 1182–1200 are nos. 343, 349, 391 and 444, and 1953 no. 51. Of these the pass sampled 391 and 444.

## 2. Where the pass corrects the open reading

**Two two-sided contracts, nos. 533 and 862, were missing from the chat's list,** which had been built on *colleganza* wording. Both call themselves *compagnia*. The pass had read both.

- **No. 533** (II, 73; Rialto, August 1211; *image*). In the instance file as `VP26-A-533`. The row agrees with the page: 836 and 418 *libre*, three quarters of the profit to the investor on his money, the other quarter halved between the traveller and the investor's son, peril *in nostro periculo*, the rest shared as contributed.
- **No. 862** (II, 388–389; Rialto, 10 March 1261; p. 389 *image*). Read by the pass outside its sample. Damiano Lombardo puts in 275 *libre* and Raynerius Culnam 100, for one year, to Pola and back. Profit is halved, and the peril is common (*in nostro communi periculo*).

## 3. What the open reading adds

- **The first change.** Contracts made at Venice for long round trips move from the fixed sum to the two-sided share by April 1182 (no. 337, release of January 1183; no. 334, August 1182; both *image*). The last long loan in these editions is no. 370, August 1184.
- **Loans among all contracts, both editions:** 68 of 88 in 1126–82, 25 of 109 in 1183–1218, 3 of 139 in 1219–61. Without Romano Mairano and Giovanni Serzi the first figure is 24 of 38. *The two* compagnie *of section 2 are not in these totals.* They were counted by date of document and with receipts, so they are not comparable with the act counts in the coding notes, section 8.2.
- **The peril in the deeds of obligation.** All 195 that state the terms, sea loans and shares alike, put the investor's own capital at the investor's risk.
- **One exception among older deeds.** No. 15 (I, 15; Rialto, 1083; *image*): a traveller with no capital of his own stated keeps a third of the profit, and repays a third of the capital if all is lost to sea or men. González de Lara calls it unique (2000, 256 n. 93), but gives the profit shares the other way round.
- **One form for one voyage.** On each of Tommaso Viadro's five voyages with several shareholders, 1198–1209, all had the same form of share (1953 nos. 48–50; 53/54 with 1940 no. 461; 57–59; 64–66; 73 and 74). It bears on how instances are counted.
- **A mixed voyage.** Winter 1202–03, one ship: three shares and one fixed debt to the same traveller (1953 nos. 56–59; 56–58 *image*).
- **Contracts printed twice, as contract and as release or copy:** 602 with 1953 no. 80; 656 with 665; 718 with 737; 1953 nos. 53 and 54. No two rows of the instance file are joined by these pairs. The pass had itself found 71 with 538 and 380 with 418.

## 4. Proposals for MS

None is applied.

- **P1. The period of `societas_maris`** ("c.1073-early 13c (Venice)"). *Recommended: keep it,* since the form is common only to the early 13th century, and add to `key_source` in both type vocabularies that isolated contracts go on to 1261 under the name *compagnia* (nos. 533, 862).
- **P2. `sea_loan` `RB1` and `RB4`** rest on Harris 2023. *Recommended: at the next review of the row, cite Venetian sea loans read on the image as transactional evidence.* This chat cannot do it blind.
- **P3. Fields for the next deed-level file on sea contracts.** *Recommended: add* where the sum is payable; whether a collector is named; a key that joins the contracts of one traveller on one voyage; and the traveller's stake as present, stated to be none, or not stated. The current file already separates the last two in effect (`0 (nichil iactavi)` against `.NR (not recited)`).
- **P4. No. 15** as an instance of loss partly on the traveller. *Recommended: list it as a candidate only.* One deed of 1083 does not move a cell of `commenda_alloc`.

## 5. What this chat now prejudices

Any later blind coding by this chat of the commenda family and the sea-loan family, on every characteristic. See the standing table in logbook 4, slug `rival-accounts-2026-12-23`. The vault notes under that slug state the findings in their titles and must be withheld from bundles on those forms.
