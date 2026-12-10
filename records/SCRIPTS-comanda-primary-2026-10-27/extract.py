"""Split Madurell Marimon & Garcia Sanz 1973 (labelled OCR PDF, pdftotext -layout per page)
into documents; separate the editors' heading, regest and archival/apparatus block from
the act's text. Operator script, comanda-primary 2026-10-27."""
import re, glob, csv, json, sys
M='enero|febrero|marzo|abril|mayo|junio|julio|agosto|se[pt]?tiembre|octubre|noviembre|diciembre'
HDR=re.compile(r'^\s{0,6}(\d{1,3})\s*[|.:]?\s{2,}.*?(\d{1,2})\s+('+M+r')\s+(1[2-5]\d\d)\s*$', re.I)
NUMONLY=re.compile(r'^\s{0,6}(\d{1,3})\s*$')
DATEONLY=re.compile(r'^\s{20,}(\d{1,2})\s+('+M+r')\s+(1[2-5]\d\d)\s*$', re.I)
ARCH=re.compile(r'^\s*(ACB|AHPB|ACA|AHCB|AHMB|AMB|ADB|AHN|ARV|ACV|AEV|ADG|AHPG|AHCG|BC|BUB|APB|ACM|AHPT|AMSP)\b[.\s]')
FOOT=re.compile(r'^\s{15,}\d{2,3}\s*$')
def upper_ratio(s):
    L=[c for c in s if c.isalpha()]; 
    return sum(c.isupper() for c in L)/len(L) if L else 0
lines=[]
for f in sorted(glob.glob('p[0-9][0-9][0-9].txt')):
    pdf=int(f[1:4]); printed=pdf+1
    for ln in open(f,encoding='utf-8',errors='replace').read().split('\n'):
        ln=ln.replace('\f','')
        if not ln.strip() or FOOT.match(ln): continue
        lines.append((printed,ln.rstrip()))
docs=[]; cur=None; i=0; expect=1
while i<len(lines):
    pg,ln=lines[i]
    m=HDR.match(ln); num=None
    if m: num=int(m.group(1)); date=f"{m.group(2)} {m.group(3)} {m.group(4)}"
    else:
        m2=NUMONLY.match(ln)
        if m2 and i+1<len(lines) and DATEONLY.match(lines[i+1][1]):
            num=int(m2.group(1)); d=DATEONLY.match(lines[i+1][1]); date=f"{d.group(1)} {d.group(2)} {d.group(3)}"; i+=1
    # accept header only if number is the expected next (tolerate OCR misread of the number)
    if num is not None and (num==expect or (abs(num-expect)<=1 and num>=expect)) :
        cur={'doc':expect,'num_ocr':num,'page':pg,'hdr_date':date,'regest':[],'text':[],'apparatus':[]}
        docs.append(cur); expect+=1; state='regest'; i+=1; continue
    if num is not None and num!=expect and cur is not None:
        cur.setdefault('hdr_rejects',[]).append(f'{num}@p{pg}')
    if cur is None: i+=1; continue
    if state=='regest':
        if upper_ratio(ln)>0.6 or (cur['regest'] and not cur['text'] and upper_ratio(ln)>0.45 and len(cur['regest'])<6 and not re.search(r'[a-z]{4,}\s+[a-z]{4,}\s+[a-z]{4,}',ln)):
            cur['regest'].append(ln.strip()); i+=1; continue
        state='text'
    if state=='text':
        if ARCH.match(ln): state='app'
        else: cur['text'].append(ln); i+=1; continue
    if state=='app': cur['apparatus'].append(ln.strip())
    i+=1
json.dump(docs,open('docs.json','w'),ensure_ascii=False,indent=0)
print('docs',len(docs),'last',docs[-1]['doc'],'num mismatches',sum(d['doc']!=d['num_ocr'] for d in docs))
print('no apparatus:',[d['doc'] for d in docs if not d['apparatus']])
print('empty regest:',[d['doc'] for d in docs if not d['regest']])
print('long regest (>5 lines):',[(d['doc'],len(d['regest'])) for d in docs if len(d['regest'])>5])
print('rejected headers:',[(d['doc'],d['hdr_rejects']) for d in docs if d.get('hdr_rejects')][:20])
