# Working on this repo

Coding datasets for *Clearing and Settling the Realm* / HistorEE. `CONTRIBUTING.md` is the coding protocol and `CHARACTER-CODING.md` is the methodological rationale with its literature. These rules govern any assistant work here, whichever agent or model does it, and take precedence over general instincts about "helpfully" adding structure. This file was `CLAUDE.md` until 2026-12-05; `CLAUDE.md` is now a one-line pointer here, kept for Claude Code.

## Skills: the procedures behind the rules

Procedures longer than a rule live as **skills**, one folder each under `.agents/skills/<name>/`, in the open Agent Skills format (a `SKILL.md` with `name` and `description` frontmatter). Agents that discover skills load them from there; Claude Code finds them through the `.claude/skills/` symlinks. **An agent that does not discover skills must read the named file in full before the task it covers.** This file, `CONTRIBUTING.md` and `CHARACTER-CODING.md` take precedence over any skill.

| Before you …                                                                       | Read in full                                                                                       |
|------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| code a form from sources, propose rows, or do anything inside a blind bundle       | `.agents/skills/code-a-form/SKILL.md`                                                              |
| plan a batch, build a blind bundle, or apply an approved proposal to the live tree | `.agents/skills/run-a-coding-batch/SKILL.md`                                                       |
| turn an online collection or finding aid into a vault reference note               | `.agents/skills/bookmark-collection-to-foam/SKILL.md` in `HistorEE_vault` (it writes to the vault) |

- **One procedure for every coder.** A skill names operations, not tools, because `coder_model` and `recodings.csv` treat a second model as a second rater, and that comparison means something only if every coder followed the same text. Never fork a skill per model or per tool.
- **Environment notes carry the tool calls.** `references/env-<environment>.md` inside a skill maps its operations onto one environment's tools (`env-claude-ai.md`, `env-claude-code.md` so far). A note may say *how* a step is done, never *what* the step is; anything else belongs in the skill. Write a note for a new environment when someone first works in it, not before.
- **A skill change is a protocol change.** Bump `metadata.version` in its frontmatter, record the change in `CHANGELOG.md`, and, where it alters how coding is done, in the logbook. Skills ship in every blind bundle and the manifest records their hash, so they are read back against the withheld section like the prompt (`run-a-coding-batch`).
- **The repository copy is canonical.** Copies installed elsewhere (the maintainer's claude.ai account, a user's global skills folder) are built from these folders with `scripts/package_skills.sh`, never edited in place.

## The standing instruction

**The maintainer is a financial historian, not a specialist in classification theory or phylogenetic systematics.** He has said so explicitly. That places the burden on the assistant: do not make coding-ontology decisions silently and do not assume a methodological consequence will be noticed.

When a request or a coding decision has consequences in that literature, **say so before acting, in plain terms, with the specific failure named.** Examples of things to surface rather than quietly handle:

- a new characteristic that duplicates an existing one, or that is only meaningful conditional on another;
- a characteristic imported from one tradition and applied to others (the *waqf*-shaped `AP4`, `MG4`, `FP4`);
- a request that would license an unweighted similarity or clustering claim;
- a proposed value that conflates uncertainty with partial presence;
- a coding that would launder a source's silence into an asserted absence.

Being right and unhelpful is a failure. Being agreeable and wrong is a worse one. State the objection, give the recommendation, then do what is decided.

## Before adding a characteristic

Discriminating power is free: with enough characteristics **any** two forms separate, so "it lets us tell X from Y" is never a justification. Five tests, in `CHARACTER-CODING.md` with citations:

1. **Well-formedness.** Does an existing characteristic silently ask two questions? If yes, splitting is mandatory — that is a repair, not an embellishment. `LR2`/`LR6` is the worked case.
2. **Ontological dependence.** Is it meaningful only given another's state? Then record it in `applicability_on`; do not treat it as a free dimension.
3. **Comparative-concept hygiene.** Is it defined in terms available to *every* tradition, or borrowed from one? Borrowed categories get flagged in the vocabulary, not silently applied.
4. **Discriminant validity.** Does it ever take a value the existing characteristic does not predict? Unanswerable from the desk. Only forms answer it.
5. **Diversity budget.** Characteristics are paid for in forms.

**Default recommendation in almost every case: add forms, not features.** Two new forms in one session produced two falsifications; no amount of reasoning did.

## Claims, not columns

The matrix serves three purposes with three different constraints. Do not let a rule from one migrate to another — the assistant has already made this mistake once by importing a QCA threshold into a descriptive coding that has no outcome variable.

- **Description.** No budget. More characteristics is strictly better. This is most of what the matrix does.
- **Similarity and distance claims** — clustering, "convergence pair", "A is more like B than C". The ugly duckling theorem binds here and **adding forms does not help**; only a declared weighting does. Never run or endorse an unweighted distance computation over the full characteristic set.

  **The declared weighting already exists**: the `component` and `work_package` columns. WP2 carries the application's five (entity shielding, capital lock-in, transferable claims, legal personality, perpetual succession); WP1 carries four (owner shielding, outcome coupling, loss sharing, risk pooling). Twelve characteristics are `none` in both and are description only (`CI5` became the twelfth on 2026-10-11). **Any comparative claim must state which set it runs on, and must never run on all 33.** Nor may it group characteristics by facet (the two-letter prefix): facets are filing addresses, and components cut across them (`CHARACTER-CODING.md` rule 4). **Any distance or similarity computation uses the rule declared in `CHARACTER-CODING.md` rule 5** (Gower-type, per-component weights, missing tokens excluded, a coverage floor, two sensitivity tests, and a third, for milieu (`MB1`), on WP1 claims); never improvise one. A characteristic marked `none` is `none` because the theory makes no prediction about it; promoting one into a set is a theoretical claim needing the same justification as adding a characteristic, and the set must be fixed before the coding it will be used on rather than assembled afterwards.
- **Configurational or causal inference.** The QCA case-to-condition budget binds here and binds hard. At present *n* this is not available; say so rather than producing it.

## Missing values

`.NR` not recorded in the source · `.IL` illegible · `.NA` not applicable · `.TI` tied across a form's instances (no modal state; since 2026-12-03) · `.NV` no fitting value in the vocabulary (the source answers, no allowed value fits; since 2026-12-09) · `0` an observed absence. A cell not yet coded has no row. Conflating these is the fastest way to discredit the dataset.

- **A source that does not address a question yields `.NR`, never `0`.** `bazacle_mill AP1` and `asiento_averia AP1` are both `.NR` because neither source asks whether a member's private creditors could reach the fund. Coding `0` would assert an absence the evidence cannot support.
- **Inapplicability runs backwards.** If a child characteristic is `.NA`, that is evidence about the parent's value. `waqf_khayri LR4` was corrected from `P` to `0` on exactly this reasoning.
- When `value` is `.NA`, propagate `.NA` through `confidence`, `source_ref` and `source_lang`.

## `P` means half-present

`P` is a structural state, not a hedge. Uncertainty belongs in `confidence`; functional analogy belongs in `notes`. **A `P` sitting beside `low` confidence and a note arguing for `0` is almost always a `0`** — that is how the *waqf* pooling error survived.

## Dependence: two relations, never merged

`applicability_on` records whether a cell *exists*. `dependence_group` plus `dependence_scope` record whether it *adds evidence*. Collapsing them into one column repeats the conflation the columns exist to catch.

A dependence asserted on logical grounds is a **hypothesis**. `agent-loss-exposure` was asserted as one degree of freedom and `asiento_averia` separated it on substantive values within a day.

## Coding practice

- **Code from the maintainer's own sources and vault notes where they exist**, not from general knowledge. `asiento_averia` was coded from his Hierro Anibarro notes; `bazacle_mill` from the supplied paper. Where a vault note flags a question as open, the coding inherits `low` confidence and says so.
- **Preserve the source's limits.** Carry `[verify]` flags through rather than resolving them by assertion. Where an author hedges — Le Bris, Goetzmann & Pouget call share standardisation "a preliminary for depersonalization" — the coding does not exceed the hedge.
- **Verify citations before entering them.** Resolve DOIs through CrossRef rather than from memory; mark anything unresolved as unverified in the note. Memory has been wrong in this repo's history.
- **Record disagreement as a coding, not a verdict.** `bazacle_mill FP1=mixed` holds the Harris versus Le Bris/Goetzmann/Pouget dispute open deliberately.

## Attribution

`coder=ai` marks provisional assistant codings pending human verification, and the datapackage description, the `coder` field description and the "PARTLY ASSISTANT-CODED" title all depend on it. **Do not bulk-convert `ai` to initials.** If adoption needs recording, propose an additive `verified_by` column, which preserves who entered a row against who checked it.

**Every `ai` row also carries `coder_model` and `coder_effort`** (since 2026-09-26; logbook 1). Fill both on every new or re-coded row with the coding chat's model identifier and effort setting, e.g. `claude-opus-5-5` / `high`. A blank is a declared missing value, so no check will catch a forgotten one. Re-codings do not overwrite history: each goes to `recodings.csv` with `value_at_recoding` and `adjudication=pending`, and `data.csv` changes only when MS adjudicates `replaced`. **Every `recodings.csv` row also fills `source_class`** (since 2026-09-27; logbook 1): the class of the cited *passage* (`secondary`, `primary-transactional`, `primary-normative`, `primary-institutional` or `mixed`), not of the publication that contains it.

## Reserved terminology

Mirrors the vault's rules; the same words appear in `notes` fields.

- **`genetic` is reserved for biological heredity.** Never for the descent of institutions.
- **`convergence` means strict cladistic convergence** — independent arrival from *different* ancestral conditions. Where a shared ancestral condition is plausible, the word is **parallelism**. Le Bris, Goetzmann & Pouget's joint-stock case fails this test on their own evidence.
- **`hazard` and `risk` are not interchangeable, and the secondary literature treats them as if they were.** A **hazard** is a peril conceived as an event that may befall: no distribution over outcomes, not priceable, met by avoidance, sharing or propitiation. A **risk** is a peril conceived as a quantified distribution: priceable, and therefore transferable to a party with no stake in the venture. The movement from the first conception to the second is the semantic shift the project describes, and calling the earlier thing a "risk" makes that shift invisible by naming its endpoint as though it had always obtained. Harris (2023) writes of "maritime risks" and "risk mitigation" for institutions his own Knightian framework places under *uncertainty* — general average above all. **Do not inherit that usage.** Where a characteristic must be neutral as between the two conceptions, name it for the peril: `PR1` is "peril priced ex ante", not "risk priced ex ante".
- **Units are instruments, not populations.** Institutions are transmitted as texts and drafting practices. Never describe a legal tradition as a population with a heritable disposition, and object when a source does.

## Markdown prose style

Every Markdown file in the repo is **soft-wrapped**: one physical line per paragraph, list item and blockquote, with blank lines between blocks. Do not hard-wrap prose at a column width — let the editor wrap. Hard-wrapped entries have had to be re-flowed by hand after the fact. Headings, tables, `---` rules, and fenced or indented code are exempt. This is a house-style rule, not a data rule, but it applies to every file an assistant writes. **`records/` is exempt from both rules and from tidying of any kind**: it is the tracked batch record — priors, prompts, coding notes, proposed rows — preserved verbatim so that what the deposit claims about how it was made can be checked. Never reformat it. The rule attaches at a file's first commit: a file a session writes into `records/` itself has its tables aligned once, before that commit, with `python scripts/check_tables.py --fix --new-record <file>`, which refuses any file Git already tracks; anything carried out of a blind bundle goes in exactly as received. `proposed*/` stays ignored and holds only work in flight. See `records/README.md`. **Tables are exempt from the wrapping rule but have one of their own: they are padded to equal column widths**, so that a table is legible in the raw file and not only after rendering. `scripts/check_tables.py` enforces it repo-wide and `--fix` aligns in place; the generators have always produced aligned tables, and since 2026-09-08 hand-written ones are held to the same standard.

`scripts/check_softwrap.py` enforces it and CI runs it; since 2026-12-27 `.githooks/pre-commit` runs it too, with `check_tables.py`, on the Markdown files a commit stages. It excludes the files nobody hand-wraps: the verbatim `LICENSE-DATA.md`, and the generated `datasets/*/codebook.md` and `views/*.md` (whose wrapping lives in the build scripts). `python scripts/check_softwrap.py --fix` unwraps offending paragraphs in place, rendering-preserving — but where a missing blank line has turned a paragraph into a list item's lazy continuation, it folds that prose into the bullet rather than guessing the split; check its diff.

## Checks before any PR

```sh
python -m frictionless validate datasets/<dataset>/datapackage.json
python scripts/check_dependence.py [datasets/<dataset>]
python scripts/check_vocabularies.py
python scripts/check_softwrap.py
python scripts/check_citations.py            # --zotero locally, against the library
python scripts/check_counts.py               # register every new census, instance or coding file in it
python scripts/check_error_rates.py
python scripts/agreement.py --check         # Krippendorff's alpha per characteristic, blind re-codings
python scripts/build_codebook.py --check
python scripts/build_views.py --component <component> --check
```

`frictionless` sees types, enums and keys. It cannot see the vocabulary's `allowed_values`, the dependence columns, or `.NA` propagation — `check_dependence.py` covers the second and third, and a `value`-against-`allowed_values` sweep should be run by hand when adding rows.

Regenerate `codebook.md` via `scripts/build_codebook.py` after any schema change; never hand-edit it. **It also goes stale on data change**, because it publishes row counts and per-field fill counts — it stood at 485 rows against an actual 579 on 2026-08-30. `--check` catches that without writing. The same is true of `views/`, which nothing in CI checks at all. Bump the datapackage `version` and record the decision in `CHANGELOG.md`, including what was *considered and rejected*.

## Safety

- Do not delete or rename files without explicit confirmation.
- Git commits and pushes are the maintainer's, in VSCode. **Do not run `git` from the sandbox** — it cannot write to `.git` and leaves `index.lock` files that block his client.
