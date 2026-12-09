# Rulings: adjudication of pass `nv-token-2026-12-09`

Ruled by MS on 2026-12-09, on the 39 re-codings proposed under ruling 1 of `records/RULINGS-instrument-gaps-2026-12-09.md` (`OF-R0310`–`OF-R0319`, `LM-R0127`–`LM-R0155`). Before the ruling, each candidate was checked against its characteristic's current `allowed_values`. That check found the one cell overruled below.

## Ruling 1: 37 cells replaced, `.NR` → `.NV`

Every candidate except `OF-R0319` and `LM-R0128`. The value is written into `data.csv`, the re-coding is marked `replaced`, and the row's `coder_model` and `coder_effort` become `claude-opus-5-5` / `high`. Each row's `notes` gains a `REPLACED` prefix naming its re-coding. The change is to the token only: `confidence`, `articulation` and the source fields stand as coded, and a `confidence` of `.NR` means the confidence that no value fits was not assessed. The 37 fall into three kinds:

- **Two answers to a single-valued question.**
  - `MG4`: `partenrederij`, `begijnhof`.
  - `MG1`: `deed_of_settlement_company`.
  - `CF3`: `compagnie_antwerpen_1582` and `_1608`.
  - `MG2`: `compania_factoria_sevilla`.
  - `MB1`: `ko_hokinosawa_1820`, `she_death_aid`.
  - `MB3`: `ko_meio_1498`, `ko_gotensama_1843`, `ko_choko_1854`.
  - `CN2`: `ko_daikokuya_1848`, `ko_gotensama_1843`, `ko_choko_1854`.
  - `PY0`: `avariz_fund`.
  - `PY2`: `ko_usui_bango_1822`.
- **A state the value set cannot name.**
  - `GV1`: `ko_mochiyori_yutsu_1876`, `ko_hokoin_1832`, `ko_usui_bango_1822`, `ko_shijunin_1829`, `torinoke_mujin`, `guild_relief_england`, `ko_kosaburo_1802`.
  - `MC1`: `particular_average`, `ko_daikokuya_1848`, `shenhui_gu_alloc`, `ko_gotensama_1843`, `ko_choko_1854`.
  - `PY2`: `craft_widows_fund_edinburgh`, `monte_doti_florence`.
  - `CN1` and `PY1`: `avariz_fund`.
  - `LS3` and `RB3`: `ko_meio_1498`.
  - `TS4`: `compania_factoria_sevilla`.
- **The concept does not fit the period.** `AP3` and `LR1` of `chartered_corporation_england`.

## Ruling 2: `LM-R0128` overruled, `LM-0123` → `real-estate`

`ko_mochiyori_yutsu_1876` `RB3`. The cell's note was written against `RB3`'s old values (`vessel|cargo|personal|none`) and records the pledge as a 田畑書入証, a mortgage deed over fields and house plots. On 2026-08-12 `RB3` gained `real-estate`, and the cell was not revisited when it did. Neither `.NR` nor the proposed `.NV` stands, so `real-estate` is written at `medium`: 池田 2022 was not re-read, and `articulation` stays unassessed. The re-coding is marked `overruled`.

## Ruling 3: `OF-R0319` kept, `OF-0992` stays `.NR`

`compania_castilla` `TS2`. The normative text gives three durations and no default. MS reads this as silence on a default duration, not as an answer the vocabulary cannot hold. The re-coding is marked `kept`.
