R=dict(pgpid='1103',shelfmark='T-S 13J3.19',scribe='.NR',
parties='''אבו אלפכר בן אלשיך אבו אלפתוח אללוי אלשמאע (Abū al-Fakhr b. Abū al-Futūḥ ha-Levi the chandler): partner, contributes 1000 dirhams; אבו אלבהא בן אלשיך כלף הזקן (Abū al-Bahā b. Khalaf): partner, contributes 100 dirhams''',
date_as_given='''פי אלעשר אלאול מחדש שבט שנת אלפא וחמש מאה ותמניסרי שנין לשטרות (the deed) | מדה סתה אשהר מתואליה אולהא מסתהל חדש שבט שנת אלפא וחמש מאה ותמניסרי שנין לשטרות אלמואפק לגמאדי אלאכר סנה תלת וסת מאיה לתאריך אלערב (start of term)''',
date_standard='first ten days of Shevat 1518 Era of Documents (Seleucid) = January 1207 CE | term from 1 Shevat 1518 Sel. = Jumādā II 603 AH (Islamic, as the deed itself equates) = January 1207 CE; coder conversion',
languages='Judaeo-Arabic; Hebrew/Aramaic formulary',editors='Ackerman-Lieberman 2007 (Doc. 82); Goitein unpublished',translation_used='n',assigned='y',
variant='P2-C2-T2-L0',parties_n='2',capital_from='Abū al-Fakhr: cash, אלף דרהמא; Abū al-Bahā: cash, מאיה דרהמא ואחדה ורק גיאדא נקד מצר',transacts='Abū al-Fakhr: y; Abū al-Bahā: y',labour_only='none',
initiation='''contribution: ועקדנא ביננא שרכה פי מאל מבלגה אלף דרהמא ואחדה ומאיה דרהמא ... מן דלך לאבו אלפכר ... אלף דרהמא ולאבו אלבהא ... מאיה דרהמא "we concluded between us a shirka in capital amounting to 1,100 dirhams, of which 1,000 belong to Abū al-Fakhr and 100 to Abū al-Bahā" (ll. 5-7)''',
scope='''ונביע ונשתרי ונאכד ונעטי פי חואיג אלעטר מן מצר אלי אלקאהרה ומן אלקאהרה אלי מצר "we sell and buy and take and give in perfumers'/druggists' goods from Fustat to Cairo and from Cairo to Fustat" (ll. 8-10)''',
term='''מדה סתה אשהר מתואליה "a period of six consecutive months" (l. 10)''',exit='.NR',
restrictions='''וקד אלתזם כל ואחד מנא [... אגתנאב] אלכיאנה ומראקבה אללה "each of us has bound himself [... avoidance of] dishonesty and fear of God" (ll. 15-16; the word אגתנאב is ed. 1's restoration)''',
formulary='קנין שלם [בכלי הכשר לקנות בו] (restored); בלי אונס; ביטול מודעין (restored); אסתכרנא אללה',forum='deed before undersigned witnesses, Fustat; signatures lost',
document_kind='founding contract',damage='partial',
notes='''Ll. 16-20 largely in lacuna (ed. 1 restores formulary). Two editions diverge: (1) l. 8 ed. 1 נתרכין "we shall act as partners", ed. 2 נתרבין (no sense; probably a misreading); carries assignment only, which l. 5 שרכה settles in both. (2) l. 15 ed. 1 ענד אלמעאמל[ין כאנת] [ביננא] "with the counterparties, it shall be between us", ed. 2 אלמעאמל[ה ] "in the dealing"; both then read נצפין באלסויה, so the loss division is not in doubt, but the locus of loss (counterparties' default vs the dealing in general) is: bears on RB1/RB2, see INSTANCE-CHARS. Ed. 2 appends after l. 19 a long Judaeo-Arabic passage on a widow's maintenance and an heir's obligation to execute a will (מצוה לקיים דברי המת); not in ed. 1 and not part of the partnership deed's text as ed. 1 prints it; recorded as an edition divergence, not coded. Translation renders אלמעאמלין "the work[ers"; muʿāmilūn are the parties dealt with (customers/debtors); logged. Profit and loss equal halves against capital 1000:100.''')
L='PGPID 1103 (T-S 13J3.19), ed. Ackerman-Lieberman 2007, recto'
G='ed. Goitein (unpubl.)'
P='''ומהמא פתח אלכאלק סבחאנה לנא בה מן אלפאידה פי אלמדה אלמדכורה כאן דלך ביננא נצפין באלסויה "whatever profit the Creator opens to us in that period shall be between us in equal halves" (ll. 12-14)'''
Lq='''ואן חדת ואלעיאד באללה כסארה או אנכסאר ענד אלמעאמל[ין כאנת] [ביננא] נצפין באלסויה (ed. 1) / ... ענד אלמעאמל[ה ] נצפין באלסויה (ed. 2) "and if, God forbid, a loss or a breaking occurs with the counterparties [ed. 1] / in the dealing [ed. 2], [it shall be between us] in equal halves" (ll. 14-15)'''
C=[('CF1','0','''שרכה פי מאל ... לאבו אלפכר ... אלף דרהמא ולאבו אלבהא ... מאיה דרהמא ... ונביע ונשתרי "a partnership in capital ... 1,000 dirhams Abū al-Fakhr's, 100 Abū al-Bahā's ... and we [both] sell and buy" (ll. 5-9)''',L+' ll. 5-9; '+G+' ll. 5-9','both contribute capital and both transact (first person plural); capital unequal 10:1'),
('CF3','bilateral','as CF1',L+' ll. 3-7','two partners'),
('LR3','1',P,L+' ll. 12-14; '+G+' ll. 12-14','profit in equal halves, not proportional to capital (1000:100)'),
('LR2','coupled',P+' / '+Lq,L+' ll. 12-15; '+G,'both partners transact and share profit and loss'),
('LR6','symmetric',Lq,L+' ll. 14-15; '+G+' ll. 14-15','loss in equal halves in both editions; editions diverge only on the locus of loss (A8 does not bite on the division)'),
('CI1','common','''שרכה פי מאל מבלגה אלף דרהמא ואחדה ומאיה דרהמא "a partnership in capital amounting to 1,100 dirhams" (l. 5)''',L+' l. 5; '+G,'contributions stated per party but traded as one sum: אן נתרכין פי אלמבלג אלמדכור (l. 8, ed. 1; ed. 2 נתרבין)'),
('TS2','fixed-term','''מדה סתה אשהר מתואליה "six consecutive months" (l. 10)''',L+' l. 10; '+G,''),
('MG1','contract','''ועקדנא ביננא שרכה ... ווקע אלאתפאק ביננא "we concluded a partnership between us ... agreement took place between us" (ll. 5, 8)''',L+' ll. 5, 8; '+G,''),
('MG2','collective','''ונביע ונשתרי ונאכד ונעטי "we sell and buy and take and give" (ll. 8-9)''',L+' ll. 8-9; '+G,'both partners conduct the business'),
('FP1','commercial-profit','''פי חואיג אלעטר ... מן אלפאידה "in druggists' goods ... of profit" (ll. 9, 13)''',L+' ll. 9-13',''),
('MC1','allocation',Lq,L+' ll. 12-15','profit and loss assigned by the contract'),
('MB3','voluntary','''ועקדנא ביננא שרכה ... ווקע אלאתפאק ביננא (ll. 5, 8)''',L+' ll. 5, 8','agreement stated in the body (not only the duress formula)'),
('RB2','shared',Lq,L+' ll. 14-15; '+G+' ll. 14-15','A8: editions diverge on the locus (ed. 1 losses at the counterparties, i.e. bad debt/market; ed. 2 losses in the dealing generally). Division halves in both. Image to be checked.'),
('RB1','shared',Lq,L+' ll. 14-15; '+G+' ll. 14-15','ed. 2\'s general "loss or ruin in the dealing" covers peril; ed. 1 restricts to the counterparties. A8 divergence on whether the clause reaches peril at all; image to be checked.'),
('PR1','0',P+' / '+Lq,L+' ll. 12-15','no price for bearing peril; shares of outcome only'),
('LP2','.NR','''שרכה פי מאל "a partnership in capital" (l. 5)''',L+' l. 5','C6/A11 designation only. FLAG C6.')]
