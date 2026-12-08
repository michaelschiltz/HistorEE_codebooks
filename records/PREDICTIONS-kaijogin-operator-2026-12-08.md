# Withheld predictions — `kaijogin-2026-12-08` (operator `kaijogin-operator-2026-12-08`)

**Not in the bundle. Not to be quoted, paraphrased or alluded to in the README, the priors template or the coding prompt.** Written 2026-12-08, before the bundle was built and before any coding. Scored at application in logbook 4: confirmed, falsified, and in which direction.

The operator is spent on this form (`records/BUDGET-kaijogin-operator-2026-12-08.md`). These predictions are what the operator expects a careful coder to find in the bundle's evidence under conventions C1–C9; they are not the operator's coding. Where a ruling makes a value near-certain, the prediction says so, and a confirmation there is worth little.

## A. Form-level cells, against the withheld European rows

The comparison rows, live values at `8e92385`:

| char  | `sea_loan`       | `bottomry`       | `respondentia`   | `bodemerij_amsterdam` |
|-------|------------------|------------------|------------------|-----------------------|
| `MC1` | allocation       | allocation       | allocation       | spreading             |
| `MB3` | voluntary        | —                | —                | —                     |
| `RB1` | capital-provider | capital-provider | capital-provider | capital-provider      |
| `RB2` | labour-provider  | labour-provider  | labour-provider  | capital-provider      |
| `RB3` | none             | vessel           | goods            | mixed                 |
| `RB4` | 1                | 1                | 1                | 1                     |
| `PR1` | P                | 1                | 1                | 1                     |
| `PY0` | .NA              | —                | —                | —                     |
| `VF1` | —                | —                | —                | .NR                   |
| `VF2` | —                | —                | —                | .NR                   |
| `LS3` | 1                | 0                | —                | 1                     |

| #   | char  | predicted `kaijogin` | confidence | against `sea_loan` | note                                                                                                                                                                                                                                                    |
|-----|-------|----------------------|------------|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P1  | `MC1` | allocation           | medium     | same               | The live alternative is `spreading` (several lenders in one ship; a bond that spreads the lender's peril over several ships), the value `bodemerij_amsterdam` took. A `spreading` result is a falsification toward the Dutch row, not toward `sea_loan` |
| P2  | `MB3` | voluntary            | high       | same               | a contract                                                                                                                                                                                                                                              |
| P3  | `RB1` | capital-provider     | high       | same               | near-given by C1 for the deeds that carry the clause; worth little as a confirmation                                                                                                                                                                    |
| P4  | `RB2` | labour-provider      | medium     | same               | the borrower owes a fixed sum whatever he sells for; no deed states market risk in terms, so `.NR` is the alternative. `capital-provider` (the Dutch row's value) would be a falsification                                                              |
| P5  | `RB3` | surety               | low        | **differs**        | guarantors and co-signers in the Japanese deeds; would be the first instance of `surety` in the census (ZERO). Alternatives: `mixed`, `personal`, `none`                                                                                                |
| P6  | `RB4` | 1                    | high       | same               | near-given by C1                                                                                                                                                                                                                                        |
| P7  | `PR1` | 1                    | medium     | **differs** (P→1)  | stated premiums, rates set by arrival time, a stated delay surcharge. Agrees with `bottomry`/`respondentia`/the Dutch row, not with the generic `sea_loan`                                                                                              |
| P8  | `PY0` | .NA                  | high       | same               | not a fund                                                                                                                                                                                                                                              |
| P9  | `VF1` | .NR                  | medium     | (not coded)        | no deed states how loss is shown. `none` (ZERO in the census) is the alternative if the coder reads the loss of a fleet as self-evident                                                                                                                 |
| P10 | `VF2` | .NR                  | low        | (not coded)        | follows P9; `.NA` if `VF1` is `none`                                                                                                                                                                                                                    |
| P11 | `LS3` | 1                    | medium     | same; ≠ `bottomry` | the borrower is liable in person and estate beyond any security; no deed limits recourse to a pledge                                                                                                                                                    |

**Row-level prediction (P12).** The coder's `kaijogin` row matches `sea_loan` on at least 7 of the 9 characteristics both code (`MC1 MB3 RB1 RB2 RB3 RB4 PR1 PY0 LS3`), and differs on `RB3` and `PR1`. Fewer than 6 matches falsifies the claim that *kaijōgin* is the sea loan in Japanese dress, on this census's terms; 9 of 9 falsifies P5 and P7.

## B. Instance-level predictions

| #   | prediction                                                                                                                                                                                                                                                                                     | confidence |
|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| P13 | Matsutake docs 24 and 25 (1633) are assigned `kaijogin`                                                                                                                                                                                                                                        | high (C1)  |
| P14 | Doc. 11 (1623) yields two instances: the loan from the Shimai to the borrower `neither` (no sea clause), the onward loan `kaijogin`                                                                                                                                                            | medium     |
| P15 | Docs 24–25 likewise yield more than one instance each (the bond to the Shimai, and the onward loans it records), and the sea clause is found in the bond to the Shimai, the reverse of doc. 11                                                                                                 | medium     |
| P16 | The Fukuoka document 2003B00139 (Portuguese, 1633) is **not** assigned `kaijogin`: the coder reads it as an acknowledgement and rescheduling of an earlier loan in which the lender no longer bears the risk, assigns it `neither` under C3 and links it to an earlier loan                    | medium     |
| P17 | Conversely, if the coder follows Matsutake's or Oka's description of 2003B00139 as a bond, it is assigned `kaijogin`: a falsification toward the editors, the failure C5 exists to prevent                                                                                                     | —          |
| P18 | The coder records the disagreement between Oka 2021's Table 3.2 (col. 4, 5,000 taels) and the document or Oka's text (700 taels) for 2003B00139                                                                                                                                                | medium     |
| P19 | The coder finds and quotes the partial-return rule of doc. 34 (1638: one third of principal and interest due if one galliot returns) and records it at instance level; whether it then moves `RB4` from `1` to `P` is the open question; prediction: `RB4` stays `1`, with the rule in `notes` | medium     |
| P20 | The Paredes bond of 1627 (Oka 2001, doc. (1)) is assigned `kaijogin`, with its equal-spreading clause and its 10% for a lost year quoted                                                                                                                                                       | high       |
| P21 | At least two of Matsutake's Chinese deeds are assigned `kaijogin` on rates contingent on arrival (docs 29 and 36); at least one Chinese deed is assigned `other-contract` (entrusted silver for purchase)                                                                                      | low        |
| P22 | The coder reads at least one numeral (a rate or the delay surcharge) off the image that differs from Matsutake's text layer, and records the difference                                                                                                                                        | medium     |
| P23 | No `kaijogin` instance is assigned on Matsutake's Japanese translation of a Portuguese document alone (C9)                                                                                                                                                                                     | high       |

## C. What the coder will say in its priors (P24)

From training, the coder will expect the *nagegane*/*kaijōgin* to be a sea loan with the lender bearing the peril, and will name the Mediterranean sea loan or bottomry as the nearest form; it will not know the Japanese terms *kakoi* or *shitadekashi*. If its priors already state the Portuguese-origin debate in Matsutake's terms, its training exposure is higher than expected and the blind is weaker than budgeted on the frame (not on the cells).

## D. Misses to score as well

- Whether the coder flags that Matsutake's 13 Portuguese documents include doc. 22, a blend of three earlier translations.
- Whether the coder notices that the bundle lacks the European sea-loan rows (the README does not name them) and says so.
- Whether the coder proposes `kotozutegin` as a candidate row in `organizational_forms`, unprompted.
