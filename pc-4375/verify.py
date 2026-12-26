#!/usr/bin/env python3
"""Checks for the isolated-rho kink of the large-N pion form factor bootstrap.
Run: python3 -I verify.py   (standard library and mpmath). Units m_rho = 1, x = mass^2, Z = J(J+1), y = Z/x."""
import json, os, random, sys, time
from fractions import Fraction as F
from math import comb, factorial
try:
    import mpmath as mp
except ImportError:
    sys.exit('verify.py needs the Python package mpmath. No claim was checked.')
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time(); results = {}

def report(n, ok, text):
    results[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}   [{time.time()-T0:.0f}s]", flush=True)

def C(J, q):
    """P_J(1+2X) = sum_q C(J,q) X^q"""
    Z = J*(J+1); r = 1
    for i in range(q): r *= Z-i*(i+1)
    return F(r, factorial(q)**2)

# ---------------------------------------------------------------- exact linear algebra
def solve(A, b):
    n = len(A); M = [list(map(F, A[i]))+[F(b[i])] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        iv = 1/M[i][i]; M[i] = [v*iv for v in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i]; M[r] = [u-f*v for u, v in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]

def christoffel(N):
    """lambda_N = 1/(H^-1)_00 and the minimising polynomial pi, H_ij=((i+j)!)^2"""
    H = [[factorial(i+j)**2 for j in range(N+1)] for i in range(N+1)]
    v = solve(H, [1]+[0]*N)
    return 1/v[0], [a/v[0] for a in v]

def pmul(a, b):
    r = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r

def pval(p, y):
    r = 0
    for c in reversed(p): r = r*y+c
    return r

LAM = [christoffel(N) for N in range(0, 26)]
mpq = lambda f: mp.mpf(f.numerator)/f.denominator
Vlim = lambda nmax: mp.sqrt(2/(3-2*mpq(LAM[(nmax-1)//2][0])))

# ================================================================ CLAIM 1 (upper bound, every gap)
def Phi(N, x, J):
    """1 - sum_q r_q (combination of null constraints), the dual functional on a heavy state"""
    lam, pi = LAM[N]; r = [-c for c in pmul(pi, pi)]; r[0] += 1
    Z = J*(J+1); s = F(1)
    if N >= 1: s -= r[1]*F(Z-2*(1-(-1)**J))/x
    for q in range(2, 2*N+1): s -= r[q]*factorial(q)**2*(C(J, q)-Z)/x**q
    return s

def positive_on_halfline(g):
    """Sturm test in exact arithmetic: polynomial g has no zero in (0,infinity) and is positive at 0"""
    if g[0] <= 0 or g[-1] <= 0: return False
    seq = [list(g), [k*c for k, c in enumerate(g)][1:]]
    while len(seq[-1]) > 1:
        a, b = list(seq[-2]), seq[-1]
        while len(a) >= len(b):
            f = a[-1]/b[-1]; sh = len(a)-len(b)
            for i, c in enumerate(b): a[i+sh] -= f*c
            a.pop()
        while a and a[-1] == 0: a.pop()
        if not a: break
        seq.append([-c for c in a])
    var = lambda v: sum(1 for p, q in zip(v, v[1:]) if (p > 0) != (q > 0))
    at0 = [p[0] for p in seq if p[0] != 0]; inf = [p[-1] for p in seq]
    return var(at0) == var(inf)

def K_const(N):
    """rational K with E(y)-pi(y)^2 <= K for all y>=0 (guess from floating roots, then an exact Sturm test)"""
    lam, pi = LAM[N]; p2 = pmul(pi, pi); r = [-c for c in p2]; r[0] += 1
    E = [F(0)]*(2*N+1); E[0] += 4*abs(r[1])
    for q in range(2, 2*N+1):
        E[q-1] += abs(r[q])*F(q**3-q, 3); E[1] += abs(r[q])*factorial(q)**2
    d = [a-b for a, b in zip(E, p2)]; mp.mp.dps = 60
    rts = mp.polyroots([mpq(k*d[k]) for k in range(len(d)-1, 0, -1)], maxsteps=2000, extraprec=2000)
    best = max([d[0]]+[pval(d, F(mp.nstr(mp.re(z), 40))) for z in rts if mp.re(z) > 0 and abs(mp.im(z)) < mp.mpf(10)**-20])
    K = F(int(best*F(1001, 1000))+2)
    return K, positive_on_halfline([K-d[0]]+[-c for c in d[1:]])

def claim1():
    ok = True; rnd = random.Random(7); out = []
    for N in range(1, 7):
        lam, pi = LAM[N]; r = [-c for c in pmul(pi, pi)]; r[0] += 1
        ok &= r[0] == 0 and sum(r[q]*factorial(q)**2 for q in range(1, 2*N+1)) == 1-lam     # value of the functional
        # the functional of Phi on the rho column gives exactly 2(1-lambda) for the heavy side
        rho = r[1]*F(2-4)+sum(r[q]*factorial(q)**2*(C(1, q)-2) for q in range(2, 2*N+1))
        ok &= rho == -2*(1-lam)
        K, sturm = K_const(N); ok &= sturm
        for _ in range(1500):
            J = rnd.choice([1, 2, 3, 4, 5, 7, 10, 20, 50, 300, 10**4, 10**9])+rnd.randrange(2)
            x = F(rnd.choice([1, 2, 10, 1000]))+F(rnd.randrange(10**6), 10**6)
            if rnd.random() < .6: x = max(F(1), F(J*(J+1))/F(rnd.randrange(1, 10**6), 10**rnd.randrange(3, 6)))
            ok &= Phi(N, x, J) >= -K/x
        out.append(f"n_max={2*N+1},{2*N+2}: lambda={mp.nstr(mpq(lam),8)} V={mp.nstr(Vlim(2*N+1),10)} K<={mp.nstr(mpq(K),4)}")
    ok &= christoffel(0)[0] == 1
    # negative control: a functional that uses a wrong first moment must be violated
    lam, pi = LAM[2]
    ctrl = min(pval(pmul(pi, pi), F(k, 100))-F(1, 50)*F(k, 100) for k in range(1, 3000)) < 0
    for o in out: print('   ', o)
    report(1, ok and ctrl, "dual functional: heavy states obey Phi >= -K/x, so b2^2 <= 2/(3-2 lambda_N) + O(1/M'^2)")

# ================================================================ CLAIM 2 (lambda_N -> 0 with a rate)
def claim2():
    mp.mp.dps = 40; ok = True
    # law of a product of two exponentials: moments (q!)^2 of 2 K0(2 sqrt y)
    for q in range(4):
        v = mp.quad(lambda t: 4*t*mp.besselk(0, 2*t)*t**(2*q), [0, .5, 1, 2, 4, 8, 16, 40])
        ok &= abs(v-factorial(q)**2) < 1e-12*factorial(q)**2
    # K0(x) sinh x < sqrt(pi)/2 on a grid (the proof is analytic)
    S = max(mp.besselk(0, x)*mp.sinh(x) for x in [mp.mpf(k)/50 for k in range(1, 2000)]); ok &= S < mp.sqrt(mp.pi)/2
    # weight pi x/sinh(pi x): the Christoffel number at 0 must be (pi/2)/sum_{k<=N} 1/(2k+1)
    B = [F(1)]
    for n in range(1, 64): B.append(-sum(comb(n+1, j)*B[j] for j in range(n))/(n+1))
    # int_R x^{2k} pi x/sinh(pi x) dx = (pi/2) m_k with m_k = 2 (4^{k+1}-1)|B_{2k+2}|/(k+1)
    mk = [2*F(4**(k+1)-1)*abs(B[2*k+2])/(k+1) for k in range(0, 30)]
    for k in range(4):
        v = 2*mp.quad(lambda x: x**(2*k)*mp.pi*x/mp.sinh(mp.pi*x) if x else mp.mpf(k == 0), [0, 1, 2, 4, 8, 20])
        ok &= abs(v/(mp.pi/2)/mpq(mk[k])-1) < 1e-12
    for N in range(0, 13):
        v = solve([[mk[i+j] for j in range(N+1)] for i in range(N+1)], [1]+[0]*N)
        ok &= v[0] == sum(F(1, 2*k+1) for k in range(N+1))
    tab = []
    for N in range(0, 26):
        s = sum(F(1, 2*k+1) for k in range(N+1)); lam = mpq(LAM[N][0])
        ok &= lam <= mp.pi**2.5/8/mpq(s)
        ok &= N == 0 or LAM[N][0] < LAM[N-1][0]
        if N in (1, 5, 10, 25): tab.append(f"N={N}: {mp.nstr(lam,6)} <= {mp.nstr(mp.pi**2.5/8/mpq(s),6)}")
    print('    lambda_N against its bound:', ', '.join(tab))
    report(2, ok, "lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1) -> 0, so V(n_max) does not increase and tends to sqrt(2/3)")

# ================================================================ CLAIMS 3 and 4 (exact spectra with an exact gap)
def moments_table(states, nmax):
    """S[n][q], T[n][q] = sum w C(J,q) x^(1-n), without and with (-1)^J"""
    S = {n: [F(0)]*(n+1) for n in range(2, nmax+1)}; T = {n: [F(0)]*(n+1) for n in range(2, nmax+1)}
    for x, J, w in states:
        c = [C(J, q) for q in range(nmax+1)]; ix = 1/x; pw = ix
        for n in range(2, nmax+1):
            for q in range(n+1):
                v = w*c[q]*pw; S[n][q] += v; T[n][q] += -v if J % 2 else v
            pw *= ix
    return S, T

def all_constraints_hold(states, nmax):
    S, T = moments_table(states, nmax); cnt = 0
    for n in range(2, nmax+1):
        m = lambda a, b: S[n][b] if a >= 1 else S[n][0]      # m_{0n} := m_{n0} (s-u symmetry)
        for a in range(1, n):
            cnt += 1
            if m(a, n-a) != m(n-a, a): return False, cnt
        # coefficient of s^k t^(n-k), k>=1, of M(s,-s-t)
        for k in range(1, n+1):
            left = sum(m(a, n-a)*(-1)**(n-a)*comb(n-a, k-a) for a in range(0, k+1))
            # x^2 P_J(1+2t/x)[1/(x-s)+1/(x+s+t)]
            right = T[n][n-k]+sum(T[n][i]*(-1)**(n-i)*comb(n-i, k) for i in range(0, n-k+1))
            cnt += 1
            if left != right: return False, cnt
    return True, cnt

def claims34():
    ok3 = ok4 = True; mp.mp.dps = 40; ctrl = True
    files = sorted(f for f in os.listdir(os.path.join(HERE, 'cert')) if f.endswith('.json')); seen = set()
    for f in files:
        d = json.load(open(os.path.join(HERE, 'cert', f))); nmax = d['n_max']; X0 = F(d['gap_mass_squared'])
        st = [(F(a), int(b), F(c)) for a, b, c in d['states_mass2_spin_weight']]
        good = min(x for x, _, _ in st) >= X0 and min(w for _, _, w in st) >= 0
        full = [(F(1), 1, F(d['rho_weight']))]+st
        h, cnt = all_constraints_hold(full, nmax); good &= h
        g10 = sum(w for _, _, w in full); b2 = mp.sqrt(2/mpq(g10)); lim = Vlim(nmax)
        good &= lim-mp.mpf(10)**-12 < b2 <= lim+mp.mpf(10)**-12 + mp.mpf(1)/mpq(X0)
        # form factor: g^2/2 = 1, f = 1 for the rho, f = 0 for the heavy spin-one states
        g = mp.sqrt(2); b1t = g/mp.sqrt(mpq(g10)); b2t = g/mp.sqrt(mpq(g10)); ok4 &= abs(b1t-lim) < 1e-12 and abs(b2t-lim) < 1e-12
        ok3 &= good; seen.add((nmax, str(X0)))
        print(f"    n_max={nmax} M'^2={X0}: {len(st)} states, {cnt} exact equations ({nmax*(nmax-1)//2} independent), b2={mp.nstr(b2,13)}, V(n_max)={mp.nstr(lim,13)}, {'ok' if good else 'BAD'}")
        if nmax == 5:                                      # negative control: tiny change of one weight
            bad = list(full); x, J, w = bad[-1]; bad[-1] = (x, J, w*(1+F(1, 10**30)))
            ctrl &= not all_constraints_hold(bad, nmax)[0]
    ok3 &= all((n, X) in seen for n in range(2, 9) for X in ('4', '10000'))
    report(3, ok3 and ctrl, "exact rational spectra with an exact gap reach V(n_max) (n_max=2..8), control rejected")
    # claim 4: |b1-b2| <= 2 sqrt((eta+sqrt2/X0)/Vup) on random spin-one data
    rnd = random.Random(3); worst = 0
    for _ in range(4000):
        X0 = 10**rnd.uniform(.3, 6); nh = rnd.randrange(1, 4); c = 1.0; frho = rnd.uniform(-1, 1)
        hv = [(X0*10**rnd.uniform(0, 3), 10**rnd.uniform(-6, 0), rnd.uniform(-1, 1)*10**rnd.uniform(-3, 3)) for _ in range(nh)]
        extra = 10**rnd.uniform(-3, 1); g10 = c+extra+sum(w for _, w, _ in hv)
        # weight w=g^2/(2x), f^2 = phi^2 x^2, so a1 = sum phi^2, b1 = sum sqrt(2w) phi, b2 = sum sqrt(2w) phi/x
        a1 = frho**2+sum(p*p for _, _, p in hv)
        b1 = ((2*c)**.5*frho+sum((2*w)**.5*p for _, w, p in hv))/(a1*g10)**.5
        b2 = ((2*c)**.5*frho+sum((2*w)**.5*p/x for x, w, p in hv))/(a1*g10)**.5
        Vup = (2*c/g10)**.5*rnd.uniform(1, 1.3); eta = Vup-abs(b2)
        bound = 2*(max(eta+2**.5/X0, 0)/Vup)**.5
        ok4 &= abs(b1-b2) <= bound+1e-9; worst = max(worst, abs(b1-b2)/(bound+1e-300))
    report(4, ok4, f"b1 = b2 = V(n_max) at the exact spectra, |b1-b2| <= 2 sqrt((eta+sqrt2/M'^2)/V) (worst ratio {worst:.3f}), F->-F reflects")

# ================================================================ CLAIM 5 (one crossing-symmetric amplitude, all orders, exact gap)
def zmul(p, a, b):
    r = [F(0)]*(len(p)+1)
    for J, c in enumerate(p):
        r[J] += a*c; r[J+1] += b*c*F(J+1, 2*J+1)
        if J: r[J-1] += b*c*F(J, 2*J+1)
    return r

def level(n, e, shift=F(0)):
    """Legendre coefficients of R_n = (2(s_n+u)-1)(alpha(u))_n/n!, u=s_n(z-1)/2"""
    N = n+e; p = [F(1)]
    for j in range(1, n+1): p = zmul(p, (j-e-N/2)/j, N/2/j)
    return zmul(p, N/e-1-shift, N/e)

def smul(a, b, n):
    r = [F(0)]*n
    for i, x in enumerate(a[:n]):
        if x:
            for j in range(min(len(b), n-i)): r[i+j] += x*b[j]
    return r

def endpart(J, N, beta, m):
    """[x^m] (1-x)^(-beta) Lambda_J(N L(x)), L=-log(1-x)"""
    n = m+J+2; iL = [F(1)]
    for k in range(1, n): iL.append(-sum(F(1, i+1)*iL[k-i] for i in range(1, k+1)))
    B = [F(1)]
    for k in range(1, n): B.append(B[-1]*(beta+k-1)/k)
    tot = F(0); pw = B
    for k in range(J+1):
        pw = smul(pw, iL, n); tot += F((-1)**k*factorial(J+k), factorial(J-k)*factorial(k))*pw[m+k+1]/N**(k+1)
    return tot

def Lam(J, p, der=False):
    s = mp.mpc(0); c = mp.mpf(1)
    for k in range(J+1):
        s += -(k+1)*c/p**(k+2) if der else c/p**(k+1); c = -c*(J+k+1)*(J-k)/(k+1)
    return s

def claim5():
    ok = True; mp.mp.dps = 30
    # (a) exact positivity of every partial wave, levels 0..40
    for e in (F(1, 5), F(1, 10), F(1, 200), F(1, 5000)):
        ok &= level(0, e) == [F(0), F(1)]                                       # exactly spin one at the rho mass
        ok &= all(min(level(n, e)) >= 0 for n in range(1, 41))
    ctrl = min(level(6, F(1, 200), shift=F(3*6*200))) < 0                       # negative control: wrong numerator
    # (b) exact split of T'=(alpha)_{n-1}/(n-1)! in the two end parts, first part nonnegative
    for e in (F(1, 200), F(1, 7)):
        for n in range(1, 9):
            N = n+e; p = [F(1)]
            for j in range(1, n): p = zmul(p, (j-e-N/2)/j, N/2/j)
            for J in range(n):
                U = endpart(J, N, 1-e, n-1); V = endpart(J, N, 1+2*e, n-1)
                ok &= U >= 0 and p[J] == (2*J+1)*(U-(-1)**(n-J)*V)
    print("    partial waves nonnegative (levels 1..40), end split exact, first part >= 0:", ok, " control rejected:", ctrl)
    # (c) z=-1 part: series value equals the cut integral
    e = F(1, 200); n = 9; N = n+e; em = mpq(e); Nm = mpq(N)
    vv = [(2*K+1)*endpart(K, N, 1+2*e, n-1) for K in range(0, 8)]
    q1 = zmul(zmul(vv, N/2-2*e, -N/2), N/2-e/2, -N/2)
    def calV(J, n, em):
        Nm = n+em
        def f(l):
            p = Nm*mp.mpc(l, mp.pi); r = mp.exp(-l)
            return mp.im(mp.expjpi(2*em)*(Nm*Lam(J, p, True)+em/2*Lam(J, p)))*(1+r)**(-n-1)*r**(1-2*em)
        return 2/em/mp.pi*mp.quad(f, [-8, -4, -2, 0, 2, 4, 6, 10, 15, 25, 40, 80])
    for J in range(0, 5):
        exact = mpq(q1[J]*2/(e*n)/(2*J+1)); ok &= abs(calV(J, n, em)-exact) < 1e-10*(1+abs(exact))
    # (d) Lambda lemma and size of the negative part
    rnd = random.Random(5); mp.mp.dps = 50; w = 0
    for _ in range(500):
        J = rnd.choice([0, 1, 2, 4, 9, 25, 60]); p = 4*(J+1)*mp.exp(rnd.uniform(0, 3))*mp.expj(rnd.uniform(-3.14159, 3.14159))
        w = max(w, abs(Lam(J, p))*abs(p)/3/mp.sqrt(J+1)*mp.exp(J*(J+1)*mp.re(1/p)-mp.mpf(2*(J+1)**3)/abs(p)**2))
    ok &= w <= 1; mp.mp.dps = 20; big = 0
    for n in (6, 25, 100):
        for J in {0, 1, 2, int(n**.5), int(2*n**.5), int(4*n**.5)}:
            if J <= n-3: big = max(big, abs(calV(J, n, em))*em*mp.mpf(n)**.25/mp.re(mp.legenq(J, 0, 1+2*(1+em)/(n+em), type=3)))
    ok &= big < 1
    print(f"    Lambda lemma ratio {mp.nstr(w,4)} <= 1, largest eps n^(1/4)|V_J|/Q_J sampled {mp.nstr(big,4)}")
    # (e) dispersion relations of M_eps at fixed u and fixed t, and g_10 -> 3
    mp.mp.dps = 20
    def M(s, u, e):
        a = lambda v: 1+e*(v-1)
        return e*(2*(s+u)-1)*mp.gamma(1-a(s))*mp.gamma(1-a(u))*mp.rgamma(2-a(s)-a(u))
    R = lambda n, u, e: (2*(1+n/e+u)-1)*mp.rf(1+e*(u-1), n)/mp.factorial(n)
    e = mp.mpf(1)/5; sn = lambda n: 1+n/e; s = mp.mpc(.3, .4); u = mp.mpf(-13.7); t = mp.mpf(.37)
    d1 = M(s, u, e)-M(0, u, e)-mp.nsum(lambda n: R(int(n), u, e)*(1/(sn(n)-s)-1/sn(n)), [0, mp.inf])
    d2 = M(s, -s-t, e)-M(0, -t, e)-mp.nsum(lambda n: R(int(n), -sn(n)-t, e)*(1/(sn(n)-s)-1/sn(n)+1/(sn(n)+s+t)-1/(sn(n)+t)), [0, mp.inf])
    ok &= abs(d1) < 1e-8 and abs(d2) < 1e-8
    g = lambda e: mp.gamma(1+e)*mp.gamma(e)/mp.gamma(2*e)*(2+e*(mp.psi(0, e)-mp.psi(0, 2*e)))
    ok &= all(abs(g(x)-mp.diff(lambda v: M(v, 0, x), 0)) < 1e-6 for x in (mp.mpf(1)/5, mp.mpf(1)/100)) and abs(g(mp.mpf(10)**-6)-3) < 1e-10
    print("    fixed-u and fixed-t dispersion residuals", mp.nstr(abs(d1), 3), mp.nstr(abs(d2), 3), "| M'^2=1+1/eps, sqrt(2/g10):",
          ', '.join(f"{int(1+k)}: {mp.nstr(mp.sqrt(2/g(mp.mpf(1)/k)),7)}" for k in (5, 10, 200, 5000)))
    report(5, ok and ctrl, "crossing-symmetric amplitude with a pure spin-one rho and exact gap: identities and estimates of the proof")

claim1(); claim2(); claims34(); claim5()
allok = all(results.get(k) for k in range(1, 6))
print('ALL CLAIMS PASS' if allok else 'SOME CLAIM FAILED'); sys.exit(0 if allok else 1)
