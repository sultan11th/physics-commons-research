#!/usr/bin/env python3
"""Checker for the closed-form Lax operator of the double golden chain.
Run: python3 -I verify.py   (needs sympy and mpmath). Prints one line CLAIM n: PASS/FAIL per claim.
Strings: P = up, N = down. An entry "out<in" of the checked Lax operator acts on the four sites (a b c j)."""
import itertools, random, sys, time
from fractions import Fraction
import mpmath as mp
import sympy as sp
from sympy import ZZ, field
T0 = time.time(); RES = {}
random.seed(20241225)

# ---------------------------------------------------------------- the closed form
E = {
 'PPNP<PPPP': ("-(z**2-1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)/(2*z*q)", "z*(z**2-1)**2/(2*q)"),
 'PNPP<PPPP': ("-(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2-u+z**4-z**2)/(2*z*(z**2-1)*(z**2+1))", "-z*(z**2-1)/(2*(z**2+1))"),
 'PPPN<PPPN': ("-(u*z**4-4*u*z**2+u+z**2-2)/2", "-z**2*(z**2-1)/(2*(2*u*z**2-z**2+1))"),
 'PNPN<PPPN': ("(-2*u**3*z**6+8*u**3*z**4+2*u**3*z**2+u**2*z**10-5*u**2*z**8+6*u**2*z**6-4*u**2*z**4+5*u**2*z**2+u**2+2*u*z**8-7*u*z**6+5*u*z**4-u*z**2+u+z**6-2*z**4+z**2)/(2*z*q)",
               "-z*(z**2-1)*(u*z**4-2*u*z**2-u+z**2-1)/(2*q)"),
 'PNPP<PPNP': ("(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2-u+z**4-z**2)/(2*(z**2-1)*(z**2+1))", "z**2*(z**2-1)/(2*(z**2+1))"),
 'PPPP<PNPP': ("-(2*u**2*z**8-8*u**2*z**6-2*u**2*z**4-u*z**8+6*u*z**6-4*u*z**4-u-z**6+2*z**4-z**2)/(2*z*(z**2-1)*(z**2+1))", "-z*(z**2-1)/(2*(z**2+1))"),
 'PNPP<PNPP': ("(2*u*z**2-z**2+1)*(u*z**6-4*u*z**4-u*z**2+z**4-2*z**2-1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)/(2*z**2*(z**2-1)**2*(z**2+1))",
               "(u*z**8-3*u*z**6-u*z**4-u*z**2+z**6-z**4+z**2-1)/(2*(z**2-1)*(z**2+1))"),
 'PPPN<PNPN': ("(u**2*z**10-6*u**2*z**8+6*u**2*z**6+6*u**2*z**4+u**2*z**2+2*u*z**8-8*u*z**6+3*u*z**4+2*u*z**2+u+z**6-2*z**4+z**2)/(2*z*(z**2-1)*(z**2+1))",
               "z*(z**2-1)**2*(u*z**2+1)/(2*(z**2+1)*(2*u*z**2-z**2+1))"),
 'PNPN<PNPN': ("(-4*u**2*z**8+14*u**2*z**6-2*u**2*z**2+u*z**10-3*u*z**8-6*u*z**6+8*u*z**4+u*z**2-u+z**8-z**6-z**4+z**2)/(2*z**2*(z**2-1)**2)", "-(z**2-1)/2"),
}
QDEN = "(u**2*z**6-4*u**2*z**4-u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+2*z**2-1)"
E = {k: (a.replace('q', QDEN), b.replace('q', QDEN)) for k, (a, b) in E.items()}
TRIV = {'PPPP<PPPP': "1+u*(z**2-1+2*z**2/(1-z**2))", 'PPPP<PPNP': "z*u", 'PPNP<PPNP': "u*0+1", 'PPNP<PNPP': "u",
        'NPPP<NPPP': "u*0+1", 'NPNP<NPNP': "u*0+1", 'NPPN<NPPN': "u*0+1"}
DS = "(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z**2-1)**3)"
code = {k: tuple(compile(x, k, 'eval') for x in v) for k, v in E.items()}
tcode = {k: compile(v, k, 'eval') for k, v in TRIV.items()}; dcode = compile(DS, 'D', 'eval')
def strs(n): return [s for s in map(''.join, itertools.product('PN', repeat=n)) if 'NN' not in s]
def ringS(n): return [s for s in strs(n) if not s[0] == 'N' == s[-1]]
S4 = strs(4); NINE = list(E)

# ---------------------------------------------------------------- finite field class and exact point evaluation
p = 2**61 - 1
class M:                                   # integers mod p
    __slots__ = 'v'
    def __init__(s, v): s.v = v % p
    def __add__(s, o): return M(s.v + (o.v if isinstance(o, M) else o))
    __radd__ = __add__
    def __neg__(s): return M(-s.v)
    def __sub__(s, o): return M(s.v - (o.v if isinstance(o, M) else o))
    def __rsub__(s, o): return M(o - s.v)
    def __mul__(s, o): return M(s.v * (o.v if isinstance(o, M) else o))
    __rmul__ = __mul__
    def __pow__(s, n): return M(pow(s.v, n, p))
    def __truediv__(s, o): return M(s.v * pow(o.v if isinstance(o, M) else o, -1, p))
    def __rtruediv__(s, o): return M(o * pow(s.v, -1, p))
def sqrtp(a): r = pow(a.v, (p + 1) // 4, p); return M(r) if r * r % p == a.v else None
def lax_at(u, z, s):
    env = {'u': u, 'z': z}; d = {k: eval(c, env) for k, c in tcode.items()}
    d.update({k: eval(a, env) + eval(b, env) * s for k, (a, b) in code.items()}); return d
def rndpoint(z=None):
    """random z,u,v mod p with D(u), D(v) squares and a random choice of each root"""
    while 1:
        zz = z or M(random.randrange(2, p)); u, v = M(random.randrange(p)), M(random.randrange(p))
        su, sv = (sqrtp(eval(dcode, {'u': w, 'z': zz})) for w in (u, v))
        if su and sv: return zz, u, v, su * random.choice((1, -1)), sv * random.choice((1, -1))
A3 = strs(3)
def tmatrix(L4, n):
    """transfer matrix tr_abc[L_n ... L_1] mod p, as dict in -> {out: value}, all inputs of n spins"""
    step = {}
    for k, v in L4.items():
        o, i = k.split('<'); step.setdefault((i[:3], i[3]), []).append((o[1:], o[0], v.v))
    T = {}
    for s in ringS(n):
        tot = {}
        for a0 in A3:
            cur = {(a0, ''): 1}
            for ch in s:
                nxt = {}
                for (a, out), w in cur.items():
                    for a2, o, v in step.get((a, ch), ()):
                        nxt[a2, out + o] = (nxt.get((a2, out + o), 0) + w * v) % p
                cur = nxt
            for (a, out), w in cur.items():
                if a == a0: tot[out] = (tot.get(out, 0) + w) % p
        T[s] = {o: w for o, w in tot.items() if w}
    return T
def mul(A, B):                              # A after B
    R = {}
    for i, c in B.items():
        r = {}
        for m, w in c.items():
            for o, v in A[m].items(): r[o] = (r.get(o, 0) + v * w) % p
        R[i] = {o: v for o, v in r.items() if v}
    return R

# ================================================================ CLAIM 1: ansatz, Taylor data, uniqueness
def claim1():
    ok = True
    F, Z = field('z', ZZ); u, z = sp.symbols('u z'); KMAX = 10
    def ser(e):
        n, d = sp.fraction(sp.together(sp.sympify(e))); P = lambda q: [F.from_expr(c) for c in sp.Poly(q, u).all_coeffs()[::-1]] + [F(0)] * (KMAX + 3)
        a, b = P(n), P(d); r = []
        for k in range(KMAX + 1): r.append((a[k] - sum((b[j] * r[k - j] for j in range(1, k + 1)), F(0))) / b[0])
        return r
    d = ser(DS); ok &= d[0] == 1; s = [F(1)]
    for n in range(1, KMAX + 1): s.append((d[n] - sum((s[k] * s[n - k] for k in range(1, n)), F(0))) / 2)
    C = {k: ser(v) for k, v in TRIV.items()}
    for k, (A, B) in E.items():
        a, b = ser(A), ser(B); C[k] = [a[n] + sum((b[i] * s[n - i] for i in range(n + 1)), F(0)) for n in range(KMAX + 1)]
    # density h of the problem, as entries
    a, b, c = 2*Z**2/(1-Z**2), -(1+Z**2)/Z, (1-7*Z**4+2*Z**6)/(Z**2*(Z**2-1)); one = F(1)
    h = {'PPPP<PPPP': Z**2-1+a, 'PPPP<PPNP': Z, 'PPNP<PPPP': Z, 'PNPP<PPPP': b+Z, 'PPPP<PNPP': b+Z, 'PPNP<PNPP': one, 'PNPP<PPNP': one,
         'PNPP<PNPP': c, 'PPPN<PPPN': Z**2-1, 'PNPN<PPPN': b, 'PPPN<PNPN': b, 'PNPN<PNPN': c}
    # the same density built from the Pauli matrices of the problem statement, exact at z=3 and z=5/7, compared on allowed strings
    for z0 in (sp.Integer(3), sp.Rational(5, 7)):
        Xp, Yp, Pp, Np, I2 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, 0), sp.diag(0, 1), sp.eye(2); kr = lambda *m: sp.kronecker_product(*m)
        A0, B0, C0 = 2*z0**2/(1-z0**2), -(1+z0**2)/z0, (1-7*z0**4+2*z0**6)/(z0**2*(z0**2-1))
        full = kr(Pp, Xp, Xp, Pp)/2+kr(Pp, Yp, Yp, Pp)/2+z0*(kr(Pp, Xp, Pp, Pp)+kr(Pp, Pp, Xp, Pp))+A0*kr(Pp, Pp, Pp, Pp)+kr(Pp, B0*Xp+(z0**2-1)*Pp+C0*Np, Pp, I2)
        ps = list(map(''.join, itertools.product('PN', repeat=4)))
        for i, o in enumerate(ps):
            for j, t in enumerate(ps):
                if o in S4 and t in S4: ok &= sp.simplify(full[i, j]-(h[o+'<'+t].as_expr().subs(z, z0) if o+'<'+t in h else 0)) == 0
                elif t in S4: ok &= sp.simplify(full[i, j]) == 0
    ok &= all(C[k][0] == (1 if k.split('<')[0] == k.split('<')[1] else 0) for k in C)
    ok &= all(C[k][1] == h.get(k, F(0)) for k in C) and set(h) <= set(C)
    ok &= all(C[k][n] == 0 for k in TRIV for n in range(2, KMAX + 1))
    w = Z**2 - 1
    e155 = {'PPNP<PPPP': Z, 'PNPP<PPPP': -Z*(Z**2-3)/w, 'PPPN<PPPN': (Z**4+Z**2)/w, 'PNPN<PPPN': (-Z**5+Z**3+2*Z)/w, 'PNPP<PPNP': Z**2*(Z**2-3)/w,
            'PPPP<PNPP': 2*Z/w, 'PNPP<PNPP': (Z**8-8*Z**6+15*Z**4-4)/w**2, 'PPPN<PNPN': (-Z**5+Z**3+2*Z)/w, 'PNPN<PNPN': (Z**2-3)*(Z**6-4*Z**4+1)/w**2}
    ok &= all(C[k][2] == e155[k] for k in NINE)
    print('  regular, linear term h, trivial entries linear, k=2 equals the published coefficients:', ok)
    # uniqueness: O -> [Q2, sum_j O_j] is injective on the nine operators, ring of 6 sites
    n = 6; S = ringS(n); den = Z**2*(Z**2-1)
    def tot(op, one):
        R = {}
        for s_ in S:
            for j in range(n):
                i = ''.join(s_[(j+m) % n] for m in range(4))
                for k, v in op.items():
                    o, ii = k.split('<')
                    if ii == i:
                        t = list(s_)
                        for m in range(4): t[(j+m) % n] = o[m]
                        t = ''.join(t); R[t, s_] = R.get((t, s_), 0*one) + v
        return R
    H = tot({k: v*den for k, v in h.items()}, F(1)); byc, byr = {}, {}
    for (i, j), v in H.items(): byc.setdefault(j, []).append((i, v)); byr.setdefault(i, []).append((j, v))
    rows = {}
    for q, k in enumerate(NINE):
        for (i, j), v in tot({k: 1}, 1).items():
            for m, x in byc.get(i, []): rows.setdefault((m, j), [F(0)]*9)[q] += x*v
            for m, x in byr.get(j, []): rows.setdefault((i, m), [F(0)]*9)[q] -= x*v
    rows = sorted({tuple(r) for r in rows.values() if any(r)}, key=str); g = None; rng = random.Random(1)
    def det(m):
        m = [list(r) for r in m]; D_ = F(1)
        for i in range(9):
            piv = next((r for r in range(i, 9) if m[r][i]), None)
            if piv is None: return F(0)
            if piv != i: m[i], m[piv] = m[piv], m[i]; D_ = -D_
            D_ *= m[i][i]
            for r in range(i+1, 9):
                if m[r][i]:
                    f = m[r][i]/m[i][i]; m[r] = [x - f*y if y else x for x, y in zip(m[r], m[i])]
        return D_
    for _ in range(60):
        dt = det(rng.sample(rows, 9))
        if dt: assert dt.denom.is_ground; g = dt.numer if g is None else g.gcd(dt.numer)
    fac = {str(f.as_expr()) for f, _ in g.factor_list()[1]}; ok2 = fac <= {'z', 'z - 1', 'z + 1'}
    print('  gcd of 9x9 minors (6 sites) has only the factors', sorted(fac), '-> unique for every z except 0, 1, -1:', ok2)
    # the order-by-order conditions through u^10 at exact rational z
    ok3 = True
    def cond(z0, bump):
        n = 6; pe = lambda P: sum((Fraction(int(co))*z0**k[0] for k, co in P.terms()), Fraction(0)); ev = lambda f: pe(f.numer)/pe(f.denom)
        c = {k: [ev(x) for x in C[k]] for k in C}
        if bump: c['PNPN<PNPN'][7] += 1
        st = {}
        for k, v in c.items(): o, i = k.split('<'); st.setdefault((i[:3], i[3]), []).append((o[1:], o[0], v))
        t = {}
        for s_ in ringS(n):
            for a0 in A3:
                cur = {(a0, ''): [Fraction(1)] + [Fraction(0)]*KMAX}
                for ch in s_:
                    nx = {}
                    for (a_, out), w_ in cur.items():
                        for a2, o, v in st.get((a_, ch), ()):
                            r = nx.setdefault((a2, out+o), [Fraction(0)]*(KMAX+1))
                            for i_, x in enumerate(w_):
                                if x:
                                    for j_ in range(KMAX+1-i_):
                                        if v[j_]: r[i_+j_] += x*v[j_]
                    cur = nx
                for (a_, out), w_ in cur.items():
                    if a_ == a0: r = t.setdefault((out, s_), [Fraction(0)]*(KMAX+1)); t[out, s_] = [x+y for x, y in zip(r, w_)]
        H = tot({k: ev(v) for k, v in h.items()}, Fraction(1)); bad = {}
        hc, hr = {}, {}
        for (i, j), v in H.items(): hc.setdefault(j, []).append((i, v)); hr.setdefault(i, []).append((j, v))
        for (i, j), w_ in t.items():
            for m, x in hc.get(i, []): bad[m, j] = [q+x*y for q, y in zip(bad.get((m, j), [0]*(KMAX+1)), w_)]
            for m, x in hr.get(j, []): bad[i, m] = [q-x*y for q, y in zip(bad.get((i, m), [0]*(KMAX+1)), w_)]
        return [k for k in range(KMAX+1) if any(v[k] for v in bad.values())]
    for z0 in (Fraction(3), Fraction(5, 7), Fraction(-11, 4)): ok3 &= cond(z0, False) == []
    ctl = cond(Fraction(3), True); print('  [Q2,t] vanishes exactly through u^10 at z=3, 5/7, -11/4:', ok3, '| control with one coefficient of u^7 changed fails first at order', ctl[:1])
    return ok and ok2 and ok3 and ctl[:1] == [7]

# ================================================================ CLAIM 2: commutation tests, exact mod p
def claim2():
    ok = True
    for n in (4, 5, 6, 7, 8, 9):
        for _ in range(2 if n < 9 else 1):
            z, u, v, su, sv = rndpoint(); A, B = tmatrix(lax_at(u, z, su), n), tmatrix(lax_at(v, z, sv), n)
            ok &= all(o in A for T in (A, B) for c in T.values() for o in c) and mul(A, B) == mul(B, A)
    z, u, v, su, sv = rndpoint(); L_ = lax_at(v, z, sv); L_['PNPP<PNPP'] = L_['PNPP<PNPP'] + 1
    A, B = tmatrix(lax_at(u, z, su), 6), tmatrix(L_, 6); ctl = mul(A, B) != mul(B, A)
    print('  [t(u),t(v)]=0 exactly mod 2^61-1 at random (u,v,z), 4 to 9 sites:', ok, '| control with one wrong entry does not commute:', ctl)
    return ok and ctl

# ================================================================ CLAIM 3: ABF operators, Yang-Baxter, GLL with explicit G
class ABF:
    def __init__(s, q): s.q = mp.mpc(q); s.l = mp.pi/5; s.h1, s.h2 = s.h(s.l), s.h(2*s.l); s.r = mp.sqrt(s.h1*s.h2)
    def h(s, x): return mp.jtheta(1, x, s.q)
    def el(s, l, b, r, d, x):
        if l == 'P' == r: return s.h(x)/s.r if b != d else s.h(2*s.l+(x if b == 'P' else -x))/s.h2
        return 0 if 'N' in (b, d) else s.h(s.l+(x if l == r else -x))/s.h1
    def X(s, i, x, n):
        S = strs(n); J = {t: k for k, t in enumerate(S)}; R = mp.zeros(len(S))
        for t in S:
            for d in 'PN':
                o = t[:i-1]+d+t[i:]
                if o in J: R[J[o], J[t]] = s.el(t[i-2], t[i-1], t[i], d, x)
        return R
def claim3():
    mp.mp.dps = 40; ok = True; eps = mp.mpf(10)**-30; rc = lambda: mp.mpc(random.uniform(-1, 1), random.uniform(-.5, .5)); worst = 0
    # constant check in the proof of Yang-Baxter: a=b=pi/5, k^2=h(pi/5)/h(2pi/5) a free symbol
    k = sp.symbols('k', positive=True)
    val = {1: dict(m=0, n=1/k**2, M=[[1, k], [k, k**2]]), 2: dict(m=-1, n=1/k**2, M=[[k**2, 1/k], [1/k, 0]])}
    def Xk(i, j):
        R = sp.zeros(8)
        for t in S4:
            l, b, r = t[i-2:i+1]
            for e, d in enumerate('PN'):
                o = t[:i-1]+d+t[i:]
                if o in S4: R[S4.index(o), S4.index(t)] = val[j]['M'][e]['PN'.index(b)] if l == 'P' == r else (0 if 'N' in (b, d) else val[j]['n' if l == r else 'm'])
        return R
    ybe0 = sp.simplify(Xk(2, 1)*Xk(3, 2)*Xk(2, 1)-Xk(3, 1)*Xk(2, 2)*Xk(3, 1)) == sp.zeros(8)
    for q in (mp.mpf('0.1'), mp.mpc('.2', '.3'), mp.mpc('-.35', '.1')):
        A = ABF(q); s = mp.pi/2; a, b, x, y = rc(), rc(), rc(), rc(); X = lambda i, w, n=4: A.X(i, w, n)
        rho = A.h(A.l-a)*A.h(A.l+a)/A.h1**2
        e = [X(2, a)*X(3, a+b)*X(2, b)-X(3, b)*X(2, a+b)*X(3, a), X(2, a)*X(2, -a)-rho*mp.eye(8), X(2, a+mp.pi)+X(2, a)]
        Y = lambda i, w: A.X(i, w, 6); L1 = lambda i, w: Y(i, w-s)*Y(i+1, w)*Y(i, s); K = lambda i, w: Y(i, w-s)*Y(i-1, w)*Y(i+1, w)*Y(i, w+s)
        e.append(K(4, x-y)*L1(2, x)*L1(4, y)-L1(2, y)*L1(4, x)*K(3, x-y)); worst = max([worst]+[mp.norm(m) for m in e])
        bad = mp.norm(K(4, x-y+mp.mpf('.01'))*L1(2, x)*L1(4, y)-L1(2, y)*L1(4, x)*K(3, x-y))
        s = mp.mpf('1.2'); bad2 = mp.norm(K(4, x-y)*L1(2, x)*L1(4, y)-L1(2, y)*L1(4, x)*K(3, x-y)); ok &= bad > 1e-4 and bad2 > 1e-4
    ok &= worst < eps and ybe0
    print('  constant in the Yang-Baxter proof vanishes for free k:', ybe0, '| Yang-Baxter, inversion, antiperiodicity, GLL: largest residual', mp.nstr(worst, 3), '| controls (wrong G, shift not a half period) fail')
    # the paper-gauge GLL system has a one-dimensional solution space at random exact points
    S5, S6 = strs(5), strs(6); G = {g: n for n, g in enumerate([(o, i) for i in S5 for o in S5 if o[0] == i[0] and o[4] == i[4]])}
    def LL(A, B):
        ai, bi = {}, {}
        for D_, R in ((A, ai), (B, bi)):
            for kk, v in D_.items(): o, i = kk.split('<'); R.setdefault(i, []).append((o, v.v))
        out = {}
        for i in S6:
            w = {}
            for o, v in bi.get(i[2:], []):
                m = i[:2]+o
                for o2, v2 in ai.get(m[:4], []): w[o2+m[4:]] = (w.get(o2+m[4:], 0)+v*v2) % p
            out[i] = w
        return out
    def nullity(perturb):
        z, u, v, su, sv = rndpoint(); Lu, Lv = lax_at(u, z, su), lax_at(v, z, sv)
        if perturb: Lu['PPPN<PPPN'] = Lu['PPPN<PPPN']+1
        X, Y = LL(Lu, Lv), LL(Lv, Lu); eq = {}
        for i in S6:
            for m, w in X[i].items():
                for o in S5:
                    if (o, m[1:]) in G and 'NN' not in m[0]+o: e = eq.setdefault((m[0]+o, i), {}); g = G[o, m[1:]]; e[g] = (e.get(g, 0)+w) % p
            for o in S5:
                if (o, i[:5]) in G and 'NN' not in o+i[5]:
                    for m, w in Y[o+i[5]].items(): e = eq.setdefault((m, i), {}); g = G[o, i[:5]]; e[g] = (e.get(g, 0)-w) % p
        piv = {}
        for e in eq.values():
            e = {a: b for a, b in e.items() if b}
            while e:
                a = min(e)
                if a not in piv: iv = pow(e[a], -1, p); piv[a] = {j: w*iv % p for j, w in e.items()}; break
                f = e[a]
                for j, w in piv[a].items():
                    x = (e.get(j, 0)-f*w) % p
                    if x: e[j] = x
                    else: e.pop(j, None)
        return len(G)-len(piv)
    nl = [nullity(False) for _ in range(5)]; nb = nullity(True); print('  closed form: dimension of the solution space for the five-site G at random exact points:', nl, '| perturbed control:', nb)
    return ok and nl == [1]*5 and nb == 0

# ================================================================ CLAIM 4: closed form = gauge transform of X_2(x-s)X_3(x)X_2(s), exact identity
KF, d, X_ = field('d,X', ZZ); q_ = KF(d-(d-1)**2)
a1, a2, a3 = q_-d*(d-1)*(2*d-1), -d**3*(d-1)*(2*d-1), -q_*d**3*(d-1)*(2*d-1)     # Y^2+a1XY+a3Y=X^3+a2X^2, P=(0,0)
class FF:                                   # alpha+beta*Y, function field of the curve
    __slots__ = 'a', 'b'
    def __init__(s, a, b=None): s.a = KF(a) if isinstance(a, int) else a; s.b = KF(0) if b is None else b
    def __add__(s, o): o = o if isinstance(o, FF) else FF(o); return FF(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return FF(-s.a, -s.b)
    def __sub__(s, o): return s+(-(o if isinstance(o, FF) else FF(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, FF): return FF(s.a*o, s.b*o)
        m = s.b*o.b; return FF(s.a*o.a+m*(X_**3+a2*X_**2), s.a*o.b+s.b*o.a-m*(a1*X_+a3))
    __rmul__ = __mul__
    def __pow__(s, n):
        r = FF(1)
        for _ in range(n): r = r*s
        return r
    def norm(s): return s.a*s.a-s.a*s.b*(a1*X_+a3)-s.b*s.b*(X_**3+a2*X_**2)
    def inv(s): n = s.norm(); return FF((s.a-s.b*(a1*X_+a3))/n, -s.b/n)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, FF) else 1/KF(o))
    def __rtruediv__(s, o): return s.inv()*o
    def zero(s): return not s.a and not s.b
B10 = b10 = None
class Gr:                                   # value * b^i c^j with b^10 and c^20 known
    __slots__ = 'v', 'i', 'j'
    def __init__(s, v, i=0, j=0):
        v = v if isinstance(v, FF) else FF(v)
        while i >= 10: i -= 10; v = v*b10
        while i < 0: i += 10; v = v/b10
        while j >= 20: j -= 20; v = v/B10
        while j < 0: j += 20; v = v*B10
        s.v, s.i, s.j = v, i, j
    def __mul__(s, o): o = o if isinstance(o, Gr) else Gr(o); return Gr(s.v*o.v, s.i+o.i, s.j+o.j)
    __rmul__ = __mul__
    def inv(s): return Gr(s.v.inv(), -s.i, -s.j)
    def __truediv__(s, o): return s*(o if isinstance(o, Gr) else Gr(o)).inv()
    def __neg__(s): return Gr(-s.v, s.i, s.j)
    def __add__(s, o):
        o = o if isinstance(o, Gr) else Gr(o)
        if s.v.zero(): return o
        if o.v.zero(): return s
        assert (s.i, s.j) == (o.i, o.j), 'grading'; return Gr(s.v+o.v, s.i, s.j)
    __radd__ = __add__
    def __sub__(s, o): return s+(-(o if isinstance(o, Gr) else Gr(o)))
    def __rsub__(s, o): return (-s)+o
SHARE = {}
def claim4():
    global B10, b10
    def addp(P, R):                         # chord and tangent, for points over Q(d) or over the function field
        (x1, y1), (x2, y2) = P, R
        l = (3*x1**2+2*a2*x1-a1*y1)/(2*y1+a1*x1+a3) if P is R else (y2-y1)/(x2-x1)
        x = l*l+l*a1-a2-x1-x2; return x, l*(x1-x)-y1-x*a1-a3
    m = [None, (KF(0), KF(0))]; m.append(addp(m[1], m[1]))
    for i in range(3, 10): m.append(addp(m[-1], m[1]))
    order10 = m[9] == (KF(0), -a3) and all(m[j][0] for j in range(2, 9)) and 2*m[5][1]+a1*m[5][0]+a3 == 0
    b2, b4, b6 = a1**2+4*a2, a1*a3, a3**2; b8 = a2*a3**2; disc = -b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    dfac = sorted(str(f.as_expr()) for f, _ in disc.numer.factor_list()[1])
    W = {1: KF(1), 2: -a3}
    for j in range(2, 9): W[j+1] = -W[j]**2*m[j][0]/W[j-1]
    units = all({str(f.as_expr()) for f, _ in part.factor_list()[1]} <= {'d', 'd - 1', '2*d - 1', 'd**2 - 3*d + 1'} for w in W.values() for part in (w.numer, w.denom)); order10 &= units
    Q = (FF(X_), FF(0, KF(1))); Pp, Pm = (FF(0), FF(0)), (FF(0), FF(-a3)); h = {0: FF(1), 1: FF(1), -1: -Q[0]}; R = addp(Q, Pm); h[2] = -R[0]
    for j in range(2, 5): R = addp(R, Pm); h[j+1] = -(h[j]*h[j]*R[0])/h[j-1]
    R = Q
    for j in range(-1, -5, -1): R = addp(R, Pp); h[j-1] = -(h[j]*h[j]*R[0])/h[j+1]
    B10 = W[6]/W[4]; b10 = -(h[-5]/h[5]); SHARE['W'] = W; SHARE['m'] = m
    H = lambda k: Gr(h[k], k, k*k); c = lambda k: Gr(FF(W[k]), 0, k*k); w2 = c(2)*c(4)
    Xx = dict(m=-H(2)/c(2), n=H(-2)/c(2), M=[[H(-4)/c(4), H(0)/w2], [H(0), -H(4)/c(4)]])                    # X(x)
    Xs = dict(m=H(-3)/c(2), n=H(3)/c(2), M=[[H(1)/c(4), H(5)/w2], [H(5), H(-1)/c(4)]])                      # -X(x-s) up to the sign fixed below
    X0 = dict(m=-c(3)/c(2), n=c(3)/c(2), M=[[c(1)/c(4), c(5)/w2], [c(5), -c(1)/c(4)]])                       # X(s)
    # X(x-s)=-X(x+s) and Xs is written for x-s=x-5P: n-(x-s)=-H_7/c2=H_-3/c2, n+=H_3/c2, p=H_1/c4, m=-H_9/c4=H_-1/c4, off=H_5. No extra sign.
    minv = lambda M_: (lambda D_: [[M_[1][1]/D_, -M_[0][1]/D_], [-M_[1][0]/D_, M_[0][0]/D_]])(M_[0][0]*M_[1][1]-M_[0][1]*M_[1][0])
    def app(f, i, vec):
        o = {}
        for s, v in vec.items():
            l, _, r = s[i-2:i+1]
            if l == 'P' == r:
                for k, dd in enumerate('PN'):
                    t = s[:i-1]+dd+s[i:]; w = f['M'][k]['PN'.index(s[i-1])]*v; o[t] = o[t]+w if t in o else w
            else: o[s] = (f['n'] if l == r else f['m'] if l == 'N' else f.get('pn', f['m']))*v
        return o
    one = Gr(1); ivx = minv(Xx['M'])
    C = [[ivx[a][b]/((X0['m'], X0['n'])[a]*(Xs['m'], Xs['n'])[b]) for b in range(2)] for a in range(2)]; e = one/(X0['m']*Xx['m']*Xs['m'])
    core = lambda v: app(Xs, 2, app(Xx, 3, app(X0, 2, v)))
    B0 = {'M': C, 'm': one, 'pn': e, 'n': one}; B0i = {'M': minv(C), 'm': one, 'pn': one/e, 'n': one}
    T = {s: app(B0, 3, core(app(B0i, 2, {s: one}))) for s in ('PPNP', 'PNPP', 'PPPP')}
    al, be, ga, de = T['PPNP']['PPNP']*e, T['PPNP']['PPPP']*e, T['PNPP']['PPNP'], T['PPPP']['PPPP']
    nu = be/(ga*e); t = nu*nu*w2; zsq = (t.v-FF(2*d-1)).zero() and (t.i, t.j) == (0, 0); tt = 2*d-1
    y = (e/al)*(de-ga*(tt-1+2*KF(tt)/(1-tt))); g = y*al/e; U = (ga/g).v
    Bm = [[g*C[0][0], g*C[0][1]], [g*y*C[1][0], g*y*C[1][1]]]; B = {'M': Bm, 'm': one, 'pn': g*e, 'n': y}
    # entries of the closed form, multiplied by z^(#N_out-#N_in), as functions of t=z^2
    us, zs, ts = sp.symbols('u z t')
    def in_t(expr, dn):
        num, den = sp.fraction(sp.together(sp.cancel(sp.together(sp.sympify(expr)*zs**dn)))); out = []
        for f in (num, den):
            P = sp.Poly(f, us, zs); assert all(co.is_integer for co in P.coeffs()); assert all(k[1] % 2 == 0 for k in P.monoms()) or all(k[1] % 2 == 1 for k in P.monoms()); out.append(P)
        sh = [min(k[1] for k in P.monoms()) % 2 for P in out]; assert sh[0] == sh[1]
        return [[(k[0], (k[1]-sh[0])//2, int(co)) for k, co in P.terms()] for P in out]
    pw = [FF(1)]
    for _ in range(5): pw.append(pw[-1]*U)
    def val(expr, dn):
        r = []
        for P in in_t(expr, dn):
            acc = {}
            for i, j, co in P: acc[i] = acc.get(i, KF(0))+co*KF(tt)**j
            r.append(sum((pw[i]*co for i, co in acc.items()), FF(0)))
        return r[0]/r[1]
    a, b_ = E['PPPN<PPPN']
    Bi = {'M': minv(Bm), 'm': one, 'pn': one/B['pn'], 'n': one/y}
    a3val = app(B, 3, core(app(Bi, 2, {'PPPN': one})))['PPPN']/g; assert (a3val.i, a3val.j) == (0, 0)
    S = (a3val.v-val(a, 0))/val(b_, 0); curve = (S*S-val(DS, 0)).zero()
    print('  P has exact order 10 and the net values W_1..W_9 vanish only at bad d:', order10, '| bad values of d:', dfac, '| z^2 = 2d-1:', zsq, '| S^2 = D(U):', curve, '(%.0fs)' % (time.time()-T0), flush=True)
    # g * Lc(U,S) * B_2 = B_3 * X_2(x-s) X_3(x) X_2(s), all 64 entries
    P = {}
    for k in list(TRIV)+NINE:
        o, i = k.split('<'); dn = o.count('N')-i.count('N')
        v = val(TRIV[k], dn) if k in TRIV else val(E[k][0], dn)+val(E[k][1], dn)*S
        P.setdefault(i, []).append((o, Gr(v)*(one if dn == 0 else (one/nu if dn > 0 else nu))))
    def compare(Pm, cols=S4):
        bad = []
        for s in cols:
            lhs = {}
            for mid, v in app(B, 2, {s: one}).items():
                for o, w in Pm.get(mid, []): lhs[o] = lhs[o]+w*v*g if o in lhs else w*v*g
            rhs = app(B, 3, core({s: one}))
            for o in S4:
                l, r = lhs.get(o, Gr(0)), rhs.get(o, Gr(0))
                if not (l-r).v.zero(): bad.append(o+'<'+s)
        return bad
    bad = compare(P); P2 = dict(P); P2['PNPN'] = [(o, v+1 if o == 'PNPN' else v) for o, v in P['PNPN']]; ctl = compare(P2, ['PNPN'])
    print('  g Lc B_2 - B_3 X_2(x-s) X_3(x) X_2(s) = 0 as an identity over Q(d)(X)[Y], failing entries:', bad, '| control (one entry shifted by 1) fails at', ctl, '(%.0fs)' % (time.time()-T0), flush=True)
    SHARE['U'] = U; SHARE['zW'] = (W[1]**2*W[4]**3/(W[2]**3*W[3]**2)/B10 == tt)
    return order10 and dfac == sorted(['d', 'd - 1', '2*d - 1', 'd**2 - 3*d + 1', '4*d**2 - 2*d - 1']) and zsq and curve and bad == [] and ctl != []

# ================================================================ CLAIM 5: genus and degenerate couplings
def claim5():
    u, z = sp.symbols('u z'); D_ = sp.sympify(DS); num = sp.Poly(sp.cancel(D_*z**4*(z**2-1)**3), u)
    disc = sp.factor(sp.discriminant(num.as_expr(), u)/(z**4*(z**2-1)**3)**6)
    want = 256*(z**2+1)**5*(z**4-4*z**2-1)*(z**4+z**2-1)**2/(z**4*(z**2-1)**7); ok = sp.simplify(disc-want) == 0 and sp.simplify(D_.subs(u, 0)-1) == 0
    print('  D(0)=1 and disc_u D = 256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7):', ok)
    good = True
    tt = sp.symbols('t'); numt = sp.Poly(sp.expand(num.as_expr()), z); assert all(k[0] % 2 == 0 for k in numt.monoms())
    numt = sum(co*tt**(k[0]//2) for k, co in numt.terms())
    # as a binary quartic: phi^3 has the double root u=infinity (degree 2), 1/phi has one finite double root, the other two roots are simple
    for t, deg, dbl in ((2+sp.sqrt(5), 2, 0), ((sp.sqrt(5)-1)/2, 4, 1)):
        P = sp.Poly(sp.expand(numt.subs(tt, t)), u, extension=sp.sqrt(5))
        gg = P.gcd(P.diff(u)); print('  degree and finite double roots:', P.degree(), gg.degree()); good &= (P.degree(), gg.degree()) == (deg, dbl)
    print('  z^2=phi^3 (double root at u=infinity) and z^2=1/phi (finite double root), other two roots simple:', good)
    # explicit trigonometric parametrizations at the two critical couplings, identities over Q(sqrt 5)
    r5 = sp.sqrt(5); Z, S = sp.symbols('Z S'); zero = lambda e: sp.simplify(sp.expand(e)) == 0
    Dt = lambda t: numt.subs(tt, t)/(t**2*(t-1)**3); D3 = Dt(2+r5); D1 = Dt((r5-1)/2)
    # sin(pi/10) = (sqrt5-1)/4, sin^2(2pi/5) = (5+sqrt5)/8. Z = sin(theta), S = sin^2(v)/sin^2(2pi/5), s^2 is written in Z or S
    s10 = (r5-1)/4; a2 = (5+r5)/8; den = 1+r5-r5*S
    tr = zero(D3.subs(u, (1-1/r5)*(Z-s10))-(1-Z**2)/(1-s10**2)) and zero(sp.numer(sp.together(D1.subs(u, (S-1)/den)-S*(1-S*a2)/((1-a2)*den**4))))
    ctr = not zero(D3.subs(u, (1-1/r5)*(Z+s10))-(1-Z**2)/(1-s10**2)); good &= bool(tr and ctr)
    print('  trigonometric parametrizations at z^2=phi^3 and z^2=1/phi:', tr, '| control (wrong offset fails):', ctr)
    lead = sp.factor(num.LC()/(z**4*(z**2-1)**3)); print('  leading coefficient', lead)
    ctl = sp.simplify(disc-want*(z**2+2)) != 0
    return ok and good and ctl

# ================================================================ CLAIM 6: explicit elliptic parametrization
def claim6():
    ok = SHARE['zW']; U, m = SHARE['U'], SHARE['m']; t = KF(2*d-1); u0 = (t-1)/(2*t); u1 = -(t*t-t)/(t**3-3*t*t-t+1)
    N0 = (U-FF(u0)).norm(); N1 = (U-FF(u1)).norm(); f0 = N0.numer.factor_list()[1]; f1 = N1.numer.factor_list()[1]; Xs = sp.symbols('X')
    x2, x7 = m[2][0], m[7][0]; pX = [(f.as_expr(), k) for f, k in f0 if f.as_expr().has(Xs)]
    ok0 = sorted(k for _, k in pX) == [2, 2] and all(any(sp.cancel(f.subs(Xs, r.as_expr())) == 0 for f, _ in pX) for r in (x2, x7))
    pX1 = [(sp.Poly(f.as_expr(), Xs).degree(), k) for f, k in f1 if f.as_expr().has(Xs)]; ok1 = pX1 in ([(2, 2)], [(1, 2), (1, 2)])
    at = lambda P: (U.a.as_expr()+U.b.as_expr()*P[1].as_expr()).subs(Xs, P[0].as_expr())
    ok0 &= sp.cancel(at(m[2])-u0.as_expr()) == 0 and sp.cancel(at(m[7])-u0.as_expr()) == 0 and sp.cancel(at(m[8])-u0.as_expr()) != 0
    print('  z^2 theta quotient (exact):', SHARE['zW'], '| u-u0 has the zeros 2(2P)+2(7P):', ok0, '| u-u1 has two double zeros:', ok1)
    mp.mp.dps = 40; worst = 0; neg = 0
    for q in (mp.mpf('.1'), mp.mpc('.2', '.3'), mp.mpc('-.4', '.2'), mp.mpc('0', '.5')):
        th = lambda n, x, Q=q, k=0: mp.jtheta(n, x, Q, k); c = [0]+[th(1, k*mp.pi/10) for k in range(1, 6)]; z2 = c[1]**2*c[4]**3/(c[2]**3*c[3]**2); z = mp.sqrt(z2)
        kap = -c[5]*th(1, 0, q, 1)/(c[3]*c[4]); v0 = (z2-1)/(2*z2); v1 = -(z2*z2-z2)/(z2**3-3*z2*z2-z2+1); al = 2*mp.pi/5
        def uf(x): w = (th(1, 2*x-al, q*q)*th(4, al, q*q)/(th(4, 2*x-al, q*q)*th(1, al, q*q)))**2; return (1-w)/(1/v0-w/v1)
        x = mp.mpc(random.uniform(.05, .6), random.uniform(0, .2)); u = uf(x); up = mp.diff(uf, x, h=mp.mpf(10)**-12); s = up/kap
        worst = max(worst, abs(s*s-eval(DS))/(1+abs(s*s)), abs(mp.diff(uf, 0, h=mp.mpf(10)**-12)-kap), abs(uf(x+mp.pi/2)-u), abs(uf(mp.mpf(0))))
        # full operator: closed form at (u(x), u'(x)/u'(0)) against the ABF product, compared through a gauge invariant (trace on 5 sites)
        A = ABF(q); L0 = A.X(2, x-mp.pi/2, 4)*A.X(3, x, 4)*A.X(2, mp.pi/2, 4); env = {'u': u, 'z': z}
        P = {k: mp.mpc(eval(v, env)) for k, v in tcode.items()}; P.update({k: eval(a, env)+eval(b, env)*s for k, (a, b) in code.items()}); P2 = dict(P); P2.update({k: eval(a, env)-eval(b, env)*s for k, (a, b) in code.items()})
        Q0 = {S4[i]+'<'+S4[j]: L0[i, j] for i in range(8) for j in range(8) if L0[i, j] != 0}
        def inv(Ld):                        # scale-free invariants: (vacuum element of t_n)^2/... for n=4 and 8 and the diagonal of shifted one-particle states
            def el(i_, o_):
                tot = mp.mpc(0)
                for a0 in A3:
                    cur = {a0: mp.mpc(1)}
                    for ci, co in zip(i_, o_):
                        nx = {}
                        for a, w in cur.items():
                            for a2 in A3:
                                v = Ld.get(co+a2+'<'+a+ci)
                                if v is not None: nx[a2] = nx.get(a2, 0)+w*v
                        cur = nx
                    tot += cur.get(a0, 0)
                return tot
            v = el('PPPPP', 'PPPPP'); return [el('NPPPP', o)/v for o in ('NPPPP', 'PNPPP', 'PPNPP', 'PPPNP', 'PPPPN')]+[el('NPPPP', 'PPPPP')*el('PPPPP', 'NPPPP')/v**2]
        i0, i1, i2 = inv(Q0), inv(P), inv(P2); worst = max([worst]+[abs(a-b)/(1+abs(a)) for a, b in zip(i0, i1)]); neg = max(neg, max(abs(a-b)/(1+abs(a)) for a, b in zip(i0, i2)))
    print('  theta formulas for z, u(x), s(x)=u\'(x)/u\'(0) and gauge invariants of t: largest residual', mp.nstr(worst, 3), '| control (wrong sign of the root):', mp.nstr(neg, 3))
    # range of z^2 for a real or imaginary nome. The point P is moved to pi/10 by a modular map. Four samples per case
    mp.mp.dps = 25; ph = (1+mp.sqrt(5))/2; T = [mp.mpf(v) for v in ('.15', '.4', '.8', '1.5')]; rng = True
    def z2of(tau): cc = [mp.jtheta(1, k*mp.pi/10, mp.exp(1j*mp.pi*tau)) for k in range(5)]; return cc[1]**2*cc[4]**3/(cc[2]**3*cc[3]**2)
    for name, f, lo, hi in (('real q, shift pi/2', lambda t: 1j*t, 1/ph, 1), ('imaginary q, shift pi/2', lambda t: mp.mpf(1)/2+1j*t, 0, 1/ph),
                            ('real q, shift pi(1+tau)/2', lambda t: 1j*t/(5j*t+1), 1, ph**3), ('real q, shift pi tau/2', lambda t: (1j*t+1)/(5j*t+6), ph**3, mp.inf)):
        v = [z2of(f(t)) for t in T]; rng &= all(abs(w.imag) < 1e-15*(1+abs(w)) and lo < w.real < hi for w in v); print('  z^2 for', name+':', ' '.join(mp.nstr(w.real, 8) for w in v))
    ex = [mp.sqrt(z2of(mp.mpc(*w))) for w in (('.18613986', '.05079296'), ('.17572318', '.01482779'))]; rng &= abs(abs(ex[0])-mp.mpf('1.68082')) < 1e-5 and abs(abs(ex[1])-mp.mpf('2.63669')) < 1e-5
    print('  each sample lies in its interval between 0, 1/phi, 1, phi^3, infinity, and the two quoted tau values:', bool(rng))
    ok = ok and rng
    return bool(ok and ok0 and ok1 and worst < mp.mpf(10)**-18 and neg > 1e-3)

if __name__ == '__main__':
    names = {1: 'closed form is regular, has linear term h, matches the published k=2 data and is the unique solution of the ansatz (orders through u^10 checked)',
             2: 'transfer matrices commute (exact tests, the proof for all lengths rests on claims 3 and 4)', 3: 'Yang-Baxter, inversion and the five-site intertwiner G',
             4: 'closed form equals the gauge-transformed product of elliptic ABF operators, identity over Q(z^2)', 5: 'the spectral curve has genus 1 except at the listed couplings', 6: 'explicit theta-function parametrization'}
    for n, f in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
        if len(sys.argv) > 1 and str(n) not in sys.argv[1:]: continue
        try: r = bool(f())
        except Exception as ex: r = False; print('  error', type(ex).__name__, ex)
        RES[n] = r; print('CLAIM %d: %s  %s  (%.0fs)' % (n, 'PASS' if r else 'FAIL', names[n], time.time()-T0), flush=True)
    sys.exit(0 if all(RES.values()) else 1)
