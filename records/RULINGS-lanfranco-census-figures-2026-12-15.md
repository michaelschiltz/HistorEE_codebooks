# Rulings: Lanfranco census, OG1 readings applied to the supplement and recomputed over the whole census, 2026-12-15

Successor to the figures of `RULINGS-lanfranco-census-2026-12-15.md`, which were computed on the incomplete frame (n = 359; `CORRECTIONS-lanfranco-census-frame-2026-12-15.md`). Rulings 1 and 2 of that record are unchanged. What is scored is as `CORRECTIONS-lanfranco-census-rulings-scoring-2026-12-15.md` says: OG1 as coded, with R1 and R2 reported beside it. Computed by ai on 2026-12-15 from:

- tomo I: `INSTANCES-lanfranco-census-T1-2026-12-14.csv` (sha256 `04680d213af2f121cb8ab1b9ecd40d2d91fc72bebd1a75629af944ffb0990b77`);
- tomo II: `INSTANCES-lanfranco-census-T2-2026-12-14.csv` (sha256 `21c4af0386158133a2c7f07c58a0c53a8f038bf988b434149f4c03cad6a9f32d`);
- the supplement: `INSTANCES-lanfranco-census-T2S-2026-12-15.csv` (sha256 `0bec770322548b95ca587d385f803ae326ecc4130cb3dbe9633989a08177d71b`).

**Sample.** Every row not flagged `not-a-partnership`, less 1772 and 1773 (OG1 `.IL`): T1 175, T2 184, T2S 96, together **n = 455**. The supplement's 96 rows are all partnerships. 1631, cancelled and unfinished, is coded on what is written and stays in.

## Ruling 1 (*etcetera*) in the supplement

The supplement coder followed T2 convention 1 (`NOTES-lanfranco-census-coding-supplement-2026-12-15.md`). Thirty-eight rows are coded OG1 `not-stated` on the abbreviated pro libra clause. Under R1 they are read as carrying the full clause:

1105 1106 1107 1114 1118 1127 1131 1134 1138 1139 1141 1142 1153 1154 1155 1156 1160 1162 1176 1184 1193 1194 1198 1200 1204 1207 1209 1210 1213 1216 1217 1242 1249 1259 1265 1267 1271 1291

- **1271** stops at *Simul debent implicari.*, with no *etcetera*. It is the weaker case, as 1574 and 1650 are in tomo II.
- **1172 is not among them.** Its *Simul sunt implicite et separatim debent implicari* has neither *etcetera* nor pro libra, so ruling 1 does not reach it. The coder named `alongside` as the alternative. It stays `not-stated` under every reading.

With the 103 tomo II rows, ruling 1 covers 141 rows: 101 from 1225–1226 and 40 from 1216. The abbreviation is far commoner in the 1216 register than the tomo II record alone showed (2 rows there, 38 here).

## Ruling 2 (own capital) in the supplement

Three supplement rows keep `alongside` under R2:

| Act  | Ground in the act                             |
|------|-----------------------------------------------|
| 1187 | *porto lib. ducentas .LXXVII½. meas proprias* |
| 1192 | *porto lib. centum .LX. mihi proprias*        |
| 1202 | *impliciti cum meis in tarida nova*           |

- **The other 43 `alongside` rows** rest on the pooling clause alone and go to `not-stated`.
- **1290** (*implicitas in fegia et miliarensibus simul cum aliis que porto*) is among them. The coder read the other goods as the agent's own, but the act does not say whose they are. That is the reading ruling 2 excludes, as in act 633.
- **1260** (a societas, both parties contributing *nomine societatis*) stays `joint-stock`.

Over the whole census, R2 keeps 15 rows `alongside` and one `both` (407), turns 815 into `joint-stock`, and moves 213 coded `alongside` rows to `not-stated`.

## Figures

OG1, n = 455:

| OG1         | as coded (scored) | R1          | R2          |
|-------------|-------------------|-------------|-------------|
| alongside   | 228 (50.1%)       | 369 (81.1%) | 15 (3.3%)   |
| both        | 2 (0.4%)          | 2 (0.4%)    | 1 (0.2%)    |
| joint-stock | 10 (2.2%)         | 10 (2.2%)   | 11 (2.4%)   |
| not-stated  | 215 (47.3%)       | 74 (16.3%)  | 428 (94.1%) |

By file:

| File | n   | as coded: alongside / not-stated | R1: alongside / not-stated | R2: alongside / not-stated |
|------|-----|----------------------------------|----------------------------|----------------------------|
| T1   | 175 | 128 / 39                         | 128 / 39                   | 9 / 158                    |
| T2   | 184 | 54 / 127                         | 157 / 24                   | 3 / 178                    |
| T2S  | 96  | 46 / 49                          | 84 / 11                    | 3 / 92                     |

The 359-row figures of `RULINGS-lanfranco-census-2026-12-15.md` (50.7%, 79.4%, 3.3%) are superseded by these. "Alongside" in the predictions file is OG1 ∈ {`alongside`, `both`}; under the three readings it is 230, 371 and 16.

## FORM in the supplement: no ruling

Twenty-seven 1216 acts have no return clause, only the destination and *ad quartam proficui*. The coder coded them FORM `none`, flagged `abbreviated`, under T2 convention 6 (as act 262 in tomo I) and the README's "code what is written". It named the expansion to `bring-back` as the alternative, because the return clause is written in, between the lines, in 1113 and 1220.

No ruling is made:

- **No scored variable depends on it.** FORM is in no scored question, and LN1 is `not-stated` whether the return is missing or the house bring-back clause is understood.
- **The three files already agree.**
- **The case differs from ruling 1.** An *etcetera* is a written incipit that refers to a clause; here nothing of the clause is written.

A description of the 1216 register may report FORM both ways: as coded `none` 34 over the census, or with the 27 short forms expanded, `none` 7 and `bring-back` 429 (402 as coded).
