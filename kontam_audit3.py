import numpy as np, csv, sys
from scipy.stats import beta
from sklearn.linear_model import LogisticRegression
R = np.load('d1_featL3_real.npz', allow_pickle=True)
F = np.load('d1_featL3_fake.npz', allow_pickle=True)
print('real y uniq', np.unique(R['y']), 'fake y uniq', np.unique(F['y']), flush=True)
real = R['X'].astype('float32')
gen = F['gen']; FX = F['X']
D = {}
for g in np.unique(gen):
    m = gen == g
    if m.sum() >= 300:
        D['g_' + str(g)] = FX[m].astype('float32')
print('n generator:', len(D), 'min/max per gen', min(len(v) for v in D.values()), max(len(v) for v in D.values()), flush=True)
SEED, PI, ALPHA, K, NREF, NTEST, REPS = int(sys.argv[2]), 0.03, 0.05, 12, 5000, 5000, int(sys.argv[1]) if len(sys.argv) > 1 else 100
ETAS = [0, 0.01, 0.05, 0.1, 0.2]
rng = np.random.default_rng(SEED)
def cp_up(x, n, al): return np.where(x >= n, 1.0, beta.ppf(1 - al, x + 1, np.maximum(n - x, 1)))
def cp_lo(x, n, al): return np.where(x <= 0, 0.0, beta.ppf(al, np.maximum(x, 1), n - x + 1))
gens = sorted(D); rng.shuffle(gens)
ntr = len(gens) // 2
g_train, g_test = gens[:ntr], gens[ntr:]
ri = rng.permutation(len(real)); n = len(real)
r_train, r_ref, r_test = real[ri[:n // 2]], real[ri[n // 2:3 * n // 4]], real[ri[3 * n // 4:]]
Xf = np.concatenate([D[g][:2000] for g in g_train])
clf = LogisticRegression(max_iter=2000, class_weight='balanced', C=1.0)
clf.fit(np.concatenate([r_train, Xf]), np.r_[np.zeros(len(r_train)), np.ones(len(Xf))])
sc = lambda X: clf.decision_function(X)
s_train, s_ref, s_rtest = sc(r_train), sc(r_ref), sc(r_test)
s_seen = np.concatenate([sc(D[g]) for g in g_train])
T = np.quantile(s_train, 1 - np.logspace(np.log10(0.2), np.log10(0.001), K))
ak = ALPHA / 2 / K
poison = s_train.min() - 10.0
def bound(ref, test, em):
    xr = (ref[:, None] > T[None]).sum(0); xt = (test[:, None] > T[None]).sum(0)
    a_ub = np.minimum(1.0, cp_up(xr, len(ref), ak) / (1 - em))
    q_lo = cp_lo(xt, len(test), ak); ok = a_ub < 1
    return 0.0 if not ok.any() else float(max(0.0, np.max((q_lo[ok] - a_ub[ok]) / (1 - a_ub[ok]))))
ALPHA = 0.025; ak = ALPHA / 2 / K
rows = []
for g in g_test:
    sg = sc(D[g])
    for eta in (0.05, 0.1, 0.2):
        for m, GAM, CORR in [(300,0.7,0.7),(1000,0.7,0.7),(300,1.0,1.0),(1000,1.0,1.0)]:
            res = []
            for _ in range(REPS):
                ref = rng.choice(s_ref, NREF, replace=False).copy(); mc = int(round(eta * NREF)); ref[:mc] = poison
                hh = rng.hypergeometric(mc, NREF - mc, m); k = rng.binomial(hh, GAM) + rng.binomial(m - hh, 0.02)
                eub = min(float(cp_up(np.array(k), m, 0.025)) / CORR, 0.99)
                nf = int(round(PI * NTEST))
                test = np.concatenate([rng.choice(s_rtest, NTEST - nf), rng.choice(sg, nf)])
                res.append((bound(ref, test, eub), eub))
            b = np.array([r[0] for r in res]); e = np.array([r[1] for r in res])
            rows.append(dict(generator=g, eta=eta, m=m, gam=GAM, corr=CORR, validitas=float((b <= PI).mean()), frac=float(b.mean() / PI), eta_ub=float(e.mean()), eta_cover=float((e >= eta).mean())))
    print('selesai', g, flush=True)
with open('hasil_audit3_s'+sys.argv[2]+'.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('SELESAI audit')
