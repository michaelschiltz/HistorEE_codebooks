# Rulings: four gaps between the instrument and the literature, 2026-12-09

Ruled by MS on 2026-12-09, on the recommendations put to him in session after the gaps were flagged in logbook 1, 2026-12-09 (iii). Each ruling adopts the recommended option. Applied the same day; see logbook 1, 2026-12-09 (iv), logbook 3 and logbook 4 of that date, and the CHANGELOG.

## Ruling 1: `.NR` wording corrected; `.NV` added for "no fitting value in the vocabulary"

- **Wording.** `.NR` means *not recorded in the source*. The `value` descriptions in both datapackages, which said "not yet coded", are corrected. A cell not yet coded has no row, and no token means "not yet coded".
- **New token `.NV`.** Declared in `missingValues` for both resources of both datapackages.
  - **When to use it.** The source addresses the question, and none of the characteristic's allowed values fits what it says.
  - **What the cell carries.** Its real `source_ref`, `source_lang` and `source_read`. `notes` state what the source says and why no value fits, and `confidence` is the confidence that no allowed value fits.
  - **Children.** A child whose applicability depends on a `.NV` parent stays `.NR`.
  - **What it settles.** The question logbook 6 left open on 2026-08-08.
- **Existing cells.** They move only through `recodings.csv`, in the open pass `nv-token-2026-12-09`.
  - **The candidates.** The 39 `.NR` cells whose own notes record that the source answers and no allowed value fits, found by a keyword sweep of the notes of every `.NR` cell and read one by one. Cells whose notes record silence were left out, among them `OF-1000` (the text gives the partner's capacity, not his liability's extent), `LM-0579` (the gap is a missing characteristic, not a missing value), and `LM-0243` and `LM-0301` (deliberately still `.NR` after `RB3` was widened).
  - **The proposed change.** Each candidate is a token change only, with the coded row's other fields carried over. Each is `pending` until MS adjudicates; `data.csv` does not change before then.
  - **One borderline case is left without a recommendation.** `OF-0992` (`compania_castilla` `TS2`): a normative text that gives no default duration.

| recoding   | cell      | form                            | characteristic | recommendation |
|------------|-----------|---------------------------------|----------------|----------------|
| `OF-R0310` | `OF-0510` | `partenrederij`                 | `MG4`          | replaced       |
| `OF-R0311` | `OF-0542` | `begijnhof`                     | `MG4`          | replaced       |
| `OF-R0312` | `OF-0729` | `deed_of_settlement_company`    | `MG1`          | replaced       |
| `OF-R0313` | `OF-0771` | `compagnie_antwerpen_1582`      | `CF3`          | replaced       |
| `OF-R0314` | `OF-0803` | `compagnie_antwerpen_1608`      | `CF3`          | replaced       |
| `OF-R0315` | `OF-0809` | `chartered_corporation_england` | `AP3`          | replaced       |
| `OF-R0316` | `OF-0819` | `chartered_corporation_england` | `LR1`          | replaced       |
| `OF-R0317` | `OF-0961` | `compania_factoria_sevilla`     | `TS4`          | replaced       |
| `OF-R0318` | `OF-0974` | `compania_factoria_sevilla`     | `MG2`          | replaced       |
| `OF-R0319` | `OF-0992` | `compania_castilla`             | `TS2`          | for MS         |
| `LM-R0127` | `LM-0120` | `ko_mochiyori_yutsu_1876`       | `GV1`          | replaced       |
| `LM-R0128` | `LM-0123` | `ko_mochiyori_yutsu_1876`       | `RB3`          | replaced       |
| `LM-R0129` | `LM-0137` | `ko_hokoin_1832`                | `GV1`          | replaced       |
| `LM-R0130` | `LM-0147` | `ko_usui_bango_1822`            | `PY2`          | replaced       |
| `LM-R0131` | `LM-0152` | `ko_usui_bango_1822`            | `GV1`          | replaced       |
| `LM-R0132` | `LM-0161` | `ko_shijunin_1829`              | `GV1`          | replaced       |
| `LM-R0133` | `LM-0176` | `torinoke_mujin`                | `GV1`          | replaced       |
| `LM-R0134` | `LM-0196` | `particular_average`            | `MC1`          | replaced       |
| `LM-R0135` | `LM-0214` | `ko_daikokuya_1848`             | `MC1`          | replaced       |
| `LM-R0136` | `LM-0218` | `ko_daikokuya_1848`             | `CN2`          | replaced       |
| `LM-R0137` | `LM-0284` | `ko_hokinosawa_1820`            | `MB1`          | replaced       |
| `LM-R0138` | `LM-0303` | `shenhui_gu_alloc`              | `MC1`          | replaced       |
| `LM-R0139` | `LM-0382` | `guild_relief_england`          | `GV1`          | replaced       |
| `LM-R0140` | `LM-0418` | `craft_widows_fund_edinburgh`   | `PY2`          | replaced       |
| `LM-R0141` | `LM-0568` | `avariz_fund`                   | `CN1`          | replaced       |
| `LM-R0142` | `LM-0573` | `avariz_fund`                   | `PY0`          | replaced       |
| `LM-R0143` | `LM-0574` | `avariz_fund`                   | `PY1`          | replaced       |
| `LM-R0144` | `LM-0654` | `ko_meio_1498`                  | `MB3`          | replaced       |
| `LM-R0145` | `LM-0664` | `ko_meio_1498`                  | `LS3`          | replaced       |
| `LM-R0146` | `LM-0669` | `ko_meio_1498`                  | `RB3`          | replaced       |
| `LM-R0147` | `LM-0671` | `ko_gotensama_1843`             | `MC1`          | replaced       |
| `LM-R0148` | `LM-0674` | `ko_gotensama_1843`             | `MB3`          | replaced       |
| `LM-R0149` | `LM-0676` | `ko_gotensama_1843`             | `CN2`          | replaced       |
| `LM-R0150` | `LM-0687` | `ko_choko_1854`                 | `MC1`          | replaced       |
| `LM-R0151` | `LM-0690` | `ko_choko_1854`                 | `MB3`          | replaced       |
| `LM-R0152` | `LM-0692` | `ko_choko_1854`                 | `CN2`          | replaced       |
| `LM-R0153` | `LM-0715` | `ko_kosaburo_1802`              | `GV1`          | replaced       |
| `LM-R0154` | `LM-0764` | `she_death_aid`                 | `MB1`          | replaced       |
| `LM-R0155` | `LM-0807` | `monte_doti_florence`           | `PY2`          | replaced       |

## Ruling 2: Krippendorff's alpha per characteristic

- **The measure.** Nominal alpha per characteristic, computed by `scripts/agreement.py` from the **blind** re-codings only. An open re-coding is made knowing the value it re-examines, so it is a correction, not a second rating.
- **The unit.** One unit per blind re-coding: `value_at_recoding` against `value`.
- **Two figures per characteristic.** `alpha_tokens` treats every missingness token as a category, because `.NR` against `0` is the disagreement that matters most. `alpha_values` covers only units where both ratings are substantive.
- **Where it is reported.** Each figure is printed with its `n` and its `source_class` counts, in `logbook/4-appendix-agreement.csv`, generated and checked in CI and at commit.
- **No threshold is declared.**

## Ruling 3: the distance rule declared now

- **Where.** `CHARACTER-CODING.md`, rule 5.
- **The rule.** Gower-type: ternary `1`/`P`/`0` as 1/0.5/0; `LR2` as 0/0.5/1; nominal 0/1. Missing tokens and absent rows are excluded pair by pair. Joint absences count in the primary rule. Each component in a set carries equal weight. A pair compared on fewer than half the set's characteristics is not comparable.
- **Two sensitivity tests.** Equal weight per characteristic instead of per component, and joint absences dropped. A claim stands only if it survives both.
- **Before any claim.** Fixed before any similarity claim is run. No code implements it yet.

## Ruling 4: the tradition's own term at form level

- **The columns.** `term` (own script, as the key source writes it) and `term_romanised`, added to both `_type.csv` vocabularies.
- **Initial state.** Every row is `.NR` until the term is entered from the cited source. `data.csv` is untouched, and a cell's own idiom stays in its `articulated` quotation.
