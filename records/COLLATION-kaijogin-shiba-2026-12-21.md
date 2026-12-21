# Collation — kaijogin-2026-12-08: Shiba 1933 and 1937, the first study of the deeds, read against the instance file

Read on 2026-12-21 by a claude.ai chat (`claude-opus-5-5`), session `shiba-nagegane-2026-12-21`, at MS's request, after the `kaijogin` pass was applied. **No coded value changes and no recoding.** The frozen instance files are not edited. Six proposals for MS close the file, each with a recommendation.

## The source

- **Works.**
  - 柴謙太郎「投銀とは何、海上貸附か、コンメンダ投資か」(上)(中)(下), 『経済史研究』 nos. 45–47 (1933). Zotero `KJY6DA6G`, one PDF per part.
  - 柴謙太郎「日欧文投銀証文の考察」(上)(下), 『経済史研究』 17 (1937). Zotero `JTL24KPI`.
- **Pagination.** Pages below are the issue pages, as printed beside the volume page.

| Part      | Issue pages        | Volume pages |
|-----------|--------------------|--------------|
| 1933 (上) | 1–18               | 617–634      |
| 1933 (中) | 14–37              | 14–37        |
| 1933 (下) | 1–22; errata p. 23 | 123–145      |
| 1937 (上) | 1–34               | 1–34         |
| 1937 (下) | 1–26               | 227–252      |
- **How it was read.**
  - **The text layer.** The scans had none. Tesseract 4.1.1, `jpn_vert` (tessdata_best), was run on 400 dpi renderings, each two-page spread split at the gutter, and the layer was swapped into the Zotero PDFs on 2026-12-21. The layer was **not measured** on ten pages under CONTRIBUTING §3. Its kanji error rate on this type is high: on 中 p. 21 it reads 四割 where the image has 四割半. It locates text; it supplies no numeral, name or quotation.
  - **Checked on the page image** (each passage below marked *image*):
    - 1933 (中) pp. 21, 25;
    - 1933 (下) pp. 11–12, 21;
    - 1937 (上) p. 25;
    - 1937 (下) pp. 6, 24, 26.
  - Everything else is a reading of the layer and is marked *layer*.
- **Shiba's witnesses** (CONTRIBUTING §3, evidence classes of 2026-11-18).
  - **The Shimai texts are Kawashima's.** 「島井文書は悉く川島氏のに従ふ」 (1933 中 p. 25 n. 1, *image*), with one character corrected in 『商業と経済』. They are second-hand prints of the deeds, and the Fukuoka images govern where both exist.
  - **The Suetsugu texts** are from the Historiographical Institute's 影写本.
  - **The Portuguese bonds** are from the Institute's photographs, the plates in Takekoshi's 『日本経済史』 4 and Boxer 1933. Oka 2021, 99 says his translations contain mistakes.
  - **Matsutake 1989a/b drew on Shiba throughout.** So Shiba and Matsutake agreeing is not two witnesses.

## Concordance with `INSTANCES-kaijogin-2026-12-08.csv`

| Shiba                   | Document                                                                                                                                | Instance                                                                         | What Shiba adds or reads differently                                                                                                                                                                                                                                                                                   |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1933 上 p. 13; 中 p. 16 | Shimai, 元和3年2月11日 (1617): 豊後屋庄次郎 to 島井徳左衛門, 肥後四官's ship to 交趾, 5割, 「海上之儀は我等不存候」                     | **none**                                                                         | Not in the census. Printed whole (from Kawashima). Amount (1 貫100 目 → 1 貫650 目) *layer*.                                                                                                                                                                                                                           |
| 1933 中 pp. 17–18       | Shimai, 元和7年 (1621), Jan Joosten's ship                                                                                              | MT-10                                                                            | Shiba reads the endorsement as default: not even the principal repaid. Cocks's diary on the rumoured wreck. *layer*.                                                                                                                                                                                                   |
| 1933 中 pp. 19–22       | Shimai, 元和9年 (1623), 勝野 to 島井, on 荒木惣右衛門's ship                                                                            | MT-11a; FK-2003B00122a                                                           | Rate 四割半 (*image*, as the census). **Reads 「我等銀子同前に高尾市左衛門に借し申候」 as Katsuno's silver joined with Shimai's and lent together to Takao: Katsuno an unpaid conduit, «海損も島井勝野の共同負擔»** (p. 21, *image*). The census reads one loan, Shimai to Katsuno, passed through «as collected». P2. |
| 1933 中 p. 22           | Shimai, 寛永2年 (1625), 小濱民部's ship                                                                                                 | FK-2003B00124                                                                    | Agrees in substance. *layer*.                                                                                                                                                                                                                                                                                          |
| 1933 中 p. 22           | Shimai, 寛永5年 (1628): 牧甚兵衛's note asking three months' grace on 700 目 of interest on a 2 貫目 *海上銀* on 茶屋四郎次郎's ship    | **none**                                                                         | Not in the census. A borrower who could not pay the interest after the ship's return. *layer*.                                                                                                                                                                                                                         |
| 1933 中 pp. 22–23       | the word 海上銀                                                                                                                         | —                                                                                | The deeds' own term; 投銀 is the lender's, and Chinese borrowers write 借銀. Shiba keeps 投銀 to avoid confusing 海上 (the venture) with 海上 (the peril) in 「海上不存」. *layer*.                                                                                                                                    |
| 1933 中 p. 23           | Shimai, 寛永8年 (1631) and 寛永9年 (1632)                                                                                               | FK-2003B00131; FK-2003B00132                                                     | Agree in substance. *layer*.                                                                                                                                                                                                                                                                                           |
| 1933 中 pp. 23–24       | Shimai, 寛永10年 (1633), 高木 to 島井 ×2                                                                                                | MT-24/FK-2003B00138; MT-25/FK-2003B00137                                         | Reads 「我等銀子同前に」 here as in 1623; reads 田中吉右衛門 (a 唐人宿) as on-lending at a higher rate. *layer*.                                                                                                                                                                                                       |
| 1933 中 pp. 25–26       | Suetsugu, 慶長19年 (1614)                                                                                                               | MT-2                                                                             | Dates it 2月15日 (*image*); Matsutake follows Iwao's 12月. Body has 「船之儀十五官之舟之海上也」 (*image*).                                                                                                                                                                                                            |
| 1933 中 pp. 26–27       | Suetsugu, 元和3年 (1617)                                                                                                                | MT-4                                                                             | Identifies るいす as 西宗真. *layer*.                                                                                                                                                                                                                                                                                  |
| 1933 中 pp. 28–29       | Suetsugu, 元和5年 (1619)                                                                                                                | MT-7                                                                             | **Prints the wrapper**: of 6 貫目, 2 貫目 勝野次郎左衛門's and 1 貫500 目 利右衛門's, the rest Nakano's: three lenders, joint sea loss. The census instance records no wrapper. *layer*; P5.                                                                                                                           |
| 1933 中 pp. 29–36       | Suetsugu, 1620–1641                                                                                                                     | MT-8, MT-9, MT-16, MT-33, MT-37 (probable)                                       | Chinese deeds. Shiba's 1641 lender is 吉徳彦三郎 and its wrapper may not belong to it (p. 35). *layer*.                                                                                                                                                                                                                |
| 1933 下 pp. 1–2         | 『博多三傑伝』: 寛永4年正月2日 (printed 寛文), 中間町興兵衛 (surety 又左衛門) to 島井権平, 小濱民部's 御朱印船 to Siam, 5割, かこい 1割 | **none**                                                                         | Not in the census. The only Japanese deed with security: 「興兵衛女房家屋敷御取可被成」. Shiba reads it as the borrower going himself as 客商, the house standing in his absence. *layer*.                                                                                                                             |
| 1933 下 pp. 2–3         | 『石城志』 11, Chinese deed, 元和4年 (1618)                                                                                             | MT-6                                                                             | —                                                                                                                                                                                                                                                                                                                      |
| 1933 下 pp. 3–5         | 『全堺詳志』, Chinese deeds, 寛永16年 and 17年                                                                                          | MT-35, MT-36                                                                     | Reads 「風水不虞，皆天之命」 as the Chinese way of saying 「海上不存」. *layer*.                                                                                                                                                                                                                                       |
| 1933 下 pp. 5–6         | 『草廬雑談』 (青木昆陽): Chinese deed, 寛永4年10月14日 (1627), 京の三宅宗知 to a Nanjing ship-master, 2 貫目 at 8割                     | **none**                                                                         | Not in the census. A Kyoto lender, direct to the ship-master, at the top rate. *layer*.                                                                                                                                                                                                                                |
| 1933 下 pp. 6–9         | Letter to 角屋七郎次郎 (undated; Shiba: c. 寛文6, 1666)                                                                                 | **none** (not a deed)                                                            | Recalls a stake given 「なげかね」 to 角屋七郎兵衛 in 1631, when he sailed for Cochinchina as 客商 on 茶屋's ship. Earliest documentary なげかね Shiba knew. *layer*.                                                                                                                                                  |
| 1933 下 p. 9 (附記)     | 金田平一郎's deed, 寛永15年9月 (1638)                                                                                                   | MT-34                                                                            | —                                                                                                                                                                                                                                                                                                                      |
| 1933 下 pp. 15–17       | Shiba's table of 24 instruments, 1614–1666                                                                                              | —                                                                                | Lender, borrower, amount, rate, ship, destination, source; pooled lenders marked.                                                                                                                                                                                                                                      |
| 1937 上 pp. 8–34        | the Suetsugu Portuguese bonds, 1627–1638; the Shimai Carvalho deed, 1633                                                                | MT-18/OKA01-1, MT-22a/b, MT-23, MT-28, MT-30, MT-31, MT-32, MT-26/FK-2003B00139a | MT-32's wrapper is identical in Shiba (p. 25, *image*): 150 貫目, 2割半, かこい 1割; 高嶋 50, 末次 20, 高木 13, 大賀 13, 中野彦兵衛 34, 中野平吉 20. Carvalho's debt 7 貫目 (700 taels). *layer* apart from MT-32.                                                                                                     |
| 1937 下 pp. 8–13        | Barbosa Pereira's letter of 1631 to 島井権平                                                                                            | MT-21                                                                            | The 2 貫500 目 recovered was put out again: two new loans through the feitor Afonso de Morais at 4割 and 5割, and the rest in silk. *layer*; P5.                                                                                                                                                                       |
| 1937 下 pp. 14–18       | Okamoto 1935's four documents                                                                                                           | MT-1/OKA01-6, MT-5, MT-13/OKA01-7, MT-17/OKA01-2                                 | —                                                                                                                                                                                                                                                                                                                      |

## What the reading bears on (not coded)

1. **Pooled lenders, beyond MT-32.** The 1619 wrapper (three lenders), the 1626 wrapper, and Shiba's joint-funding reading of 「我等銀子同前」 (1623, 1633). These bear on `PY0`, whose note already reports MT-32, and on the open `MC1` query of 2026-08-16.
2. **The rate follows the borrower** (1933 下 pp. 18–21; 1937 下 pp. 1–3, 21–22; *layer* except p. 21).
   - Chinese ship-masters pay up to 8–10割.
   - A travelling merchant pays between.
   - An intermediary borrows lower and lends higher.
   - The Macao bonds run 2割半–3割, where Shiba places *respondentia*.
   - The deeds run 3割半 to 10割, against ordinary loans of 3割 a year or less (p. 21, *image*).
   - This bears on `PR1`: the premium is graded by the borrower's risk, which is what a price of the peril would show.
3. ***Kakoi* as a charge for capital held idle.** «資金固定に対する補償», not a delay penalty (1933 下 p. 21, *image*; 中 p. 20, against Kawashima's departure-delay reading).
4. **Survival of the deeds** (1933 下 p. 21, *image*).
   - Shiba's claim: settled bonds were often destroyed, and debts left unsettled remain; so few, and so many of them unsettled, the surviving deeds tell one side of the record.
   - His own qualification: not every surviving bond was unsettled; survival is partly chance; partners may have settled on deeds that did not survive; and no account book survives.
   - Logbook 5, 2026-12-21.
5. **Shiba's classification and the census.** He calls the form «共同企業の一形態», like the commenda (1933 下 pp. 11–12, *image*).
   - **His own concession runs against it.** The return is reckoned not as a share of the profit but as so many per cent of the capital (1937 下 p. 8, *layer*).
   - **The census does the same.** `kaijogin` is coded in the sea-loan family, `PR1` 1, on that ground.
   - Oka 2021, 141 n. 102 reports Yamawaki's reply.
6. **Macao.** Debts to Japanese creditors of 12,500 貫目 (1629, Dutch), 700 貫目 (1636) and 970 貫目 (1638, Carvalho for the city), and c. 7,000 貫目 (c. 1640, Manila). The surviving bonds are about a sixth of 1636–38. After 1639 the claims were void, and, Shiba writes, only then did 投銀 become 投げ銀 (1937 下 p. 6, *image*).
7. **Shimai Sōshitsu's testament of 1610, art. 4**, which Shiba prints from 『大日本史料』 12編22巻 459頁 (1937 下 pp. 24, 26 n. 1, *image*).
   - No ship of one's own (「第一船をしたてゝ唐南蠻にやり候事、中々生中のきらひ事たるべく候」).
   - Small stakes alongside 宗怡 (「五百め一貫めづゝも、宗怡などの中に候て遣候事は、宗怡次第候」).
   - **Split across ventures:** 「それも二〆めならば二所三所にも遣し候へ、一所にては無用候」.
   - Shiba reads it as about *nagegane*, practised long before 1610, and against Kawashima's Portuguese origin. The testament does not name 投銀.
   - It is normative: never coded as practice (CONTRIBUTING §3).

## Proposals (MS to rule)

- **P1. No instances from this reading.** The four documents only Shiba prints go to the replication or a `kaijogin` addendum as candidates:
  - Shimai 1617 and the Shimai note of 1628, both from Kawashima's print;
  - the 『博多三傑伝』 deed of 1627;
  - the 『草廬雑談』 deed of 1627.

  The two Shimai ones should first be looked for among the three Japanese Shimai bonds Oka counts but the museum has not put online. *Recommended.*
- **P2. MT-11a, MT-24, MT-25: keep the assignment.**
  - **The cells are unaffected.** On either reading the lender bears the sea, so `RB1` and `RB4` stand.
  - **Where the readings differ.** Shiba's joint-funding reading of 「我等銀子同前」 makes the 1623 and 1633 acknowledgements pooled loans, not pass-throughs. That bears on the `PY0` note and on `MC1`.
  - **Next.** Record it as the alternative in the `kaijogin` notes at the next review, and settle it on MS's reading of FK-2003B00122 at high resolution.

  *Recommended: keep; record the alternative.*
- **P3. Survival of the deeds.** Enter it as a source-quality caution in logbook 5 (done, 2026-12-21) and in the vault. Code nothing on outcomes from the Shimai and Suetsugu bonds without it. *Recommended.*
- **P4. Register Shiba 1933 and Shiba 1937 in `references/works.csv` only when a cell cites them** (as P4 of 2026-12-12).
  - **First, the citation key.** `check_citations.py` reads the native citation-key field before Extra. That field holds a Chinese-reading key (`ChaiTogin…1933`, `ChaiNichiobun…1937`), while Extra pins `shiba1933nagegane` and `shiba1937nagegane`.
  - **The fix.** Set the native field to the pinned keys in Zotero.

  *Recommended.*
- **P5. Before any of this carries a cell, check on Shiba's images:**
  - the MT-7 wrapper split;
  - the amounts and rates of the four documents in P1;
  - the two reinvestment rates in the Barbosa letter;
  - the 1937 下 p. 8 concession.

  *Recommended.*
- **P6. Shiba's commenda classification: no value change.** Cite Shiba 1933 下 pp. 11–12 and 1937 下 p. 8 beside Yamawaki in the `kaijogin` notes at the next review, as the historiography the `PR1` coding answers. *Recommended.*
