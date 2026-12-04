# Read-back — shirka-shutafut-2026-12-04 (operator, before the bundle)

The prompt, the bundle README and the priors template were read back against `records/PREDICTIONS-shirka-shutafut-operator-2026-12-04.md`. Then `CLAUDE.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md`, both characteristic vocabularies and the two loaded skills were read back against the predictions and against the values of the withheld rows. Method: shared six-word sequences with the predictions file, and a term sweep for each predicted value and each withheld form, with every hit read in context.

## 1. Prompt, README, priors template against the predictions

| File            | Shared 6-grams                      | Hits read in context                                                                                                                         | Action                                                 |
|-----------------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| Prompt          | 0                                   | "the Cairo Geniza" in the stop clause: names the corpus these rows are compared against (predictions §5.4–5.5)                               | **Deleted**; now "this census's rows on related forms" |
| Bundle README   | 1 ("chs. 4–5 and 9–10", structural) | "Abū Ḥanīfa" in C6, as one of the masters al-Sarakhsī reports; the `LR4` prediction rests on one of his views, but the README states no view | Kept: a list of authorities, no doctrine               |
| Priors template | 0                                   | "operator", twice, describing what the operator measured                                                                                     | Kept                                                   |

No sentence appears in both the predictions and a coder-facing file.

## 2. Loaded skills

**`code-a-form` (the coder would load it):**

- The original-script rule gives as its example "the term by which the documents name the arrangement … (*shirka* שרכה, *qirāḍ* קראץ, *shutafut* שותפות)". The documents are the geniza deeds. This tells the coder that the practice corpus names itself with the very forms under coding: **the comparison frame**, which predictions §5.4–5.5 exist to keep from the coder.
- It gives the geniza `VF1` value with its formula: `stipulated-trust`, נאמן כשני עדים כשרים (PGPID 1774, 2601, 4286). **A withheld row's value**, on a characteristic the `_alloc` rows code (`VF1`, predicted claimant-oath).
- "two further terms (*mufāwaḍa*, *shutafut*) entered without script": tells the coder that these terms already sit in a withheld type row.

**`run-a-coding-batch`:** four geniza mentions (the overwrite, C8, the holdback, `stipulated-trust` and its formula). The prompt bars the coder from loading it.

**Remedy, for MS:** (a) the prompt now bars `code-a-form` too, and the README carries what the coder needs from it. Or (b) MS accepts an edit to the skill replacing these examples with neutral ones before the coding chat opens, and the bar is lifted. **Recommendation: (a) for this batch**; (b) as a separate edit, since every later Jewish- or Islamic-form batch will hit the same examples. Either way, §1.4 of the priors template discloses that the skill carries geniza examples, without quoting them.

## 3. Doctrine files and vocabularies, against the withheld rows' values

These state values of withheld rows. All go to the hand redaction after the build (`records/NOTES-shirka-shutafut-operator-2026-12-04.md` §8): `CHARACTER-CODING.md` 3 (the `MG4`-for-*ʿisqa* sentence; the `LR2`/`LR6` worked case naming muḍāraba, *ʿisqa* and *qirāḍ* values); `CONTRIBUTING.md` 2; `ONBOARDING.md` 3; definitions of `VF1` (8), `AP3` (4), `LS3`, `AP4`, `LR1`, `LR4`, `LR6` (2 each), `AP1`, `MG2`, `RB4` (1 each). `CLAUDE.md`: 0.

**Against the predictions specifically:** none of these states a value predicted for the new rows. The `RB4` definition states the CF1 = 0 rule that the prediction for all three `_alloc` rows rests on. It is a rule, not a leak, and it stays; only its instance (a geniza row id) is redacted.

## 4. Not checkable from here

The coding chat's own context: memory and Project. Remedy in `records/NOTES-shirka-shutafut-operator-2026-12-04.md` §8: outside the Project, memory off.
