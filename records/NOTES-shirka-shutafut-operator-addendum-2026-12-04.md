# Addendum — shirka-shutafut-2026-12-04 operator: the hand review of the bundle

Operator `shirka-shutafut-operator-2026-12-04`, ai, `claude-opus-5-5`, effort `high`. Written 2026-12-04, after `records/NOTES-shirka-shutafut-operator-2026-12-04.md` was committed (`596986a` and its parent), so it is a successor, not an edit.

## 1. What was done

MS built `~/GitHub/_blind-shirka-shutafut-2026-12-04` with the command in the brief, §8, at base `596986a`, and granted this chat the folder with delete permission. The script's own manifest, beside the folder, was not read: it lies outside the granted folder. The residual review was done instead by a sweep of every file in the bundle for the withheld forms, their sources and the forms under coding.

- **651 hits in 69 files before the review; after it, 0** apart from what was kept on purpose: Udovitch cited on visible `commenda` rows (no value), the `stipulated-trust` rule in `VF1`, one *ʿinān* in `cash_waqf`'s `key_source` (Ottoman practice, not doctrine).
- **The redactions** are listed by place and count in the bundle README (`records/BUNDLE-README-shirka-shutafut-2026-12-04.md`, "Redactions"). Definitions and type rows were edited by hand, string by string. Cell notes, logbook sections and vault notes were redacted by script, by sentence, line or section.
- **One repair of the operator's own error.** The vault redaction first replaced whole lines of `tags.md`, deleting tags in use; `validate_vault.py` failed. The file was restored from the vault as committed (its blob matched the index) and only four tag tokens removed. `validate_vault.py` then passed: 498 notes, every wikilink resolving.
- **Checks inside the bundle after the review:** `check_vocabularies.py`, `check_dependence.py` on both dataset directories, `check_softwrap.py`, `check_tables.py`, `check_quotations.py --strict`, `check_citations.py` (0 errors), `frictionless validate` on both packages, and all ten views `current` under `build_views.py --check` (`--mechanism all` for `organizational_forms`).

## 2. Read-back, second pass

The final README and priors template were read back against the predictions. **One channel found and closed:** both named the two `VF1` values `claimant-oath` and `stipulated-trust` while describing the redactions, and the predictions turn on exactly that contrast for the three `_alloc` rows. The value names were removed before the files were first committed. Shared six-word sequences with the predictions: README 1 (structural), template 0, prompt 0.

## 3. Spend, beyond the brief's §2

- **Titles of about sixty vault notes and twenty maps of content left in the bundle**, printed in the sweep's per-file counts. In this vault a filename is a claim. Prejudices any later blind use of those notes by this chat.
- **The sentences redacted in the definitions, the type rows, the doctrine files, the datapackage descriptions and the scripts**, read in context to edit them. The cell-note, logbook and vault sentences were redacted by script and not displayed.
- **Of `tags.md` in the live vault**, three lines.

The standing-table row in the brief's §11 should carry this paragraph's first item when it is filed.

## 4. Files

- `records/BUNDLE-README-shirka-shutafut-2026-12-04.md` = the bundle's `README.md`; `records/PRIORS-TEMPLATE-shirka-shutafut-2026-12-04.md` = its `PRIORS-TEMPLATE.md` (byte for byte, aligned before either was first committed).
- `records/PROMPT-shirka-shutafut-coding-2026-12-04.md`: the coding prompt, unchanged by the review.
- `records/MANIFEST-shirka-shutafut-bundle-2026-12-04.sha256`: README, template and the two sources, the sources declared `uncommitted`.
