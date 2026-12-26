#!/usr/bin/env python3
"""Checker for the comparison of the two double-logarithmic treatments of small-x helicity.
Standard library only, exact rational arithmetic. Run: python3 -I verify.py
Units: abar = alpha_s Nc/(2 pi) = 1, n = Nf/Nc. s = s10, t = s21, e = eta'."""
import sys, time
from fractions import Fraction as F
from math import factorial, comb
T0 = time.time()

# ---------- exact polynomials, stored as {exponents: Fraction}. The first six variables are s,t,e,a,b,n ----------
NAMES = 'steabnwgkxyzABCD'
NV = len(NAMES)
IX = dict(zip(NAMES, range(NV)))
nkey = lambda j: (0,)*5 + (j,) + (0,)*(NV-6)                          # exponent tuple of n^j
class P:
    __slots__ = ('d',)
    def __init__(self, d=None): self.d = d if d is not None else {}
    def __add__(self, o):
        o = lift(o); r = dict(self.d)
        for k, c in o.d.items():
            v = r.get(k, 0) + c
            if v: r[k] = v
            else: r.pop(k, None)
        return P(r)
    __radd__ = __add__
    def __neg__(self): return P({k: -c for k, c in self.d.items()})
    def __sub__(self, o): return self + (-lift(o))
    def __rsub__(self, o): return lift(o) - self
    def __mul__(self, o):
        if isinstance(o, (int, F)): return P({k: c*o for k, c in self.d.items()} if o else {})
        r = {}
        for k, c in self.d.items():
            for l, g in o.d.items():
                m = tuple(x+y for x, y in zip(k, l)); r[m] = r.get(m, 0) + c*g
        return P({k: c for k, c in r.items() if c})
    __rmul__ = __mul__
    def __eq__(self, o): return not (self - lift(o)).d
def lift(x): return x if isinstance(x, P) else P({(0,)*NV: F(x)} if x else {})
def var(c): return P({tuple(int(i == IX[c]) for i in range(NV)): F(1)})
s, t, e, a, b, n = (var(c) for c in 'steabn')
_pw = {}
def power(q, k):
    key = tuple(sorted(q.d.items())); tab = _pw.setdefault(key, [lift(1)])
    while len(tab) <= k: tab.append(tab[-1]*q)
    return tab[k]
def sub(p, **m):
    """simultaneous substitution variable -> polynomial"""
    idx = [(IX[c], lift(q)) for c, q in m.items()]; groups = {}
    for k, c in p.d.items():
        ex = tuple(k[i] for i, _ in idx); r = list(k)
        for i, _ in idx: r[i] = 0
        g = groups.setdefault(ex, {}); r = tuple(r); g[r] = g.get(r, 0) + c
    out = P()
    for ex, g in groups.items():
        f = lift(1)
        for (i, q), x in zip(idx, ex): f = f*power(q, x)
        out = out + P(g)*f
    return out
def integ(p, v, lo, hi):
    i = IX[v]
    A = P({k[:i]+(k[i]+1,)+k[i+1:]: c/(k[i]+1) for k, c in p.d.items()})
    return sub(A, **{v: hi}) - sub(A, **{v: lo})
def diff(p, v):
    i = IX[v]
    return P({k[:i]+(k[i]-1,)+k[i+1:]: c*k[i] for k, c in p.d.items() if k[i]})

# ---------- the evolution equations ----------
def E(X, cr=1, cv=1):
    """added term E: int db int_s^w da [cr X(a,w,b) - cv X(s,w,b)], w = t-e+b, b from e-t+s to e"""
    w = t - e + b
    H = cr*integ(sub(X, s=a, t=w, e=b), 'a', s, w) - cv*((w - s)*sub(X, t=w, e=b))
    return integ(H, 'b', e - t + s, e)
def UV(K, lo=None):
    lo = s if lo is None else lo
    return integ(integ(K, 'b', a, e - t + a), 'a', lo, t) + integ(integ(K, 'b', a, e), 'a', t, e)
def IR(L): return integ(integ(L, 'b', a, e - t + a), 'a', 0, s)
def large_nc(N, wG, w2):
    """eqs. (11) of arXiv:2304.06161, G0 = 0, G2_0 = 1, plus weights of E in the two neighbour equations"""
    G, Gm, G2, Gm2 = [P()], [P()], [lift(1)], [lift(1)]
    for _ in range(N):
        K = sub(Gm[-1] + 3*sub(G[-1], s=t) + 2*sub(G2[-1], s=t) + 2*Gm2[-1], t=a, e=b)
        gm = UV(K); gm2 = 2*IR(sub(G[-1] + 2*G2[-1], s=a, e=b))
        if any(wG): gm = gm + E(Gm[-1], *wG)
        if any(w2): gm2 = gm2 + E(Gm2[-1], *w2)
        Gm.append(gm); Gm2.append(gm2); G.append(sub(gm, t=s)); G2.append(sub(gm2, t=s))
    return G, Gm, G2, Gm2
def large_ncnf(N, extra, ini=(0, 0, 1, 0)):
    """eqs. (10) of arXiv:2508.00195 with n = Nf/Nc symbolic, constant initial values ini = (G, Q, G2, Qt)"""
    g0, q0, k0, u0 = map(lift, ini)
    Q, Gb, G, Gt, G2, Gm2, Qt = q0, q0, g0, g0, k0, k0, u0
    outG2, outQt = [G2], [Qt]
    for _ in range(N):
        d = lambda x: sub(x, s=t)
        KQ = sub(2*d(G) + 2*Gt + d(Q) - Gb + 2*Gm2 + 2*d(G2), t=a, e=b)
        KG = sub(3*d(G) + Gt + 2*d(G2) + (2 - n*F(1,2))*Gm2 - n*F(1,4)*Gb - n*F(1,2)*d(Qt), t=a, e=b)
        LQ = sub(Q + 2*G2, s=a, e=b); LG = sub(G + 2*G2, s=a, e=b)
        gb = UV(KQ) + F(1,2)*UV(LQ, lo=lift(0)); gt = UV(KG) - n*F(1,4)*IR(LQ); gm2 = 2*IR(LG)
        if extra: gb, gt, gm2 = gb + E(Gb), gt + E(Gt), gm2 + E(Gm2)
        Qt = -sub(IR(LQ), t=s)
        Gb, Gt, Gm2 = gb, gt, gm2
        Q, G, G2 = sub(gb, t=s), sub(gt, t=s), sub(gm2, t=s)
        outG2.append(G2); outQt.append(Qt)
    return outG2, outQt
def laplace(p):
    """p(s, e=s+rho): coefficient table {(k,m): poly in n} of s^k rho^m/m!"""
    q = sub(p, e=s + e); r = {}
    for k, c in q.d.items():
        g = r.setdefault((k[0], k[2]), P()); g.d[nkey(k[5])] = c*factorial(k[2])
    return r

# ---------- 2x2 matrices over polynomials in n ----------
def mm(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] for j in (0,1)] for i in (0,1)]
def ma(A, B, c=1): return [[A[i][j] + c*B[i][j] for j in (0,1)] for i in (0,1)]
def ms(c, A): return [[c*A[i][j] for j in (0,1)] for i in (0,1)]
O2 = [[P(), P()], [P(), P()]]; I2 = [[lift(1), P()], [P(), lift(1)]]
def mat(*x): return [[lift(x[0]), lift(x[1])], [lift(x[2]), lift(x[3])]]
M0, M8, G0 = mat(4, -n, 1, F(1,2)), mat(2, n*F(-1,2), 1, 0), mat(1, 0, 0, F(1,2))
def meq(A, B): return all(A[i][j] == B[i][j] for i in (0,1) for j in (0,1))
def Yseries(N, shock):
    """octet factor Y=sum Y_k/w^(2k+1): BER w Y=1+Y'+M8 Y^2, shock wave w Y=1+(M8-1) Y^2"""
    Y = [I2]; C = ma(M8, I2, -1) if shock else M8
    for k in range(1, N):
        q = O2
        for i in range(k): q = ma(q, mm(Y[i], Y[k-1-i]))
        q = mm(C, q)
        if not shock: q = ma(q, ms(-(2*k-1), Y[k-1]))
        Y.append(q)
    return Y
def gamma_series(N, shock):
    """gamma(w-gamma)=M0-(4/w) G0 M8 Y, gamma=sum g_k/w^(2k+1)"""
    Y = Yseries(N, shock); g = []
    for k in range(N):
        q = M0 if k == 0 else ms(-4, mm(G0, mm(M8, Y[k-1])))
        for i in range(k): q = ma(q, mm(g[i], g[k-1-i]))
        g.append(q)
    return g
def scalar_series(N, shock):
    f = [1]; g = []
    for k in range(1, N): f.append(sum(f[i]*f[k-1-i] for i in range(k))*(1 if shock else 2) - (0 if shock else (2*k-1)*f[k-1]))
    for k in range(N): g.append((4 if k == 0 else -8*f[k-1]) + sum(g[i]*g[k-1-i] for i in range(k)))
    return f, g
def exp_matches(G2, Qt, g, N):
    """(G2,-Qt/2)^T = exp(gamma s)(1/w,0)^T, all powers of s, to order N"""
    pw = [{0: I2}]                                  # pw[k][i]: abar^i part of gamma^k
    for k in range(1, N+1):
        d = {}
        for i, A in pw[-1].items():
            for j, B in enumerate(g):
                if i + j + 1 <= N: d[i+j+1] = ma(d.get(i+j+1, O2), mm(A, B))
        pw.append(d)
    for i in range(1, N+1):
        for col, p, c in ((0, G2[i], 1), (1, Qt[i], F(-1,2))):
            L = laplace(p)
            for k in range(0, 2*i+1):
                want = pw[k][i][col][0]*F(1, factorial(k)) if k <= i and i in pw[k] else P()
                if not (c*L.get((k, 2*i-k), P()) == want): return False
    return True
def ode_holds(G2, Qt, shock, N, ini):
    """d(w-d) y1 = [M0-(4/w)G0 M8 Y] y1 + (1/w) diag(2,1/2)(c1,c2), y1=(G2,-Qt/2), c=(G0-n Qt0/4, Q0+Qt0/2).
    Coefficients are labelled (k,p) for s^k/w^p."""
    Y = Yseries(N, shock); M = [M0] + [ms(-4, mm(G0, mm(M8, Y[j]))) for j in range(N-1)]
    g0, q0, k0, u0 = map(lift, ini); y = []
    for i in range(N+1):
        d = {}
        for col, p, c in ((0, G2[i], F(1)), (1, Qt[i], F(-1,2))):
            for (k, m), v in laplace(p).items(): d.setdefault((k, m+1), [P(), P()])[col] = c*v
        y.append(d)
    for i in range(1, N+1):
        r = {}
        def acc(key, col, v): r[(key, col)] = r.get((key, col), P()) + v
        for (k, p), v in y[i].items():
            for col in (0, 1):
                if k: acc((k-1, p-1), col, k*v[col])
                if k > 1: acc((k-2, p), col, -k*(k-1)*v[col])
        for j in range(1, i+1):
            for (k, p), v in y[i-j].items():
                for col in (0, 1): acc((k, p+2*j-2), col, -(M[j-1][col][0]*v[0] + M[j-1][col][1]*v[1]))
        if i == 1: acc((0, 1), 0, -2*(g0 - F(1,4)*n*u0)); acc((0, 1), 1, -F(1,2)*(q0 + F(1,2)*u0))
        if any(v.d for v in r.values()): return False
    return True
def gg(G2): return [laplace(G2[i]).get((1, 2*i-1), P()) for i in range(1, len(G2))]
def num(p): return p.d.get((0,)*NV, F(0))

results = []
def claim(k, text, tests):
    ok = all(v for _, v in tests); results.append(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}")
    for name, v in tests: print(f"    [{'ok' if v else 'BAD'}] {name}")
    print(f"    time {time.time()-T0:.1f} s", flush=True)

BER = [4, 8, 56, 504, 4920, 50552]; SHW = [4, 8, 56, 496, 4824, 49552]
def main():
    # ---- 1 ----
    N = 6
    old = large_nc(N, (0,0), (0,0)); new = large_nc(N, (1,1), (1,1))
    v_old, v_new = [[num(x) for x in gg(r[2])] for r in (old, new)]
    t1 = [(f"published large-Nc shock-wave equations give {SHW}", v_old == SHW == scalar_series(N, True)[1]),
          (f"with E in both neighbour equations {BER}", v_new == BER == scalar_series(N, False)[1])]
    for name, wG, w2 in (("in Gamma only", (1,1), (0,0)), ("in Gamma2 only", (0,0), (1,1)), ("virtual part only", (0,1), (0,1)), ("weight 2 in Gamma only", (2,1), (0,0))):
        v = [num(x) for x in gg(large_nc(5, wG, w2)[2])]
        t1.append((f"negative control, term {name}: {[int(x) for x in v]} is not BER", v != BER[:5]))
    claim(1, "the added term E turns 496 into 504 and gives the BER coefficients through six loops", t1)
    # ---- 2 ----
    G, Gm, G2, Gm2 = new
    tau = t - s; okD = okP = okV = True
    D = [diff(x, 's') for x in Gm]; D2 = [diff(x, 's') for x in Gm2]
    dr = lambda p: diff(p, 'e'); dt = lambda p: diff(p, 't') + diff(p, 'e')   # at fixed (t,s) and at fixed rho=e-t
    h = [sub(dt(sub(x, s=t)), t=s, e=e - t + s) for x in G2]                   # d/ds G2(s,s+rho), rho=e-t
    gauss = lambda k: F((-1)**k, 2**k*factorial(k))*power(tau, 2*k)
    for i in range(N+1):
        okD &= D2[i] == sum((gauss(k)*h[i-k] for k in range(i+1)), P())
        if i:
            q = dt(D[i]) + tau*D[i-1]
            okP &= dr(q) - dt(q) == D[i-1] + 2*D2[i-1]
    # operator algebra, as polynomial identities in all symbols: d/ds acts as g, kappa=k, y=(y1,y2), R generic
    w, g, k, x, y1, y2, r1, r2, r3, r4 = (var(c) for c in 'wgkxyzABCD'); half = F(1,2)
    # large Nc: G=(w g/2-2)G2, h=g G2, v0=(g-w)G, v1=(w-k)(v0+2h). Times w kappa/2, so no denominators.
    Gs = half*w*g - 2; v0 = (g-w)*Gs
    okA = w*(g-w)*Gs + 4*Gs + 4 - (w-k)*(v0 + 2*g) == half*w*k*(g*(g-w) + 4) - 4
    # large Nc&Nf: same with matrices
    mv = lambda A, u: [A[0][0]*u[0]+A[0][1]*u[1], A[1][0]*u[0]+A[1][1]*u[1]]; R = [[r1, r2], [r3, r4]]
    gv = [half*w*g*y1 - 2*y1, -w*g*y2 - 2*y1]                                   # (G,Q)
    Ph = [w*gv[0] - F(1,4)*n*w*y2, w*gv[1] + half*w*y2]; v0 = [g*gv[i] - Ph[i] for i in (0,1)]
    v1 = mv(R, [v0[i] + 2*g*y1 for i in (0,1)])
    Kd = [4*gv[0] - F(1,4)*n*gv[1] + (4-half*n)*y1 - half*n*y2, 4*gv[0] + 4*y1]
    rs = [(g-w)*Ph[i] - v1[i] + Kd[i] + (half*(gv[1]+2*y1) if i else 0) for i in (0,1)]
    Zy = [half*y1*g*(g-w) + 2*y1 + F(1,4)*n*y2, -y2*g*(g-w) + 2*y1 - half*y2]
    kZ = [w*Zy[i] - mv(R, Zy)[i] for i in (0,1)]; By = [4*y1 + half*n*y2, 4*y1]
    okB = all(rs[i] == w*kZ[i] - By[i] for i in (0,1))
    # similarity, times w, for any Y=k+x M8: sigma^-1 S Y S^-1 B - w sigma^-1 N = T(4 G0 M8 Y - w M0)T^-1
    Yg = ma(ms(k, I2), ms(x, M8))
    L = mm(mat(2,0,0,-1), mm(mat(1,0,0,2), mm(Yg, mm(mat(1,0,0,half), mat(4, half*n, 4, 0)))))
    rhs = ma(ms(4, mm(G0, mm(M8, Yg))), ms(w, M0), -1)
    okS = meq(ma(L, ms(w, mat(4, half*n, -2, half)), -1), mm(mat(1,0,0,-2), mm(rhs, mat(1,0,0,-half))))
    Cm = mat(1, n*F(-1,4), 2, -1)
    okC = meq(Cm, mm(mat(1,0,0,2), mm(ma(M8, I2, -1), mat(1,0,0,F(1,2))))) and all(Cm[i][0]*2 + Cm[i][1]*2 == (2 - n*F(1,2), lift(2))[i] for i in (0,1))
    # Riccati relation R = w - S Y^-1 S^-1 solves w R = C + R' + R^2 (series to order 10)
    M = 10; Y = Yseries(M, False); Yi = [I2]
    for k in range(1, M):
        q = O2
        for i in range(k): q = ma(q, mm(Yi[i], Y[k-i]), -1)
        Yi.append(q)
    Rk = [ms(-1, mm(mat(1,0,0,2), mm(Yi[k+1], mat(1,0,0,F(1,2))))) for k in range(M-1)]; okR = True
    for k in range(M-1):
        q = Cm if k == 0 else ms(-(2*k-1), Rk[k-1])
        for i in range(k): q = ma(q, mm(Rk[i], Rk[k-1-i]))
        okR &= meq(q, Rk[k])
    claim(2, "the lemmas of the all-order proof hold", [
        ("Gaussian lemma for d_s Gamma2 on the exact iterates, orders 0 to 6", okD),
        ("differential equation for d_s Gamma on the exact iterates, orders 1 to 6", okP),
        ("elimination at large Nc gives gamma(w-gamma)=4-8/(w kappa), polynomial identity", okA),
        ("elimination at large Nc and Nf gives w kappa Z y = B y, polynomial identity", okB),
        ("similarity transformation to the BER matrices, polynomial identity", okS),
        ("C = S(M8-1)S^-1 and c = C(2,2) for every n", okC),
        ("kappa = S Y^-1 S^-1 solves the Riccati equation, 9 orders, every n", okR)])
    # ---- 3 ----
    N3 = 5; o2, oq = large_ncnf(N3, False); n2, nq = large_ncnf(N3, True); gB, gS = gamma_series(N3, False), gamma_series(N3, True)
    sets = [(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1), (2,-3,5,7)]; N4 = 5      # five loops: with G2=Qt=0 at the start the octets differ first there
    new_i, old_i = [[large_ncnf(N4, x, q) for q in sets] for x in (True, False)]
    four = lambda c0, c1, c2: lift(F(c0,4)) + F(c1,4)*n + F(c2,4)*n*n
    claim(3, "with quarks the added term gives the BER 2x2 anomalous dimension matrix, five loops, every Nf/Nc", [
        ("published equations equal exp(gamma s) with the shock-wave octet, five loops", exp_matches(o2, oq, gS, N3)),
        ("four-loop gamma_GG published = (1984-549n+20n^2)/4", gg(o2)[3] == four(1984, -549, 20)),
        ("completed equations equal exp(gamma s) with the BER matrix, five loops, both components", exp_matches(n2, nq, gB, N3)),
        ("four-loop gamma_GG completed = (2016-557n+20n^2)/4", gg(n2)[3] == four(2016, -557, 20)),
        ("constant initial values (Theorem 3), five loops: BER matrix plus a source without s, five choices", all(ode_holds(*r, False, N4, q) for r, q in zip(new_i, sets))),
        ("the same for the published equations with the shock-wave octet", all(ode_holds(*r, True, N4, q) for r, q in zip(old_i, sets))),
        ("negative controls: the two crossed combinations fail for every choice", not any(ode_holds(*r, True, N4, q) for r, q in zip(new_i, sets)) and not any(ode_holds(*r, False, N4, q) for r, q in zip(old_i, sets))),
        ("negative control: published equations do not match BER", not exp_matches(o2, oq, gB, N3)),
        ("published equations do match BER through three loops", exp_matches(o2, oq, gB, 3))])
    # ---- 4 ---- exact amplitudes, X^(2k) coefficients as x -> 0, y=-1-x, Laurent series [x^-1, x^0]
    def lau(num_, xpow, ypow):
        """num_(x,y) dict {(i,j):c} times x^-xpow y^-ypow, coefficients of x^-1 and x^0"""
        out = {-1: F(0), 0: F(0)}
        for (i, j), c in num_.items():
            for o in out:
                r = o - i + xpow; q = j - ypow                      # y^q=(-1)^q(1+x)^q, coefficient of x^r
                if r >= 0:
                    bc = F(1)
                    for z in range(r): bc = bc*F(q - z, z + 1)
                    out[o] += c*(1 if q % 2 == 0 else -1)*bc
        return out
    plus = lambda *L: {o: sum(l[o] for l in L) for o in (-1, 0)}
    tree = {'mm': lau({(0,0): F(-1)}, 1, 0), 'mp': lau({(0,2): F(-1)}, 1, 0)}
    one = {'mm': lau({(0,0): F(-1,2)}, 1, 0), 'mp': lau({(0,0): F(-1,2), (1,1): F(1), (2,2): F(-1,2)}, 1, 2)}
    two = {'mm': plus(lau({(2,0): F(1,12), (0,2): F(6,12), (1,1): F(-3,12)}, 0, 0), lau({(0,3): F(1,8), (1,2): F(-3,8), (2,1): F(6,8)}, 1, 0)),
           'mp': plus(lau({(0,0): F(-3,24), (2,0): F(-3,24)}, 1, 0), lau({(0,0): F(2,24), (2,0): F(2,24)}, 0, 2))}
    c1 = {'mm': lau({}, 0, 0), 'mp': plus(lau({(1,0): F(1,2)}, 0, 2), lau({(0,0): F(-1,4)}, 0, 0))}
    c2 = {'mm': lau({(2,0): F(2,24), (1,1): F(-6,24), (0,2): F(3,24)}, 0, 0), 'mp': lau({(0,0): F(-3,48), (2,0): F(-3,48)}, 0, 2)}
    H = [z['mm'][-1]/tree['mm'][-1] for z in (tree, one, two)]; Hp = [z['mp'][-1]/tree['mp'][-1] for z in (tree, one, two)]
    odd = [z['mp'][0] - z['mm'][0] for z in (tree, one, two)]
    r0 = odd[0]; r1 = odd[1] - r0*H[1]; r2 = odd[2] - r1*H[1] - r0*H[2]
    beta = 2*r1; alpha = r0 - beta; f2 = r2*24/beta                     # odd/H = alpha + beta(1+L^2/2+f2 L^4/24)
    YB, YS = Yseries(3, False), Yseries(3, True)
    oct_ = lambda Y: [mm(M8, Y[k])[0][0]*F(1,2) for k in range(3)]
    def nf_pred(Y):
        o = oct_(Y); lin = [p.d.get(nkey(1), F(0)) for p in o]; return beta*lin[1]/2, beta*(lin[2]/24 + lin[1]/2*H[1])
    n1, n2_ = c1['mp'][0]-c1['mm'][0], c2['mp'][0]-c2['mm'][0]
    print("    amplitude: H =", *map(str, H), " odd/H =", r0, r1, r2, " f2 =", f2, " Nf:", n1, n2_, " predictions BER", *map(str, nf_pred(YB)), " shock", *map(str, nf_pred(YS)))
    claim(4, "under assumptions (A1), (A2) of proof.md the two-loop gg->gg amplitude gives f2 = 1, in agreement with the BER octet input (this program tests the arithmetic, not A1, A2)", [
        ("leading power is helicity independent, H = 1+L^2/2+L^4/8", H == Hp == [1, F(1,2), F(1,8)]),
        ("odd part over H = -2+L^2+L^4/12", (r0, r1, r2) == (-2, 1, F(1,12))),
        ("second octet coefficient f2 = 1 (BER)", f2 == scalar_series(3, False)[0][2] == 1),
        ("negative control: the coefficient 2 of the shock-wave formula is a different number", f2 != scalar_series(3, True)[0][2] == 2),
        ("Nf part, one loop: -1/4 in the amplitude and in both approaches", n1 == nf_pred(YB)[0] == nf_pred(YS)[0] == F(-1,4)),
        ("Nf part, two loops: -3/16 in the amplitude and in BER", n2_ == nf_pred(YB)[1] == F(-3,16)),
        ("negative control: the shock-wave formula read as an octet amplitude would give -5/24", nf_pred(YS)[1] == F(-5,24) != n2_)])
    # ---- 5 ---- octet functions in rapidity space, f=sum f_k y^(2k)/(2k)!
    K = 12; fB, fS = scalar_series(K, False)[0], scalar_series(K, True)[0]
    conv = lambda f, k: sum(f[i]*f[k-i] for i in range(k+1))              # coefficient of y^(2k+1)/(2k+1)! in f*f
    miss = [conv(fB, k) - (2*k+1)*fB[k] for k in range(K-1)]               # int_0^y du[f(u)f(y-u)-f(y)]
    vol = -E(lift(1), 0, 1)
    claim(5, "the two octet equations differ by a real-minus-virtual term, and E has the same form", [
        ("BER octet function is cosh y, shock wave I1(2y)/y (Catalan numbers)", fB == [1]*K and fS == [comb(2*k, k)//(k+1) for k in range(K)]),
        ("f_BER' - f*f = int_0^y du[f(u)f(y-u)-f(y)] through y^21", all(fB[k+1] - conv(fB, k) == miss[k] for k in range(K-1))),
        ("its first term is -y^3/6, which lowers f2 from 2 to 1", miss[0] == 0 and miss[1] == -1),
        ("area of the region of E is (s21-s10)^2/2 and does not depend on eta'", vol == F(1,2)*power(t - s, 2)),
        ("E vanishes on an amplitude that does not depend on the dipole size", all(E(q) == P() for q in (lift(1), t, e*t, e*e*t))),
        ("effect in formula (1.1) at four loops: -8 (f2_BER - f2_shock) = 504-496", -8*(fB[2]-fS[2]) == 8 == 504-496)])
    # ---- 6 ---- intercepts by exact sign changes
    p = lambda w: (w*w)**2 - 17*w*w + 48                                    # w^2 = 16-32/(w^2-1)
    # shock wave: phi=(16-w^2)w/32, w phi = 1+phi^2
    q = lambda w: 1 + ((16-w*w)*w/32)**2 - w*(16-w*w)*w/32
    br = lambda f, lo, hi: f(F(lo))*f(F(hi)) < 0
    # BER: w^2 solves u^2-17u+48=0, increasing for u>17/2, so the bracketed root is the largest one.
    ber_top = F('3.66393')**2 > F(17, 2)
    # shock wave, q=1+phi^2-w phi. For w>=4, phi<=0 and q>=1. On [3.66,4] phi>=0 decreases, and
    # q'=(-phi')(w-2phi)-phi is at least its value at 3.66, since -phi', w-2phi and -phi all increase.
    a0 = F('3.66'); ph = (16-a0*a0)*a0/32; dph = (3*a0*a0-16)/32
    shw_top = dph > 0 and a0 - 2*ph > 0 and dph*(a0-2*ph) - ph > 0 and q(F('3.66074')) < 0 < q(F('3.66075'))
    phi_small = (16 - F('3.66074')**2)*F('3.66074')/32 < 1
    claim(6, "intercepts of the two treatments", [
        ("BER branch point sqrt((17+sqrt(97))/2) in (3.66393, 3.66394)", br(p, '3.66393', '3.66394')),
        ("shock-wave branch point in (3.66074, 3.66075), on the perturbative branch phi<1", br(q, '3.66074', '3.66075') and phi_small),
        ("no larger real root of the BER condition (proof by monotonicity)", ber_top),
        ("no larger real root of the shock-wave condition (proof by monotonicity)", shw_top),
        ("negative control: the BER bracket is not a root of the shock-wave condition", not br(q, '3.66393', '3.66394'))])
    ok = all(results) and len(results) == 6
    print("ALL CLAIMS PASS" if ok else "SOME CLAIM FAILED"); return 0 if ok else 1
sys.exit(main())
