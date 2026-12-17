import csv,collections as C
fl=['hasil_kontaminasi_nyata.csv','hasil_L3_s1.csv','hasil_L3_s2.csv']
d=C.defaultdict(list)
for f in fl:
    b=C.defaultdict(list)
    for r in csv.DictReader(open(f)):
        if r['kontaminan']=='poison_low': b[(r['metode'],float(r['eta']))].append((float(r['validitas']),float(r['frac_kebenaran'])))
    for k,v in b.items(): d[k].append((sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v)))
for m in ('naif','koreksi_eta','koreksi_eta_setengah'):
    print(m,' '.join('%.2f:%.3f/%.3f/%.3f'%(e,*[sum(x[i] for x in d[(m,e)])/3 for i in (0,1)],min(x[0] for x in d[(m,e)])) for e in (0.0,0.01,0.05,0.1,0.2)))
