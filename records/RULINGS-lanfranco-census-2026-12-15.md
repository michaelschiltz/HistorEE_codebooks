# Rulings: Lanfranco census, OG1 and the pro libra clause, 2026-12-15

Ruled by MS on 2026-12-15, on ai's recommendation, after both coding sessions were closed and committed. The coding records are:

- tomo I: `INSTANCES-lanfranco-census-T1-2026-12-14.csv` (sha256 `04680d213af2f121cb8ab1b9ecd40d2d91fc72bebd1a75629af944ffb0990b77`) and `NOTES-lanfranco-census-coding-2026-12-14.md` (sha256 `db0f60986ad8c1e3cd243106194058cf5a59b936691ca9069385579accfcea78`);
- tomo II: `INSTANCES-lanfranco-census-T2-2026-12-14.csv` (sha256 `21c4af0386158133a2c7f07c58a0c53a8f038bf988b434149f4c03cad6a9f32d`) and `NOTES-lanfranco-census-coding-T2-2026-12-14.md` (sha256 `94afddce70860cc07db6b72568aec56e75509ecf3b22de7170a6d8d1a04e2f2d`).

The records stay as coded. These rulings define the readings under which OG1 is reported. No other variable is affected.

**On blindness.** ai coded tomo I and read the tomo II record before recommending these rulings, so ai is not blind to the results. Ruling 1 is a rule applied to a list that the tomo II coder fixed (T2 convention 1). Ruling 2 applies the rule of `RULINGS-own-goods-adjudication-2026-12-14.md`, ruling 2, as it already stood. The per-act judgments it needs are listed below so that they can be checked.

## Ruling 1: *etcetera* incorporates the pro libra clause

In the 1225–1226 register the notary usually writes the pro libra clause only as *Simul debent implicari etcetera*. The tomo II coder coded these rows OG1 `not-stated` and flagged them `abbreviated`, under the bundle README's rule for abbreviated entries ("code what is written"; T2 convention 1).

**Ruling.** *Etcetera* is a stopper, not an omission. The written incipit incorporates the clause by reference, as the README's continuation rule incorporates an earlier act. The reference is determinate: all 157 OG1 quotes in either CSV that contain *simul debent implicari* written in full go on to *cum aliis que porto* (or *alia mea*). There is no other completion in the cartulary. Each of the 103 rows is therefore read as carrying the full clause, and coded as the full clause is coded (ruling 2 decides how that is).

This holds whether the *etcetera* is the notary's or the editors'. If it is the editors', the manuscript carries the clause in full. Checking the register (Archivio di Stato di Genova, *Notai antichi*, registers II, 1 and II, 2) would settle the evidential grade, not the reading.

- **Rows (103, all tomo II):** 927 1255 1336 1342 1343 1345 1346 1354 1355 1357 1358 1359 1360 1361 1363 1366 1367 1368 1370 1372 1374 1375 1377 1381 1382 1383 1390 1456 1485 1520 1526 1527 1530 1531 1536 1542 1543 1544 1547 1548 1552 1555 1556 1557 1558 1559 1561 1562 1563 1565 1567 1569 1573 1574 1576 1577 1579 1581 1583 1584 1585 1586 1587 1601 1604 1605 1606 1607 1609 1610 1612 1613 1616 1617 1618 1623 1624 1625 1632 1636 1637 1638 1639 1641 1643 1645 1647 1648 1649 1650 1651 1652 1656 1663 1664 1665 1715 1722 1745 1751 1760 1762 1763.
- **1722** (*Simul debent implicari in reditu etcetera*) carries the *in reditu* variant, which is attested in full (e.g. 1680).
- **1574 and 1650** stop at *Simul debent implicari.*, with no *etcetera*. They are read the same way, as the weaker case: investment "together" presupposes something it is together with. They are two rows and move no figure.

## Ruling 2: the pro libra clause alone does not show the trader's own capital

The bundle README lists, as an `alongside` example, "his other goods traded together with it, with expenses or profit reckoned *per libram*". Both sessions followed it, and coded *Simul debent implicari et pro libra expendere et lucrari cum aliis que porto* and its variants (*communiter*, *separatim*, *in reditu*) as `alongside`. The clause says that the capital shares expenses and profit pro rata with the other goods the trader carries. It does not say that those goods are his. They may be other investors' commendas. That is the reading ruled on 2026-12-14 for the same kind of clause (`RULINGS-own-goods-adjudication-2026-12-14.md`, ruling 2: "goods carried 'cum aliis' without an owner named may be other commendators'").

**Ruling.** OG1 is reported under two readings:

- **R1, pooling clause.** As coded, with ruling 1 applied. `alongside` here measures that the capital is pooled with other goods carried in the same venture. It describes the cartulary's contract practice, not ownership.
- **R2, own capital.** `alongside` only where the act itself shows that the goods or money travelling outside the traded capital are the trader's: named as his (*mea*, *de meis*, *mihi proprias*, *cum meis*), held at his fortune, or his share in a societas or ship in the same venture. Otherwise `not-stated`. Joint-stock components are unaffected. This is the reading for any test of the trader's own wealth exposed to the same wreck, consistent with the scored reading of the own-goods record.

**Rows kept `alongside` under R2 (12):**

| Act | Ground in the act |
|---|---|
| 138 | *porto lib. .LXXXX. mihi proprias* |
| 266 | *porto de meis lib. .XXVII.* |
| 327 | the agents' own societas with Gualterius de Besenzono travels in the same venture (as own-goods ruling 2, the societas reading) |
| 557, 558 | *porto de meis propriis lib. .XXVIIII.* |
| 666 | capital invested *in nave mea et sociorum*: his share in the ship is in the same venture (ai's judgment; the coder decided on the pro libra clause) |
| 863 | *implicitas cum meis* |
| 878 | *mutuate cum meis*: his money lent with the investor's on the same sea exchange |
| 885 | licence to leave the goods *cum aliis meis* |
| 1016 | ten of the twenty pounds are a gratuitous loan at the agent's fortune, traded in the same venture |
| 1553 | *implicitas in nave et in alia mea implicita* |
| 1634 | *exceptis lib. .XV. que sunt implicite in mea implicita* |

**`both` under R2:** 407 stays `both` (*porto ultra predictam societatem lib. .XLV. mihi proprias*). 815 becomes `joint-stock`: the investor's declaration that four pounds of the traded sum are the agent's stands, but its pro libra clause names no owner.

**Moved to `not-stated` under R2:** every other `alongside` row, that is, 170 rows coded `alongside` and the 103 rows of ruling 1. Three of these need a word:

- **139** names its own goods only in act 138. A cross-act inference does not enter the coding (own-goods ruling 2, act 954).
- **633** says *cum aliis que portamus*; the act does not say whose.
- **1566**: the T2 notes' "of his own" refers to the investor's capital (*lib. .XX. jan. tuas*), not the agent's.

## Figures

Partnerships, both tomi, n = 359 (1772 and 1773, OG1 `.IL`, excluded):

| OG1 | as written | R1 | R2 |
|---|---|---|---|
| alongside | 182 (50.7%) | 285 (79.4%) | 12 (3.3%) |
| both | 2 | 2 | 1 |
| joint-stock | 9 | 9 | 10 |
| not-stated | 166 | 63 | 336 |

The as-written column is not a reading; it is given for reference to the coding records. Answer 6 in the T2 notes (the priors) is unchanged in direction under R2: the predicted 28% joint-stock and 53% not-stated meet 3% and 94%.

## For future bundles

These are amendments to the bundle README template, not to the Lanfranco bundle's committed README:

- **Abbreviated entries.** Where the words written identify a formula written out elsewhere in the same register, code the state from that formula and flag `abbreviated`. Quote the written incipit and give its locator in the variable's quote and locator columns even when the state is `not-stated`. T2 has the 103 incipits only in `notes`.
- **OG1 `alongside`.** Drop "with expenses or profit reckoned *per libram*" as a sufficient example. A pooling clause shows `alongside` only where the act names the other goods as the trader's.
