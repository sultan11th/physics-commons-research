"""Numerical checks of the lemmas in proof.md (upper bounds for the Coulomb gap, Theorems A and B).
The theorems are proved in proof.md. These checks test each lemma on random instances."""
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(7); res = {}
erfc = np.vectorize(math.erfc)
def ewald(R, L, a=2.5):
    """V_L at the rows of R (no lattice image of 0 allowed)."""
    e = a/L; R = np.asarray(R, float); s = np.full(len(R), -math.pi/(e*e*L**3))
    for m in itertools.product(range(-3, 4), repeat=3):
        d = np.sqrt(((R+L*np.array(m))**2).sum(1)); s += erfc(e*d)/d
    for m in itertools.product(range(-6, 7), repeat=3):
        k = 2*math.pi*np.array(m)/L; k2 = k@k
        if k2 > 0: s += 4*math.pi/L**3*math.exp(-k2/(4*e*e))/k2*np.cos(R@k)
    return s
# --- small torus, full enumeration ---
N = 8; S = np.array(list(itertools.product(range(2), repeat=3)))
D = (S[:, None]-S[None]) % 2; V = np.zeros((N, N)); off = ~np.eye(N, dtype=bool)
V[off] = ewald(D[off], 2); mL = max(0, -V[off].min())
assert abs(ewald([[1, 1, 1]], 2, 2.5)-ewald([[1, 1, 1]], 2, 2.0))[0] < 1e-8 and abs(2*V[0, 7]+0.80194) < 1e-4
ST = np.array([[i in c for i in range(N)] for c in itertools.combinations(range(N), 4)]).astype(int)
U0 = .5*np.einsum('si,ij,sj->s', ST-.5, V, ST-.5)
W = 2.; sg = 1.2
laws = {'gauss': (lambda n: rng.normal(0, sg, n), lambda x: np.exp(-x*x/2/sg**2)/sg/math.sqrt(2*math.pi), lambda x: -x/sg**2)}
def rc(n):
    x = rng.uniform(-W, W, (4*n[0], n[1])); y = rng.random(x.shape) < (1+np.cos(np.pi*x/W))/2
    return np.stack([x[y[:, j], j][:n[0]] for j in range(n[1])], 1)
laws['cosine'] = (rc, lambda x: np.where(np.abs(x) < W, (1+np.cos(np.pi*x/W))/2/W, 0), lambda x: -np.pi/W*np.tan(np.pi*x/2/W))
def branches(phi, k, U0=U0, ST=ST):
    h = phi@ST.T+U0-phi[:, k:k+1]*ST[:, k]; o = np.where(ST[:, k] == 1)[0]; z = np.where(ST[:, k] == 0)[0]
    return o[h[:, o].argmin(1)], z[h[:, z].argmin(1)], h[:, z].min(1)-h[:, o].min(1)
# CLAIM 1: response identity E[s(phi_k) n_a] = -E[rho(T_k) nu_a], and equal wall measure for all flipped sites
z1 = zc = zf = 0; M = 500000
for draw, rho, score in laws.values():
    phi = draw((M, N)); n = ST[(phi@ST.T+U0).argmin(1)]; face = []
    for k in range(3):
        s1, s0, T = branches(phi, k); r = rho(T)[:, None]; nu = ST[s0]-ST[s1]
        A = score(phi[:, k])[:, None]*(n-.5); B = -r*nu; d = A-B
        z1 = max(z1, np.abs(d.mean(0)/(d.std(0)/math.sqrt(M))).max())
        d = A+B; zc = max(zc, np.abs(d.mean(0)/(d.std(0)/math.sqrt(M))).max())
        key = np.minimum(s1, s0)*70+np.maximum(s1, s0)
        face.append((np.bincount(key, r[:, 0], 4900)/M, np.bincount(key, r[:, 0]**2, 4900)/M**2))
    for i, j in ((0, 1), (0, 2), (1, 2)):
        both = [a*70+b for a in range(70) for b in range(a+1, 70) if ST[a][i] != ST[b][i] and ST[a][j] != ST[b][j]]
        x, y = face[i], face[j]; ok = [q for q in both if x[0][q] > 1e-3]
        zf = max(zf, max(abs(x[0][q]-y[0][q])/math.sqrt(x[1][q]+y[1][q]) for q in ok))
res[1] = (z1 < 5 and zf < 5 and zc > 20, f"response identity z={z1:.1f}, wall measure z={zf:.1f}, wrong sign z={zc:.0f} (control)")
# CLAIM 2: two-site resampling, length of {phi_a : b_k >= -eps, a filled when k empties} <= 2 eps + m, m = max(0, -min V)
# (the lemma holds for any symmetric interaction, here plain 1/r on the open cube, since V_2 < 0 violates V > 2 eps)
r1 = np.sqrt(((S[:, None]-S[None])**2).sum(-1)); Vo = np.zeros((N, N)); Vo[off] = 1/r1[off]; Uo = .5*np.einsum('si,ij,sj->s', ST-.5, Vo, ST-.5)
worst = 0; hits = 0; grid = np.linspace(-6, 6, 6001); dx = grid[1]-grid[0]
for _ in range(2500):
    p = rng.normal(0, sg, N); k = 0; a = int(rng.integers(1, 8)); eps = rng.uniform(.02, Vo[0, a]/2*.95)
    P = np.tile(p, (len(grid), 1)); P[:, a] = grid; s1, s0, T = branches(P, k, Uo); P[:, k] = T
    n1 = ST[s1]; e = P+(n1-.5)@Vo
    mu = (np.where(n1 == 1, e, -9e9).max(1)+np.where(n1 == 0, e, 9e9).min(1))/2; b = e[:, k]-mu
    c = ((b >= -eps) & (n1[:, a] == 0) & (ST[s0][:, a] == 1)).sum(); hits += c > 0
    worst = max(worst, ((c-1)*dx)/(2*eps)); assert b.max() <= 1e-9
res[2] = (worst <= 1 and hits > 50, f"two-site resampling, {hits} non-empty cases, largest length/bound {worst:.3f}")
# --- the kernels of Section 4 ---
def eta0_un(r): return np.where(r < .25, np.exp(-1/np.maximum(1-(4*r)**2, 1e-9)), 0)
t = (np.arange(4000)+.5)/16000; eZ = (4*np.pi*t*t*eta0_un(t)).sum()/16000; e_inv = (4*np.pi*t*eta0_un(t)).sum()/16000/eZ
qa = (np.arange(13)-6)/24.; QP = np.stack(np.meshgrid(qa, qa, qa, indexing='ij'), -1).reshape(-1, 3)
qw = eta0_un(np.sqrt((QP**2).sum(1))); QP = QP[qw > 0]; qw = qw[qw > 0]/qw.sum()
def fs(t): return np.where(t > 0, np.exp(-1/np.maximum(t, 1e-9)), 0)
def Gr(r): t = (3/8-r)*16; return fs(t)/(fs(t)+fs(1-t))
def kernel(l):
    """g = g_1 * eta_0 on lattice points, by quadrature"""
    R = int(l/2)+1; ax = np.arange(-R, R+1); X = np.stack(np.meshgrid(ax, ax, ax, indexing='ij'), -1).reshape(-1, 3)
    return X, l**-1.5*sum(w*Gr(np.sqrt(((X-p)**2).sum(1))/l) for w, p in zip(qw, QP))
def on_torus(X, g, B):
    G = np.zeros((B,)*3); np.add.at(G, tuple((X % B).T), g); return np.fft.rfftn(G)
def conv(f, FG): return np.fft.irfftn(np.fft.rfftn(f)*FG, s=f.shape, axes=(0, 1, 2))
# CLAIM 3 (Lemma 4): number of isolated flips <= C sum (g*nu)^2 with the kernel g of Section 4, C = l^3/#{|y| <= l/4}
worst = 0; ncase = 0; B = 32; shape = True
for l in (4, 8, 12):
    X, g = kernel(l); r = np.sqrt((X**2).sum(1)); shape &= np.allclose(g[r <= l/4], l**-1.5) and np.all(g[r >= l/2] == 0) and g.min() >= 0
    c0 = (r <= l/4).sum()/l**3; FG = on_torus(X, g, B)
    for t in range(200):
        m = int(rng.integers(1, 12)); pts = np.unique(rng.integers(0, B if t % 2 else 12, (2*m, 3)), axis=0); sgn = rng.permutation(np.resize([1, -1], len(pts)))
        nu = np.zeros((B,)*3); nu[tuple(pts.T)] = sgn
        d = np.abs(pts[:, None]-pts[None]); d = np.minimum(d, B-d); near = (d**2).sum(-1) < l*l
        iso = (~(near & (sgn[:, None] != sgn[None])).any(1)).sum()
        y = (conv(nu, FG)**2).sum(); ncase += iso > 0; worst = max(worst, iso*c0/y if y > 1e-9 else 9*(iso > 0))
res[3] = (shape and worst <= 1+1e-9 and ncase > 50, f"Lemma 4 with the kernel g, {ncase} cases, largest ratio to the bound {worst:.3f}")
# CLAIM 4 (Lemmas 5 and 6): smoothed potential against the LOCAL supremum of the disorder, and the smoothed charge
zs = np.array(list(itertools.product(np.linspace(0, .5, 6), repeat=3))); la = np.array(list(itertools.product(range(-2, 4), repeat=3))); kap = 9
for z in zs:
    d = np.sqrt(((la[:, None]+QP[None]-z)**2).sum(-1)); kap = min(kap, (2*np.pi*qw*np.where(d < 1, (1/np.maximum(d, .02)-1)/4/np.pi, 0)).sum())
cc = kap/2
class Torus:
    def __init__(s, L):
        s.L = L; s.Q = np.array(list(itertools.product(range(L), repeat=3))); v0 = np.zeros(L**3); v0[1:] = ewald(s.Q[1:], L)
        s.v = v0; s.F = np.fft.rfftn(v0.reshape((L,)*3)); s.sh = [(.5, .5, .5), (.5, 0, 0), (.5, .5, 0)]
        s.FF = [np.fft.rfftn(ewald(s.Q+np.array(h), L).reshape((L,)*3)) for h in s.sh]
        s.self0 = e_inv-2.8372974795/L; ax = np.minimum(np.arange(L), L-np.arange(L)); s.ax = ax
    def u(s, n): return conv((n-.5).reshape((s.L,)*3), s.F).ravel()
    def row(s, a): return s.v[((s.Q-s.Q[a]) % s.L)@np.array([s.L**2, s.L, 1])]
    def stable(s, phi):
        n = np.zeros(len(phi), int); n[np.argsort(phi)[:len(phi)//2]] = 1; e = phi+s.u(n)
        VV = s.v[((s.Q[:, None]-s.Q[None]) % s.L)@np.array([s.L**2, s.L, 1])]
        for it in range(20000):
            o = np.where(n == 1)[0]; z = np.where(n == 0)[0]; o = o[np.argsort(-e[o])]; z = z[np.argsort(e[z])]; o1, z1 = o[:150], z[:150]
            w = e[z1][None]-e[o1][:, None]-VV[np.ix_(o1, z1)]
            if w.min() > -1e-10: o1, z1 = o, z; w = e[z1][None]-e[o1][:, None]-VV[np.ix_(o1, z1)]
            j = w.argmin()
            if w.flat[j] > -1e-10: return n, True
            a, b = o1[j//len(z1)], z1[j % len(z1)]; n[a], n[b] = 0, 1; e += VV[:, b]-VV[:, a]
        return n, False
    def smooth(s, phi, n):
        """sup |U~ - mu|, and the excess over the local supremum, at sites and at three kinds of half-integer points"""
        q = (n-.5).reshape((s.L,)*3); u = s.u(n); e = phi+u; mu = (e[n == 1].max()+e[n == 0].min())/2; top = ex = 0
        for h, Ut in [((0, 0, 0), u+q.ravel()*s.self0)]+[(h, conv(q, F).ravel()) for h, F in zip(s.sh, s.FF)]:
            loc = np.full(len(phi), 0.); L = s.L; f = np.abs(phi)
            for k in range(len(phi)):
                d = np.abs(s.Q+np.array(h)-s.Q[k]); d = np.minimum(d, L-d); loc = np.maximum(loc, f[k]-cc*(d*d).sum(1))
            A = np.abs(Ut-mu); top = max(top, A.max()); ex = max(ex, (A-loc).max()-(e_inv/2 if h == (0, 0, 0) else 0))  # at a site: minus the self term of Lemma 5(a)
        return top, ex
rr = (np.arange(40000)+.5)/80000; hh = rr[1]-rr[0]; dG = np.gradient(Gr(rr), hh)
KG = np.abs(np.gradient(rr**2*dG, hh)).sum()*hh   # (1/4pi) int |Laplace G|
ex = []; stab = 0; r6 = 0; T8 = Torus(8); T12 = Torus(12); lm = {l: [] for l in (4, 8, 12)}; lr = {l: [] for l in (4, 8, 12)}
for t in range(8):
    T = T12 if t < 3 else T8; n3 = T.L**3; phi = [rng.normal(0, 1, n3), rng.normal(0, 3, n3), rc((n3, 1))[:, 0]][t % 3]
    n, ok = T.stable(phi); stab += ok; top, x = T.smooth(phi, n); ex.append(x)
    if T is T12:
        rnd = np.zeros(n3); rnd[rng.permutation(n3)[:n3//2]] = 1
        for l in lm:
            FG = on_torus(*kernel(l), 12); y = conv((n-.5).reshape((12,)*3), FG); r6 = max(r6, np.abs(y).max()*math.sqrt(l)/(KG*top))
            lm[l].append(l*(y**2).mean()); lr[l].append(l*(conv((rnd-.5).reshape((12,)*3), FG)**2).mean())
slab = T8.smooth(rng.uniform(-1, 1, 512), (T8.Q[:, 0] < 4).astype(int))[1]
a, b = ([float(np.mean(z[l])) for l in z] for z in (lm, lr))
res[4] = (stab == 8 and max(ex) < 3 and slab > 3 and r6 <= 1 and max(a) < .5*max(b),
  f"Lemma 5, {stab} hop-stable states, c={cc:.3f}, excess over the local supremum (after the site self term {e_inv/2:.2f}) <= {max(ex):.2f}, slab state {slab:.2f} (control). "
  f"Lemma 6, largest ratio {r6:.4f}, l*mean (g*q)^2 for l=4,8,12: " + ' '.join(f'{x:.3f}' for x in a) + ', random states ' + ' '.join(f'{x:.3f}' for x in b) + ' (control)')
# CLAIM 5: Lemma 1, the assembled bound with explicit constants on an open chain, density comparison, exponent
from fractions import Fraction as Fr
bad = 0; r1 = rc5 = 0
for (draw, rho, score), I in zip(laws.values(), (1/sg**2, (np.pi/W)**2)):
    x = rng.uniform(-5, 5, 200000); d = rng.uniform(0, 1, 200000); bad += (rho(x-d) > 2*rho(x)+I*d/2+1e-12).sum()
    M1 = 100000; phi = draw((M1, N)); n = ST[(phi@ST.T+U0).argmin(1)]; e = phi+(n-.5)@V
    te = e[:, 0]-(np.where(n == 1, e, -9e9).max(1)+np.where(n == 0, e, 9e9).min(1))/2
    s1, s0, T = branches(phi, 0); p2 = phi.copy(); p2[:, 0] = T; n1 = ST[s1]; e = p2+(n1-.5)@V
    b = e[:, 0]-(np.where(n1 == 1, e, -9e9).max(1)+np.where(n1 == 0, e, 9e9).min(1))/2; bad += (b > mL/2+1e-9).sum()
    for ep in (.02, .05, .15):
        dl = 2*ep+mL; lhs = ((np.abs(te) <= ep) & (n[:, 0] == 1)).mean(); r1 = max(r1, lhs/(2*dl*(rho(T)*(b >= -ep)).mean()+I*dl**2/2))
    # chain of 10 sites, 1/r, spacing 1: here l = 3, g = 1 on |x| <= 1, C = 1/3, V > 2 eps for |x| < 3 when eps < 1/4, and m = 0
    m = 10; SC = np.array([[i in c for i in range(m)] for c in itertools.combinations(range(m), 5)]).astype(int)
    dd = np.abs(np.subtract.outer(np.arange(m), np.arange(m))); VC = np.where(dd > 0, 1/np.maximum(dd, 1), 0); UC = .5*np.einsum('si,ij,sj->s', SC-.5, VC, SC-.5)
    phi = draw((M1, m)); n = SC[(phi@SC.T+UC).argmin(1)]; e = phi+(n-.5)@VC
    te = e-((np.where(n == 1, e, -9e9).max(1)+np.where(n == 0, e, 9e9).min(1))/2)[:, None]
    pad = np.pad(n-.5, ((0, 0), (2, 2))); gq = pad[:, :-2]+pad[:, 1:-1]+pad[:, 2:]; iso = math.sqrt(m*I*3)*math.sqrt((gq**2).sum(1).mean())/3
    pairs = ((dd > 0) & (dd < 3)).sum(); sup = rho(np.zeros(1))[0]
    for ep in (.02, .05, .15, .24):
        lhs = ((np.abs(te) <= ep) & (n == 1)).sum(1).mean(); rhs = 2*(2*ep)*(sup**2*pairs*2*ep+iso)+m*I*(2*ep)**2/2; rc5 = max(rc5, lhs/rhs)
al = lambda p: 1+min(1-3*p, p/2); best = max((al(Fr(i, 700)), Fr(i, 700)) for i in range(1, 233))
res[5] = (bad == 0 and 0 < r1 <= 1 and 0 < rc5 <= 1 and best == (Fr(8, 7), Fr(2, 7)),
  f"Lemma 1 largest ratio {r1:.3f}, assembled bound on a 10-site chain largest ratio {rc5:.3f}, pointwise violations {bad}, exponent {best[0]} at l = eps^-({best[1]})")
# CLAIM 6 (Section 7, uniform law): identity (5), inequality (6), the maximum principle of Lemma 7 and its lattice sums
M = 500000; phi = rng.uniform(-W, W, (M, N)); n = ST[(phi@ST.T+U0).argmin(1)]; z5 = c5 = 0
cut = lambda x: np.clip(W-np.abs(x), 0, 1)
for k in range(3):
    s1, s0, T = branches(phi, k); nu = ST[s0]-ST[s1]; dchi = np.where(np.abs(phi[:, k]) > W-1, -np.sign(phi[:, k]), 0)[:, None]
    d = dchi*(n-.5)+(cut(T)/2/W)[:, None]*nu; z5 = max(z5, np.abs(d.mean(0)/(d.std(0)/math.sqrt(M))).max())
    d = (np.abs(T) < W)[:, None]/2/W*nu; c5 = max(c5, np.abs(d.mean(0)/(d.std(0)/math.sqrt(M))).max())   # no cutoff: the edge term is missing
w6 = nc = bad6 = 0
for l in (4, 8, 12):
    X, g = kernel(l); r = np.sqrt((X**2).sum(1)); c0 = (r <= l/4).sum()/l**3; FG = on_torus(X, g, B)
    for t in range(200):
        pts = np.unique(rng.integers(0, B if t % 2 else 12, (2*int(rng.integers(1, 12)), 3)), axis=0); sgn = rng.permutation(np.resize([1, -1], len(pts)))
        ch = np.where(rng.random(len(pts)) < .5, 1, rng.random(len(pts))); nu = np.zeros((B,)*3); nx = nu.copy(); nu[tuple(pts.T)] = sgn; nx[tuple(pts.T)] = sgn*ch
        d = np.abs(pts[:, None]-pts[None]); d = np.minimum(d, B-d); near = (d**2).sum(-1) < l*l
        iso = ((~(near & (sgn[:, None] != sgn[None])).any(1)) & (ch == 1)).sum(); G1 = conv(nu, FG); G2 = conv(nx, FG)
        p = (G1*G2).sum(); e2 = ((G1-G2)**2).sum()/4; nc += iso > 0; w6 = max(w6, iso*c0/(p+e2) if p+e2 > 1e-9 else 9*(iso > 0))
    nu = np.zeros((B,)*3); nx = nu.copy(); nu[:2, :2, :2] = 1; nu[2, 0, 0] = nx[2, 0, 0] = -1; nu[16:23, 16, 16] = -1   # control: 8 edge flips next to one opposite inner flip
    G1 = conv(nu, FG); G2 = conv(nx, FG); p = (G1*G2).sum(); bad6 += p < 0 <= p+((G1-G2)**2).sum()/4
def gam(z, r):
    la = np.array(list(itertools.product(range(-int(r)-2, int(r)+3), repeat=3))); d = np.sqrt(((la[:, None]+QP[None]-z)**2).sum(-1))
    return la, (qw*np.maximum(1/np.maximum(d, .02)-1/r, 0)).sum(1)/4/np.pi
c2 = 9; q2 = 0
for r in (5, 8, 11):
    for _ in range(3): la, gm = gam(rng.random(3), r); c2 = min(c2, gm.sum()/r**2); q2 = max(q2, (gm**2).sum()/r)
la, gm = gam(np.zeros(3), 5.); occ = []; top = []
for WW, plant in ((3., 0), (8., 0), (8., 3.6)):
    phi = rng.uniform(-WW, WW, 1728); dq = np.minimum(T12.Q, 12-T12.Q)
    if plant: phi[(dq**2).sum(1) < plant**2] = -WW
    n, ok = T12.stable(phi); u = T12.u(n); e = phi+u; mu = (e[n == 1].max()+e[n == 0].min())/2; Ut = u+(n-.5)*T12.self0-mu; k = Ut.argmax(); stab += ok
    occ.append((n[((T12.Q[k]+la) % 12)@np.array([144, 12, 1])]*gm).sum()/gm.sum()); top.append(np.abs(u-mu).max())
res[6] = (z5 < 5 and c5 > 20 and w6 <= 1+1e-9 and nc > 50 and bad6 == 3 and c2 > .15 and q2 < 1 and stab == 11 and min(occ) > .45 and top[1] < 7 and top[2] > top[1]+1,
  f"uniform law: identity (5) z={z5:.1f}, without cutoff z={c5:.0f} (control), inequality (6) in {nc} cases, largest ratio {w6:.3f} (without the edge term it fails in {bad6} of 3 built cases, control), Sigma/r^2 >= {c2:.3f}, sum gamma^2/r <= {q2:.3f}, "
  f"weighted occupation at the maximum {min(occ):.2f} to {max(occ):.2f}, max |u-mu| at W=3, 8: {top[0]:.2f}, {top[1]:.2f}, with a planted cluster at W=8: {top[2]:.2f}")
for c in res: print(f"CLAIM {c}: {'PASS' if res[c][0] else 'FAIL'} {res[c][1]}")
sys.exit(0 if all(x[0] for x in res.values()) else 1)
