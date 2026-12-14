import json,subprocess,sys,os
Z=os.path.expanduser('~/mnt/ZoteroFiles/')
F={1:Z+'Krueger and Reynolds - 1951 - Lanfranco (1202–1226).pdf',2:Z+'Krueger and Reynolds - 1951 - Lanfranco (1202–1226) 1.pdf'}
OFF={1:-14,2:2}; out=os.path.expanduser('~/lanb/bundle/sources/pages')
pg=json.load(open('pages_needed.json')); a,b=int(sys.argv[1]),int(sys.argv[2])
for t,printed in pg[a:b]:
    dst=f'{out}/T{t}-p{printed:03d}.png'
    if os.path.exists(dst): continue
    pdf=printed-OFF[t]
    subprocess.run(['pdftoppm','-f',str(pdf),'-l',str(pdf),'-r','110','-gray','-png','-singlefile',F[t],dst[:-4]],check=True)
print('done',a,b,len(os.listdir(out)))
