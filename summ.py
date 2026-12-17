import csv,glob,collections as C,statistics as st
def load(f):
    d=C.defaultdict(list)
    for r in csv.DictReader(open(f)):
        if r['kontaminan']!='poison_low': continue
        d[(r['metode'],float(r['eta']))].append((float(r['validitas']),float(r['frac_kebenaran'])))
    return {k:(sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v)) for k,v in d.items()}
files={'L1':['hasil_L1_s0.csv','hasil_L1_s1.csv','hasil_L1_s2.csv'],'L2':['hasil_L2_s0.csv','hasil_L2_s1.csv','hasil_L2_s2.csv'],'L3':['hasil_kontaminasi_nyata.csv','hasil_L3_s1.csv','hasil_L3_s2.csv'],'L4':['hasil_L4_s0.csv','hasil_L4_s1.csv','hasil_L4_s2.csv'],'HGB':['hasil_hgb_L3_s0.csv']}
cols=[('naif',0.0,1,'powEta0'),('naif',0.1,0,'naifV.10'),('naif',0.2,0,'naifV.20'),('koreksi_eta',0.2,0,'korV.20'),('koreksi_eta',0.2,1,'korPow.20'),('koreksi_eta_setengah',0.2,0,'halfV.20')]
for ch,fl in files.items():
    R=[load(f) for f in fl]
    out=[]
    for m,e,i,n in cols:
        v=[r[(m,e)][i] for r in R]
        out.append('%s=%.3f+-%.3f'%(n,st.mean(v),st.stdev(v) if len(v)>1 else 0))
    print(ch,len(fl),' '.join(out))
a=C.defaultdict(list)
for f in glob.glob('hasil_audit3_s*.csv'):
    b=C.defaultdict(list)
    for r in csv.DictReader(open(f)): b[(float(r['eta']),int(r['m']),float(r['gam']),float(r['corr']))].append((float(r['validitas']),float(r['frac']),float(r['eta_cover'])))
    for k,v in b.items(): a[k].append([sum(x[i] for x in v)/len(v) for i in range(3)])
for k in sorted(a):
    v=a[k]; print('A3 eta=%.2f m=%d gam=%.1f corr=%.1f val=%.3f pow=%.3f cov=%.3f'%(k+tuple(sum(x[i] for x in v)/len(v) for i in range(3))))
