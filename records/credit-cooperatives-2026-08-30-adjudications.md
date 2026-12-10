# `raiffeisen_kasse` / `schulze_delitzsch_verein` — adjudications, 2026-08-30

**Working copy** `~/GitHub/blind-mutual-pole-2026-08-30`. Coder `ai`, unreviewed.
No `git` run; `data.csv` not edited; nothing written outside `proposed-of/`.

## The result, stated plainly

**No rows are proposed. Neither form was coded. Not one of the ten targeted
values was filled.**

The reason is not that the sources declined to answer. It is that **the sources
are not there.** The Zotero collection named in the brief,
`HistorEE — credit cooperatives`, **does not exist**, and the library holds no
material on either form.

This is a finding about the acquisition, not about the census. The brief's
prediction — that this pair plausibly reaches `FP1=mutual-provision`, `LR4=P`,
`LR3=P` and `MG3=P`, and separates on `AP3` and `LR1` by construction — remains
untested. It has not been falsified. Nothing was learned about the ten cells.

## What was checked before concluding that

Step 1.5 in full, and it is worth recording the negative because the same search
should not be repeated:

1. **`zotero_get_collections`** — the complete collection tree, 60+ collections
   including ten `HistorEE — …` ones. No `HistorEE — credit cooperatives`.
   `zotero_search_collections "credit cooperatives"` returns nothing;
   `"HistorEE"` returns the ten that exist. The collection has not been created,
   or was created in a library this session cannot see.
2. **Author search.** `Guinnane` → one item, *German Debt in the Twentieth
   Century* (`9RGN4DY9`), a Goetzmann & Rouwenhorst chapter on twentieth-century
   sovereign and corporate debt. Nothing on cooperatives.
3. **Institution's own terms, in the source language** —
   `Genossenschaft` → one item, Haff 1910 on medieval *Transportgenossenschaften*
   (`MDTEH7NV`), already read out in the 2026-08-29 batch and found to be about
   carters' and boatmen's guilds. `Darlehnskassenverein`, `Vorschussverein`,
   `Kreditgenossenschaft` → nothing; the semantic fallback returns Vienna stock
   exchange histories, which is the search telling you it has failed.
4. **`Raiffeisen`** → exactly one hit in 5,673 items, and it is instructive.
   Item `4J8HWVFU` is an untitled **note** holding the transcribed table of
   contents of a German banking-history *Festschrift*; one chapter in it is
   *"Die Raiffeisen-Kreditgenossenschaften 1864: die Expansion des
   genossenschaftlichen Kredits im 19. Jahrhundert"* by **Timothy W. Guinnane**.
   The note has **no parent item and no children** — no bibliographic record for
   the volume, no chapter item, no attachment. It is a stray contents listing.
   See the acquisition brief: this is the cheapest lead in the library and it is
   one item-creation away from being usable.
5. **`Schulze-Delitzsch`** → no lexical hit anywhere.
6. **The 2026-08-29 sweep tag** `cooperative-pole-sweep-2026-08-29` → the ten
   beguinage-and-ship items of the last batch, nothing else. The twenty most
   recently added items are all from that batch. **No credit-cooperative
   acquisition has been made since.**
7. **The working copy** — no PDFs, DjVu or EPUBs loose in
   `blind-mutual-pole-2026-08-30/`; `raiffeisen` and `schulze` appear in neither
   repository, vault included.

## Why no rows rather than thin rows

The alternative was a pair of rows carrying `.NR` in all or nearly all 32 cells,
or values coded from general knowledge of the Raiffeisen and Schulze-Delitzsch
models. Both were rejected, and the second is the one worth naming.

**Coding these two forms from general knowledge would be easy and would be
fabrication.** The models are famous; unlimited joint liability at Raiffeisen
against limited liability and share capital at Schulze-Delitzsch is in every
textbook, and a plausible 32-cell row for each could be written in an hour. Every
one of those cells would fail the repo's own test — `CLAUDE.md`, *Coding
practice*: "Code from the maintainer's own sources and vault notes where they
exist, not from general knowledge"; and the skill's: "If you find yourself
writing a value you cannot point to a page for, that cell is `.NR`."

The specific damage would be worse than an empty batch. **`FP1=mutual-provision`
is the value the entity census has never held, and a textbook-sourced
`mutual-provision` would close the gap the vault has been arguing about since
08-29 without any evidence closing it.** The zero-instance list is the census's
own record of where it is thin; filling it from memory turns a diagnostic into a
decoration. `source_ref` would have to read `[verify]` on all 64 cells, and
`articulation` could never be `articulated` — CI enforces that — so the rows
would enter as an unfalsifiable block that later looks like coverage.

The all-`.NR` alternative is more honest but still wrong: a 32-cell row of `.NR`
asserts that a source was consulted and was silent. No source was consulted.
That is a different epistemic state again, and the schema has no token for it —
correctly, because the answer is *no row*.

## Comparative-concept hygiene, flagged in advance

Recording this now so it constrains the coding when the sources arrive, rather
than being discovered afterwards.

**`LR1=unlimited-joint` for `raiffeisen_kasse` must be read off the statutes,
not off the label.** The brief describes the form as carrying "unlimited joint
member liability", and that is the standard characterisation. But `LR1`'s value
set distinguishes `unlimited-joint` from `unlimited-several`, and German
cooperative law after the *Genossenschaftsgesetz* of 1889 offered three liability
regimes side by side, with cooperatives converting between them. A form that
spans two values of `LR1` must be **split**, on the rule the census already
applied to `ortoq`, `kabu_nakama` and `voc`. So `raiffeisen_kasse` as a single
row is a hypothesis about the form's homogeneity, and the source must be allowed
to break it.

**`AP3` and `LR1` are the cells the brief expects to separate the pair, and both
carry the 2026-08-18 locator repair.** Their locator is the *labour-supplying
party* where `CF1` is `1` or `P`, reverting to *members* where `CF1` is `0`. A
credit cooperative has no capital-labour asymmetry in the *commenda* sense, so
`CF1=0` and the locator reverts to members — but that must be coded from the
source, not assumed, because a Raiffeisen *Kasse* had a salaried *Rendant* and an
unpaid volunteer *Vorstand*, and whether that is `CF1=P` is a real question the
sources will have to answer before `AP3` and `LR1` mean anything.

**`MG3=P` is one of the ten targets and is the most likely to be forced.**
`MG3` is meaningful only where `MG1=membership`, and "membership is closed or
numerically restricted" is a poor fit for a cooperative whose admission is
open-in-principle but bounded in practice by a parish, a *Haftpflicht* register
and a *Vorstand* vote. The temptation will be to call that `P`. It may be `P`;
it may equally be `0` with the parish boundary recorded in `notes`. **`P` means
structural half-presence, not "the fit is awkward."**

## Two repository findings, independent of this batch

### 1. `build_views.py` silently produces an empty, plausible-looking view for `organizational_forms`

**This blocks Step 1 of the `code-a-form` protocol and it fails without an
error.** `load()` (line 68) takes the `--dataset` argument for `data.csv` but
**hardcodes the loss-mitigation vocabularies**:

```python
def load(dataset):
    base = ROOT / "datasets" / dataset
    chars = {... open(ROOT / "vocabularies" / "loss_mitigation_characteristic.csv") ...}
    types = {... open(ROOT / "vocabularies" / "loss_mitigation_type.csv") ...}
    rows  = list(csv.DictReader(open(base / "data.csv", ...)))
```

So `--dataset organizational_forms` reads the right rows against the wrong
characteristic set. Reproduce:

```sh
python3 scripts/build_views.py --dataset organizational_forms \
        --component risk-pooling --mechanism all --claim '' --out /tmp/v.md
```

The output is a well-formed table of **26 entity forms × the nine loss-mitigation
characteristics** `CN1 HZ1 HZ2 MB3 MC1 PR1 PY0 PY1 PY2`, every cell `--`, and a
"Forms" legend reading `(not in vocabulary)` against 25 of the 26 rows.

**Why it is silent rather than loud.** Four component names exist in *both*
vocabularies — `risk-pooling`, `owner-shielding`, `loss-sharing`,
`outcome-coupling` — so `select()` finds characteristics and the guard
`sys.exit("no characteristics with component ...")` never fires. Those four are
exactly the WP1 component set, i.e. **precisely the views an entity-census coding
session is told to generate.** A coder following the skill gets a table that
looks like a coverage map and reports that nothing has ever been coded.

Not in `CHANGELOG.md`. Distinct from the two `build_views` items already logged
there (the stale committed view at line 220 and the `--check` default mismatch at
line 369). No fix proposed here — it is a one-line change to derive the
vocabulary filenames from `dataset`, but `scripts/` is yours.

The comparative views for this session were therefore generated by a scratch
script outside the repo, and are reproduced in
`credit-cooperatives-2026-08-30-declined.md`.

### 2. `LR5=na` cannot be reached by coding, and should come off the target list

`LR5=na` is in the brief's ten. It is not acquirable by any form. As logbook 1
and `A scheme for extending the entity census` both record, the literal value
`na` in `LR5`'s `allowed_values` is **shadowed by the `.NA` sentinel**: `LR5` is
applicable only where `LR4 ≠ 0`, and every row where `LR4 = 0` correctly carries
`.NA` — fifteen of eighteen do. There is no state of the world in which a coder
should write the literal string `na`, so no acquisition can fill it.

That makes the honest count **nine reachable values, not ten**, and it means the
"eight of the ten are WP1" figure is really eight of nine. Recommendation:
either drop `na` from `LR5`'s `allowed_values` in a vocabulary-only commit, or
annotate it in the `definition` column as a reserved-and-unused literal. Either
way it should stop appearing in zero-instance lists as though it were a gap in
the evidence. **Not proposed in this batch** — a vocabulary change belongs in its
own commit, per the vault's own standing rule.

## `frictionless` is not installed where this session ran

Step 4 could not have been run even had there been rows:
`python3 -m frictionless validate` → `No module named frictionless` in the
sandbox on `macbook-air-local`. `check_dependence.py` and `check_vocabularies.py`
both run and both pass on the current `data.csv` (0 dependence problems;
vocabularies valid, 6 files, 159 codes) — recorded so the baseline is on the
record even though this batch changed nothing.

## What I recommend

1. **Create the collection and put something in it.** The acquisition brief
   beside this file names four DOI-verified candidates and one that is already
   half-present in the library.
2. **Re-run this batch unchanged once it is populated.** The aimed-cell analysis
   in the declined-cells file is written to be reusable: it states, per targeted
   value, what a source would have to establish. That is the part of this session
   worth keeping.
3. **Decide `LR5=na` separately**, before the next zero-instance list is drawn
   up, so that list stops carrying an unreachable value.
