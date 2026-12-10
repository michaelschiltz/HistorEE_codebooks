import json,re,glob,csv
A={int(k):v for k,v in json.load(open('aligned.json')).items()}
def findline(fname,pat):
    L=open(fname).read().split('\n')
    for k,ln in enumerate(L):
        if re.search(pat,ln): return k
    raise SystemExit('no '+pat)
A[20]=dict(page=165,line=findline('p164.txt',r'^\s{3}20\s+BANYERES'),num='20',date='28 junio 1266')
A[151]=dict(page=277,line=findline('p276.txt',r'^151\s'),num='151',date='10 septiembre 1398')
A[223]=dict(page=346,line=findline('p345.txt',r'^2283 \.'),num='2283',date='28 junio 1487')
A[255]=dict(page=378,line=findline('p377.txt',r'^255\s'),num='255',date='Sin fecha [mediados del siglo xiv]')
assert sorted(A)==list(range(1,256))
# flat line stream with (page,line)
stream=[]
for f in sorted(glob.glob('p[0-9][0-9][0-9].txt')):
    pg=int(f[1:4])+1
    for k,ln in enumerate(open(f).read().replace('\f','').split('\n')): stream.append((pg,k,ln.rstrip()))
pos={(p,k):i for i,(p,k,_) in enumerate(stream)}
starts=[pos[(A[d]['page'],A[d]['line'])] for d in range(1,256)]
assert starts==sorted(starts)
ARCH=re.compile(r'^\s*[\'"“:.\-•,]*\s*(ACB|AHPB|ACA|AHCB|AHC|ACH|AHMB|AMB|ADB|AHN|BC|APB|ACV|AHCG|ADG|ARM|ACM)\b|^\s*\((Biblioteca|Archivo)')
RESUME=re.compile(r'^\s{20,}(\d{1,2}\s+\w+\s+\d{4}|Sin fecha)|^\s*\[\d\]|^\s*(Die|Simile|Noverint|Sit |In Dei|Item|Eodem)\b')
FOOT=re.compile(r'^\s{15,}\d{2,3}\s*[.,]?\s*$')
def ur(s):
    L=[c for c in s if c.isalpha()]; return sum(c.isupper() for c in L)/len(L) if L else 0
docs=[]
for d in range(1,256):
    a=starts[d-1]+1; b=starts[d] if d<255 else len(stream)
    body=[(p,k,ln) for p,k,ln in stream[a:b] if ln.strip() and not FOOT.match(ln)]
    # header date line may follow the number line
    while body and re.fullmatch(r'\s{20,}.*\d{4}\s*[.]?',body[0][2]) and ur(body[0][2])<0.5: body=body[1:]
    while body and len(re.sub(r'[^A-Za-zÀ-ÿ]','',body[0][2]))<6: body=body[1:]
    reg=[];i=0
    while i<len(body) and i<12:
        ln=body[i][2]; na=len(re.sub(r'[^A-Za-zÀ-ÿ]','',ln))
        if na<6: i+=1; continue
        if ur(ln)>=0.5: reg.append(ln.strip()); i+=1; continue
        break
    text=[];app=[];state='t'
    for p,k,ln in body[i:]:
        if state=='t' and ARCH.match(ln): state='a'; app.append((p,ln)); continue
        if state=='a' and RESUME.match(ln):
            state='t'
            if re.match(r'^\s{20,}',ln): text.append((p,'--- next act in the same entry; editors\' date: '+ln.strip()+' ---')); continue
        (text if state=='t' else app).append((p,ln))
    docs.append(dict(doc=d,page=A[d]['page'],hdr_date=A[d]['date'],regest=' '.join(reg),
        text_pages=sorted({p for p,_ in text}),text='\n'.join(l for _,l in text),apparatus=' '.join(l.strip() for _,l in app)))
json.dump(docs,open('docs.json','w'),ensure_ascii=False,indent=0)
print('docs',len(docs))
print('no apparatus:',[x['doc'] for x in docs if not x['apparatus']])
print('empty regest:',[x['doc'] for x in docs if not x['regest']])
print('short text (<300 chars):',[(x['doc'],len(x['text'])) for x in docs if len(x['text'])<300])
import statistics
print('text chars median',statistics.median(len(x['text']) for x in docs),'max',max((len(x['text']),x['doc']) for x in docs))
print('apparatus long (>400):',[(x['doc'],len(x['apparatus'])) for x in docs if len(x['apparatus'])>400])
# post-fix: upper-case regest lines surviving within the first 5 text lines
for d in docs:
    L=d['text'].split('\n'); cut=None
    for j,ln in enumerate(L[:5]):
        if ur(ln)>=0.6 and len(re.sub(r'[^A-Za-zÀ-ÿ]','',ln))>=15: cut=j
    if cut is not None:
        d['regest']=(d['regest']+' '+' '.join(x.strip() for x in L[:cut+1])).strip(); d['text']='\n'.join(L[cut+1:])
json.dump(docs,open('docs.json','w'),ensure_ascii=False,indent=0)
print('post-fix done')
