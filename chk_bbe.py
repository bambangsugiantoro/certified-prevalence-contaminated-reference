import csv
orig={0:'hasil_kontaminasi_nyata.csv',1:'hasil_L3_s1.csv',2:'hasil_L3_s2.csv'}
rd=lambda f: list(csv.DictReader(open(f)))
for s in (0,1,2):
    old={(r['generator'],r['kontaminan'],r['eta'],r['metode']):r for r in rd(orig[s])}
    n=nd=0; mxv=0
    for r in rd('hasil_bbe_L3_s%d.csv'%s):
        k=(r['generator'],r['kontaminan'],r['eta'],r['metode'])
        if k in old:
            n+=1; d=abs(float(r['validitas'])-float(old[k]['validitas'])); mxv=max(mxv,d); nd+=d>1e-9
    print('seed',s,'rows compared',n,'rows differing',nd,'max |dvalid|',round(mxv,3))
