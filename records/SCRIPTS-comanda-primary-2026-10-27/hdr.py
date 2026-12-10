import re,glob,json
M=r'(enero|febrero|marzo|abril|mayo|junio|julio|agosto|se[pt]?tiembre|octubre|noviembre|diciembre)'
R=re.compile(r'^(?P<left>.*?)\s{3,}(?P<d>\d{1,2})\s+(?P<m>'+M+r')\s+(?P<y>\d{4})\s*$',re.I)
NUM=re.compile(r'^\s{0,6}(\d{1,4})\b')
def clean_left(left):
    toks=[t for t in re.split(r'\s+',left.strip()) if t]
    num=None
    if toks and re.fullmatch(r'\d{1,4}[.\-]?',toks[0]): num=toks[0].rstrip('.-'); toks=toks[1:]
    junk=all(len(re.sub(r'[^A-Za-z]','',t))<=2 for t in toks)
    return num,junk
C=[]
files=sorted(glob.glob('p[0-9][0-9][0-9].txt'))
for f in files:
    L=open(f).read().split('\n'); pg=int(f[1:4])+1
    for k,ln in enumerate(L):
        m=R.match(ln)
        if not m: continue
        num,junk=clean_left(m.group('left'))
        if not junk:
            # merged line: look back up to 2 lines for a number-only line
            for j in (1,2):
                if k-j>=0 and re.fullmatch(r'\s{0,6}\d{1,4}\s*',L[k-j]): num=L[k-j].strip(); junk=True; break
        if not junk:
            # number on next line?
            if k+1<len(L) and re.fullmatch(r'\s{0,6}\d{1,4}\s*',L[k+1]): num=L[k+1].strip(); junk=True
        if junk: C.append(dict(page=pg,file=f,line=k,num=num,date=f"{m.group('d')} {m.group('m').lower()} {m.group('y')}"))
    # number-only lines with the date on the following line handled above by DATE line detection
json.dump(C,open('hdr.json','w'),ensure_ascii=False)
print(len(C))
seq=[c['num'] for c in C]
# report positions where ocr num != position index
for i,c in enumerate(C,1):
    if c['num']!=str(i): print(i,c['num'],c['page'],c['date'])
