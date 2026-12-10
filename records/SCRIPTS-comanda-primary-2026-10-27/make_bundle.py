import csv, json, os, re, shutil, io
CB='HistorEE_codebooks'; W='_work-comanda-primary-2026-10-27'; B='_blind-comanda-primary-2026-10-27'
if os.path.exists(B+'/proposed-of') and os.listdir(B+'/proposed-of'): raise SystemExit('proposed-of has coder output; refusing')
for d in ['doctrine','schema','vocab','scope','sources','templates','proposed-of']: os.makedirs(f'{B}/{d}',exist_ok=True)
MK='[withheld 2026-10-27: names a form under re-coding]'
MKR='[withheld 2026-10-27: names forms related to the rows under re-coding]'
LOG=[]
def rep(s,old,new,where):
    n=s.count(old); assert n==1, f'{where}: expected 1 match, got {n}: {old[:60]}'
    LOG.append(f'{where}: replaced "{old[:90]}{"…" if len(old)>90 else ""}"'); return s.replace(old,new)
# doctrine
for f in ['CLAUDE.md','CONTRIBUTING.md','EDITING-CSV.md']: shutil.copyfile(f'{CB}/{f}',f'{B}/doctrine/{f}')
s=open(f'{CB}/CHARACTER-CODING.md').read()
s=rep(s,"returned `coupled` for the *muḍāraba*, the *commenda* and the *ʿisqa* alike.",f"returned `coupled` for three forms alike {MKR}.",'doctrine/CHARACTER-CODING.md test 1')
open(f'{B}/doctrine/CHARACTER-CODING.md','w').write(s)
# schema
for ds in ['organizational_forms','loss_mitigation_forms']:
    s=open(f'{CB}/datasets/{ds}/datapackage.json').read()
    old="'ca' (Catalan) added 2026-10-11 for the Llibre del Consolat de Mar read in Catalan;"
    n=s.count(old); assert n==2, (ds,n)
    s=s.replace(old,f"'ca' (Catalan) added 2026-10-11 {MK};"); LOG.append(f'schema/{ds}.datapackage.json: source_lang description (x2, data and recodings): removed the source for which ca was added')
    json.loads(s); open(f'{B}/schema/{ds}.datapackage.json','w').write(s)
# vocab
def load(p):
    raw=open(p,newline='').read(); rows=list(csv.reader(io.StringIO(raw)))
    buf=io.StringIO(); csv.writer(buf,lineterminator='\n').writerows(rows); assert buf.getvalue()==raw, 'round-trip failed '+p
    return rows
RUL='records/RULINGS-comanda-adjudications-2026-10-11.md'
def scrub(code,col,v):
    if RUL in v:
        k=v.count(RUL); v=v.replace(RUL,MK); LOG.append(f'vocab {code}.{col}: ruling file name withheld (x{k})')
    if code=='AP1' and col=='definition':
        v=rep(v,'; Barcelona, Recognoverunt proceres c. 69)',f'; {MK})','vocab AP1.definition')
        v=rep(v,' comanda P -> .NR,',f' {MK},','vocab AP1.definition')
    if code=='VF1' and col=='definition':
        v=rep(v,'(Consolat cap. 279; the amin',f"({MK}; the amin",'vocab VF1.definition')
        v=rep(v,'First instance: comanda_alloc (Consolat cap. 279). Candidate second instances, not yet coded: qirad_alloc, isqa_alloc.',MK,'vocab VF1.definition')
        v=rep(v,'Three instances, three traditions sharing a Near Eastern and Mediterranean legal substrate: parallelism, not convergence.',MK,'vocab VF1.definition')
        v=rep(v,'commenda_alloc is a fourth instance',f'commenda_alloc is an instance {MKR}','vocab VF1.definition')
        v=rep(v,'The four commenda-family rows now agree on claimant-oath.',MKR,'vocab VF1.definition')
    if code=='RB3' and col=='definition':
        v=rep(v,"; the Catalan general obligation of goods secures the commendatary's duty to render account and restore what was not lost by an excused cause.",f"; {MK}.",'vocab RB3.definition')
    return v
LMKEEP={'MC1','MB3','RB1','RB2','RB3','RB4','PR1','PY0','VF1','VF2'}
for voc,keep in [('organizational_form_characteristic',None),('loss_mitigation_characteristic',LMKEEP)]:
    rows=load(f'{CB}/vocabularies/{voc}.csv'); h=rows[0]; ex=h.index('exemplar') if 'exemplar' in h else -1
    out=[[c for j,c in enumerate(h) if j!=ex]]
    for r in rows[1:]:
        if keep and r[0] not in keep: continue
        d=dict(zip(h,r)); out.append([scrub(r[0],c,d[c]) for c in h if c!='exemplar'])
    with open(f'{B}/vocab/{voc}.csv','w',newline='') as f: csv.writer(f,lineterminator='\n').writerows(out)
    LOG.append(f'vocab/{voc}.csv: '+('exemplar column dropped; ' if ex>=0 else 'no exemplar column; ')+f'{len(out)-1} rows kept')
# scope
T={}
for voc,ds in [('organizational_form_type','organizational_forms'),('loss_mitigation_type','loss_mitigation_forms')]:
    for r in csv.DictReader(open(f'{CB}/vocabularies/{voc}.csv')): T[(ds,r['code'])]=r
with open(f'{B}/scope/types-in-scope.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['census','code','name','tradition','period','in_scope'])
    for ds,code,ins in [('organizational_forms','comanda','yes'),('organizational_forms','comanda_ad_societatem','no (context: the census separates it from comanda on the loss rule; assign acts to it, do not code it)'),
                        ('loss_mitigation_forms','comanda_alloc','yes'),('loss_mitigation_forms','comanda_ad_societatem_alloc','no (context, as comanda_ad_societatem)')]:
        r=T[(ds,code)]; period=re.sub(r'\s*\(.*\)\s*$',f' {MK}',r['period']) if '(' in r['period'] else r['period']
        tradition=r['tradition']
        w.writerow([ds,code,r['name'],tradition,period,ins])
LOG.append('scope/types-in-scope.csv: name and tradition as in the census; the parenthetical evidence lists in period withheld; key_source, cooccurs_with and boundary columns not supplied')
# cells in scope
rows=[]; nxt={'organizational_forms':265,'loss_mitigation_forms':98}; pre={'organizational_forms':'OF-R','loss_mitigation_forms':'LM-R'}
NB={('comanda','CF2'):'no: boundary (the census separates comanda from comanda_ad_societatem on the loss rule)',
    ('comanda_alloc','RB1'):'no: boundary (loss rule)',('comanda_alloc','RB2'):'no: boundary (loss rule); code it all the same',
    ('comanda_alloc','RB4'):'no: boundary (loss rule)',('comanda_alloc','MC1'):'no: the type name states it'}
for ds,t in [('organizational_forms','comanda'),('loss_mitigation_forms','comanda_alloc')]:
    for d in csv.DictReader(open(f'{CB}/datasets/{ds}/data.csv')):
        if d['type_id']!=t: continue
        rid=f"{pre[ds]}{nxt[ds]:04d}"; nxt[ds]+=1
        rows.append([ds,d['record_id'],t,d['char_id'],rid,NB.get((t,d['char_id']),'yes')])
with open(f'{B}/cells-in-scope.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['census','record_id','type_id','char_id','recoding_id_blind','blind_test']); w.writerows(rows)
LOG.append(f'cells-in-scope.csv: {len(rows)} cells; recoding ids OF-R0265..OF-R{nxt["organizational_forms"]-1:04d}, LM-R0098..LM-R{nxt["loss_mitigation_forms"]-1:04d}')
# templates
for ds in ['organizational_forms','loss_mitigation_forms']:
    h=open(f'{CB}/datasets/{ds}/recodings.csv').readline()
    open(f'{B}/templates/recodings-header-{ds}.csv','w').write(h)
# source
shutil.copyfile(f'{W}/madurell-garcia-sanz-1973_docs-1-255_acts.txt',f'{B}/sources/madurell-garcia-sanz-1973_docs-1-255_acts.txt')
open(f'{W}/bundle-build.log','w').write('\n'.join(LOG)+'\n')
print('\n'.join(LOG))
