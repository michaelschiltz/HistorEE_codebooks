# Rulings — shirka-shutafut-2026-12-04: adjudication at application

Ruled by MS on 2026-12-04 at about 22:05 JST, at application of the blind first coding of `shirka_mufawada`, `shirka_inan` and `shutafut`. Put to him by the applying chat (`claude-opus-5-5`), which was also the coding chat: the coding record was frozen in the bundle's `proposed-of/` and committed (`d748a41`) before the live tree was approached. No cell was reconsidered after the freeze except as these rulings direct.

The record: `records/NOTES-shirka-shutafut-coding-2026-12-04.md`, the proposed rows, the instance files, `records/PRIORS-shirka-shutafut-2026-12-04.md` and `records/CORRECTIONS-shirka-shutafut-priors-ordering-2026-12-04.md`.

## Ruling 1 — a two-limb characteristic fails when either limb fails (`AP2`)

**Question.** `AP2` holds only if neither members nor their creditors can force partition. For the two *shirka* forms the members' limb fails outright: either partner can dissolve alone in the other's presence (al-Sarakhsī, *Mabsūṭ* 11, pp. 202, 209). The creditors' limb is not addressed. The coding gave 0. The commenda secondary pass kept `.NR` where one limb was answered and the other was unevidenced (OF-R0091).

**Ruling.** A conjunction fails if either limb fails. Where one limb is shown to fail, the cell is 0, whatever the other limb's evidence. `.NR` is right only where no limb is shown to fail and at least one is unevidenced.

**Consequences.**

- `shirka_mufawada` and `shirka_inan` `AP2` = 0 stand as coded.
- `shutafut` `AP2` = `.NR` stands. The members' limb is only partial there, since division is blocked while goods with a known time of sale are unsold (4:4), so no limb fails outright.
- **Flagged, not repaired:** the `commenda` `AP2` cell replaced through OF-R0091 kept `.NR` while recording that the creditors' limb «points against». Under this ruling that cell needs a separate recode pass to decide whether the limb is shown to fail. Nothing in this batch touches it.

## Ruling 2 — "like one person" is not legal personality (`LP1`, `shirka_mufawada`)

**Question.** Al-Sarakhsī says three times that the two *mufāwiḍ*s are «like one person» (*ka-shakhṣ wāḥid*), or «have become one person», in what each undertakes by way of trade, while the *mufāwaḍa* stands (pp. 174, 190, 214). He grounds this in mutual suretyship and agency. The coding gave `.NR`.

**Ruling.** `.NR` stands. The phrase describes the partners' unity for trade, not a person distinct from them, and the text never asks the personality question. The three passages stay quoted in the cell's notes.

## Ruling 3 — instance files of a multi-form pass stay `STANDALONE` (`check_counts.py` C4)

**Question.** C4 requires one instance row per (unit, characteristic). In this pass one printed page or *halakha* often bears on the same characteristic for several forms. The coding also wrote one row per quotation, against the README's one row per unit. The files were registered in `STANDALONE` so they could be committed (`d748a41`).

**Ruling.** They stay `STANDALONE`. No successor files are issued. The defect is recorded in logbook 3: C4 should key on `type_id` for a pass whose units bear on several forms. The record also notes the coding chat's own error of one row per quotation.

## Ruling 4 — the priors commit is confirmed by its hash before a source is opened

**Question.** The priors of this pass were committed after the coding chat opened the sources. The first import had failed unnoticed (`python` is not on the maintainer's machine), and the coding chat went ahead on the report «Everything was pushed» (`records/CORRECTIONS-shirka-shutafut-priors-ordering-2026-12-04.md`).

**Ruling.** Adopted. A coding chat opens no file in `sources/` until it has seen evidence of the priors commit itself, in one of two forms:

- the `git log` line naming the commit, pasted by the maintainer, with the priors' sha256 matching the file's;
- or, where the chat can read the live tree, the file present in `.git/index` with the matching blob hash.

A report that the priors were pushed is not that evidence. The rule goes into CONTRIBUTING §3 and is proposed as an edit to the `run-a-coding-batch` skill.
