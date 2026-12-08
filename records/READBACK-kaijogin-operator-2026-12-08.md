# Read-back — kaijogin-2026-12-08 (operator, after the build, before the coding)

The prompt, the bundle README and the priors template were read back against `records/PREDICTIONS-kaijogin-operator-2026-12-08.md`. Then the shipped skills (`.agents/skills/`) and `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `CHARACTER-CODING.md` and `EDITING-CSV.md` inside the bundle were read back against the predictions and against the values of the withheld rows. Method: shared six-word sequences with the predictions file, and a term sweep for each predicted value, each predicted clause and each withheld form, with every hit read in context.

## 1. Prompt, README, priors template against the predictions

| File            | Shared 6-grams                              | Hits read in context                                                                                                                                                                                      | Action                                                                                                      |
|-----------------|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Prompt          | 0                                           | none                                                                                                                                                                                                      | —                                                                                                           |
| Bundle README   | 3 (the list of eleven characteristic codes) | C3 names acknowledgement, rescheduling, settlement and guarantee as kinds of document; C4 names timing, ships and outcome as kinds of clause; `linked_to` first said "chained to"                         | C3 and C4 kept as ruled, and disclosed in the priors template §1.4; "chained to" replaced by "connected to" |
| Priors template | 3 (the same list)                           | §1.2 first named the European sea-loan forms by their terms (two of them withheld type codes); §2 first asked about a ship "lost, late, or partly lost"; §5 first asked about a "form outside the bundle" | All three rewritten neutrally before the first commit                                                       |

No sentence of the predictions appears in a coder-facing file. The source files in `sources/` are named by museum number and author, not by the museums' or editors' titles (C5).

## 2. Shipped skills and doctrine files

- **`code-a-form`:** one line names *bodemerij* among example Zotero search terms. No value. The prompt bars the skill; the priors template §1.4 discloses that it names a Dutch maritime term.
- **`run-a-coding-batch`:** no hit on any predicted clause or withheld form. Barred by the prompt.
- **Doctrine files:** no hit on any predicted clause (fleet, galliot, rescheduling, surety, guarantor, delay surcharge, the two named borrowers of the predictions, partial loss). `ONBOARDING.md` quoted a vault title stating a claim about the sea loan; removed.

## 3. The repository copy

Term sweep over every `.md`, `.csv`, `.json`, `.txt` and `.py` file for the four withheld type codes and the sea-loan family's terms in five languages, the Estado and Nagasaki terms, and the authors of the withheld rows' sources: 75 lines before, 0 stating a withheld value after. Deliberate keeps, each naming no value: Kohn 2003's list of forms (logbook 2); the partenrederij search scope (logbook 2); a Catalan act classified as a sea loan by its editors (logbook 5); Lopez & Raymond's table of contents (logbook 5); Hoover 1926's title (logbook 5); the loss datapackage's other forms; a pilot design's list of Genoese contract types (`Claude outputs/`); one `societas_maris` recoding listing Genoese acts by type. Redactions listed by place and count in the README.

## 4. Not checkable from here

The coding chat's own context: memory and Project. Remedy, as in the prompt: outside the Project, memory off.
