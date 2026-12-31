# HistorEE_codebooks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21341360.svg)](https://doi.org/10.5281/zenodo.21341360)

Versioned, timestamped, attributed data and codebooks for the project HistorEE.

This repository is the data-and-documentation backbone of HistorEE. It is the natural successor to the single-author logbook method used in [`even-keel`](https://github.com/michaelschiltz/even-keel), yet extended into a team-grade apparatus for a multi-year, multi-member project.

Two sibling repositories belong to the same project: [`HistorEE_vault`](https://github.com/michaelschiltz/HistorEE_vault) holds the arguments, and [`HistorEE_models`](https://github.com/michaelschiltz/HistorEE_models) the simulation models. **A blind coder opens neither, and anyone who may soon be asked to code blind settles it with the maintainer first** (`ONBOARDING.md`, §9.1 and §10, step 6).

The design goal is *provenance that survives scrutiny*: every datum traceable to a source, every coding decision attributed to a person and a date, and every published state frozen and citable.

## How this repository is organised

```
HistorEE_codebooks/
├── datasets/<dataset>/        one folder per dataset
│   ├── data.csv               the data — plain text, diffable, canonical
│   ├── datapackage.json       machine-readable schema (Frictionless Table Schema)
│   └── codebook.md            human-readable codebook — GENERATED, do not hand-edit
├── datasets/_template/        scaffold for a new dataset — copy it, don't edit in place
├── datasets/LICENSE-DATA.md   pointer reaffirming the CC-BY-4.0 default and override policy
├── vocabularies/              controlled vocabularies (one CSV per coded field)
├── logbook/                   narrative decision log (the even-keel convention)
├── records/                   batch record: briefs, priors, blind-coding prompts, rows as proposed — tracked, preserved verbatim
├── Claude outputs/            pilot designs from assistant sessions, cited from the logbooks
├── onboarding/                dated, self-guided walk-throughs for newcomers, as Marp decks (excluded from blind bundles)
├── references/works.csv       resolves every work a source_ref names to a Zotero item
├── views/                     reader-facing scoped matrices — GENERATED, one per declared component
├── scripts/build_codebook.py  regenerates every codebook.md from its datapackage.json
├── scripts/build_views.py     regenerates every matrix in views/
├── scripts/check_vocabularies.py   allowed_values, cross-references, ragged rows, enum agreement
├── scripts/check_dependence.py     applicability_on and dependence_group — constraints a Table Schema cannot express
├── scripts/make_blind_bundle.py    builds a working copy with withheld material physically absent
├── scripts/package_skills.sh  packages each skill in .agents/skills/ as a .skill archive for installing elsewhere
├── .agents/skills/<name>/     the procedures as agent skills (open Agent Skills format) — see AGENTS.md
├── .claude/skills/            symlinks into .agents/skills/, so that Claude Code finds the same files
├── .github/workflows/validate.yml  CI: vocabularies, dependence columns, schema, codebooks, views
├── .github/CODEOWNERS         enforces review on schema/data/vocabulary changes to protected main
├── .githooks/                 pre-commit: records/ append-only, count audit, Markdown style, generated files current · pre-push: research-ledger (git config core.hooksPath .githooks)
├── .vscode/settings.json      opens codebook.md and views/ read-only in VS Code
├── .marprc.yml                Marp CLI settings for the onboarding decks (local pictures, the historee theme)
├── CONTRIBUTING.md            the coding manual — read before touching data
├── CHARACTER-CODING.md        when a new characteristic is warranted, and when it is a mistake
├── AGENTS.md                  rules governing any agent working in this repository, and the list of skills
├── CLAUDE.md                  one-line pointer to AGENTS.md, for Claude Code
├── EDITING-CSV.md             how to hand-edit data.csv in VS Code without breaking it
├── ONBOARDING.md              manual for researchers joining the project: both repos, coding sessions, skills
├── CITATION.cff               makes the repo citable ("Cite this repository")
├── CHANGELOG.md               human-readable record of dataset-level changes
└── LICENSE / LICENSE-DATA.md  dual licence: code vs. data (see below)
```

## Working with AI agents

The rules for any agent working here, of whatever make, are in [`AGENTS.md`](AGENTS.md), the cross-tool convention most coding agents read on their own; `CLAUDE.md` is a pointer to it for Claude Code. The longer procedures (coding a form, running a batch) are **skills** in [`.agents/skills/`](.agents/skills), one `SKILL.md` per procedure, written once for every agent: a second model is a second rater only if it followed the same text. Each skill's `references/env-<environment>.md` maps its steps onto one environment's tools (claude.ai and Claude Code so far). `ONBOARDING.md` §8.3 explains how to use them from other agents.

## Three layers, one source of truth

1. **Data** — `data.csv`. Plain-text UTF-8. Canonical. **Never a spreadsheet**.
2. **Schema** — `datapackage.json`. Machine-readable field definitions, types, constraints, and controlled-vocabulary references (Frictionless standard).
3. **Codebook** — `codebook.md`. The human-readable, interpretive layer. It is **generated** from `datapackage.json` by `scripts/build_codebook.py` (Python, standard library only — no dependencies). **Editing the codebooks by hand is a mistake**: edit the schema and regenerate. One source of truth, rendered two ways.

## Provenance apparatus

- **Git history** supplies line-level attribution and timestamps (`git blame`).
- **Signed commits** and a **protected `main`** make attribution cryptographic.
- **Timestamped pushes**: every push is anchored in the public ledger [`research-ledger`](https://github.com/michaelschiltz/research-ledger), which dates each pushed commit with an OpenTimestamps proof in the Bitcoin blockchain, independently of GitHub and of the committer's clock. The `pre-push` hook that writes the entry also refuses force pushes, so an anchored commit missing from the history can only mean a rewrite. The ledger is itself archived at Zenodo: [concept DOI](https://doi.org/10.5281/zenodo.24275780). See `CONTRIBUTING.md` §3.
- **Tagged releases minted to a Zenodo DOI** freeze citable snapshots at each milestone (the model used by the Seshat Global History Databank). Cite the version-independent [concept DOI](https://doi.org/10.5281/zenodo.21341360), which always resolves to the latest release. Each tagged version also receives its own snapshot DOI on Zenodo. Releases up to v0.2.0 were also deposited at FigShare ([10.6084/m9.figshare.32947250](https://doi.org/10.6084/m9.figshare.32947250)); that deposit is no longer updated.
- **Redundancy**: every release is archived at Zenodo, in CERN's data centre, so survival does not depend on GitHub alone.

## Licensing

This repository uses a **dual licence**, because code and data are different things and conflating them causes exactly the mess visible in the Seshat databank (where the GitHub copy carried CC0 while the project page asserted CC-BY-NC-SA). Do not repeat that.

- **Code** (`scripts/`, workflows) — MIT. See [`LICENSE`](LICENSE).
- **Data, codebooks and generated views** (`datasets/`, `vocabularies/`, `logbook/`, `views/`) — **Creative Commons Attribution 4.0 (CC-BY-4.0)**. See [`LICENSE-DATA.md`](LICENSE-DATA.md). `views/` is generated from `datasets/` and carries the same licence as its source.
- **Documentation at the repository root** (`README.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md`, `AGENTS.md`, `CLAUDE.md`, `EDITING-CSV.md`, `ONBOARDING.md`, `CHANGELOG.md`) and the skills in `.agents/skills/` — **CC-BY-4.0**, with the data. It is prose about method, not software, and the MIT clause above is deliberately confined to `scripts/` and the workflows.

If a source archive imposes non-commercial or redistribution restrictions on transcribed material, that dataset's folder carries its own `LICENSE` overriding this default, and the restriction is noted in its codebook. Resolve licence questions **before** publishing a dataset, never after.

## Provisional status

The schema is deliberately minimal and **additive-extensible**. This means that fields will accrete from archival work; they will not be retrofitted. The provenance apparatus is fixed from the first commit, because history cannot be back-dated.

> ⚠️ The dataset shipped in `datasets/clearing_records/` is **illustrative and synthetic** — a worked example demonstrating the schema, not archival data. See its codebook header.
