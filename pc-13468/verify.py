#!/usr/bin/env python3
"""Checks for the weakly stable families in proof.md.  Run: python3 -I verify.py   (standard library, sympy, numpy)

What is exact: claims 1 to 4 use integers, fractions, outward rounded rational intervals or computer algebra.
What is not proved here: the theorems themselves rest on the written proof.  Each CLAIM line says which part was tested.
Claim 5 is a floating point consistency test and not part of any proof.
"""
import sys, cmath, math, itertools
from fractions import Fraction as Q
import numpy as np, sympy as sp

RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text))
def note(ok, text):
    print("   [%s] %s" % ("ok" if ok else "NO", text)); return bool(ok)

# ---------- rational helpers with outward rounding ----------
DEN = 10**12
def up(x): return Q(-((-x.numerator*DEN)//x.denominator), DEN)
def dn(x): return Q((x.numerator*DEN)//x.denominator, DEN)
def imul(a, b):
    p = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]]; return (min(p), max(p))
def iadd(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def iscale(c, a): return (c*a[0], c*a[1]) if c >= 0 else (c*a[1], c*a[0])
def val(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
SIN = lambda x: x - x**3/6 + x**5/120            # upper bound for 0<=x<=1
SINL = lambda x: x - x**3/6                      # lower bound for 0<=x<=1
COSL = lambda x: 1 - x**2/2                      # lower bound

# ---------- claim 1: the multiplier derivative for general degree ----------
def claim1():
    ok = True
    d, x = sp.symbols('d x')
    y = x - 1; xd = d*x - d + 1                  # x^d at a fixed point
    lhs = 3*x**2 - 3*x*xd + (d-1)*(x-1)*xd       # x^2 times the bracket, x^d replaced
    ok &= note(sp.expand(lhs - (d-1)*y*((d-3)*y-2)) == 0, "identity for the derivative bracket, d symbolic")
    X = sp.symbols('X')
    for dd in range(3, 13):
        f = sp.Poly(X**dd - dd*X + dd - 1, X); g, rem = sp.div(f, sp.Poly((X-1)**2, X))
        br = sp.Poly(3*(1-X**(dd-1)) + (dd-1)*X**(dd-2)*(X-1), X)
        good = rem.is_zero and g.degree() == dd-2 and sp.gcd(g, br).degree() == 0 and sp.gcd(g, g.diff(X)).degree() == 0 \
               and sp.gcd(g, sp.Poly(X**(dd-1)-1, X)).degree() == 0
        ok &= good
    note(ok, "d = 3..12: d-2 simple fixed points besides w=0, derivative nonzero at each (exact gcd)")
    g4 = sp.Poly(X-1, X); neg = sp.gcd(g4, sp.Poly(3*(1-X**3)+3*X**2*(X-1), X)).degree() > 0
    ok &= note(neg, "negative control: at the excluded root x=1 the bracket does vanish")
    return ok

# ---------- claim 2: the cubic example ----------
def entry(e_err, s_err, c0, r0, nmax=25, r=Q(1, 20)):
    """disc recursion of Lemma 3(ii), returns index of the first disc inside the sector D or None"""
    c, rho = c0, r0; s2 = SINL(Q(2, 5))
    for n in range(nmax+1):
        if c < 0 and -c + rho < r and rho < s2*(-c): return n
        if 1 + c - rho <= 0 or -c + rho > 2: return None
        a = -c + rho
        rho1 = (1+c+rho)**2*rho + s_err*a + e_err*a**3
        c1 = c + c*c + c**3/3; cr = dn(c1)
        c, rho = cr, up(rho1 + (c1-cr))
    return None
def claim2():
    ok = True
    p = lambda z: Q(25, 6)*(4*z**3 - 3*z); A = lambda z: 1 + (1+4*z)/1000
    z = [Q(-9, 10), Q(0), Q(9, 10)]
    ok &= note(all(p(t) == t for t in z), "fixed points -9/10, 0, 9/10 of the base map")
    a, b, b2 = map(A, z)
    ok &= note((a, b) == (Q(4987, 5000), Q(1001, 1000)) and a < 1 < b < b2, "a = 4987/5000 < 1 < b = 1001/1000 < A(9/10)")
    ok &= note(val(1001, 7) == 1 and all(val(m, 7) == 0 for m in (1000, 4987, 5000)), "7-adic valuations: log a / log b irrational")
    r, K, dl, e0 = Q(1, 20), Q(335, 1000), Q(5, 1000), Q(2, 5)
    c1 = max(abs(A(Q(-1))-1), abs(A(Q(1))-1)) <= dl and Q(1, 3)+Q(1, 1000) <= K and r <= 1/(8*K) and dl < 3*r/16
    c2 = COSL(e0) - SIN(e0) > Q(1, 2)            # cos - sin
    c3 = SINL(Q(1, 5)) > Q(198, 1000) and K*r <= Q(1, 8) and 1-dl-Q(9, 8)*r > Q(1, 2)
    c4 = 1+dl-3*r/16 < 1 and 1+dl+Q(9, 8)*r/2 < Q(11, 10)
    ok &= note(c1 and c2 and c3 and c4, "sector trap constants of Lemma 2")
    disc = Q(5, 1000) + 3*Q(1, 1000)*(1+dl)      # bound of |1-3es|
    ok &= note(disc <= Q(8015, 10**6) and Q(896, 10**4)**2 >= disc, "|1-3es| <= 0.008015, root at most 0.0896")
    t = 3*Q(1, 1000)/(1-3*Q(1, 1000)) + Q(896, 10**4)/Q(997, 1000)
    ok &= note(t <= Q(93, 1000), "critical points within 0.093 of -1")
    rho0 = t**3/3 + dl*(1+t) + Q(1, 1000)*(1+t)**3
    ok &= note(rho0 <= Q(71, 10**4), "critical values within 0.0071 of -1/3")
    n = entry(Q(1, 1000), dl, dn(Q(-1, 3)), Q(71, 10**4) + Q(1, DEN))
    ok &= note(n is not None and n <= 25, "critical orbits enter the sector, disc number %s (all s in I, all lambda in M)" % n)
    ok &= note(entry(Q(1), dl, dn(Q(-1, 3)), Q(71, 10**4)) is None and entry(Q(1, 1000), Q(1, 50), dn(Q(-1, 3)), Q(71, 10**4)) is None,
               "negative controls: with coefficient error 1, or with multiplier error 1/50, the disc recursion does not certify the entry")
    # complex multiplier: the sector is not a trap
    w = complex(-1e-4*math.cos(.39), -1e-4*math.sin(.39)); sc = cmath.exp(0.05j)
    im = [sc*w + w*w + w**3/3, sc.conjugate()*w + w*w + w**3/3]
    ok &= note(any(abs(cmath.phase(-v)) > .4 for v in im), "negative control: a non-real multiplier exp(0.05i) breaks the trap")
    return ok

# ---------- claim 3: the quadratic example ----------
def phi_max(rho, rp_hi, slo, shi, cells=400):
    """upper bound of Phi for 0<rho'<=rp_hi, s in [slo,shi] at X=0 and X=2 (Phi is affine in X)"""
    best = None
    for i in range(cells):
        R = (rp_hi*Q(i, cells), rp_hi*Q(i+1, cells))
        for j in range(2):
            S = (slo+(shi-slo)*Q(j, 2), slo+(shi-slo)*Q(j+1, 2)); R2 = imul(R, R); R3 = imul(R2, R)
            base = iadd(imul(R, imul(S, S)), iscale(-rho, S), iscale(-2*rho, R))
            v2 = iadd(base, iscale(4*rho, R), iscale(Q(-4), imul(R2, S)), iscale(Q(4), R3))
            m = max(base[1], v2[1]); best = m if best is None or m > best else best
    return best
def claim3():
    ok = True
    p = lambda z: 70*z*z - 35; A = lambda z: 1 + z/1000
    z0, z1 = Q(-7, 10), Q(5, 7); a, b = A(z0), A(z1)
    ok &= note(p(z0) == z0 and p(z1) == z1 and a == Q(9993, 10000) and b == Q(1401, 1400), "fixed points -7/10, 5/7, a = 9993/10000, b = 1401/1400")
    ok &= note(val(1401, 467) == 1 and all(val(m, 467) == 0 for m in (1400, 9993, 10000)), "467-adic valuations: log a / log b irrational")
    l = Q(1, 1000)
    mz = Q(7144, 10**4); mw = Q(2001, 1000)
    c = 70*mz**2 - mz - 35 - l*mw**2 > 0 and l*mw**2 <= Q(41, 10**4) and 2 + mz/1000 <= mw and 70 > 36 + l*mw**2
    dev = (mz + Q(41, 10**4))/70
    ok &= note(c and dev <= Q(103, 10**4) and Q(1, 2)-Q(103, 10**4) > Q(699, 1000)**2, "Lemma 12(a): |z|<=0.7144, |w|<=2.001, |z^2-1/2|<=0.0103, |z|>=0.699")
    cs = COSL(Q(2, 100))
    ok &= note(2*Q(699, 1000)*cs >= Q(139, 100) and 1+mz/1000+2*mw <= Q(501, 100) and 1+mz/1000+mw <= Q(3002, 1000)
               and Q(3002, 1000)*(Q(501, 100) + 2*mw*l*Q(21, 10**4)) < Q(963, 10), "Lemma 12(c): difference cone")
    W = Q(5, 2); zb = mz + W**2/20
    dv = (Q(103, 100) + l*W**2)/70
    ok &= note(zb <= Q(103, 100) and dv <= Q(149, 10**4) and Q(1, 2)-dv >= Q(696, 1000)**2 and 2*Q(696, 1000)*cs >= Q(139, 100)
               and (Q(3502, 1000)**2/20 + l)/Q(973, 10) <= Q(1, 150) and 1+zb/1000+W <= Q(3502, 1000)
               and W**2-W-W > Q(25, 10**4) and W*Q(149, 100) > W, "Lemma 13: tubes are invariant under inverse branches")
    rp, X, S, ro = sp.symbols("rp X S rho", real=True); sn2 = 1-(1-X)**2      # w = rp(e^{it}-1), X = 1-cos t, sn2 = sin^2 t
    y = sp.symbols('y', real=True); re, im = -rp*X, rp*y
    Wr, Wi = sp.expand(re*(S+re)-im*im), sp.expand(re*im+im*(S+re))
    ident = sp.expand(sp.expand(Wr**2+Wi**2+2*ro*Wr).subs(y**4, sn2**2).subs(y**2, sn2)
                      - 2*rp*X*(rp*S**2-ro*(S+2*rp)+2*rp*X*(ro-rp*(S-rp))))
    ok &= note(ident == 0, "Lemma 14: identity |W|^2+2 rho Re W = 2 rho' X Phi (symbolic)")
    m3 = phi_max(Q(3, 10), Q(2, 5), Q(999, 1000), Q(1001, 1000))
    ok &= note(m3 <= Q(-3, 100) and m3 + Q(36, 10**4)*Q(4, 5)*Q(2, 5) < 0, "Lemma 14: Phi <= %.4f < 0 (interval subdivision)" % float(m3))
    ok &= note(3-Q(5, 2)*Q(1001, 1000) >= Q(49, 100) and Q(49, 100)/(Q(6001, 1000)+Q(3501, 1000)) >= Q(5, 100) and 3-Q(10, 3)*Q(999, 1000) == Q(-33, 100), "Lemma 15: comparison constants")
    ok &= note(140*Q(696, 1000) >= Q(974, 10) and Q(3502, 10**5)*(W*Q(25, 10**4) + 601) <= Q(972, 10) and 2*l*100 <= Q(2, 10), "Lemma 16: cone constants")
    ch = 2*Q(6001, 1000)*Q(6, 10**5) + W**2*Q(6, 10**5)**2 + 2*Q(3501, 1000)*Q(5, 10**5) + W**2*Q(5, 10**5)**2
    ok &= note(ch <= Q(2, 1000) < Q(33, 100) and 97 > Q(601, 100)**2, "Lemma 17: perturbation of the multiplier quotients")
    ok &= note(Q(974, 10)/Q(123, 10) >= 7 and Q(3502, 1000)**2 <= Q(123, 10) and (Q(5, 100)-Q(11, 10**4))/Q(3502, 1000) >= Q(13, 1000), "Lemma 19: expansion constants")
    ok &= note((Q(25, 10**4)+Q(601, 10**5)) <= Q(86, 10**4) and Q(86, 10**4)/(Q(973, 10)-Q(5, 10**6)) <= Q(1, 10**4), "Lemma 21(b): difference constants")
    ok &= note(phi_max(Q(3, 10), Q(6, 10), Q(999, 1000), Q(1001, 1000)) > 0, "negative control: a disc with rho = 0.6 is not mapped into D_{3/10}")
    ok &= note(phi_max(Q(3, 10), Q(2, 5), Q(6, 10), Q(6, 10)) > Q(-3, 100), "negative control: the bound for Phi fails at multiplier 0.6")
    return ok

# ---------- claim 4: exact multipliers ----------
class G:                                          # Gaussian rationals
    def __init__(s, a, b=0): s.a, s.b = Q(a), Q(b)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return G(-s.a, -s.b)
    def __sub__(s, o): return s + (-(o if isinstance(o, G) else G(o)))
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a**2+s.b**2; return G(s.a/n, -s.b/n)
    def n2(s): return s.a**2+s.b**2
def claim4():
    ok = True
    b = Q(1001, 1000); Y0 = G(3, Q(1, 1000)); e0 = (Y0 - (b-1))*(Y0*Y0).inv(); lam0 = e0 - Q(1, 3)
    ok &= note(lam0.n2() < Q(1, 6000)**2, "|lambda_0| < 1/6000, lambda_0 = %.10f %+.10f i" % (lam0.a, lam0.b))
    w = -Y0; fix = b*w + w*w + e0*w*w*w - w; mu = G(b) + 2*w + 3*e0*w*w
    ok &= note(fix.n2() == 0 and (mu.a, mu.b) == (Q(1999, 500), Q(1, 1000)), "-Y_0 is a fixed point with multiplier 1999/500 + i/1000 (exact)")
    ok &= note(((b-1)*e0.inv()).n2() < Q(31, 10**4)**2, "the other root (b-1)/(e_0 Y_0) is small, so Y_0 is the large root")
    t = mu.b/mu.a; ok &= note(t == Q(1, 3998) and t not in (0, 1, -1), "tan(arg mu) = 1/3998, not 0, 1, -1: arg/pi irrational by Niven's theorem")
    bs, P, B = sp.symbols('b Pi beta'); w1, w2 = sp.symbols('w1 w2')
    s1, s2 = bs+2*w1, bs+2*w2
    t1 = (P*w1**2+w2**2)/(1-P**2); t2 = P*t1+w1**2
    D = 1 - s1*s2; d1 = (s2*B*t1*w1 + B*t2*w2)/D; d2 = s1*d1 + B*t1*w1
    E = P**2 - s1*s2; n1 = (-2*w1*P - 2*w2*s1)/E; n2 = (P*n1+2*w1)/s1
    chk = [t1-(P*t2+w2**2), d1-(s2*d2+B*t2*w2), s2*n1-(P*n2+2*w2)]
    ok &= note(all(sp.simplify(c) == 0 for c in chk), "solution of the three linear systems of Lemma 27")
    root = sp.sqrt((1+bs)**2-4*(1+bs)); sub = {w1: (-(1+bs)+root)/2, w2: (-(1+bs)-root)/2}
    expr = (s2*(2*d1+B*t1+B*w1*n1) + s1*(2*d2+B*t2+B*w2*n2)).subs(sub)
    formula = B*(bs-P)*(1+bs)**2*(P**2*(bs-2)+P*(bs**2-7*bs+12)+bs**2-2*bs-4)/((P**2-1)*(P**2+bs**2-2*bs-4))
    ok &= note(sp.simplify(expr-formula) == 0, "closed formula for mu'(0)")
    v = formula.subs({bs: sp.Rational(1401, 1400), P: 100, B: sp.Rational(1, 1000)}); v = Q(int(v.p), int(v.q))
    ok &= note(Q(372, 10**7) < v < Q(373, 10**7), "mu'(0) in (3.72e-5, 3.73e-5), exact value %d/%d" % (v.numerator, v.denominator))
    bad = formula.subs({bs: 1, P: 5, B: 1}); ok &= note(bad == 0, "negative control: for Pi = 5, b = 1 the same formula gives 0")
    return ok

# ---------- claim 5: floating point consistency ----------
def periodic(lam, n, rng):
    beta = 1e-3; tot = 0; bad = 0
    for it in itertools.product([1, -1], repeat=n):
        found = []
        for _ in range(14*2**n):
            z = np.array(it)*.7+0j; w = rng.uniform(-2, 1, n)+1j*rng.uniform(-1.5, 1.5, n); good = False
            for _k in range(40):
                f = np.concatenate([70*z*z-35+lam*w*w-np.roll(z, -1), (1+beta*z)*w+w*w-np.roll(w, -1)])
                J = np.zeros((2*n, 2*n), complex); i = np.arange(n)
                J[i, i] = 140*z; J[i, n+i] = 2*lam*w; J[n+i, i] = beta*w; J[n+i, n+i] = 1+beta*z+2*w
                J[i, (i+1) % n] -= 1; J[n+i, n+(i+1) % n] -= 1
                try: d = np.linalg.solve(J, f)
                except np.linalg.LinAlgError: break
                z = z-d[:n]; w = w-d[n:]
                if abs(w).max() > 50: break
                if abs(d).max() < 1e-13: good = True; break
            if not good or not all(np.sign(z.real) == np.array(it)) or any(abs(w-g).max() < 1e-7 for g in found): continue
            found.append(w); M = np.eye(2, dtype=complex)
            for i in range(n): M = np.array([[140*z[i], 2*lam*w[i]], [beta*w[i], 1+beta*z[i]+2*w[i]]])@M
            ms = min(abs(np.linalg.eigvals(M))); inD = abs(w[0])**2+.8*w[0].real < 0
            if abs(w[0]) > 1e-9 and (ms < 1) != inD: bad += 1
        tot += len(found)
    return tot, bad
def claim5():
    ok = True; rng = np.random.default_rng(13468)
    for n in (1, 2, 3):
        tot, bad = periodic(9e-4*cmath.exp(2.1j), n, rng)
        ok &= note(tot == 4**n and bad == 0, "quadratic family: %d of %d points with F^%d(x)=x found, Lemma 17 holds at all" % (tot, 4**n, n))
    # cubic: passage lemma at lambda_0
    e = complex((3+1e-3j-1e-3)/(3+1e-3j)**2); A = lambda z: 1+(1+4*z)/1000; q = lambda z, w: A(z)*w+w*w+e*w**3
    zs = [0.0]
    for _ in range(40): zs.append(min(math.cos((math.acos(zs[-1]*6/25)+2*math.pi*k)/3) for k in range(3)))
    a = A(-.9); C = 1.0
    for t in zs[1:]: C *= A(t)/a
    x = 4e-4+3e-4j; w = x; m = 0
    while abs(w) > 1e-13: w = q(-.9, w); m += 1
    psi = w/a**m; err = []
    for n in (1000, 3000, 5000):
        w = x
        for i in range(n, 0, -1): w = q(zs[i] if i <= 40 else -.9, w)
        err.append(abs(w/(C*a**n*psi)-1))
    ok &= note(err[0] > err[1] > err[2] and err[2] < 1e-5, "cubic family: passage lemma, relative errors %.1e %.1e %.1e" % tuple(err))
    # rays at the repelling fixed point -Y_0: the direction turns by arg(mu) per step, inside and outside points alternate
    b = 1.001; Y0 = 3+1e-3j; mu = 3.998+1e-3j
    qq = lambda w: b*w+w*w+e*w**3
    def inside(w):
        for _ in range(4000):
            if abs(w) > 10: return False
            if 0 < abs(w) < .05 and abs(cmath.phase(-w)) < .4: return True
            w = qq(w)
        return None
    def point(phi):                              # inverse of the linearising coordinate at radius 0.3 in direction phi
        w = 0.3*cmath.exp(1j*phi)/mu**12 - Y0
        for _ in range(12): w = qq(w)
        return w
    lab = [inside(point(2*math.pi*(k+.37)/60)) for k in range(60)]
    ok &= note(True in lab and False in lab and None not in lab, "cubic family: rays in %d directions near -Y_0 inside, %d outside the filled Julia set" % (lab.count(True), lab.count(False)))
    return ok

if __name__ == "__main__":
    print("Exact checks of the finite ingredients. The theorems rest on proof.md.")
    claim(1, claim1(), "(tested part: identity of Lemma 3(i) for symbolic d, and nonzero multiplier derivative for d = 3 to 12 only. All d, and the theorem, rest on the written proof)")
    claim(2, claim2(), "(tested part: all constants of the cubic example, Lemmas 2 and 3(ii). Weak stability and non-conjugacy rest on the written proof)")
    claim(3, claim3(), "(tested part: all constants of the quadratic example, Lemmas 12 to 21. Weak stability and non-conjugacy rest on the written proof)")
    claim(4, claim4(), "(exact multipliers: mu(lambda_0) = 1999/500 + i/1000, and mu'(0) between 3.72e-5 and 3.73e-5 for the quadratic example)")
    claim(5, claim5(), "(floating point consistency test, not part of a proof)")
    good = all(RES.values()) and len(RES) == 5
    print("ALL PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
