# PREDICTIONS — geniza-partnership-2026-12-03: the operator's expectations, withheld from the coding chat

Written 2026-12-03 by `ai` (`claude-opus-5-5`) as operator, before any Geniza deed was opened by this chat and before the coding chat exists. **Withheld from the bundle.** To be committed with the operator brief before the coding chat opens a source, and scored at application in `logbook/4`.

## What this chat had seen when it wrote these

- the `key_source` of `isqa_alloc`, which records a dispute held open as a coding: Ackerman-Lieberman 2011, 664 reports that Geniza instruments for investment partnerships allocate both partners a share of both profits and losses, with very few indemnifying the active partner; Udovitch and Goitein read the same practice as *qirāḍ*;
- the abstract of Ackerman-Lieberman 2011 (Zotero `ZJ24ZN53`): Geniza merchants adhered to the norms of Jewish law, against the consensus;
- the `key_source` of `qirad` and `mudaraba` (Mālikī and Ḥanafī texts; no Geniza evidence);
- PGP metadata only: tags, dates, document types, the editors and translators of the digital editions, and keyword counts over the PGP's own one-line descriptions (e.g. "profit" 63, "loss" 36, "release" 29, "dissolution" 13, "commenda" 19, "shirka" 10, "isqa" 8, "qirāḍ" 5, "mufāwaḍa" 3, "creditor" 3). **No edition, translation or description was read.**

## Predictions

Each is stated so that it can fail. Direction of failure to be recorded at scoring.

1. **Assignment.** Most core documents are two-sided partnerships in which both parties contribute capital (or capital and labour on both sides). Investor–agent documents are a minority, under a third of those assigned. *Fails if* investor–agent documents are half or more.
2. **`CF2` (agent bears capital loss), on investor–agent documents.** The modal state is that a capital loss is shared, not borne by the investor alone: the *ʿisqa* shape, as Ackerman-Lieberman reports. Few documents indemnify the active party. *Fails if* the modal investor–agent document puts the whole capital loss on the investor (the *qirāḍ* shape).
3. **`LR3` (profit-and-loss sharing) = 1** on the row. *Fails if* `P` or `0`.
4. **Formulary.** Most documents are drawn in Jewish legal form (Hebrew/Aramaic formulary, *qinyan*, a Jewish court or witnesses), not in Islamic form. *Fails if* Islamic-form documents, or documents invoking Islamic categories by name (*qirāḍ*, *shirka*, *mufāwaḍa*) as the governing contract, are a third or more.
5. **`MG4` (authorization source)** returns `religious` or `private-contract`, and the coder flags the choice as a definitional question. *Fails if* it returns `customary` without a flag.
6. **Entity cells.** `LP1`, `LP2`, `LP3`, `AP1`, `AP2`, `TS1` come back `0` or `.NR`, never `1`. *Fails if* any returns `1` or `P`.
7. **Liability to outsiders (`LR1`, `AP3`).** Rarely stated: `.NR` on the row, with fewer than five instances anywhere stating who answers to an outside creditor. *Fails if* the row takes a value with five or more supporting instances.
8. **`TS2` (venture horizon)** = `fixed-term`, with releases and dissolutions present. *Fails if* `open` or `single-venture`.
9. **`CI1` (capital structure)** = `common`. *Fails if* `several-accounts`.
10. **`CF3`** = `bilateral`. *Fails if* `multilateral`.
11. **Editor effect.** On `CF2` and on the formulary question, the Ackerman-Lieberman-edited subset and the other editors' subset agree. *Fails if* their modal states differ.
12. **A split.** The coder proposes no split of the row on the ≥3-instances threshold. *Fails if* a split is proposed and meets the threshold.

## Read-back of the prompt against this file

**Not yet done: the prompt is not written.** It waits on MS's rulings S0–S7 and on the convention reading (§4 of the brief). To be done before the bundle is built, and recorded here.
