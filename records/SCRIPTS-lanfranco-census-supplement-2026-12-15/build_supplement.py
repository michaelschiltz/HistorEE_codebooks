"""Build the act texts and page list of the lanfranco-census supplement bundle (2026-12-15).

build_texts.py of 2026-12-14, unchanged in what it writes for an act, run on the repaired cut
(acts3-fixed.json) for the acts of supplement.json only. Spans are computed as frame.json's were:
from the act's PDF page to the PDF page of the next located act of the same tomo (reproduces all 354
spans of frame.json).

    python3 build_supplement.py ACTS3_FIXED SUPPLEMENT_JSON T1_TXT T2_TXT BUNDLE_SOURCES_DIR
t1.txt and t2.txt are `pdftotext -raw` (poppler 22.02.0) of the two PDFs (Zotero 7QVXYALL, attachments
UV8CCHVA and WSKV3S4C); re-made on 2026-12-15, they give fill.py's 2026-12-14 regests for all 1,764 acts."""
import json, re, os, sys
acts = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
for v in acts.values(): v['tomo'] = int(v['tomo']); v['pdf_page'] = int(v['pdf_page'])
sup = json.load(open(sys.argv[2]))['supplement']
pages = {1: open(sys.argv[3]).read().split('\f'), 2: open(sys.argv[4]).read().split('\f')}
B = sys.argv[5]
OFF = {1: -14, 2: 2}
noise = re.compile(r'biblioteca digitale|^\s*LANFRANCO\s*\d*\s*$|^\s*\d*\s*H\.\s*C\.\s*KRUEGER|^\s*\d+\s*$')
def clean(t): return '\n'.join(l for l in t.split('\n') if not noise.search(l))
def seg(tomo, p0, p1, start, end):
    txt = '\f'.join(pages[tomo][p0-1:p1])
    a = txt.find(start[:25]); a = 0 if a < 0 else a
    b = txt.find(end[:25], a+10) if end else -1
    return clean(txt[a:b if b > 0 else len(txt)].replace('\f', '\n'))
def nxt(n):
    k = n+1
    while k not in acts and k < n+8: k += 1
    return acts.get(k)
out = []
for n in sup:
    a = acts[n]; t = a['tomo']; p0 = a['pdf_page']; nx = nxt(n)
    p1 = nx['pdf_page'] if nx and nx['tomo'] == t else p0
    end = nx['reg'] if nx and nx['tomo'] == t else None
    body = seg(t, p0, p1, a['reg'], end)
    pv = acts.get(n-1); prev = ''
    if pv and pv['tomo'] == t: prev = seg(t, pv['pdf_page'], p0, pv['reg'], a['reg'])
    pp = [p+OFF[t] for p in range(p0, p1+1)]
    d = f'{B}/LF-{n:04d}'; os.makedirs(d, exist_ok=True)
    hdr = (f"Lanfranco (1202–1226), ed. H. C. Krueger & R. L. Reynolds, Notai liguri del sec. XII e del XIII VI, Genova 1951–1953, tomo {'I' if t==1 else 'II'}.\n"
           f"ACT {n}. Printed page(s): {', '.join(map(str,pp))}. Page images: " + ', '.join(f'../pages/T{t}-p{p:03d}.png' for p in pp) + "\n"
           "Code ONLY act %d. The text below is the edition's OCR text layer (letter-spaced words and garbled numerals are common; read the image where it matters). The Italian regest at the head is the editors', not evidence.\n\n=== ACT %d (text layer) ===\n" % (n, n))
    tail = ("\n\n=== For reference only: the act that precedes it (act %d), in case act %d continues it ('Item', 'similiter', 'eodem modo') ===\n" % (n-1, n) + prev) if prev else ''
    open(f'{d}/act.txt', 'w').write(hdr+body+tail)
    out.append((n, t, pp))
json.dump(out, open(os.path.join(os.path.dirname(sys.argv[2]), 'supplement_items.json'), 'w'))
pg = sorted({(t, p) for _, t, pp in out for p in pp})
json.dump(pg, open(os.path.join(os.path.dirname(sys.argv[2]), 'supplement_pages.json'), 'w'))
print('items', len(out), 'pages', len(pg))
