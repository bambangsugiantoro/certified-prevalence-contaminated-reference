import csv,collections as C
F={'L1':['hasil_L1_s%d.csv'%i for i in range(3)],'L2':['hasil_L2_s%d.csv'%i for i in range(3)],'L3':['hasil_kontaminasi_nyata.csv','hasil_L3_s1.csv','hasil_L3_s2.csv'],'L4':['hasil_L4_s%d.csv'%i for i in range(3)],'HGB':['hasil_hgb_L3_s0.csv']}
for ch,fl in F.items():
    d=C.defaultdict(list)
    for f in fl:
        for r in csv.DictReader(open(f)):
            if r['kontaminan']!='poison_low' and r['metode']=='naif': d[(r['kontaminan'],float(r['eta']))].append((float(r['validitas']),float(r['frac_kebenaran'])))
    print(ch,' '.join('%s@%.2f:V%.3f/P%.3f'%(k[0][5:],k[1],sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v)) for k,v in sorted(d.items()) if k[1] in (0.05,0.2)))
