import csv,collections as C,statistics as st
orig={0:'hasil_kontaminasi_nyata.csv',1:'hasil_L3_s1.csv',2:'hasil_L3_s2.csv'}
def rd(f): return list(csv.DictReader(open(f)))
tab=C.defaultdict(list); mx=0.0
for s in (0,1,2):
    new=rd('hasil_bbe_L3_s%d.csv'%s); old={(r['generator'],r['kontaminan'],r['eta'],r['metode']):r for r in rd(orig[s])}
    for r in new:
        k=(r['generator'],r['kontaminan'],r['eta'],r['metode'])
        if k in old: mx=max(mx,abs(float(r['validitas'])-float(old[k]['validitas'])),abs(float(r['frac_kebenaran'])-float(old[k]['frac_kebenaran'])))
    d=C.defaultdict(list)
    for r in new: d[(r['kontaminan'],r['metode'],float(r['eta']))].append((float(r['validitas']),float(r['frac_kebenaran'])))
    for k,v in d.items(): tab[k].append((sum(x[0] for x in v)/len(v),sum(x[1] for x in v)/len(v)))
print('max abs diff vs original files (naif/koreksi rows):',mx)
for k in sorted(tab):
    if k[2] in (0.0,0.1,0.2) and k[1].startswith('bbe') or (k[0]=='poison_low' and k[1] in ('naif','koreksi_eta') and k[2] in (0.0,0.1,0.2)):
        v=[x[0] for x in tab[k]]; p=[x[1] for x in tab[k]]
        print('%-14s %-12s eta=%.2f val=%.3f(%.3f) frac=%.3f(%.3f)'%(k+(st.mean(v),st.stdev(v),st.mean(p),st.stdev(p))))
