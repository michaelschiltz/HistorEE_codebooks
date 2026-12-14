# Build the own-goods blind bundle (operator: HistorEE session 2026-12-13).
# Frame and sample per the rulings of 2026-12-13; neutral ids; act texts and page images.
import csv, json, os, random, re, shutil, subprocess, collections, html
H = os.path.expanduser("~"); R = f"{H}/mnt/HistorEE_codebooks/records"; Z = f"{H}/mnt/ZoteroFiles"
W = f"{H}/mnt/_work-comanda-primary-2026-10-27"; OUT = f"{H}/ogb/bundle"; SEED = 20261213
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8")))
g = rd(f"{R}/INSTANCES-commenda-primary-2026-09-28.csv"); v = rd(f"{R}/INSTANCES-venetian-pass-2026-11-05-ii.csv")
m = rd(f"{R}/instances-2026-11-03.csv"); s = rd(f"{R}/INSTANCES-compania-sevilla-2026-11-19.csv")
gi = rd(f"{R}/INSTANCES-geniza-partnership-2026-12-03.csv"); gc = rd(f"{R}/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv")
G = {r["instance_id"]: r for r in g}; V = {r["instance_id"]: r for r in v}; Mm = {r["instance_id"]: r for r in m}
S = {r["instance_id"]: r for r in s}; GI = {"PGPID-" + r["pgpid"]: r for r in gi}

# ---- frame (ruling 2) and comparison sample (ruling 3) ----
gL = [r["instance_id"] for r in g if r["loss_rule"] in ("working party answers for capital", "P")]
mL = ["CMD-003-1", "CMD-201-1", "CMD-220-1", "CMD-247-1"]; sL = ["CS-06", "CS-08"]
cf2 = {r["instance_id"] for r in gc if r["char_id"] == "CF2" and r["state"] == "P"}
zL = sorted(cf2)
pools = {
  "genoa":   sorted(i for i in G if i.endswith("-C") and i not in gL),
  "venice":  sorted(i for i, r in V.items() if r["loss_rule"].startswith("loss to the stated peril on the investor")),
  "madurell":sorted(i for i, r in Mm.items() if r["loss_rule"].startswith("investor") and r["form_assigned"] == "comanda"),
  "seville": ["CS-01", "CS-04", "CS-07", "CS-09", "CS-10"],
  "geniza":  sorted(k for k, r in GI.items() if r["assigned"] == "y" and k not in cf2 and r["labour_only"] not in ("none", ".NR", "")),
}
quota = {"genoa": 20, "venice": 15, "madurell": 15, "seville": 5, "geniza": 5}
rng = random.Random(SEED)
N = []
for c in ("genoa", "venice", "madurell", "seville", "geniza"):
    N += [(c, i) for i in rng.sample(pools[c], min(quota[c], len(pools[c])))]
L = [("genoa", i) for i in gL] + [("madurell", i) for i in mL] + [("seville", i) for i in sL] + [("geniza", i) for i in zL]
acts = [(c, i, "L") for c, i in L] + [(c, i, "N") for c, i in N]
random.Random(SEED + 1).shuffle(acts)
key = [(f"OG-{k+1:02d}", c, i, grp) for k, (c, i, grp) in enumerate(acts)]

# ---- page lookup by running head ----
def head_num(pdf, p):
    t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", pdf, "-"], capture_output=True, text=True).stdout
    lines = [l for l in t.splitlines() if l.strip()]
    for l in lines[:2] + lines[-2:]:
        for n in re.findall(r"(?<![\d])(\d{1,3})(?![\d])", l):
            yield int(n)
ESTIMATED = []
# pages located by hand where the running head is misread (operator, 2026-12-14):
OVERRIDE = {("Hall et al. - 1938 - Guglielmo Cassinese (1190–1192).pdf", 424): 451,   # head OCR '421'; act 1078 found on it
            ("Morozzo della Rocca and Lombardo - 1940 - Documenti del commercio veneziano nei secoli XI–XIII.pdf", 250): 257}  # head OCR '230'
def find_pdf_page(pdf, printed, offset, window=8):
    if (os.path.basename(pdf), printed) in OVERRIDE:
        return OVERRIDE[(os.path.basename(pdf), printed)]
    for d in sorted(range(-max(window, 14), max(window, 14) + 1), key=abs):
        p = printed + offset + d
        if p >= 1 and printed in set(head_num(pdf, p)):
            return p
    ESTIMATED.append((os.path.basename(pdf), printed, printed + offset))
    return printed + offset   # running head unreadable: page estimated from the offset
def span(x):
    a = [int(t) for t in re.findall(r"\d+", x)]
    return (a[0], (a[1] - a[0] + 1) if len(a) > 1 else 1)
def text_pages(pdf, p0, n=2):
    return subprocess.run(["pdftotext", "-f", str(p0), "-l", str(p0 + n - 1), "-layout", pdf, "-"], capture_output=True, text=True).stdout
def image(pdf, p, dest):
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "110", "-gray", "-png", "-singlefile", pdf, dest], check=True)

PDF = {"Giovanni Scriba I": (f"{Z}/Chiaudano and Moresco - 1935 - Il cartolare di Giovanni Scriba 3.pdf", 65),
       "Guglielmo Cassinese I": (f"{Z}/Hall et al. - 1938 - Guglielmo Cassinese (1190–1192).pdf", 23)}
BL = {"I": (f"{Z}/Blancard - 1884 - Documents inédits sur le commerce de Marseille au Moyen Âge 1.pdf", 69),
      "II": (f"{Z}/Blancard - 1884 - Documents inédits sur le commerce de Marseille au Moyen Âge 2.pdf", 9)}
VE = {"I": (f"{Z}/Morozzo della Rocca and Lombardo - 1940 - Documenti del commercio veneziano nei secoli XI–XIII 1.pdf", 33),
      "II": (f"{Z}/Morozzo della Rocca and Lombardo - 1940 - Documenti del commercio veneziano nei secoli XI–XIII.pdf", 7)}
MAD = f"{Z}/Madurell Marimón and García Sanz - 1973 - Comandas comerciales barcelonesas de la Baja Edad Media.pdf"
MG = f"{Z}/Martínez Gijón - 1970 - La práctica del comercio por intermediario en el tráfico con las Indias durante el siglo XVI 1.pdf"
AMA_TXT = open(f"{R}/BUNDLE-commenda-primary-2026-09-28/sources/amalric1248_blancard_notulae_latin.txt", encoding="utf-8").read()
VEN_TXT = open(f"{R}/BUNDLE-venetian-pass-2026-10-25/sources/morozzo-lombardo-1940_acts-1-865_latin.txt", encoding="utf-8").read()
DOCS = {d["doc"]: d for d in json.load(open(f"{W}/docs.json", encoding="utf-8"))}
def block(txt, pat_start, pat_any):
    mt = re.search(pat_start, txt, re.M)
    if not mt: return None
    nxt = re.compile(pat_any, re.M).search(txt, mt.end())
    return txt[mt.start(): nxt.start() if nxt else len(txt)]

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(f"{OUT}/sources"); log = []
for og, c, iid, grp in key:
    d = f"{OUT}/sources/{og}"; os.makedirs(d)
    hdr, body, pages = "", "", []
    if c == "genoa" and iid.startswith(("SCR", "CAS")):
        r = G[iid]; pdf, off = PDF[r["corpus"]]; pp, k = span(r["page_printed"]); k = max(k, 1) + 1; p = find_pdf_page(pdf, pp, off, 10)
        hdr = f"{r['corpus']} (edition: {os.path.basename(pdf)}), act no. {r['act_no']}, beginning on printed page {pp}. The text below is the text layer of printed pages {pp}-{pp+k-1}; the act is the one numbered {r['act_no']}."
        if p: body = text_pages(pdf, p, k); pages = [(pdf, p + j, pp + j) for j in range(k)]
    elif c == "genoa":   # Amalric
        r = G[iid]; n = int(r["act_no"]); b = block(AMA_TXT, rf"^==== NOTULA {n}\s", r"^==== NOTULA \d+")
        mt = re.search(r"Blancard t\. (I+), p\. (\d+)", b or ""); hdr = f"Giraud Amalric, cartulary of 1248, notula {n}, as edited by Blancard (Latin only)."
        body = b or ""
        if mt:
            pdf, off = BL[mt.group(1)]; pp = int(mt.group(2)); p = find_pdf_page(pdf, pp, off, 10)
            if p: pages = [(pdf, p, pp), (pdf, p + 1, pp + 1)]
    elif c == "venice":
        r = V[iid]; n = int(r["act_no"]); b = block(VEN_TXT, rf"^=== act {n} \|", r"^=== act \d+ \|")
        mt = re.search(r"vol\. (I+) \| p\. (\d+)", b or ""); hdr = f"Morozzo della Rocca & Lombardo 1940, act {n} (Latin, editors' writing removed)."
        body = b or ""
        if mt:
            pdf, off = VE[mt.group(1)]; pp = int(mt.group(2)); p = find_pdf_page(pdf, pp, off, 10)
            if p: pages = [(pdf, p, pp), (pdf, p + 1, pp + 1)]
    elif c == "madurell":
        r = Mm[iid]; dn = int(r["doc_no"]); dd = DOCS[dn]; part = r["act_in_entry"]
        hdr = f"Madurell & García Sanz 1973, document {dn}" + (f" (act {part} of the entry)" if part not in ("", "1") else "") + ". Latin text of the document, the editors' regest removed."
        body = dd["text"]; pages = [(MAD, pg - 1, pg) for pg in dd["text_pages"]]
    elif c == "seville":
        r = S[iid]; pp, k = span(r["page_printed"]); p = find_pdf_page(MG, pp, -4, 6)
        hdr = f"Martínez Gijón 1970, Apéndice documental, document {r['doc_no']}, printed pages {pp}-{pp+k-1}. Text layer of those pages."
        if p: body = text_pages(MG, p, k); pages = [(MG, p + j, pp + j) for j in range(k)]
    elif c == "geniza":
        pg = iid.split("-")[1]; fs = [f for f in os.listdir(f"{Z}/Geniza PGP") if f.startswith(f"Geniza PGPID-{pg} ")]
        hdr = f"Cairo Geniza document (Princeton Geniza Project), edition and translation, with images."
        for f in fs:
            ext = "edition-and-translation.html" if f.endswith(".html") else "images.pdf"
            shutil.copy(f"{Z}/Geniza PGP/{f}", f"{d}/{ext}")
        body = "(see edition-and-translation.html and images.pdf in this folder)"
    with open(f"{d}/act.txt", "w", encoding="utf-8") as fh:
        fh.write(f"{og}\n{hdr}\n\n{body}\n")
    for pdf, p, pp in pages:
        if p and p >= 1: image(pdf, p, f"{d}/page-{pp}")
    log.append((og, c, iid, grp, len(body), len(pages), "ok" if body.strip() else "EMPTY"))

os.makedirs(f"{H}/ogb/withheld", exist_ok=True)
with open(f"{H}/ogb/withheld/KEY-own-goods-2026-12-13.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["og_id", "corpus", "instance_id", "group"]); w.writerows(key)
with open(f"{H}/ogb/build-log.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["og_id", "corpus", "instance_id", "group", "chars", "pages", "status"]); w.writerows(log)
print("acts", len(key), collections.Counter(c for _, c, _, _ in key), collections.Counter(gp for *_, gp in key))
print("estimated pages:", ESTIMATED); print("empty:", [l for l in log if l[-1] != "ok"]); print("no pages:", [l[:3] for l in log if l[5] == 0 and l[1] != "geniza"])
