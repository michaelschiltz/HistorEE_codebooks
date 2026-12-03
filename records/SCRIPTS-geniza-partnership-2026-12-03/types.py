"""Write the two proposed type rows. Usage: python3 types.py <outdir>"""
import csv, sys
OUT = sys.argv[1]
KS = ("SCOPE (S0, S1): partnership as practised in the legal documents of the Cairo Geniza, coded from 67 documents. "
      "The documents are the PGP's own selection: every legal document tagged partnership, commenda, qirad, investment, muslim partners "
      "or non-jewish partners, with a digital edition, dated or inferred before 1300 (87 documents, of which 20 are held back for "
      "replication, S2). SURVIVAL AND SELECTION RULE: the corpus is the Princeton Geniza Project's tagging (pgp-metadata commit "
      "82678cbc), not a reading of the documents, and every count below inherits it: what the cataloguers tagged, among what survived "
      "in the Geniza and has a digital edition. ASSIGNMENT BY STRUCTURE (C1, A9, A10): 31 of the 67 documents are assigned, forming "
      "30 instances (PGPID 1421 is a note of the same arrangement as 2180, C10). The 36 not assigned are releases and settlements that "
      "restate no terms, powers of attorney, wage and apprenticeship contracts, deposits, an inheritance division, and fragments whose "
      "profit provision is lost. Four of these are flagged as borderline for MS: 3200, 4143, 8366 and 35686. THE WORD IS NOT THE "
      "FORM: assigned instances call the arrangement shirka, shutafut, khulṭa, qirāḍ, muḍāraba and ʿisqa, sometimes two of these at "
      "once ('by the law of ʿisqa, under the rule of qirāḍ', PGPID 9252). The variant is recorded per instance (A2). TWO VARIANTS, A "
      "SPLIT PROPOSED (S4): both partners contribute and both work (8 instances), and capital-labour (12 instances: 5 with all capital "
      "from one side, 7 with the working partner also contributing). See the coding notes. SOURCES: digital editions of the PGP: "
      "Ackerman-Lieberman 2007 (dissertation, the majority), Goitein's unpublished editions, Weiss 1967 and 1970, Gil 1983, Goitein and "
      "Friedman 2009, Khan 1993. Translations were used only to log divergences. NON-INDEPENDENCE, DECLARED BEFORE ANY COMPARISON: "
      "most instances rest on one editor (Ackerman-Lieberman 2007), often with Goitein's transcription of the same text. Some persons "
      "recur: ʿUlla ha-Levi b. Joseph and Yaḥyā (3445, 8366, 8872, 2094); the Lebdī family (5335, 5351, 5353); Hillel b. ʿEli among "
      "the witnesses of several deeds. Court clerks' formularies recur. NOT IN references/works.csv: rows for each edition must be added "
      "before application (check_citations.py). Coded 2026-12-03, blind first coding, by ai (claude-opus-5-5; effort high as asked, not "
      "verified); unreviewed. Batch record: records/NOTES-geniza-partnership-coding-2026-12-03.md (at application).")
org = dict(code='geniza_partnership',
           name='Geniza partnership (shirka / shutafut / qirāḍ / ʿisqa, assigned by structure, in the legal documents of the Cairo Geniza)',
           tradition=("Jewish communities of Fatimid and Ayyubid Egypt: Fustat, Cairo, Alexandria, Bilbays, Qalyūb and Minyat Ashna. Deeds drawn "
                      "before Rabbanite Jewish courts and witnesses, in Judaeo-Arabic with Hebrew and Aramaic formulary, a few in Hebrew; "
                      "one assigned deed refers to Arabic deeds of title (5335); no Arabic-script deed is assigned"),
           period=("1061-1239 (dated assigned instances: earliest 9290, 1061; latest 5335, 1239). One Hebrew deed (15739) is datable only to "
                   "989-1088. Eight assigned instances are undated in the surviving text (2405, 2601, 2717, 2719, 2734, 3451, 5351, 8872); 3096 is datable to 1229-1238"),
           key_source=KS, cooccurs_with='geniza_partnership_alloc@loss_mitigation_forms', cooccurrence_basis='same-institution')
lm = dict(code='geniza_partnership_alloc', name='Geniza partnership (loss-allocation aspect)', tradition=org['tradition'], period=org['period'],
          key_source=("CROSS-REFERENCE: coded as an entity question in organizational_forms 'geniza_partnership'. Scope, selection rule, "
                      "assignment and non-independence are stated there. Here only the ten cells coded for the commenda family's _alloc rows "
                      "(S7): MC1, MB3, RB1-RB4, PR1, PY0, VF1, VF2. RB3 and VF1 rest on one instance each and are flagged. Coded 2026-12-03, "
                      "blind, ai (claude-opus-5-5)."),
          cooccurs_with='geniza_partnership@organizational_forms', cooccurrence_basis='same-institution',
          boundary_basis='documented-instance', boundary_confidence='medium')
for name, d, cols in (('organizational_forms', org, ['code', 'name', 'tradition', 'period', 'key_source', 'cooccurs_with', 'cooccurrence_basis']),
                      ('loss_mitigation_forms', lm, ['code', 'name', 'tradition', 'period', 'key_source', 'cooccurs_with', 'cooccurrence_basis', 'boundary_basis', 'boundary_confidence'])):
    with open(f'{OUT}/proposed-type-rows-geniza-partnership-2026-12-03-{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerow(d)
print('ok')
