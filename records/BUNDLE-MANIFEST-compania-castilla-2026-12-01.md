# Blind bundle manifest — FOR THE MAINTAINER, NOT THE CODER

- base `HistorEE_codebooks` = `c19b889a1f9aa2c6bc17e4a132a22cfc1919d2e0`
- base `myfoamrepo` = `7b1225bf80ef5b55c3d82137de200862c90819cc`
- withheld dates: 2026-11-19
- withheld sessions: compania-sevilla-coding-2026-11-19, compania-sevilla-operator-2026-11-19, martinez-gijon-1979-ocr-and-reading-2026-11-30
- withheld types: compania_factoria_sevilla
- NEXT FREE record_id for organizational_forms: `OF-0984` -- SUPPLY THIS TO THE CODER
- NEXT FREE recoding_id for loss_mitigation_forms: `LM-R0113` -- SUPPLY THIS TO THE CODER
- NEXT FREE recoding_id for organizational_forms: `OF-R0309` -- SUPPLY THIS TO THE CODER

## Removed

- copied HistorEE_codebooks at c19b889a -- 359 tracked file(s)
-   1678 file(s) excluded by the standing floor (.git, __pycache__, proposed*, *.tar)
-   6 UNTRACKED file(s) in HistorEE_codebooks were NOT copied -- read this list before handing over the bundle:
-     - .claude/settings.local.json
-     - records/BUNDLE-README-compania-castilla-2026-12-01.md
-     - records/NOTES-compania-castilla-operator-2026-12-01.md
-     - records/PREDICTIONS-compania-castilla-operator-2026-12-01.md
-     - records/PRIORS-compania-castilla-2026-12-01.md
-     - records/PROMPT-compania-castilla-coding-2026-12-01.md
-   ^ anything here the coder legitimately needs belongs in the repo, committed, not copied into the bundle by hand.
-   stripped column 'exemplar' from loss_mitigation_characteristic.csv
-   removed from 1. database architecture.md: ## 2026-11-19 (ii) — ai — every batch that reads primary documents keeps a deed-level record, registered as a pass
-   removed from 1. database architecture.md: ## 2026-11-19 — ai — a tie across a form's instances is answered, not silent: a token `.TI`, ruled now and added at the first tie
-   removed from 2. data inclusion and exclusion.md: ## 2026-11-19 — ai — new form `compania_factoria_sevilla`: three Seville deeds of 1542–1550 coded blind; the deed of 1516 ruled out of scope
-   removed from 3. software packages and algorithms employed.md: ## 2026-11-19 (ii) — ai — `eyeball_sample.py`: a seeded draw of record fields for a blind human reading, and a scorer that flags but never rules
-   removed from 3. software packages and algorithms employed.md: ## 2026-11-19 — ai — `check_counts.py`: a form-level instance file registered, and a quoted source hash resolved against the batch manifest
-   removed from 4. tests done and results used or discarded.md: ## 2026-11-19 — ai — compania-sevilla blind first coding scored: R1 reached blind; the misfit test failed on the operator's side; doc. 2 ruled out of scope
-   removed from 5. quality and nature of sources.md: ## 2026-11-19 — ai — Martínez Gijón 1970, Apéndice documental: the text layer read against all 41 page images by the coder; the edition's own slips
-   removed 33 row(s) for compania_factoria_sevilla from organizational_forms/data.csv
-   removed clearing_records/codebook.md (row counts would betray the removal)
-   removed loss_mitigation_forms/codebook.md (row counts would betray the removal)
-   removed organizational_forms/codebook.md (row counts would betray the removal)
-   removed 1 vocabulary row(s) for compania_factoria_sevilla from vocabularies/organizational_form_type.csv (key_source states the reasoning under test)
-   regenerated 9 view(s) for organizational_forms from the scrubbed data.csv
-   removed CHANGELOG.md (it records the reasoning under test)
- copied myfoamrepo at 7b1225bf -- 740 tracked file(s)
-   1773 file(s) excluded by the standing floor (.git, __pycache__, proposed*, *.tar)
-   removed note: Castilian doctrine bars transfer of a share and succession by heirs
-   removed note: Castilian doctrine leaves the lost capital with its owner unless a pact shifts it
-   removed note: Castilian merchant practice held investors' capital for at least a year
-   removed note: Martinez Gijon 1979 on the Castilian compania
-   removed note: Mercado's Seville-Indies partner answered for no more than his account
-   removed note: Salgado de Somoza separates the company's creditors from the partner's
-   removed note: Seville compania y factoria coding and application 2026-11-19
-   dereferenced withheld titles in 4 file(s)
-   regenerated graph/ from the scrubbed note set

## RESIDUAL MENTIONS -- HAND REVIEW REQUIRED BEFORE THE BUNDLE SHIPS

A withheld type code, or the TITLE of a withheld vault note, is still named in
the files below. This is expected and cannot be automated away: characteristic
definitions, neighbouring forms' cell notes and other type rows' scope prose all
legitimately discuss a withheld form and must survive, and prose that QUOTES a
note title -- logbook 4's standing table does, as evidence of what a session
spent -- is beyond the reach of any dereferencer.
READ EACH ONE AND DECIDE. A mention that merely names the form is usually fine;
a mention that states one of its VALUES, or the reasoning behind one, is a leak,
and so is a quoted note title, because in this vault a title IS a claim. Redact
by hand, or withhold the neighbouring type or session as well.

- `HistorEE_codebooks/logbook/1. database architecture.md`:11 (`compania_factoria_sevilla`) -- one` / `unreviewed` on every cell since the schema was written; the first review (the 33 `compania_factoria_sevilla` cells, by MS) would otherwise define the status by example.
- `HistorEE_codebooks/logbook/4. tests done and results used or discarded.md`:249 (`compania_factoria_sevilla`) -- , the header and the round-trip only. Prejudices, in addition, any later blind coding of `compania_factoria_sevilla` by this chat.
- `HistorEE_codebooks/logbook/4. tests done and results used or discarded.md`:250 (`compania_factoria_sevilla`) -- itten by the applying chat from the coding notes.** Prejudices any later blind coding of `compania_factoria_sevilla`, of the ten deeds, or of the Seville material by that chat.
- `HistorEE_codebooks/records/BUNDLE-README-compania-sevilla-2026-11-19.md`:15 (`compania_factoria_sevilla`) -- Working type code `compania_factoria_sevilla`, in `organizational_forms`. The maintainer has scoped it as follows, before any coding:
- `HistorEE_codebooks/records/NOTES-compania-sevilla-coding-2026-11-19.md`:1 (`compania_factoria_sevilla`) -- # Coding notes — compania-sevilla-2026-11-19 (first coding of `compania_factoria_sevilla`)
- `HistorEE_codebooks/records/NOTES-compania-sevilla-operator-2026-11-19.md`:17 (`compania_factoria_sevilla`) -- | D1 | Row name | `compania_factoria_sevilla`. The deeds' own words for the relation are *compañía y factoría* and *factor y compañero* (docs. 3, 8, 10). The working label `compan
- `HistorEE_codebooks/records/PRIORS-compania-sevilla-2026-11-19.md`:1 (`compania_factoria_sevilla`) -- # Priors — compania-sevilla-2026-11-19 (first coding of `compania_factoria_sevilla`)
- `HistorEE_codebooks/records/PRIORS-compania-sevilla-filled-2026-11-19.md`:1 (`compania_factoria_sevilla`) -- # Priors — compania-sevilla-2026-11-19 (first coding of `compania_factoria_sevilla`)
- `HistorEE_codebooks/records/PROMPT-compania-sevilla-coding-2026-11-19.md`:1 (`compania_factoria_sevilla`) -- `compania-sevilla-2026-11-19`, for the HistorEE_codebooks census. You code one new form, `compania_factoria_sevilla` in `organizational_forms`, from one printed edition of Seville notarial deeds, and from nothing else.
- `HistorEE_codebooks/records/RULINGS-compania-sevilla-2026-11-19.md`:5 (`compania_factoria_sevilla`) -- ## Ruling 1. Doc. 2 is not an instance of `compania_factoria_sevilla`
- `HistorEE_codebooks/records/RULINGS-tie-across-instances-2026-11-19.md`:7 (`compania_factoria_sevilla`) -- ent drafting variant. It has no answer where there is no modal state. The blind coder of `compania_factoria_sevilla` met two such cells (`CF1` and `CF3`, 2:2 across four deeds) and coded them `.NR`, stating the tie (`records/NOTES-compania-sevilla-co
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:2 (`compania_factoria_sevilla`) -- OF-XXXX-01,compania_factoria_sevilla,LP1,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:3 (`compania_factoria_sevilla`) -- OF-XXXX-02,compania_factoria_sevilla,LP2,0,low,analyst-imposed,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:4 (`compania_factoria_sevilla`) -- OF-XXXX-03,compania_factoria_sevilla,LP3,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:5 (`compania_factoria_sevilla`) -- OF-XXXX-04,compania_factoria_sevilla,AP1,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:6 (`compania_factoria_sevilla`) -- OF-XXXX-05,compania_factoria_sevilla,AP2,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:7 (`compania_factoria_sevilla`) -- OF-XXXX-06,compania_factoria_sevilla,AP3,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:8 (`compania_factoria_sevilla`) -- OF-XXXX-07,compania_factoria_sevilla,AP4,.NA,.NA,.NA,.NA,.NA,ai,.NA,none,unreviewed,INAPPLICABLE. No founder and no corpus endowed from a founder's patrimony; a contract a
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:9 (`compania_factoria_sevilla`) -- OF-XXXX-08,compania_factoria_sevilla,TS1,P,low,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:10 (`compania_factoria_sevilla`) -- OF-XXXX-09,compania_factoria_sevilla,TS2,fixed-term,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:11 (`compania_factoria_sevilla`) -- OF-XXXX-10,compania_factoria_sevilla,TS3,P,medium,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 15
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:12 (`compania_factoria_sevilla`) -- OF-XXXX-11,compania_factoria_sevilla,TS4,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:13 (`compania_factoria_sevilla`) -- OF-XXXX-12,compania_factoria_sevilla,CI1,common,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:14 (`compania_factoria_sevilla`) -- OF-XXXX-13,compania_factoria_sevilla,CI2,P,low,analyst-imposed,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 3 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:15 (`compania_factoria_sevilla`) -- OF-XXXX-14,compania_factoria_sevilla,CI3,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:16 (`compania_factoria_sevilla`) -- OF-XXXX-15,compania_factoria_sevilla,CI4,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:17 (`compania_factoria_sevilla`) -- OF-XXXX-16,compania_factoria_sevilla,CI5,segregated,medium,analyst-imposed,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 9 (APS, Oficio XV, Alonso de Cazalla, l
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:18 (`compania_factoria_sevilla`) -- OF-XXXX-17,compania_factoria_sevilla,LR1,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:19 (`compania_factoria_sevilla`) -- OF-XXXX-18,compania_factoria_sevilla,LR2,coupled,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 3 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º d
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:20 (`compania_factoria_sevilla`) -- OF-XXXX-19,compania_factoria_sevilla,LR3,1,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 3 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1542
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:21 (`compania_factoria_sevilla`) -- OF-XXXX-20,compania_factoria_sevilla,LR4,0,high,analyst-imposed,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 3 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:22 (`compania_factoria_sevilla`) -- OF-XXXX-21,compania_factoria_sevilla,LR5,.NA,.NA,.NA,.NA,.NA,ai,.NA,none,unreviewed,"INAPPLICABLE. LR4 is 0, so there are no pooled baskets whose correlation could be aske
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:23 (`compania_factoria_sevilla`) -- OF-XXXX-22,compania_factoria_sevilla,LR6,symmetric,low,analyst-imposed,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecil
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:24 (`compania_factoria_sevilla`) -- OF-XXXX-23,compania_factoria_sevilla,MG1,contract,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:25 (`compania_factoria_sevilla`) -- OF-XXXX-24,compania_factoria_sevilla,MG2,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:26 (`compania_factoria_sevilla`) -- OF-XXXX-25,compania_factoria_sevilla,MG3,.NA,.NA,.NA,.NA,.NA,ai,.NA,none,unreviewed,"INAPPLICABLE. MG1 is contract, not membership.",claude-opus-5-5,high
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:27 (`compania_factoria_sevilla`) -- OF-XXXX-26,compania_factoria_sevilla,MG4,private-contract,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vall
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:28 (`compania_factoria_sevilla`) -- OF-XXXX-27,compania_factoria_sevilla,FP1,commercial-profit,high,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Val
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:29 (`compania_factoria_sevilla`) -- OF-XXXX-28,compania_factoria_sevilla,FP2,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:30 (`compania_factoria_sevilla`) -- OF-XXXX-29,compania_factoria_sevilla,FP3,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:31 (`compania_factoria_sevilla`) -- OF-XXXX-30,compania_factoria_sevilla,FP4,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:32 (`compania_factoria_sevilla`) -- OF-XXXX-31,compania_factoria_sevilla,CF1,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 8 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1550, fols.
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:33 (`compania_factoria_sevilla`) -- OF-XXXX-32,compania_factoria_sevilla,CF2,0,low,articulated,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 9 (APS, Oficio XV, Alonso de Cazalla, lib. 1.º de 1542,
- `HistorEE_codebooks/records/proposed-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:34 (`compania_factoria_sevilla`) -- OF-XXXX-33,compania_factoria_sevilla,CF3,.NR,.NR,.NR,"Martínez Gijón 1970, AHDE 40, Apéndice documental, doc. 2 (APS, Oficio XV, Bernal González Vallecillo, lib. de 1516,
- `HistorEE_codebooks/records/proposed-type-rows-compania-sevilla-2026-11-19-organizational_forms.csv`:2 (`compania_factoria_sevilla`) -- compania_factoria_sevilla,Compañía y factoría (Seville partnership with a resident factor-partner in the Indies),Castilian (Seville; Carrera de Indias),"1516-15

## Limits

Removal stops leakage; it does not create independence. Same coder and same
model means this remains test-retest, not inter-rater — logbook 4 2026-08-13 (iv).
A different model (recorded in coder_model / coder_effort) is a second rater with
a shared upstream, not an independent one — logbook 6 2026-09-26. Named effort
levels are not comparable across models.
The operator must name every relevant --withhold-sessions slug; the script cannot
guess which sessions formed expectations. Content that legitimately belongs -- other
forms' row notes, key_source fields -- is NOT scrubbed, and should not be: the blind
covers the forms under test, not the whole matrix. FOR A RE-CODING
(--withhold-types) the forms under test are the exception and are scrubbed
everywhere they are stated: their data.csv rows, their vocabulary type rows
(whose key_source states the very reasoning under test), every codebook.md, and
the component views that tabulate them. Before 2026-09-07 the type rows and the
views were left in place, which made a re-coding bundle state its own answer.
