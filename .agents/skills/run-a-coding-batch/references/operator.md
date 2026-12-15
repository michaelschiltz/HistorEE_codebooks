# run-a-coding-batch: the operator's part

Part of the `run-a-coding-batch` skill, moved here verbatim on 2026-12-05 so that `SKILL.md` stays short. The operator chat reads it in full before any reconnaissance.

## Primary editions: settle the reading before the rows

`CONTRIBUTING.md` §3, "Reading a printed primary edition", is the doctrine, and `code-a-form` Step 1.5 is the practice. The operator's share is three things, done before the bundle is built:

1. **Measure the text layer.** Read about ten pages against their images and record in the brief the errors by class: numerals, characters, structure, truncation and headings. Say which classes oblige image checks in the coding chat. Comparing `pdftotext` with Zotero's rendering does not count: both read the same layer, so the comparison checks layout, not OCR. Where a second OCR engine can be run, put its output in the bundle beside the layer so the coder can compare them line by line.
2. **Settle the reading conventions as rulings.** These are how an abbreviated clause, an incorporating "simile" entry, a salvage clause and an errand are assigned. Read one notary's (scribe's, register's) series in full, see whether the written-out clauses agree, and put the convention to the maintainer **before** the coding chat opens a source. Commit it with the priors. On the comanda pass the convention was set in the coding, and it sent abbreviated acts to the neither row. The full series showed every written-out clause naming the investor, and the corrected convention decided 60 of the 202 comanda acts (`records/RULINGS-madurell-translation-2026-11-03.md`). The OCR errors decided none.
3. **Tell the coder that editorial headings and regests are not evidence of roles.** The comanda edition's headings reverse investor and agent in two acts, and the coding followed one.
4. **Ask for the deed-level record in the prompt and the bundle README.** `INSTANCES-` (one row per document read, assigned or not) and `INSTANCE-CHARS-` (`instance_id,char_id,state,quote,locator,notes`), as `code-a-form` Step 3 (d) and `CONTRIBUTING.md` §3 require. The Seville bundle of 2026-11-19 asked only for an instance file, and got clause fields without per-characteristic states.
5. **Ask in the bundle README for CSVs written with LF line endings** (`csv.writer(..., lineterminator="\n")`), and for the sha256 of each file as written. Python's `csv` module writes CRLF by default. `.gitattributes` stores CSVs as LF, so a hash printed for a CRLF file matches the maintainer's working tree but not a fresh checkout. The three Lanfranco coding chats of 2026-12-14/15 wrote CRLF, and so were the own-goods instance file and key of 2026-12-14. The codebooks' C9 check and both record tests in HistorEE_models then failed in CI, from the first push of each record until 2026-12-15 (`records/CORRECTIONS-lanfranco-census-line-endings-2026-12-15.md`). `check_counts.py` and the two scripts now accept either form, but a record whose printed hash is the committed hash needs no such allowance. `code-a-form` already says this to a coder who reads it; the README is what every coder reads.

The bundle should carry the page images, or a way to render them, for every page the coder may need to check. A bundle with only the text layer cannot honour the rule that **an absence read off the layer is a claim about the layer.**

## The blind economy

Blind is a consumable. It is spent by *reconnaissance* at least as often as by reading, and reconnaissance is where it gets wasted, because the instruments differ enormously in cost and the expensive ones do not look expensive.

### The ladder — climb no higher than your question

0. **Catalogue metadata.** Is it held, by whom, what year, is there an attachment, does the DOI resolve. Spends nothing about content.
1. **Counts.** Files matching a term, hits per term, notes per slug, cells per form, values per column. Spends almost nothing: a count is weak evidence about a corpus, and the record already treats it so.
2. **Structure.** Page count, PDF metadata, page offset, table of contents, running heads, section titles of a *source* (not of a vault note), and the error profile of a source's text layer. Spends a source's shape, not its claims.
3. **Field values.** `source-session` slugs, tags, dates, note counts per slug. Metadata *about* notes without rendering the notes.
4. **Titles and filenames.** ⚠️ **In this vault a filename is a claim** (the disclosure of 2026-08-16, `logbook/4`). This rung looks like rung 1 and costs like rung 5. It is the rung that killed the Harris 2020 blind on 2026-09-05: one title, *"Harris 2020 on the late plurality of limited liability"*, is that article's thesis.
5. **Bodies, abstracts, coded values, zero-instance tables.** Spends everything on the topic.

**Write the question down before climbing.** A rung climbed without a question in hand is a rung spent for nothing, and that is the commonest way the blind gets wasted.

**Measuring a text layer is rung 2, and settling a reading convention is not free.** Reading a notary's series to see how he writes his risk clause is a reading of the source's form, not of the cells. But record it in the spend row per topic (for example, "clause drafting: spent; cell values: clean"), because a convention ruling tells the coder something about the evidence.

### Four rules that follow

**The bundle's own cost may never be assessed from the material the bundle would withhold.** `make_blind_bundle.py --withhold-sessions` takes **slugs**, which are rung 3: nine sessions can be quarantined without reading one title. On 2026-09-05 a session climbed to rung 4 to decide whether a bundle was worth building, and by finding out, made the answer no. If the honest conclusion is "too expensive to blind", reach it from counts and slug lists.

**A count can prove a vault clean; only a title can prove it dirty. So accept "clean" and stop.** Zero hits across the mechanism terms is a real result needing no confirmation. The 09-05 sweep had it: `double liability` 0 files, `reserve liability` 0, `unlimited liability` 1. The vault was clean on the mechanism and dirty on the frame, and that was the whole answer.

**Check the standing table before spending anything.** If a prior slug already spent this material, cite its row rather than re-spending. `entity-census-scheme` (08-29) and `mutual-pole-scheme` (09-04) each read the same 33 MOC titles, six days apart, and the second row says so in terms. Re-spending buys nothing and costs a slug.

**Prefer the instrument that answers without discriminating.** Whole-store term sweeps, per-form cell counts and offset measurement are rungs 1–2, and they are how most selection questions get answered. Reserve rungs 4–5 for a question you have written down and cannot answer lower.

### Scope the spend, don't just record it

**A blind is not binary, and the table should stop implying it is.** The 09-05 brief found the distinction and had nowhere structured to put it: *"the blind is not uniformly spent — it is spent on the frame and clean on the mechanism."* Record spend **per topic** (frame against mechanism, form against characteristic, period against doctrine) so a later session can still code blind on the clean half. A row that says only "prejudices later coding of X" throws away a usable distinction.

### Budget first, reconcile after

Draft the standing-table row **before** reconnaissance, as an intended budget: the questions to be answered, the highest rung planned for each, and why nothing lower will do. Reconcile it at the end against what was actually read. **A row that ends higher than it budgeted must say what forced it.** That sentence is the only mechanism by which the ladder gets tested rather than admired. Then file the row in `logbook/4`: slug, date, what it spent, what that prejudices. Never remove a line; a spent blind does not un-spend. **Deleting the bundle afterwards does not un-spend it either. The standing row is the permanent record and stands whether or not the directory exists.**

**Check that the previous session actually filed its row.** On 2026-09-07 the operator's own row, written out in full in §9 of his brief, was absent from the table. The applying session transcribed it verbatim and said whose words they were. Transcribing a row someone already wrote is a repair; inventing one on their behalf is not.

### When the blind is already spent

Say so early, name the slug that spent it, and re-plan in the open rather than staging bundle theatre. An open pass with the spend disclosed is worth more than a bundle with a hole in it. Note also what a blind never protected in the first place: **documentation, scope, disambiguation and verification are decided by argument, not by sight**, so a spent blind is no reason to defer them.

### A holdback is protected by the bundle, not by secrecy

Withholding documents for a replication protects them only from a coder who is not given the means to derive them. A holdback drawn from a public corpus can be derived without the withheld list, as the one drawn on 2026-12-03 can: a selection rule stated in the bundle README regenerates the corpus from the public data, and the committed `INSTANCES-` file names the documents that were coded, so the difference is the holdback. **So a replication bundle carries neither the first pass's instance files nor its bundle README, and the coding chat is not granted `records/`.** Withhold, beside the list itself, any seeded script that regenerates it: that is why the 2026-12-03 pass's extract script is `withheld` in C8. Record in the replication's standing-table row what the coder could have derived, and from what.

### Redacting a definition: remove the instance, keep the scope

A withheld form is often named in the vocabulary itself, in a definition's notes on where a characteristic applies. **Redact the instance, keep the rule** (the shirka-shutafut operator's practice, 2026-12-04). But a single phrase can do both jobs: it names the withheld forms *and* states which forms the rule covers. Blanking such a phrase removes the rule along with the instance, and a marker does not put it back.

**The case: `kaijogin`, 2026-12-08.**

- **What was redacted.** The `LS3` definition says the characteristic is exact for "the sea-loan family", where the member is a single party facing outside creditors. It is not coded for bilateral capital-labour contracts such as `commenda_alloc`. The bundle replaced "the sea-loan family, where it is exact" with `[redacted: names a withheld row]`, and its README said that a redaction never removes a rule. All that remained was the commenda exclusion.
- **What the coder did with it.** The form under test was a sea loan. The coder challenged `LS3` on the commenda ground, and MS withdrew the cell.
- **The repair.** Forty minutes later the live definition was seen and the ruling reopened. That took three rulings files, a reopening commit and ten recodings (`LM-R0117`–`R0126`; logbook 4, 2026-12-08).

**So, for every sentence redacted in a definition, a type row or a ruling summary:**

1. **Split it into instance and rule before redacting.** The instance is the withheld form's name or value. The rule is what the sentence says about which forms, locators or values it applies to.
2. **Keep the rule, in the definition's own terms, beside the marker.** For example, "the sea-loan family, where it is exact" becomes "[redacted: names a withheld row]; that is, where the member is a single debtor facing outside creditors, where it is exact". If the rule cannot be stated without the instance, say so in the brief and put it to the maintainer before the bundle ships. A rule the coder cannot see is a ruling the coder cannot follow.
3. **Read every redacted definition of a characteristic in scope back against the form under test.** Would the unredacted text decide whether or how the characteristic applies to this form? If it would, the rule must survive the redaction, even if it discloses that forms of that class exist in the census. That disclosure is a cost of the blind, to record in the spend row, not a reason to hide the rule.
4. **Say why a characteristic is in scope.** If the operator adds one beyond the form's usual set, the README gives the reason in rule terms (for example "`LS3`: the census codes it for forms whose member is a single debtor"), unless the reason states a value. The `kaijogin` README gave none, and the coder had nothing to weigh against its locator objection.
5. **List each definition redaction in the README by kind:** "instance only", or "instance; scope restated". "The rules stand" is a claim to check, not a formula.

### A structural limit of `--withhold-types`

**Withholding a form's rows withholds its *antecedents* too.** Any characteristic whose locator or applicability depends on another cell **of the same form** becomes uncodable inside the bundle, and the coder can only guess or flag. `AP3` and `LR1` depend on `CF1`; `PY1`–`PY3` on `PY0`; `VF2` on `VF1`; `DR2` on `DR1`. On 2026-09-07 a coder resolved `CF1` from the sources, concluded there was no labour-supplying party, and took the locator as `members`, but the live `CF1` was `P`. The values survived only because the previous coding had already made them robust to both readings. **A re-coding bundle should either withhold the dependent cells and hand the coder its own antecedents, or accept that every such cell comes back flagged.** Neither is free, and the choice belongs to the operator.
