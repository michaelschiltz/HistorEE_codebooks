#!/usr/bin/env python3
"""Emit the deed_of_settlement_company half of the proposed rows fragment."""

T = "deed_of_settlement_company"
EN = "en"
ROWS = []


def cell(char, value, conf, art, ref, lang, note, read="partial"):
    ROWS.append(dict(type_id=T, char_id=char, value=value, confidence=conf,
                     articulation=art, source_ref=ref, source_lang=lang,
                     coder="ai", source_read=read, reviewed_by="none",
                     review_status="unreviewed", notes=" ".join(note.split())))


def na(char, note):
    ROWS.append(dict(type_id=T, char_id=char, value=".NA", confidence=".NA",
                     articulation=".NA", source_ref=".NA", source_lang=".NA",
                     coder="ai", source_read=".NA", reviewed_by="none",
                     review_status="unreviewed", notes=" ".join(note.split())))


def nr(char, note):
    ROWS.append(dict(type_id=T, char_id=char, value=".NR", confidence=".NR",
                     articulation=".NR", source_ref=".NR", source_lang=".NR",
                     coder="ai", source_read=".NR", reviewed_by="none",
                     review_status="unreviewed", notes=" ".join(note.split())))


LOC = ("ENTITY LOCATOR, 2026-08-31 RULE: the entity is the company as the deed of "
       "settlement scopes it - the joint stock the shareholder-partners are members of - "
       "and NOT the body of trustees.")

cell("LP1", "0", "high", "analyst-imposed", "Televantos 2020, 18, 43-46, 150", EN, f"""
A partnership was not a legal entity and so could not own property (18); the courts throughout
the period refused to treat deed-of-settlement companies as anything other than partnerships
(43-46); 'Partnerships do not have legal personality' (150). {LOC} Televantos writes that the
trustees 'acted as the legal personality for the firm' (38); that is a functional substitute
supplied by a device inside the arrangement, not personhood in the arrangement, and reading the
trustees as the entity would make LP1-LP3 answer a question about three named individuals rather
than about the company. The trust fund is NOT a sub-pool for locator purposes - it is the whole
arrangement's circulating assets - so the sub-pool exclusion does not bite on this row.
""")

cell("LP2", "0", "high", "analyst-imposed", "Televantos 2020, 18, 37-38", EN, """
The company could not own property. Legal title to the circulating trade assets was settled on a
fixed body of trustees, and the shareholder-partners were equitable co-owners of the joint stock,
no partner being able to claim any particular asset of the firm as his own (18, 37-38). The
capacity that fails is capacity in the COMPANY, which had none; the trustee device is how the
arrangement worked around that, and it is recorded here rather than coded. Entity locator as at LP1.
""")

cell("LP3", "P", "medium", "analyst-imposed", "Televantos 2020, 38, 48-50, 172", EN, """
STRUCTURAL HALF, NOT A HEDGE, AND THE CELL A REVIEWER SHOULD LOOK AT FIRST. At common law the deed
of settlement provided that the firm's litigation be conducted in the trustees' names alone, and
this worked: the trustees held legal title to company property and to the debts owed the business
and could sue on them in their own names 'without reference to the fluctuating body of
shareholder-partners' (38; Metcalf v Bruin (1810), Lord Ellenborough CJKB). In Chancery it failed:
joinder required every shareholder-partner as a party, Lord Eldon would not routinely dispense with
it, and these companies 'could not reliably sue or be sued in Chancery' (50). Televantos's own
summary is that 'a company could not sue in its own name, rather than that of its shareholders or
trustees, without an Act of Parliament' (172). Read as the trustees the cell is 1; read as the
company 0; read as the whole arrangement, which is what the 2026-08-31 locator rule requires, it is
P. ALTERNATIVE READING STATED FAIRLY: a coder who held that standing exercised only through named
natural persons is not standing in the entity would code 0, and the evidence for that is preserved
here.
""")

cell("AP1", "1", "high", "articulated", "Televantos 2020, 22-23, 145, 165-168", EN, """
The jingle rule. On the partners' bankruptcy the joint estate was administered as a distinct estate
and distributed to partnership creditors in priority to each partner's separate creditors (22-23,
145; Ex p Ruffin (1801)). TELEVANTOS'S OWN EVIDENCE, NOT A RESTATEMENT OF HKS: the cell rests on
Lord Eldon's judgments, the Bankruptcy Court order books (record class B 1) and Eldon's judicial
notebooks. HKS is the frame he argues with, and at 144 he says in terms that Hansmann, Kraakman and
Squire 'overlook limitations on partnership law's ability to preserve business assets for business
creditors'. ARTICULATED on Lord Eldon's own words in Ex p Ruffin, quoted at 165: the joint creditors
'had clearly no lien whatsoever upon the partnership effects ... the equity is not that of the joint
creditors, but that of the partners with regard to each other, that operates to the payment of the
partnership debts'. THE PRIORITY IS DERIVATIVE AND DEFEASIBLE: it ran by subrogation to the
partners' rights of indemnity and lien, so where the partners voluntarily discharged the lien by
transferring the assets to a continuing partner the priority vanished - Ruffin's actual holding
(166) - and 'Partnership creditors could thus never be safe from partners, by private agreement,
emptying the partnership estate and so rendering their claims worthless' (168). That defeasibility
is recorded here and NOT coded, because whether members can strip the pool is AP2's question.
""")

cell("AP2", "P", "medium", "analyst-imposed", "Televantos 2020, 24, 51-52, 148", EN, """
STRUCTURAL HALF. Members' creditors: a separate creditor levying judgment against a partner's share
could claim only that partner's right to the residue after the partnership creditors had been paid
(148) - shielding present, and by a substantive rule. Members: as a matter of substantive law any
partner could dissolve at will (24), which would partition the pool; in practice shareholders 'could
not easily use the courts to dissolve or withdraw their capital from such concerns', and 'the
difficulty shareholders had in suing such entities de facto acted as a capital lock-in mechanism'
(51-52). Televantos states expressly that this was 'a by-product of what was, in effect, a rejection
of jurisdiction over such companies, rather than a substantive rule of law' (51), and he rejects
Morley's reading of Van Sandau v Moore (1826) as designed to lock capital in (50). WELL-FORMEDNESS
FLAG, RAISED AND NOT REPAIRED: AP2 asks two questions - can members force partition, and can their
creditors - and this pair of rows separates them. See the compagnie_antwerpen AP2 note: both rows
read P and the two P's are not the same state, so this is not agreement.
""")

cell("AP3", "0", "high", "articulated", "Televantos 2020, 44-46, 172", EN, """
Shareholders of a deed-of-settlement company were in law partners of the firm and so 'personally
liable without limit for the firm's debts' (44); clauses in the deed purporting to give them limited
liability 'were not fully effective', creditors being able to sue shareholders personally unless
they had agreed not to (45); and 'the directors and shareholders of such companies were treated as
personally liable for the debts of the firm' (172). ARTICULATED on Lord Ellenborough's words in R v
Dodd (1808), quoted at 46: 'As to the subscribers themselves, indeed, they may stipulate with each
other for this contracted responsibility; but as to the rest of the world it is clear that each
partner is liable to the whole amount of the debts contracted by the partnership.' LOCATOR: CF1=P
puts the locator on the labour-party, here the directors, and 172 answers for them directly; the
cell is unchanged on the members fallback, since shareholder-partners and directors alike were
liable without limit. DISAGREEMENT RECORDED, NOT RESOLVED: John Morley argues the trust did give
shareholders limited liability; Televantos answers that the argument 'would have surprised
contemporaries' (45-46). ONE DATUM, TWO CELLS: the R v Dodd passage carries this cell and LR1.
""")

na("AP4", """
No founder. The company was constituted by subscription under a deed of settlement, not by an
endowment out of an identifiable founder's patrimony, so the 2026-08-30 AP4 rule returns .NA and not
0. ACQUISITION LEAD RECORDED: the TESTAMENTARY TRADING TRUST, which Televantos treats alongside this
form at 53-60, IS founder-endowed - a testator settles trade assets on trustees to carry on his
business for his estate - and on Ex p Garland (1804) the corpus available to trade creditors was
capped at the sum the will set aside, the rest of the personal estate staying out of reach (56-60).
That is a form on which AP4 might take a value other than 1. See the notes file.
""")

cell("TS1", "P", "medium", "analyst-imposed", "Televantos 2020, 24, 38, 43-46, 150", EN, """
Default partnership law dissolved the firm on any partner's death, retirement, bankruptcy, or simply
at will, and even a new partner joining dissolved the old partnership and joint estate and created a
new one (24, 150). Settling the assets on a fixed body of trustees was 'designed to insulate the
company from the effect of the rules effecting mandatory partnership dissolution upon any change of
partners, which could have been particularly troublesome in concerns with hundreds or even thousands
of shareholder-partners' (38). It did not make the company persist as a legal unit - the courts
treated these firms as partnerships throughout (43-46), and Chapter 7's Rule IV is that a single
business in fact could in law be a succession of separate partnership estates (150) - but it did
carry the asset-holding across the change of members. Half-present: the pool survives the member's
exit, the entity does not. NOT CODED 1: Televantos nowhere says the device achieved succession.
""")

nr("TS2", """
Not recorded. Televantos never asks what duration these concerns intended. The design intent at 38
and the practice from 1824 of writing into the articles a promise to seek incorporation by Act (40)
both invite 'open', and the cell is left uncoded rather than inferred: the inference would come from
general knowledge about banks and insurance offices, not from this source.
""")

cell("TS3", "P", "medium", "analyst-imposed", "Televantos 2020, 24, 51", EN, """
The substantive right survived and the remedy did not. Any partner could dissolve the firm
unilaterally at any time (24), and since the courts treated deed-of-settlement companies as
partnerships the rule reached them; but Lord Eldon's Chancery would not entertain the suit, so
shareholders 'could not easily use the courts to dissolve or withdraw their capital from such
concerns' (51). ONE DATUM, THREE CELLS with AP2's second limb and CI2 - the capital-immobility group
is collinear on this row by construction, and this row is no evidence that its members separate.
""")

nr("TS4", """
Not recorded for this form. Printed 19 carries the partnership rule that partners had to agree
unanimously to change the scope of the firm's business (Const v Harris (1824); Natusch v Irving
(1824), itself a deed-of-settlement company case), but that rule is about not binding a partner to
debts he had not agreed to, not about whether the concern could alter its own rules or purpose by
internal decision. Coding TS4 from it would stretch the passage past what it says.
""")

cell("CI1", "common", "high", "analyst-imposed", "Televantos 2020, 18, 37", EN, """
One common fund - the joint stock - vested in a fixed body of trustees who held the circulating
partnership assets (37); the partners were equitable co-owners and 'no partner could claim any
particular asset of the firm as his own' (18). The partners' 'separate estates' are their own
patrimonies, not sub-pools of the entity, so nothing here engages the sub-pool exclusion. Per
logbook 1, 2026-08-31 (ii): CI1 records how many pools there are and cannot record that this one was
held through a trust, which is the fact that distinguishes the form.
""")

cell("CI2", "1", "medium", "analyst-imposed", "Televantos 2020, 19-20, 51-52, 147", EN, """
A partner's interest in the joint stock was residual. Each partner's right of indemnity was secured
by an equitable lien over the others' shares, so no partner could claim any asset of the firm
personally until the firm's creditors had been paid and an account taken (19-20), and a partner
could not withdraw his stock from a factually insolvent firm because his share was then 'a liability
rather than an asset' (147; West v Skipp (1749), quoted). For this form the effect was reinforced
procedurally, shareholders being unable to use the courts to withdraw capital (51-52). CAUTION ON
THE FRAME: Televantos cites Blair's 'locking in capital' only as part of the hindsight narrative he
is criticising (28 n 91), and on his own account the lock-in here is a by-product of a jurisdictional
refusal rather than a doctrine (51). One datum with AP2's second limb and TS3.
""")

cell("CI3", "1", "medium", "analyst-imposed", "Televantos 2020, 36-37, 40, 172", EN, """
Deed-of-settlement companies excluded the default partnership rule by providing expressly that
partners could alienate their shares (36), and the trust made transfer effective by entry in the
company's own books, operating as an assignment of the equitable interest by a direction to hold to
the use of another (37; Ashby v Blackwell (1765)). TWO QUALIFICATIONS CARRIED, NOT RESOLVED:
directors were typically given a veto over transfers (36 n 45); and free transferability was the very
feature that exposed the company to prosecution under the Bubble Act until its repeal in 1825, and
thereafter to Lord Eldon's view that raising sums by selling freely alienable shares without Act or
Charter remained an offence at common law (40, 43, 172). Confidence medium for that reason: the
clauses were drafted and used, their lawfulness was never settled.
""")

cell("CI4", "P", "medium", "analyst-imposed", "Televantos 2020, 37, 39, 41-42, 44-45", EN, """
Half-present. In form the interest was negotiable: shares changed hands by book entry (37) and were
dealt in by stockbrokers - Josephs v Pebrer (1825) is a broker suing a client for unpaid shares (39)
- amid a promotion boom that floated 624 companies in 1824-25 (39). In substance the holder's
identity kept mattering: directors held a veto over transfers, every holder remained personally
liable without limit, and Lord Eldon proposed a shareholder register precisely so that creditors
could identify and sue them, with transfers null until registration (45). Televantos, following
Ireland, dates the impersonal market in shares and the consequent separation of company from
partnership to later in the century (44). CI4=P with CI3=1 is consistent with the declared entailment.
""")

cell("LR1", "unlimited-joint", "high", "articulated", "Televantos 2020, 46, 149-151, 172", EN, """
Each partner was 'liable to the whole amount of the debts contracted by the partnership' (R v Dodd
(1808), Lord Ellenborough CJKB, quoted at 46). The form is JOINT rather than joint-and-several on
Televantos's own framing: Chapter 7's Rule IV is titled and argued as 'Joint Creditors Have Rights
against the Partners' Jointly, not a Firm' (149-151), and a creditor remained a creditor of the
partners as they stood when the debt was contracted, unless he had accepted the new partners in
lieu. LOCATOR: as at AP3, robust to CF1=P (directors, answered at 172) and to the members fallback.
ONE DATUM, TWO CELLS with AP3, and see LR6.
""")

cell("LR2", "coupled", "medium", "analyst-imposed", "Televantos 2020, 29-30, 44, 172", EN, """
The decision-makers - directors, themselves shareholder-partners - were personally liable without
limit for the firm's debts (172), so they were bound to the venture's outcomes. RECORDED AS
DISAGREEMENT, NOT RESOLVED: the contemporary charge against joint-stock trading, which Televantos
reports at length and does not endorse, is precisely that the split of ownership from management
attenuated that exposure - Adam Smith on directors as 'the managers rather of other people's money
than their own' (30), Godwin on directors 'fattened on the vitals of their fellow citizens' (30),
and Gisborne's proposal that directors hold a large shareholding 'to make them more like partners'
(30). A coder persuaded by the contemporaries would code 'attenuated'; the legal fact codes
'coupled'. Confidence medium for that reason.
""")

cell("LR3", "1", "medium", "articulated", "Televantos 2020, 17-18, 44", EN, """
ARTICULATED on William Watson, A Treatise of the Law of Partnership (2nd edn 1807) 1, quoted at 17:
a partnership is 'a voluntary contract, between two or more persons, for joining together their
money, goods, labour, and skill, or either or all of them, upon an agreement that the gain or loss
shall be divided proportionally between them'. Partners were presumed equally entitled to the joint
stock and profits absent contrary agreement (18), and shareholders were partners 'by definition in
having pooled assets for the purpose of running business of which they were to receive a profit'
(44). QUALIFICATION CARRIED, NOT RESOLVED: Televantos says Watson's definition 'was not quite
accurate' and quotes Lord Eldon in Ex p Langdale (1811) that a man 'may also be a partner, when the
contract is that he shall suffer no loss ... the true criterion is, whether they are to participate
in profit' (17). Confidence medium for that reason.
""")

nr("LR4", """
Not recorded, and the reason is about the characteristic as much as about the source. LR4 asks
whether the form mutualises idiosyncratic risk ACROSS MEMBERS. A deed-of-settlement company pools
subscribed capital into one venture whose outcome all members share, which is LR3's question, and
Televantos never asks whether members' separate risks were mutualised. Some of these concerns were
fire offices (36), but what a fire office pools is its POLICYHOLDERS' peril, not its members'. See
the notes file: LR4's definition does not distinguish one venture's outcome shared from members'
separate baskets mutualised, and that is flagged, not repaired.
""")

nr("LR5", """
LR4 is .NR, so whether this cell applies is undetermined and it is .NR rather than .NA.
check_dependence.py blocks LR5 only where LR4=0, and .NA here would assert an LR4 value not held.
""")

cell("LR6", "symmetric", "medium", "analyst-imposed", "Televantos 2020, 18, 172", EN, """
The decision-makers shared in profits on the same footing as the other partners (equal entitlement
to joint stock and profits absent contrary provision, 18) and bore the firm's losses without limit
(172). ONE DATUM, FOUR CELLS: AP3, LR1, this cell and, through CF1, the whole agent-loss-exposure
group rest on the personal-liability rule for this form. The group is collinear on this row by
construction, and this row is not evidence that its members vary independently.
""")

nr("MG1", """
VOCABULARY GAP, FLAGGED AND NOT REPAIRED. The allowed values are membership | contract | beneficiary,
and the deed-of-settlement shareholder is all three at once and by design: a member of the company, a
party to the deed of settlement and so in law a partner (44), and a beneficiary of the trust in which
the assets are vested. Televantos's own term for him is 'beneficiary-shareholders' (45). No single
allowed value states a fact about this form, so the cell is .NR rather than the nearest wrong value.
""")

cell("MG2", "collective", "medium", "analyst-imposed", "Televantos 2020, 37", EN, """
'control of the business was vested in a mixture of directors, a general court consisting of
proprietors, and a fixed body of trustees who held the circulating partnership assets', and
'shareholder-partners would have no individual powers of management over the concern' (37).
Collective rather than founder-fixed or single-principal. The vocabulary's three values cannot record
the directors / general court / trustees division, which is the interesting fact about this form's
governance; it is carried here. Note also that the trustees' role varied - DuBois shows the Phoenix
Fire Office's trustees managing alongside the directors while many trustees played no managerial role
at all (37 n 46, 38).
""")

nr("MG3", """
MG1 is .NR, so whether this cell applies cannot be determined. Deliberately NOT .NA: .NA would assert
that MG1 takes one of the blocking values ('contract' or 'beneficiary'), which is exactly what is
unknown, and check_dependence.py would not catch the difference.
""")

cell("MG4", "private-contract", "high", "analyst-imposed",
     "Televantos 2020, 35-36, 40, 43, 50, 172", EN, """
Constituted by a private deed of settlement with no Royal Charter, patent or Act of Parliament, and
that absence is the form's defining feature rather than an incident of it. It is also what made it
precarious: the Bubble Act 1720 made it a criminal offence to purport to act as a corporation or to
raise capital by issuing transferable stock without such authority (35), and after the Act's repeal
in 1825 Lord Eldon held that doing so remained an offence at common law (43), saying in Van Sandau v
Moore (1826) that the very 'inconvenience or impracticability of dealing with them in a court of
justice, proved bodies of that kind to be illegal at common law' (50). ARTICULATION analyst-imposed:
the four-value taxonomy is the analyst's comparative concept, even though the tradition's own words
are on the page.
""")

cell("FP1", "commercial-profit", "high", "analyst-imposed", "Televantos 2020, 36, 150, 183", EN, """
Trading concerns: London corn factors, fire insurance companies, metal companies in Birmingham and
the Midlands including Matthew Boulton's, and the Birmingham Flour and Bread Company (36), and the
country banks whose collapses in 1810-11 and 1825-26 generate much of the litigation (150).
Televantos's glossary defines the form as 'a business which raised capital by issuing shares and/or
bonds' (183).
""")

cell("FP2", "0", "high", "analyst-imposed", "Televantos 2020, 3, 35-36, 40", EN, """
An observed absence, not a silence: the question is squarely put throughout. Corporate status and the
privileges attached to it lay in the gift of Crown or Parliament and were granted to quasi-public
entities such as canal companies and overseas trading companies (3); the deed-of-settlement company
held no charter, patent or franchise; and Lord Eldon's objection to it was that raising large sums by
selling freely transferable shares 'involved usurping privileges properly belonging to the Crown and
Parliament' (40) - that is, holding none. Contrast compagnie_antwerpen FP2=.NR, where the source
never puts the question and a 0 would launder a silence.
""")

nr("FP3", """
DEFINITION UNDERDETERMINED, FLAGGED AND NOT REPAIRED. FP3 reads 'the form confers legal-status or
access arbitrage for its principals', and the census's worked instance is identity-masking (the
nacion flamenca). Televantos supplies abundant evidence of a different thing - a form used to obtain
corporate-like advantages without the Crown's grant - and his finding is that it largely failed to do
so, the courts treating these companies as ordinary partnerships and eliciting no more than 'bare
tolerance of their existence' (43-46, 52, 172). Which of the two questions FP3 asks decides whether
this row is P or .NR. Left .NR pending the maintainer's fix; the evidence is here either way.
""")

cell("FP4", "0", "high", "analyst-imposed", "Televantos 2020, 45, 51, 52", EN, """
Unregistered, and on the courts' own account illegible. There was no register of shareholders; Lord
Eldon PROPOSED one in June 1824 precisely so that creditors of such companies 'could identify and sue
the shareholders more easily' and never brought his bill in (45, 51); and registration arrived only
with the Joint Stock Companies Act 1844, which forced large partnerships to incorporate by
registration, 'bringing them within the law and the jurisdiction of the courts' (52). The row's period
claim ends at 1844 for exactly this reason: the Act is where this cell would flip.
""")

cell("CF1", "P", "medium", "analyst-imposed", "Televantos 2020, 29, 37, 44, 183", EN, """
Half-present, and flagged for comparative-concept hygiene (Haspelmath; CHARACTER-CODING test 3).
Televantos's own glossary makes the split constitutive: a deed-of-settlement company 'was distinct
from a typical partnership, where the partners who managed the business provided the capital' (183),
its deeds provided 'for a split in the firm's ownership and management' (44), and shareholder-partners
had no individual powers of management (37) - against the typical partnership, in which 'partners were
both owners and managers of the business' (29). But the managers were themselves shareholder-partners,
not a party supplying labour instead of capital, so this is an owner/manager separation and not the
capital-labour contract CF1 was built around (the commenda family). Coded P and not 1 for that reason.
CONSEQUENCE: CF1=P puts AP3's and LR1's locator on the labour-party; both cells are unchanged on either
reading, and their notes say so.
""")

nr("CF2", """
Applicable - CF1=P does not block - but not recorded. CF2 asks whether the working party bears loss of
the principal's capital. Televantos establishes at length that directors and shareholders alike were
liable to the firm's CREDITORS (44-46, 172); he nowhere asks whether directors answered to the
proprietors for capital lost. The 2026-08-18 AP3 disposition applies in the mirror: where a source
addresses only the venture's creditors, this cell is .NR, not a value carried over. Printed 48 ('the
rule could make it difficult for shareholders to call managers to account') is about access to a
forum, not about who bears the loss.
""")

cell("CF3", "multilateral", "medium", "analyst-imposed", "Televantos 2020, 38, 48", EN, """
Many principals by construction: these were concerns 'with hundreds or even thousands of
shareholder-partners' (38), and in Ellison v Bignold (1821) Lord Eldon applied the ordinary
partnership rule to a deed-of-settlement company of 2,000 people on the footing that it was a
'general partnership' (48). Contrast compagnie_antwerpen CF3=.NR, where the form does not fix its
membership size and neither allowed value states a fact about it.
""")

if __name__ == "__main__":
    import json
    print(json.dumps(ROWS))
