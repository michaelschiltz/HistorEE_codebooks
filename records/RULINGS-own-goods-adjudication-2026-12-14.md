# Rulings: own-goods coding, adjudication, 2026-12-14

Ruled by MS on 2026-12-14, on ai's recommendation, after the coding record was frozen and before the key (`proposed-of/KEY-own-goods-2026-12-14.csv`) was joined to it. The coding record is `INSTANCES-own-goods-2026-12-14.csv` (sha256 dae57c94…) and `NOTES-own-goods-coding-2026-12-14.md` (sha256 e502c645…), imported byte for byte from the bundle `_blind-own-goods-2026-12-14`. The pre-registration is `HistorEE_models/predictions/2026-12-14-own-goods-record-test.md`.

**On blindness.** ai built the key in the operator session and is not formally blind to group membership. These rulings therefore add no discretionary recoding to the scored result. They adopt the reading the pre-registration already fixes ("reads the coder's CSV and the key, and nothing else") and declare the variants that will be reported beside it.

## Ruling 1: the coding is scored as given

The scored analysis uses OG1 and OG2 exactly as the coder entered them. "Alongside" means OG1 ∈ {`alongside`, `both`}, as pre-registered.

## Ruling 2: two cross-act readings are reported as variants, not scored

The coder raised two readings that move OG1 (notes, cross-act rulings):

| Reading                                                                                     | Acts                | Coded        | Sea acts among them |
|---------------------------------------------------------------------------------------------|---------------------|--------------|---------------------|
| A societas the trader holds travels with the commenda; his contribution to it is not stated | OG-04, OG-14, OG-90 | `alongside`  | OG-14, OG-90        |
| An expense or profit clause shared pro rata with other goods he carries, not said to be his | OG-54, OG-55, OG-75 | `not-stated` | OG-54, OG-55        |

The scoring file reports, beside the scored result, aL, aN and p under:

- **V1:** the societas acts recoded `not-stated`;
- **V2:** the pro-rata acts recoded `alongside`;
- **V1+V2:** both.

Over the whole sample (before the key), "alongside" among sea acts is 10 of 52 as coded, 8 under V1, 12 under V2, and 10 under V1+V2. The variants are not scored and do not change any answer to Q1–Q5.

ai's view, accepted: the coded reading fits the model's variable, which is the trader's own wealth exposed to the same wreck. A share in a societas carried with the commenda is such wealth; goods carried "cum aliis" without an owner named may be other commendators'. Act 954 (Cassinese), which shows OG-55's trader carrying money of his own on the same voyage, is outside the sample and does not enter the coding of act 956.

## Ruling 3: the duplicate is counted once

OG-69 and OG-77 are the same act (Amalric 1248, notula 41; same text, byte-identical images). In every analysis the act counts once, under OG-69. If the key places the two copies in different groups, the act is excluded from both and reported as a frame error. Both copies are coded `land`, so the act is outside the sea sample and the ruling does not move the test. The duplicate is an operator error in the bundle's build; its cause is traced in a corrections file once the key and build log are in `records/`.

## Matters needing no ruling

- **Not partnerships.** OG-19, -79, -80, -86 and -87 are flagged `not-a-partnership` and are excluded under the pre-registration. OG-19, -79 and -80 are coded `sea`; all five are `not-stated` on OG1.
- **Text layer only.** OG-12 and OG-73 were coded from the text layer, the supplied images not carrying the act (`image-mismatch`). They are coded as given; both are `sea` and `not-stated`.
- **No translation.** OG-07, -17, -46, -59 and -75 (Geniza) carry no English translation in the edition; the coder read the originals. Coded as given.
- **Wrong page in headers.** OG-34, -52 and -78 cite the page of Blancard's French regest; the Latin was among the images supplied. No effect on the coding.
- **The prompt.** `PROMPT-as-received.md` in the bundle is byte-identical to `PROMPT-own-goods-coding-2026-12-14.md` (sha256 4d41a5e9…); it is not imported again.
