import json,re,csv,collections
D={d['doc']:d for d in json.load(open('docs.json'))}
Y={int(r['doc']):(int(r['year']) if r['year'] else None) for r in csv.DictReader(open('years.csv'))}
def period(y):
    if y is None: return '?'
    return '1236-1299' if y<1300 else '1300-1349' if y<1350 else '1350-1399' if y<1400 else '1400-1449' if y<1450 else '1450-1501'
def atype(r):
    R=r.upper()
    if re.search(r'ASEGURA',R): return 'insurance'
    if re.search(r'FORMULARIO|F[OÓ]RMULA',R): return 'formulary'
    if re.search(r'SENTENCIA|ARBITRA|LAUDO|PLEITO|DEMANDA|RECLAMA',R): return 'dispute/award'
    if re.search(r'CESI[OÓ]N|CEDE\b',R): return 'cession'
    if re.search(r'RENOVA|PRORROGA|PR[OÓ]RROGA',R): return 'renewal'
    if re.search(r'LIQUIDA|CUENTA|RINDE|BALANCE',R): return 'account/liquidation'
    if re.search(r'DEVUELV|RESTITUY|CARTA DE PAGO|ÁPOCA|APOCA|RECIBO|FINIQUITO|DEFINICI|ABSUELV|RECONOCE HABER RECIBIDO|COBRA',R): return 'release/return'
    if re.search(r'PROCURA|APODERA|PODER',R): return 'mandate'
    if re.search(r'SOCIEDAD|COMPAÑ[IÍ]A',R) and not re.search(r'EN COMANDA',R): return 'partnership'
    if re.search(r'EN COMANDA|COMANDA',R): return 'comanda contract'
    if re.search(r'TESTAMENT|INVENTARI',R): return 'testament/inventory'
    return 'other'
T=collections.Counter(); TP=collections.defaultdict(collections.Counter); rows=[]
for n,d in D.items():
    a=atype(d['regest']); T[a]+=1; TP[period(Y[n])][a]+=1
    rows.append(dict(doc=n,page=d['page'],year=Y[n] or '',period=period(Y[n]),act_type_from_regest=a,regest=d['regest'][:200]))
with open('doc-measure.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n'); w.writeheader(); w.writerows(rows)
print('ACT TYPES',T.most_common())
P=['1236-1299','1300-1349','1350-1399','1400-1449','1450-1501','?']
print('by period'); [print(' ',p,sum(TP[p].values()),dict(TP[p].most_common())) for p in P]
print('other regests:',[(r['doc'],r['regest'][:90]) for r in rows if r['act_type_from_regest']=='other'][:20])
# clause counts by period over act text (docs of type comanda contract only, and all)
CL={
 'peril/fortune clause (ad fortunam/ad risicum/periculo/sicut Deus salvaverit/Deo salvante)': r'ad\s+(fortunam|risicum|resicum|riscum)|periculo|pericul|sicut\s+Deus\s+\w*\s*salva|Deo\s+salvante|prout\s+tunc\s+Dominus\s+Deus\s+salvaverit|redegum',
 'quarter of profit to agent (quartam partem / quarta parte)': r'quart(a|am)\s+part',
 'third / half of profit': r'terci(a|am)\s+part|medietat(em|e)\s+lucri|mitat',
 'into the agent\'s common fund (in comuni / comunitate / comuna)': r'in\s+(mei|meo|nostro|nostri|vestro|dicto)?\s*comuni|comunitat|comuna\b',
 'term in years (ad unum/duos/tres annos; hinc ad)': r'(ad|usque\s+ad)\s+(unum|duos|tres|quatuor|quinque)\s+annos|hinc\s+ad\s+(unum|duos|tres)',
 'single voyage (in presenti viatico / facto dicto viatico)': r'presenti\s+viatic|facto\s+(dicto|isto)\s+viatic|viagio',
 'societas / ad societatem': r'ad\s+societatem|sive\s+societas|societatis\b',
 'loss sharing words (dampn*/perdua/perdita) ': r'dampn|perdu|perdit',
 'oath (sacramentum/juramentum/jurare)': r'sacrament|juram|jurare|jur[ao]\b',
 'general obligation of goods (obligo ... bona)': r'obliga\w*\s+.{0,40}bona|bona\s+mea\s+mobilia',
 'mixing with own goods (cum aliis bonis/simul cum alia peccunia)': r'simul\s+cum\s+alia\s+pec+unia|cum\s+aliis\s+(bonis|mercibus|rebus)\s+meis',
 'quart diner (Catalan)': r'quart\s+diner',
}
cp=collections.defaultdict(lambda:collections.Counter()); n_by=collections.Counter()
for r in rows:
    if r['act_type_from_regest']!='comanda contract': continue
    t=D[r['doc']]['text'].replace('\n',' '); p=r['period']; n_by[p]+=1
    for k,pat in CL.items():
        if re.search(pat,t,re.I): cp[k][p]+=1
print('\nCLAUSES in comanda contracts (docs with >=1 hit) by period; n =',dict(n_by))
for k in CL: print(f'  {k[:70]:70s}',' '.join(f"{p[:4]}:{cp[k][p]}/{n_by[p]}" for p in P if n_by[p]))
