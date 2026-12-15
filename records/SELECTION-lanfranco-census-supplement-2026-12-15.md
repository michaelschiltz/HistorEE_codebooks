# Operator brief: the Lanfranco census supplement (lanfranco-census-supplement, 2026-12-15)

## 1. Purpose

To code the 96 partnership acts that the frame of `SELECTION-lanfranco-census-2026-12-14.md` left out (`CORRECTIONS-lanfranco-census-frame-2026-12-15.md`). Then the census covers the frame the brief meant to draw: 450 acts. The questions, definitions and analysis are those of HistorEE_models `predictions/2026-12-14-lanfranco-census.md`, unchanged. Nothing in `data.csv` is coded or changed.

## 2. Rulings

None new. The LN1 reading convention, FORM and continuations stand as ruled on 2026-12-14 (`SELECTION-lanfranco-census-2026-12-14.md` §2) and are stated in the bundle README as before. `RULINGS-lanfranco-census-2026-12-15.md` governs how OG1 is reported, not how it is coded, and is not given to the coder. The supplement is coded as T1 and T2 were, so that the three files are one record.

## 3. Frame

The 96 acts of `SCRIPTS-lanfranco-census-supplement-2026-12-15/supplement.json`:

1103 1105 1106 1107 1108 1109 1110 1112 1113 1114 1116 1117 1118 1119 1120 1121 1123 1127 1129 1131 1134 1136 1137 1138 1139 1141 1142 1147 1149 1151 1152 1153 1154 1155 1156 1158 1159 1160 1161 1162 1163 1164 1165 1166 1167 1168 1169 1171 1172 1173 1176 1179 1181 1182 1184 1185 1187 1188 1192 1193 1194 1195 1196 1198 1199 1200 1201 1202 1204 1205 1206 1207 1209 1210 1211 1212 1213 1214 1216 1217 1220 1240 1242 1249 1253 1259 1260 1265 1267 1269 1271 1290 1291 1292 1293 1631

They come from the repaired cut and the 2026-12-14 rule with one rule added for contracts that also record a receipt (`CORRECTIONS-lanfranco-census-frame-2026-12-15.md`). Ninety-five are from September–November 1216; 1631 is from October 1225. There are no check items. Ids are `LF-<act number>`, as before.

## 4. Sources and the bundle

- **`act.txt` and page images.** Made by `build_supplement.py` and `render_supplement.py`, which are `build_texts.py` and `render.py` of 2026-12-14 run on the repaired cut. The format is the same.
  - 59 page images are included: tomo II, printed pp. 85–128, 136–137, 140–142, 144, 148–151, 158–160, 296–297.
  - The seven pages also in the first bundle (pp. 109, 110, 114, 115, 142, 296, 297) render byte-identical to it.
- **`README.md`.** The first bundle's README, verbatim in "The variables" and "Rules for every variable". Its other parts are changed only as follows:
  - **Opening and "What is in the bundle":** rewritten for 96 items, one session, no check items and `CONVENTIONS.md`.
  - **"The text layer":** verbatim, less the clause "which is why 35 acts are check items".
  - **"What you hand back":** new file names, and the six answers given at the end of the one session.
- **`CONVENTIONS.md`.** Verbatim sections of the two coding notes:
  - T1 notes: "How I read" and "Conventions I adopted where the README leaves a choice";
  - T2 notes: "Conventions I adopted in tomo II".

  It contains no tallies, check-item outcomes, uncertain-act lists or answers. Two phrases in T2 convention 1 are redacted, each **instance only**: the count of the earlier coder's abbreviated rows, and "the effect is large (see answer 1)". The rule itself is kept whole.
- **`PRIORS-TEMPLATE.md`.** The first template, with question 1 asked of 96 items and no check items, and with `CONVENTIONS.md` named as a source.
- **Deliverables.** Their names are not in `records/`:
  - `PROMPT-lanfranco-census-supplement-as-received-2026-12-15.md`
  - `PRIORS-lanfranco-census-supplement-2026-12-15.md`
  - `INSTANCES-lanfranco-census-T2S-2026-12-15.csv`
  - `NOTES-lanfranco-census-coding-supplement-2026-12-15.md`

## 5. Declarations

- **Read-back.** The prompt, README, `CONVENTIONS.md` and priors template were read back against `predictions/2026-12-14-lanfranco-census.md`. No hypothesis, reading, prediction or first-test term appears.
  - One word overlaps: "fault", in T1 convention 3 ("Fault-only loss clauses"). It is a coding category the tomo I coder named from the acts, and the tomo II coder already had it in the notes it was given. It is disclosed, not removed, because the rule it states is needed.
  - The skills available to the coding chat were not read back, as in the first batch.
- **What the coder learns beyond the first coders.** The README says that an error in the operator's selection script left these acts out. The regests show that the acts are mostly from 1216.
  - **Conventions.** The coder sees the earlier coders' conventions, which name acts and clauses of tomi I–II. It does not see their rows, tallies or answers, nor any ruling, correction or prediction.
  - **The tomo II coder's report.** The tomo II coder reported the six omitted acts it had seen (1168, 1169, 1171–1173, 1631). That is in its notes, which the coder is not given.
- **The coding chat.** It runs in a fresh chat with no access to the HistorEE Project or the maintainer's memory, and is granted only the bundle folder.
- **Priors.** The coder writes new priors for the supplement, and they are committed before it opens `sources/`.
- **The operator is not blind.** This brief is written by ai, which coded tomo I and has read the tomo II record, the rulings and the predictions file. None of that is in the bundle.

## 6. What this operator session spent (standing table, `logbook/4`)

- **Budget.** Rebuild the frame and the 96 texts (rung 2–3: regests and structure). Measure nothing new. Read no act beyond its regest.
- **Reconciled.**
  - **Frame:** as budgeted. The 96 regests were read to check the repair.
  - **Act texts:** the 96 `act.txt` files were opened only to check where they start and how long they are. The text of one, act 1168, was seen in full while checking the format.
  - **Act 1566:** its text was read on 2026-12-15 to check the rulings (not a supplement act).
  - **Session:** this session is the tomo I coder (`NOTES-lanfranco-census-coding-2026-12-14.md`), so its blind on Lanfranco was spent before this brief.
- **Prejudices.** Nothing for the coding chat, which is fresh.

## 7. Files

- **Bundle:** `~/GitHub/_blind-lanfranco-supplement-2026-12-15`. Manifest `MANIFEST-lanfranco-census-supplement-bundle-2026-12-15.sha256`.
- **Copies of the bundle's documents:**
  - `BUNDLE-README-lanfranco-census-supplement-2026-12-15.md`
  - `BUNDLE-CONVENTIONS-lanfranco-census-supplement-2026-12-15.md`
  - `PRIORS-TEMPLATE-lanfranco-census-supplement-2026-12-15.md`
  - `PROMPT-lanfranco-census-supplement-2026-12-15.md`

  The CSV header is byte-identical to `BUNDLE-lanfranco-census-INSTANCES-header-2026-12-14.csv`.
- **Scripts and intermediate files:** `SCRIPTS-lanfranco-census-supplement-2026-12-15/`. Nothing is withheld.
