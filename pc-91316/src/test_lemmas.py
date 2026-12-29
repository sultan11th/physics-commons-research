"""Random tests of the lemmas and of the whole statement. Shares no code with verify.py. Not part of the proof.
Usage: python3 -I test_lemmas.py CERTIFICATE SEED"""
import sys, itertools
import numpy as np
rng = np.random.default_rng(int(sys.argv[2])); s5 = np.sqrt(5); x = np.sqrt(2+s5); N = 5+s5; i = 1j
fam = [[(x,1,1,1),(x,1,-1,-1),(x,-1,1,-1),(x,-1,-1,1)],[(i,x,1,-i),(i,x,-1,i),(-i,x,1,i),(-i,x,-1,-i)],[(i,i,x,-1),(i,-i,x,1),(-i,i,x,1),(-i,-i,x,-1)],[(i,1,-i,x),(i,-1,i,x),(-i,1,i,x),(-i,-1,-i,x)]]
W = np.array(sum(fam, [])).conj()/np.sqrt(4*N); HM = 2.3795273174310818
def ent(y):
    p = np.abs(y @ W.T)**2/(np.abs(y)**2).sum(-1)[..., None]; return -(p*np.log(np.where(p > 0, p, 1))).sum(-1)
def minorant(c, d, R):
    """Lemma 5 in complex form"""
    z = W @ c; a = np.abs(z); dz = d @ W.T; la = np.log(np.where(a > 1e-15, a, 1)); H0 = (-2*a*a*la).sum()
    return H0+((-4*la-2)*(z.conj()*dz).real).sum(1)+.5*((-4*np.log(a+R/6)-6)*np.abs(dz)**2+4*(z.conj()*dz).imag**2/(a+R/6)**2).sum(1)
unit = lambda y: y/np.linalg.norm(y, axis=-1, keepdims=True); cg = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
worst = 9; wj = 9
for t in range(3000):
    c = unit(cg(4))
    if t % 3 == 0:                                  # centre with one, two or three probabilities equal to zero
        k = rng.choice(16, 1+t//3 % 3, replace=False); _, _, Vh = np.linalg.svd(W[k]); c = unit(Vh[len(k):].conj().T @ cg(4-len(k)))
    R = 10**rng.uniform(-3, .1); d = unit(cg(60, 4)); d *= R*rng.random((60, 1))**.2; y = unit(c+d); ph = y @ c.conj(); y *= (abs(ph)/ph)[:, None]
    d = y-c; ok = np.linalg.norm(d, axis=1) <= R; worst = min(worst, (ent(y)-minorant(c, d, R))[ok].min(initial=9))
    dl = (d @ c.conj()); assert np.abs(dl.real+np.linalg.norm(d, axis=1)**2/2).max() < 1e-12 and np.abs(dl.imag).max() < 1e-12
    assert np.abs(np.abs(d @ W.T)**2).max()/((np.abs(d)**2).sum(1).max()) <= .25+1e-12
print('Lemma 5: smallest H - minorant over 180000 pairs', worst)
# whole statement: random states -> reduced domain -> cell of the certificate -> stated inequality
G = []; key = lambda A: (np.abs(np.abs(A.conj() @ np.array(sum(fam, [])).T)**2/N**2-1) < 1e-9).any(1).all(); VV = np.array(sum(fam, []))
for pm in itertools.permutations(range(4)):
    for ph in itertools.product([1, 1j, -1, -1j], repeat=3):
        D = np.array((1,)+ph)
        for cj in (0, 1):
            if key((VV.conj() if cj else VV)[:, pm]*D): G.append((list(pm), D, cj))
star = unit(np.array([602077916226467577., 390066493367891803., -650442160269942918., 249550214761360204.])); O = np.array([star[p]*D for p, D, _ in G])
z = np.load(sys.argv[1]); codes = z['codes']; lo = np.array([[0,0,0,-1,-1,-1.]]); hi = np.ones((1, 6)); pos = 0; L = []; H = []; K = []
Y = np.concatenate([cg(3000, 4), star+cg(2000, 4)*10**rng.uniform(-4, 0, (2000, 1)), cg(500, 4)*(rng.random((500, 4)) < .6)+1e-9]); C6 = []
for y in Y:
    for p, D, cj in G:
        w = (y.conj() if cj else y)[p]*D
        if abs(w[0]) < abs(w).max()*(1-1e-15): continue
        c = w[1:]/w[0]
        if c[0].real >= 0 and c[0].imag >= 0 and c[1].real >= 0: C6.append([c[0].real, c[0].imag, c[1].real, c[1].imag, c[2].real, c[2].imag]); break
    else: raise SystemExit('state not reduced')
C6 = np.array(C6); own = np.zeros(len(C6), int); done = np.full(len(C6), -1)
while len(lo):                                      # follow the points through the tree
    cd = codes[pos:pos+len(lo)]; pos += len(lo); act = done < 0; done[act & (cd[own] > 0)] = cd[own][act & (cd[own] > 0)]
    new = np.cumsum(cd == 0)-1; w = cd == 0; l, h = lo[w], hi[w]; n = len(l); k = np.argmax(h-l, 1); j = np.arange(n); mid = (l[j, k]+h[j, k])/2
    act = done < 0; o = new[own[act]]; up = C6[act, k[o]] > mid[o]; own[act] = o+n*up; own[~act] = 0
    h1 = h.copy(); h1[j, k] = mid; l2 = l.copy(); l2[j, k] = mid; lo = np.concatenate([l, l2]); hi = np.concatenate([h1, h])
print('states by code of their cell (1 bound, 2 local, 3 outside):', np.bincount(done, minlength=4)[1:])
U = unit(Y); T2 = 1-(np.abs(U @ O.conj().T)**2).max(1); print('smallest (H - H_min)/T^2 for T > 1e-3:', ((ent(Y)-HM)/T2)[T2 > 1e-6].min(), ' smallest H - H_min - T^2/20:', (ent(Y)-HM-T2/20).min())
