import csv,collections as C,statistics as st
fl=['hasil_hgb_L3_s0.csv','hasil_hgb_L3_s1.csv','hasil_hgb_L3_s2.csv']
def load(f):
    d=C.defaultdict(list)
    for r in csv.DictReader(open(f)):
        d[(r['kontaminan'],r['metode'],float(r['eta']))].append((float(r['validitas']),float(r['frac_kebenaran'])))
    return {k:(sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v)) for k,v in d.items()}
R=[load(f) for f in fl]
for k in sorted(R[0]):
    if k[2] in (0.0,0.1,0.2):
        v=[r[k][0] for r in R]; p=[r[k][1] for r in R]
        print('%-14s %-20s eta=%.2f val=%.3f(%.3f) per-seed=%s pow=%.3f(%.3f) powseed=%s'%(k+(st.mean(v),st.stdev(v),'/'.join('%.2f'%x for x in v),st.mean(p),st.stdev(p),'/'.join('%.3f'%x for x in p))))
