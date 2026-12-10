#!/usr/bin/env python3
"""Emit the three proposed rows for vocabularies/organizational_form_type.csv."""
import csv
import sys
import unicodedata
from pathlib import Path

COLS = ["code", "name", "tradition", "period", "key_source",
        "cooccurs_with", "cooccurrence_basis"]


def ascii_only(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.replace("’", "'").replace("“", "'").replace("”", "'") \
            .replace("–", "-").replace("—", "-")


def block(*paras):
    return "\n".join(" ".join(p.split()) for p in paras)


DSC = block("""
SCOPE, WRITTEN 2026-09-05 BECAUSE THE WORKING SLUG NAMED A CLASS AND THE ROW MUST FIX ITS OWN
REFERENT: the English UNINCORPORATED JOINT-STOCK COMPANY constituted by DEED OF SETTLEMENT - a
partnership whose elaborately drafted articles excluded the default partnership rules and settled
legal title to the circulating trade assets on a fixed body of trustees, with control divided between
directors, a general court of proprietors and those trustees. CONSTITUTIVE INSTRUMENT: the deed of
settlement (the articles of association), a private deed, with no Royal Charter, patent or Act of
Parliament. Televantos's own glossary treats 'deed of settlement company' and 'joint stock company'
as one term: 'A business which raised capital by issuing shares and/or bonds. This was distinct from a
typical partnership, where the partners who managed the business provided the capital. Legally, deed
of settlement companies were partnerships, but made use of some rules of trusts law in an attempt to
emulate the benefits of incorporation' (printed 183).
""", """
THE UNIT IS THE DEED-OF-SETTLEMENT COMPANY AND NOT THE WIDER CLASS OF ENGLISH ASSOCIATIONS
CONSTITUTED BY TRUST DEED, AND THE REASON IS EVIDENTIAL RATHER THAN TIDY. Televantos's chapter 2
treats TWO trust-using business forms, and they take OPPOSITE VALUES on the census's owner-shielding
question. The deed-of-settlement company had none: its shareholders were partners, personally liable
without limit, and clauses purporting to limit that liability 'were not fully effective' (44-46,
172). The TESTAMENTARY TRADING TRUST did: on Ex p Garland (1804) the trustee's indemnity, and so the
trade creditors' reach into the testamentary estate, was capped at the sum the will set aside, which
Televantos calls in terms 'an example of how trusts could create limited liability trading entities'
(56-60). A single row spanning both would take both values on AP3 and LR1, which is the condition
under which voc was split on 2026-08-29 and under which partenrederij was held apart from the open
rederij on 2026-08-29. The testamentary trading trust is in any case not an association - it has no
members - and is proposed as an ACQUISITION, not as a row.
""", """
ALSO OUT OF SCOPE: the ordinary Regency partnership of owner-managers (Televantos chapter 1), whose
default rules this form's deed exists to displace; jointly run shipping and mining businesses, which
'were not treated as partnerships' (16 n 5); and chartered or statutory corporations, whose privileges
'lay in the gift of the Crown or Parliament' (172).
""", """
BOUNDARY WITH THE EXISTING joint_stock ROW, RESOLVED ON THE EVIDENCE AND FLAGGED FOR DOCUMENTATION.
joint_stock reads 'Joint-stock corporation | European | 17c onward | Harris 2020' and carries NO
SCOPE NOTE, and Televantos's glossary makes 'joint stock company' a synonym for the present form. But
joint_stock is NOT uncoded - it carries two cells, and its LP1=1 has the cell note 'chartered legal
personhood', which fixes its referent as the CHARTERED corporation. This row codes LP1=0. The two
therefore differ on the first characteristic either touches and there is no coding collision. A draft
scope note for joint_stock, to be applied with this batch rather than ahead of it, is at
proposed-of/PATCH-joint-stock-scope-2026-09-05.md; it also flags that joint_stock is on its face an
umbrella over the three coded voc rows.
""", """
PERIOD AND EVIDENCE ARE NOT CO-EXTENSIVE, AND THAT IS THIS ROW'S MAIN WEAKNESS - the partenrederij
problem again. The period claimed runs from the Bubble Act 1720, which by making it an offence to
raise capital by issuing transferable stock without Charter or Act drove counsel to invent the form
(35-36), to the Joint Stock Companies Act 1844, which forced large partnerships to incorporate by
registration (52). EVERY CODED CELL RESTS ON EVIDENCE FROM 1790-1827, the period Televantos's book
covers, supplemented by his reading of DuBois (1938) for the eighteenth century and of Freeman,
Pearson and Taylor (2012), who find that 209 of the 224 large partnerships they examine between 1720
and 1840 used trusts in their articles (31). FP4 in particular would flip at 1844 by definition.
""", """
CODED 2026-09-05 by ai from the blind bundle _blind-shielding-witness-2026-09-05; unreviewed. 32
cells: 23 substantive, 8 .NR, 1 .NA. SOURCE ACTUALLY CODED FROM: Televantos, A., Capitalism Before
Corporations. The Morality of Business Associations and the Roots of Commercial Equity and Law
(Oxford Legal History Series, OUP 2020), DOI 10.1093/oso/9780198870340.001.0001, verified through
CrossRef 2026-09-05. Page offset printed = PDF - 25, verified independently at printed 15, 35, 55,
75, 105, 143 and 175. source_read=partial and the cells say so: the Introduction, chapters 1, 2 and 7,
the Conclusion and the Glossary were read in full; chapters 3-6 were not.
""", """
RECRUITMENT HAZARD, CARRIED FROM THE SELECTION BRIEF SS11.3 AT THE OPERATOR'S EXPRESS INSTRUCTION
THAT IT APPEAR IN THE ROW HEADER. This batch's sources are HKS-sceptics. De ruysscher argues that
strong entity shielding was 'excepcional y de minima importancia'; Morley, the intended second witness
for the English row, argues against Blair and Hansmann that the corporation was almost never the
exclusive source of strong-form entity shielding. Meanwhile compagnia's AP1=1 and AP2=0, and fourteen
of its other cells, rest on HKS 2006. SO THE CENSUS IS ACQUIRING ROWS WHOSE EVIDENCE IS DRAWN FROM ONE
SIDE OF A LIVE DISPUTE, SET AGAINST AN EXISTING ROW DRAWN FROM THE OTHER, and the fact that they were
selected on a source-quality criterion rather than a doctrinal one does not make it not so. AGREEMENT
BETWEEN THIS ROW AND compagnia ON ANY ENTITY CHARACTERISTIC IS NOT TWO WITNESSES WHEREVER BOTH SIDES
TRACE TO HKS. The corrective named in the brief is Harris 2000, Industrializing English Law, who takes
the opposite verdict and is not held.
""", """
CO-OCCURRENCE, DECLARED IN THE SELECTION BRIEF SS4.1 BEFORE ANY ROW EXISTED AND IMPLEMENTED HERE.
joint_stock at same-polity: settled by MS on 2026-09-05 as TWO INSTITUTIONS - same polity, same
century, contrasting regimes, no shared source - and no joint_stock cell is touched by this batch.
friendly_society_england@loss_mitigation_forms at same-polity: both are English unincorporated
associations holding property through trustees, no shared source, no shared institution. THE REVERSE
DECLARATION COULD NOT BE WRITTEN INTO THE COLUMN and is written into that row's key_source prose
instead: friendly_society_england already carries cooccurs_with=guild_mutual_aid at basis 'uncertain',
and cooccurrence_basis holds ONE basis per row, so adding a same-polity relation there would have
degraded an existing declaration to a wrong one. That is a fourth recurrence of the single-basis
defect already logged for the assessed negative and the evidential relation; flagged, not repaired.
NOT DECLARED against either Antwerp row: different polities, centuries and institutions, no contact.
The relation between them is that they answer the same question, which is not what this field records.
""", """
NON-INDEPENDENCE, DECLARED: Televantos and De ruysscher cite one another in neither direction -
checked by the maintainer and re-checked here by term sweep across both texts - so agreement between
this row and either Antwerp row is two witnesses. But both authors take the CATEGORY 'weak entity
shielding' from Hansmann, Kraakman and Squire 2006, which is itself a coded source in this census and
supplies AP1's own wording. Agreement on AP1 is agreement in a borrowed grid and is not independent
of the census. This row rests on ONE source, so nothing internal to it corroborates it, and it may
not be treated as two cases against anything. NOTE ALSO that the two Antwerp rows are one source read
once and are not two witnesses to each other - see their own type rows.
""")

SPLIT_COMMON = """
PHASE SPLIT 2026-09-05 AT THE MAINTAINER'S INSTRUCTION, ON THE voc PRECEDENT OF 2026-08-29, AND THE
COST IS STATED RATHER THAN DISGUISED. compagnie_antwerpen_1582 and compagnie_antwerpen_1608 SEPARATE
ON EXACTLY TWO CELLS OF THIRTY-TWO - AP2 and FP4 - and on nothing else. Every other cell is identical
in value, and most of the shared evidence sits in De ruysscher's section II.3, headed 'Persistencia
del caracter personal de la sociedad (1582-1608)', which spans both phases by its own title.
PROHIBITION, ON THE fraterna/compagnia MODEL OF 2026-08-31: these two rows are ONE SOURCE READ ONCE.
They are not two independent cases, no agreement between them is a finding, and no similarity or
difference claim on any component may count them as two. A third separating cell would appear at FP3
if the maintainer fixed that characteristic's definition - the 1608 phase legalised secret societies
and the participatio while the 1582 phase did not - and FP3 is deliberately left .NR on both rows so
that the separation is not manufactured by a definitional choice made after the split was ordered.
"""

SPLIT_TEXTUAL = """
THE PHASE BOUNDARY IS TEXTUAL, NOT PRACTICAL, AND A READER MUST NOT TAKE IT FOR A CHANGE OF REGIME.
De ruysscher records that the 1608 Compilatae 'no tuvo mucha influencia y el de 1582 siguio siendo el
mas importante en la ciudad', that its burdensome commercial formalities 'no se acogieron
favorablemente', that it was never printed, and that its 3,643 articles made copying so laborious
that circulation was obstructed (255). Against that, the Antwerp government did order the city court
to apply the 1608 chapters on mercantile agreements (255). So the 1608 row describes an enacted text
of contested reach, not a regime that displaced its predecessor, and FP4=P on that row records
exactly this.
"""

SCOPE_COMMON = """
SCOPE, WRITTEN 2026-09-05 BECAUSE THE SOURCE WRITES ABOUT 'las sociedades' GENERALLY AND THE ROW MUST
FIX ITS OWN REFERENT: the Antwerp GENERAL COMMERCIAL PARTNERSHIP - societas generalis, compagnie -
constituted by a contrato de sociedad and governed by the default rules of Antwerp municipal
customary law. IT IS A FORM AND NOT A DOCTRINAL CATEGORY, ON DE RUYSSCHER'S OWN TERMS: the 1554
official declaration names a societas generalis as a thing of which one is a socius (240-241); the
constitutive instrument is the contrato de sociedad; the compilations give it chapters of its own
(Impressae 1582 cap. 58, with caps. 51-52 on the fund; Compilatae 1608 part 4 cap. 9); and the form
has a named pool, the corpo or capitale, with default rules attaching to it. BUT THE ROW INHERITS THE
SOURCE'S CENTRAL FINDING, WHICH IS THAT THESE RULES DID NOT FORM A SYSTEM: the 1582 compilation
'impuso tanto un blindaje debil como fuerte para las companias; de manera que el segundo hacia
innecesario el primero. No obstante, esta incoherencia no fue detectada por los compiladores de la
ley' (264). The cells should not be read as describing a regime.
"""

OUT_OF_SCOPE = """
OUT OF SCOPE AND CODED FROM NOWHERE IN EITHER ANTWERP ROW: the reederij or ship co-ownership, whose
co-owners were liable pro parte (Compilatae part 4 cap. 8 arts. 21-22, at 244 n 26) and which is
already in this census as partenrederij; the commenda-type contract, of which De ruysscher says
Antwerp instances were 'muy excepcionales' (250); the Antwerp natie, already a row and a different
institution; and the whole of the HOLLAND AND VOC material at 257 and 261-263, per the maintainer's
instruction of 2026-09-05 and because the census carries voc_1602, voc_1612 and voc_1623 coded from
other sources. THE PARTICIPATIO IS NOT OUT OF SCOPE AS A POSITION - a particeps was a socius (258) -
BUT IT MAY BE A THIRD FORM AND THAT QUESTION IS FLAGGED, NOT TAKEN. From 1608 the Compilatae excepted
from in solidum liability those financial participants who did not appear in the firm's name and were
not defined as 'socios' in the contract (260), and by then three kinds of non-active investor were
distinguished, 'Todos tenian responsabilidad limitada' (256). A row scoping the Antwerp participatio
would carry LR1=limited where these rows carry unlimited-joint; on the standing rule that a type
spanning both values of a characteristic must be split, that is an argument for a separate row rather
than for widening these.
"""

DISAGREEMENT = """
HIS DISAGREEMENT WITH HANSMANN, KRAAKMAN AND SQUIRE IS CODED AS A DISAGREEMENT AND NOT RESOLVED, per
the maintainer's standing instruction of 2026-09-05. De ruysscher argues in terms against the HKS
account: there was no preference for strong over weak entity shielding, economic growth did not depend
on strong shielding, shielding was 'una cuestion nacida de las practicas de liquidacion y, ademas de
ellas, de influencias culturales' rather than of legislative deliberation, and iura in rem were 'de
caracter excepcional y de relevancia minima' (235-236, 238-239, 263-265). Antwerp at its height 'no
contaba con un blindaje fuerte de las sociedades' and grew anyway (265). THE SPLIT MAKES THAT
ARGUMENT VISIBLE IN THE MATRIX RATHER THAN BURYING IT IN A NOTE: AP2 goes from P to 0 across the
phases while AP1 stays 1, which is his 'regresion a posiciones anteriores' (264) recorded as a coding.
"""

PROVENANCE = """
SOURCE ACTUALLY CODED FROM: De ruysscher, D., 'Entity shielding y los inicios del patrimonio de las
sociedades (Amberes, siglos XVI-XVII)', Anuario de Historia del Derecho Espanol XC (2020), 235-265,
READ IN FULL. NO DOI: checked 2026-09-05; the Tilburg University research portal record carries none,
and the article is open at the BOE's Biblioteca Juridica Digital and at revistas.mjusticia.gob.es.
CITATION FLAG: the volume is tomo XC / 2020 as printed on the article's own running feet, but the
issue appeared in 2021 and Tilburg's record dates it so; the article was received 28 September 2019
and accepted 2 March 2020. AUTHOR-NAME FLAG: the article prints 'D. de Ruysscher'; this census already
cites the same author as 'De ruysscher 2023' in the partenrederij row, and that spelling is followed
here for consistency. Page offset printed = PDF + 234, verified at fourteen visible printed page
numbers. Coded 2026-09-05 by ai from the blind bundle _blind-shielding-witness-2026-09-05; unreviewed.
32 cells: 21 substantive, 9 .NR, 2 .NA.
"""

NONINDEP = """
RECRUITMENT HAZARD, CARRIED FROM THE SELECTION BRIEF SS11.3 AT THE OPERATOR'S EXPRESS INSTRUCTION
THAT IT APPEAR IN THE ROW HEADER. This batch's sources are HKS-sceptics. De ruysscher argues that
strong entity shielding was 'excepcional y de minima importancia'; Morley, the intended second witness
for the English row, argues against Blair and Hansmann that the corporation was almost never the
exclusive source of strong-form entity shielding. Meanwhile compagnia's AP1=1 and AP2=0, and fourteen
of its other cells, rest on HKS 2006. SO THE CENSUS IS ACQUIRING ROWS WHOSE EVIDENCE IS DRAWN FROM ONE
SIDE OF A LIVE DISPUTE, SET AGAINST AN EXISTING ROW DRAWN FROM THE OTHER, and the fact that they were
selected on a source-quality criterion rather than a doctrinal one does not make it not so. AGREEMENT
BETWEEN THIS ROW AND compagnia ON ANY ENTITY CHARACTERISTIC IS NOT TWO WITNESSES WHEREVER BOTH SIDES
TRACE TO HKS. The corrective named in the brief is Harris 2000, Industrializing English Law, who takes
the opposite verdict and is not held.


CO-OCCURRENCE. The sibling phase row is declared in the column at same-institution, on the voc
precedent. THE SELECTION BRIEF SS4.1 ALSO DIRECTED A DECLARATION AGAINST natie AT same-polity - both
Antwerp, different institutions, no shared source - AND IT COULD NOT BE WRITTEN INTO THE COLUMN
alongside the sibling link, because cooccurrence_basis holds one basis per row and the two relations
have different bases. The natie relation is therefore recorded here in prose and is invisible to a
reader who consults the column alone. Fourth recurrence of the single-basis defect; flagged, not
repaired. NO DECLARATION against voc_1602/voc_1612/voc_1623, and the absence is deliberate: De
ruysscher does discuss the VOC charter of 1602 at printed 257 and 261-263, and that is a SCOPE RULE,
not a co-occurrence. NOT DECLARED against deed_of_settlement_company, per the brief.


RECRUITMENT HAZARD, CARRIED FROM THE SELECTION BRIEF SS11.3 AT THE OPERATOR'S EXPRESS INSTRUCTION
THAT IT APPEAR IN THE ROW HEADER. This batch's sources are HKS-sceptics. De ruysscher argues that
strong entity shielding was 'excepcional y de minima importancia'; Morley, the intended second witness
for the English row, argues against Blair and Hansmann that the corporation was almost never the
exclusive source of strong-form entity shielding. Meanwhile compagnia's AP1=1 and AP2=0, and fourteen
of its other cells, rest on HKS 2006. SO THE CENSUS IS ACQUIRING ROWS WHOSE EVIDENCE IS DRAWN FROM ONE
SIDE OF A LIVE DISPUTE, SET AGAINST AN EXISTING ROW DRAWN FROM THE OTHER, and the fact that they were
selected on a source-quality criterion rather than a doctrinal one does not make it not so. AGREEMENT
BETWEEN THIS ROW AND compagnia ON ANY ENTITY CHARACTERISTIC IS NOT TWO WITNESSES WHEREVER BOTH SIDES
TRACE TO HKS. The corrective named in the brief is Harris 2000, Industrializing English Law, who takes
the opposite verdict and is not held.

CO-OCCURRENCE. The sibling phase row is declared in the column at same-institution, on the voc
precedent. THE SELECTION BRIEF SS4.1 ALSO DIRECTED A DECLARATION AGAINST natie AT same-polity - both
Antwerp, different institutions, no shared source - AND IT COULD NOT BE WRITTEN INTO THE COLUMN
alongside the sibling link, because cooccurrence_basis holds one basis per row and the two relations
have different bases. The natie relation is therefore recorded here in prose and is invisible to a
reader who consults the column alone. Fourth recurrence of the single-basis defect; flagged, not
repaired. NO DECLARATION against voc_1602/voc_1612/voc_1623, and the absence is deliberate: De
ruysscher does discuss the VOC charter of 1602 at printed 257 and 261-263, and that is a SCOPE RULE,
not a co-occurrence. NOT DECLARED against deed_of_settlement_company, per the brief.

NON-INDEPENDENCE, DECLARED, IN THREE LIMBS AND ONE OF THEM WAS NOT IN THE BRIEF. (i) Televantos and De
ruysscher cite one another in neither direction, so agreement between either Antwerp row and
deed_of_settlement_company is two witnesses. (ii) But both authors take the CATEGORY 'weak entity
shielding' from HKS 2006, itself a coded source in this census and the source of AP1's own wording, so
agreement on AP1 is agreement inside a borrowed grid. (iii) THESE TWO ANTWERP ROWS SHARE THEIR AUTHOR
WITH partenrederij, whose sole source is De ruysscher 2023, and the two works overlap in substance: De
ruysscher 2020 at printed 263 discusses the reederij's pro parte liability and Grotius's right of
abandonment, which is precisely what the partenrederij row is coded from. Those rows are ONE SCHOLAR'S
READING of Low Countries commercial law and must not be treated as independent witnesses to anything
they agree on.
"""

ANT_1582 = block(SCOPE_COMMON, SPLIT_COMMON, SPLIT_TEXTUAL, """
THIS ROW IS THE COSTUYMEN IMPRESSAE OF 1582. It separates from compagnie_antwerpen_1608 on AP2=P
against 0: the Impressae took Paolo di Castro's strong-shielding rule, so that company assets could
not be seized or expropriated for a partner's personal debts (cap. 52 art. 5) and personal creditors
claimed only after dissolution and out of the remainder (art. 6) (252), while a member could still
force partition by an untimely renunciation (253) - hence P. And on FP4=0 against P: the Impressae
impose no registration or publicity requirement on the partnership contract.
""", OUT_OF_SCOPE, DISAGREEMENT, PROVENANCE, NONINDEP)

ANT_1608 = block(SCOPE_COMMON, SPLIT_COMMON, SPLIT_TEXTUAL, """
THIS ROW IS THE COSTUYMEN COMPILATAE OF 1608. It separates from compagnie_antwerpen_1582 on AP2=0
against P: 'El blindaje fuerte de la sociedad, ideado por Paolo di Castro, ya no aparecia en el
compendio del derecho de Amberes de 1608' (255), so both limbs of AP2 fail - what the Compilatae kept
is the preferential-debt rule of part 4 cap. 9 art. 27, which is priority within the pool and not
unseizability, and is coded at AP1. And on FP4=P against 0: the Compilatae required for the first time
that partnership contracts be recorded before a notary, claims on privately written contracts being
null and void (255), a rule in force but poorly diffused. WEAK SHIELDING SURVIVES THE RECOMPILATION
AND STRONG SHIELDING DOES NOT, WHICH IS THE POINT OF CODING THE PHASE AT ALL.
""", OUT_OF_SCOPE, DISAGREEMENT, PROVENANCE, NONINDEP)

rows = [
    dict(code="deed_of_settlement_company",
         name="Deed of settlement company (English unincorporated joint-stock company)",
         tradition="English (common law and equity)",
         period=("c.1720-1844 (Bubble Act 1720 to the Joint Stock Companies Act 1844); "
                 "ALL CODED CELLS REST ON 1790-1827 EVIDENCE"),
         key_source=DSC, cooccurs_with="joint_stock;friendly_society_england@loss_mitigation_forms",
         cooccurrence_basis="same-polity"),
    dict(code="compagnie_antwerpen_1582",
         name="Antwerp general commercial partnership (societas generalis / compagnie), Costuymen Impressae phase",
         tradition="Low Countries (Antwerp, duchy of Brabant)",
         period=("1582-1608 as enacted law, on evidence reaching back to c.1540; the Impressae "
                 "remained the operative compilation in Antwerp after 1608, so the phase boundary "
                 "is TEXTUAL rather than practical"),
         key_source=ANT_1582,
         cooccurs_with="compagnie_antwerpen_1608", cooccurrence_basis="same-institution"),
    dict(code="compagnie_antwerpen_1608",
         name="Antwerp general commercial partnership (societas generalis / compagnie), Costuymen Compilatae phase",
         tradition="Low Countries (Antwerp, duchy of Brabant)",
         period=("1608-c.1700 as enacted text; NEVER DISPLACED THE 1582 IMPRESSAE IN PRACTICE, "
                 "which is why FP4 is P and not 1"),
         key_source=ANT_1608,
         cooccurs_with="compagnie_antwerpen_1582", cooccurrence_basis="same-institution"),
]

out = Path(sys.argv[1])
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: ascii_only(r[k]) for k in COLS})

existing = {r["code"] for r in csv.DictReader(Path(sys.argv[2]).open(encoding="utf-8"))}
clash = existing & {r["code"] for r in rows}
print(f"  COLLISIONS: {sorted(clash)}" if clash
      else f"  {len(rows)} proposed type rows; no code collisions")
