# Rulings on the adjudication of pass geniza-partnership-2026-12-03

Maintainer: MS (Michael Schiltz). Date: 2026-12-03.
Pass: blind first coding `geniza-partnership-2026-12-03`, frozen in `proposed-of/` (priors sha256 ed0ce755…ace0c).

The agenda and recommendations came from the coding chat. **This review is not independent.** The coder proposed every item that was ruled on, and MS ruled on each one. The rows that follow from these rulings were re-derived from the frozen instance files by `SCRIPTS-geniza-partnership-2026-12-03-adjudication/split.py`. That script reads the frozen files and does not change them.

## Rulings

### 1. Split (S4)

**Ruling.** The single row is split into two rows in each dataset.

**Placement.** Instances are placed by the instance-level CF1:

| Row | CF1 | Instances |
|---|---|---|
| `geniza_partnership_joint` | 0 | 8: 1103, 2601, 2719, 4286, 5353, 7252, 8872, 9290 |
| `geniza_partnership_capital_labour` | 1 or P | 12: 1774, 2094, 2180 (+1421), 2513, 2717, 2734, 2981, 3168, 3524, 5335, 5351, 9252 |

**Unplaced instances.** Ten assigned instances have contribution or labour clauses that are lost or one-sided: 1111, 2405, 3084, 3096, 3430, 3445, 3451, 6430, 7842 and 15739.
- They are counted in neither row.
- Their states are reported in each cell's notes.
- Their placement is recorded in `INSTANCE-PLACEMENT-geniza-partnership-2026-12-03.csv`.

**Superseded rows.** The frozen rows `geniza_partnership` and `geniza_partnership_alloc` are superseded and are not entered.

**Coder's reading, for MS to confirm.** The coder also split the `_alloc` row, so that each form keeps a loss-allocation row that co-occurs with it. If the `_alloc` row is kept whole, A and B differ on RB3, RB4, VF1 and VF2, and the single row would mix them.

### 2. Ties

**Ruling.** A tie is coded `.TI`, never `P`. CONTRIBUTING §4 governs over the tie clause of S5.

**At application.** `.TI` must be added to `missingValues` in both datapackages. It is used in these cells:
- capital-labour row: TS3, CI1 and CI2;
- capital-labour `_alloc` row: VF1.

**Effect of the split on CI5.** The 2:2 tie of the frozen coding dissolves. CI5 is segregated in A (2601) and commingled in B (2180, 3524).

### 3. RB3

**Ruling.** The aḥrayut clause of 15739 is formulary under C8.

**Effect.**
- RB3 is `real-estate` in the capital-labour `_alloc` row, resting on 5335 alone (low, thin).
- RB3 is `.NR` in the joint `_alloc` row.
- 15739 is unplaced in any case.

### 4. Assignment

**Ruling.** The assignment is upheld as coded: 31 documents form 30 instances. The four borderline documents (3200, 4143, 8366, 35686) stay unassigned.

### 5. C6/A11

**Ruling.** LP2, LP3, AP1 and AP2 stay `.NR` in both rows. Naming the arrangement or its fund is not holding property. The strongest passages (2513, 5335) stay quoted in the capital-labour row's LP2 note.

### 6. Thin cells

**Ruling.** A cell that rests on one to three instances keeps its modal value at confidence `low`. It is barred from any comparative claim until the 20 held-back documents are coded. Each such cell is flagged THIN in its notes:

| Row | Thin cells |
|---|---|
| joint | TS3, CI2, CI5, LR4, FP2 |
| joint `_alloc` | VF1 |
| capital-labour | TS3, CI2, CI5 |
| capital-labour `_alloc` | RB3, VF1, VF2 |

### 7. Vocabulary

**Recorded as candidates, no value added:**
- RB1: a holder rule (peril on whoever holds the funds, 8872).
- TS2: a term ending on a condition ("until our capitals are recovered", 4286).

**Added now, VF1 `stipulated-trust`.** Draft definition for the loss_mitigation_forms vocabulary:

> **stipulated-trust**: the contract makes a named party's own statement (of loss, of what is owed, or of his dealings) decisive by stipulation, "as two valid witnesses" or free of oath (Hebrew *neʾemanut*). Distinct from `claimant-oath`, where the statement must be sworn.

**Instance recodes,** recorded in `INSTANCE-CHARS-DELTA-geniza-partnership-2026-12-03-adjudication.csv` (the frozen file is untouched):

| Instance | VF1 | Note |
|---|---|---|
| 1774 | `.NR` → `stipulated-trust` | |
| 2601 | `.NR` → `stipulated-trust` | Object of the trust lost; counted as general. |
| 4286 | `.NR` → `stipulated-trust` | |
| 2734 | stays `.NR` | The clause trusts the working party "on the profit"; VF1 asks how a loss is established. Counted, B's VF1 would read `stipulated-trust` 2:1 instead of `.TI`. **For MS.** |
| 3445 | stays `.NR` | One party's statement (C9/A6); unplaced in any case. |

### 8. Source language and scribe

**`jrb`.** `jrb` (Judaeo-Arabic) is added to `source_lang` in both datapackages. Every non-`.NA` cell moves from `ar` to `jrb`.

**Scribe.** A1's `scribe` is read strictly: it is filled only where the document names its writer, and signatories stay in `forum`. No instance changes, since all 67 already carry `.NR`.

## The re-derived rows

The full values and notes are in the PROPOSED-ROWS files.

| Dataset | Row | Instances | Cells | Changed from the frozen row |
|---|---|---|---|---|
| organizational_forms | joint | 8 | 33 | MG2 `single-principal` low → `collective` medium (7/8); CF1 `0` → `0` high (by construction); TS2 → medium; CI5 `.TI` → `segregated` (thin); AP3 `0` → `.NR`, FP4 `P` → `.NR` (their instances are unplaced) |
| organizational_forms | capital-labour | 12 | 33 | CF1 `0` → `P` low (7:5); **CF2 `.NA` → `P` medium (6/6)**; MG2 → `single-principal` medium (11/12); TS2 → `single-venture`; CI1 → `.TI` (6:6); TS3 and CI2 → `.TI`; CI5 → `commingled` (thin); LR4 → `.NR` |
| loss_mitigation_forms | joint `_alloc` | 8 | 10 | RB3, RB4 and VF2 → `.NR`; VF1 → `stipulated-trust` (thin) |
| loss_mitigation_forms | capital-labour `_alloc` | 12 | 10 | VF1 → `.TI`; RB3 `real-estate` (thin); RB4 `0` low (4 instances) |

**Check.** Every cell was checked by script against S5 on its placed instances, with ties coded `.TI`. No cell departs from it.

**Notes order.** Every note now begins with the source class. In the frozen rows, flagged cells put the flag first, contrary to the brief.

## Open for MS (not ruled)

- **a. The `_alloc` split** (the coder's reading of ruling 1, above).
- **b. RB4 in the joint `_alloc` row.** It is coded `.NR`, because the locator labour-party has no referent where CF1 is 0. If the schema conditions RB4 on CF1, the cell is `.NA`. The blind chat could not check.
- **c. 2734 on VF1** (ruling 7 table).
- **d. A further split of B.** CI1's tie follows CF1:
  - CI1 is none in all five CF1-1 instances (2180, 2734, 3524, 5351, 9252);
  - it is common in six of the seven CF1-P instances.
  
  The CF1-1 group holds all three instances that call themselves qirāḍ (2180, 3524, 9252). A split on CF1 (5 and 7 instances) would meet S4's count. It was not made.
- **e. The boundary of the capital-labour row** with the census's existing qirāḍ and ʿisqa forms. The coder saw only their `_alloc` codes (exposure declared in the NOTES), not their rows, so this boundary is for MS to settle.
- **f. 3084.** Its formulary carries a neʾemanut clause (נאמנים כשני עדים כשרים) that was not coded. 3084 is unplaced, so this changes no cell.

## Application checklist

1. Enter the four rows from `PROPOSED-ROWS-…-adjudicated-*.csv` and the four type rows from `PROPOSED-TYPE-ROWS-…-adjudicated-*.csv`. Do not enter the frozen `proposed-rows` or `proposed-type-rows`.
2. Add `.TI` to `missingValues` in both datapackages.
3. Add `jrb` to the `source_lang` enum in both datapackages.
4. Add VF1 `stipulated-trust` with the definition above. Log the RB1 and TS2 candidates.
5. Add works.csv rows for each edition: Ackerman-Lieberman 2007; Goitein, unpublished; Weiss 1967, 1970; Gil 1983; Goitein and Friedman 2009; Khan 1993.
6. Register the pass in PASSES in `check_counts.py`. Add the research-ledger entry name to the NOTES.
7. Assign record_ids in place of `OF-XXXX-NN` and `LM-XXXX-NN`.

**Coded absences.** These are unchecked against page images. Only the two A8 passages (1103 RB1, 3430 MG2) were looked at.
