import csv,glob,os,collections,importlib.util,sys
OUT=sys.argv[1]
F=['pgpid','shelfmark','scribe','parties','date_as_given','date_standard','languages','editors','translation_used','assigned','variant','parties_n','capital_from','transacts','labour_only','initiation','scope','term','exit','restrictions','formulary','forum','document_kind','damage','notes']
recs=[]
for p in glob.glob(os.path.expanduser('~/work/recs/r*.py')):
    spec=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    recs.append((int(m.R['pgpid']),m.R,m.C))
recs.sort()
for n,R,C in recs:
    if R['assigned']=='y':
        for c in list(C):
            if c[0]=='MG1' and c[1]=='contract':
                C.append(('MG4','private-contract',c[2],c[3],'the arrangement rests on the parties\' agreement as the deed states it; forum and formulary (Jewish court, qinyan, "Jewish or gentile law") are not used (C8)'))
A8={('1103','RB1'),('3430','MG2')}
with open(OUT+'/INSTANCES-geniza-partnership-2026-12-03.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,quoting=csv.QUOTE_MINIMAL,lineterminator='\n'); w.writerow(F)
    for n,R,C in recs:
        miss=[k for k in F if k not in R]; extra=[k for k in R if k not in F]
        assert not miss and not extra,(n,miss,extra)
        w.writerow([R[k] for k in F])
with open(OUT+'/INSTANCE-CHARS-geniza-partnership-2026-12-03.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(['instance_id','char_id','state','quote','locator','notes'])
    for n,R,C in recs:
        for c in C:
            note=c[4]
            if (R['pgpid'],c[0]) in A8: note='A8: not counted toward the form-level state unless the image settles the reading (it did not). '+note
            if R['assigned']=='n' and 'not counted' not in note: note='Not assigned; not counted. '+note
            w.writerow(['PGPID-'+R['pgpid'],c[0],c[1],c[2],c[3],note])
# derivation
asg=[(n,R,C) for n,R,C in recs if R['assigned']=='y' and n!=1421]
print('docs assigned',sum(1 for n,R,C in recs if R['assigned']=='y'),'instances',len(asg),'docs',len(recs))
d=collections.defaultdict(lambda: collections.defaultdict(list))
for n,R,C in asg:
    for c in C:
        st=c[1]
        key='A8' if (R['pgpid'],c[0]) in A8 else st
        d[c[0]][key].append(n)
for ch in sorted(d):
    print(ch, {k:(len(v),v) for k,v in d[ch].items()})
