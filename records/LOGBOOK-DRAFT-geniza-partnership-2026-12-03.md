# Logbook draft: geniza-partnership-2026-12-03

Draft entries for the maintainer to place, edit or reject. Written by the coding chat (`ai`, `claude-opus-5-5`, effort `high` as asked, not verified). The record IDs are placeholders.

## Logbook 2 (data inclusion and exclusion), 2026-12-03

**Geniza partnership: first coding, blind, from 67 documents.** New rows `geniza_partnership` (organizational_forms) and `geniza_partnership_alloc` (loss_mitigation_forms), coded under RULINGS-geniza-partnership-2026-12-03 and its amendments.

- **Corpus.** The Princeton Geniza Project's own tagging (S1): every legal document tagged partnership, commenda, qirad, investment, muslim partners or non-jewish partners, with a digital edition, before 1300. That is 87 documents, of which 20 are held back for replication (S2). This tagging is the rows' survival and selection rule.
- **Assignment** was by structure (C1, A9, A10): 31 of 67 documents, forming 30 instances, are assigned. The 36 not assigned are:
  - releases and court records that restate no terms;
  - powers of attorney;
  - wage and apprenticeship contracts;
  - deposits, an inheritance division and a deathbed statement;
  - fragments whose profit provision is lost. Four of these are flagged as borderline for MS: 3200, 4143, 8366, 35686.
- **Dates.** The assigned instances date from 1061 to 1239, eight of them undated.
- **Split proposed (S4).** The coding chat proposes splitting the row into a both-capital, both-labour variant (8 instances) and a capital-labour variant (12 instances), on CF1, CF2, MG2, CI1 and TS2. Not applied, pending MS.

## Logbook 4 (tests done and results used or discarded), 2026-12-03

**Priors scored against the blind coding.** The priors were committed and pushed before any source was opened (`records/PRIORS-geniza-partnership-filled-2026-12-03.md`, sha256 `ed0ce755…ace0c`).

- **Falsified:** CF2 (expected `0`/`.NR`; found `P` in 6 of 6 capital-labour instances that state it), LR4 (expected `0`; `1` in 3), MG2, CF1, TS3, AP3, FP2, FP4, RB3, RB4.
- **Coincidences with leaked values of withheld rows:** LR2, LR4, LR6, MG2, CF2 and VF1 were marked in the priors as coinciding with values leaked from withheld rows. Of these, CF2 and LR4 came out against the leaked pattern, and LR6 came out symmetric, not upside-only.
- **A8, the image-check rule for divergent editions:** applied twice (1103 RB1; 3430 MG2); neither image settled its reading.
- **Translations** diverge from the editions at cell-bearing points in 1103, 1774, 2513, 2719 and 5353, and at the point of assignment in 8946 (a "mufāwaḍa" that is a discussion).

## Logbook 1 (database architecture), 2026-12-03: open questions raised, not decided

- **CF2's `applicability_on` CF1.** With CF1 derived as a mode across mixed variants, CF2 becomes `.NA` and removes the working party's loss share from the row.
- **S5 against CONTRIBUTING §4 on ties.** S5 codes a tie `P` where allowed; CONTRIBUTING makes every tie `.TI`. The first `.TI` (CI5) needs the token added to `missingValues`.
- **VF1 lacks a value for a stipulated trust clause** (neʾemanut, "as two valid witnesses"), found in five instances.
- **RB1 lacks a value for a holder rule** (8872).
- **TS2 lacks a value for a horizon set by an internal condition** (4286).
- **`source_lang` lacks `jrb`** (Judaeo-Arabic). The cells carry `ar`.
- **The aḥrayut clause (C8 or RB3?).** Is the clause charging the whole estate formulary under C8, or security under RB3? 15739.

## Logbook 5 (quality and nature of sources), 2026-12-03

- **Editions.** Mostly Ackerman-Lieberman 2007, often with Goitein's unpublished transcription of the same text, and Weiss 1967 and 1970, Gil 1983, Goitein and Friedman 2009, Khan 1993. Some files print different fragments or sides under different editors (2094, 7252, 7959, 9294), so "two editions" is not always two readings of one text. Each of these needs a row in `references/works.csv` before application.
- **Images.** None was used except at the two A8 passages. The coding chat could not read the hands reliably enough to check coded absences against images.
