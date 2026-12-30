#!/usr/bin/env python3
"""Checks for "The half period survives for every damping and every switching rate".
Run: python3 -I verify.py   (numpy and mpmath, one core)
The theorems for all a, lambda > 0 are proved in proof.md.  This program tests the lemmas, the exact identities and
the consequences numerically in double precision (moments: mpmath).  A PASS never means more than the printed test."""
import cmath, csv, math, os, sys, time
import numpy as np
import mpmath as mp
T0 = time.time()
OK = {}
def report(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", text, time.time() - T0), flush=True)

class Par:
    def __init__(self, a, lam):
        self.a, self.lam = a, lam
        self.h = math.pi*a; self.q = math.exp(-self.h); self.p = math.exp(-lam*math.pi)
        self.c = lam*math.sqrt(math.pi)/2; self.M = 2*(1+self.q)/(1+a*a); self.X0 = self.M/(2*(1-self.q))
        self.b = .25 + (math.log(lam*math.sqrt(math.pi)) - lam*math.pi)/self.h

def entries(s, P, order=24, dens=1.6, nf=10):
    """A(++), B(+-), C(--), D(-+) of proof.md (2), by Taylor steps, vectorised in s"""
    s = np.atleast_1d(np.asarray(s, complex)); S = abs(s).max(); z = -P.a+1j; t = 0.
    K = s.size; A = np.zeros((order+1, 2*K), complex); B = A.copy(); A[0, :K] = 1; B[0, K:] = 1; ss = np.concatenate([s, s])
    fl = 2*min(1/math.sqrt(S+1), .5); fr = np.zeros(nf, complex)
    while t < math.pi-1e-15:
        ft = 2*math.exp(-P.a*t)*abs(math.sin(t))
        dt = min(dens/(S*max(ft, fl)+3*P.lam+3), .25/(1+P.a), math.pi-t)
        w = 2*cmath.exp(z*t)
        for m in range(nf): fr[nf-1-m] = w.imag; w = w*z*dt/(m+1)
        sd = ss*dt; ld = P.lam*dt
        for n in range(order):
            m = min(n, nf-1); acc = fr[nf-1-m:] @ B[n-m:n+1]
            A[n+1] = B[n]*(ld/(n+1)); B[n+1] = (ld*A[n]-sd*acc)/(n+1)
        A[0] = A.sum(0); B[0] = B.sum(0); t += dt
    return A[0, :K].copy(), B[0, :K].copy(), B[0, K:].copy(), A[0, K:].copy()

R6 = math.sqrt(6)
RA = np.array([[(88-7*R6)/360, (296-169*R6)/1800, (-2+3*R6)/225], [(296+169*R6)/1800, (88+7*R6)/360, (-2-3*R6)/225], [(16-R6)/36, (16+R6)/36, 1/9]])
RC = np.array([(4-R6)/10, (4+R6)/10, 1.])
def entries_damped(s, P, per_side=800):
    """the same entries for |arg s| well below pi/2 and any |s|<=1e12: three-stage Radau IIA on a graded mesh, all s in one batch"""
    s = np.asarray(s, complex); g = np.geomspace(1e-8, math.pi/2, per_side); K = s.size
    left = np.concatenate([[0.], g]); tl = left; I = np.eye(3)
    al = np.zeros((K, 2), complex); be = al.copy(); al[:, 0] = 1; be[:, 1] = 1
    steps = [(tl[i], tl[i+1]-tl[i], 0) for i in range(len(tl)-1)]+[(tl[i+1], tl[i+1]-tl[i], 1) for i in range(len(tl)-2, -1, -1)]
    for t, dt, side in steps:       # side 1: t is the distance to pi at the start of the step
        y = t-RC*dt if side else t+RC*dt
        f = 2*np.exp(-P.a*(math.pi-y if side else y))*np.sin(np.maximum(y, 0))
        # stage equations: a = al + lam dt RA b,  b = be + dt RA (lam a - s f b)
        m = I[None]-(P.lam*dt)**2*(RA@RA)[None]+dt*s[:, None, None]*(RA*f[None, :])[None]
        rhs = be[:, None, :]+P.lam*dt*RC[None, :, None]*al[:, None, :]
        b = np.linalg.solve(m, rhs); al = al+P.lam*dt*np.einsum('j,kjc->kc', RA[2], b); be = b[:, 2, :]
    A, B, D = al[:, 0], be[:, 0], al[:, 1]
    return A, B, (B*D+np.exp(-s*P.M))/A, D

def logH(x, P): return -x*x/(4*P.h)+P.b*x
def chain(x, P, keep=3, bottom=-34.):
    """u=(F_+,F_-) at e^x, e^(x-h), ... starting from u=(1,1) at |s|<=e^bottom.  Returns the last levels [(x,u)]"""
    n = max(0, int(math.ceil((x.real.max()-bottom)/P.h))); u = np.ones((2, x.size), complex); out = []
    for k in range(n, -1, -1):
        xx = x-k*P.h; A, B, C, D = entries(np.exp(xx), P)
        u = P.p*np.array([B*u[0]+A*u[1], C*u[0]+D*u[1]]); out.append((xx, u))
    return out[-keep:]
def Yof(x, u, P): return np.array([u[0], np.exp(x/2)*u[1]/P.c])*np.exp(-logH(x, P))
def phase(x, P):
    """P(x) from three levels, one extrapolation step in s^(-1/2), and an error estimate"""
    r = math.exp(-P.h/2); v = [Yof(xx, u, P).sum(0)/4 for xx, u in chain(x, P)]
    e1 = (v[2]-r*v[1])/(1-r); e0 = (v[1]-r*v[0])/(1-r)
    return e1, np.maximum(abs(e1-e0), 1e-12)
def phase_damped(x, P, top=26.):
    """P(x) for |Im x|<=1.35 from |s| up to about e^top, with the change of the extrapolated value over one level"""
    x = np.asarray(x, complex); x = x+np.floor((top-x.real)/P.h)*P.h; n = int(math.ceil((x.real.max()+34)/P.h))
    X = np.array([x-k*P.h for k in range(n, -1, -1)]); E = [e.reshape(X.shape) for e in entries_damped(np.exp(X).ravel(), P)]
    u = np.ones((2, x.size), complex); v = []
    for k in range(n+1):
        A, B, C, D = (e[k] for e in E); u = P.p*np.array([B*u[0]+A*u[1], C*u[0]+D*u[1]]); v.append(Yof(X[k], u, P).sum(0)/4)
    r = math.exp(-P.h/2); e1 = (v[-1]-r*v[-2])/(1-r); e0 = (v[-2]-r*v[-3])/(1-r)
    return e1, np.maximum(abs(e1-e0), 1e-12)
def Tmat(x, P):
    s = np.exp(x); A, B, C, D = entries(s, P); r = np.exp((x-P.h)/2)
    return r/(2*P.c)*np.array([[B, P.c*A/r], [np.exp(x/2)*C/P.c, D*math.exp(P.h/2)]]), (A, B, C, D)
def detT(x, P):
    s = np.exp(x); return -math.exp(-P.h/2)*s/(4*P.c**2)*np.exp(-s*P.M)
def adj(T): return np.array([[T[1, 1], -T[0, 1]], [-T[1, 0], T[0, 0]]])
def mul(T, v): return np.einsum('ijk,jk->ik', T, v)

# ---------------------------------------------------------------- claim 1
def separated(v, e):
    """sampled test: do two phases differ by more than ten times the summed error estimates?"""
    i, j = v.argmax(), v.argmin(); return v[i]-v[j] > 10*(e[i]+e[j]), v.max()/v.min()
def claim1():
    ok = True; out = []; emax = chk = 0.; sep = 1e300
    for a, lam in [(2, .01), (1, .1), (1, 1), (.5, .5), (.4, .1), (.3, .5), (.25, 3), (3, 5)]:
        P = Par(a, lam); v, e = phase_damped(np.arange(8)*P.h/8, P); s, r = separated(v.real, e); ok &= s; i, j = v.real.argmax(), v.real.argmin(); sep = min(sep, (v[i]-v[j]).real/(e[i]+e[j])); emax = max(emax, (e/abs(v)).max())
        chk = max(chk, max(abs(p/w-1).max() for p, w in zip(entries_damped(np.array([.3, 7+5j, 90, 200+150j]), P), entries(np.array([.3, 7+5j, 90, 200+150j]), P))))
        out.append("(%g,%g):%.7g%s" % (a, lam, r, "" if s else " (not separated)"))
    P = Par(2, .01); v, e = phase_damped(np.log([1500., 100.]), P); r = (v[0]/v[1]).real
    known = 3.68 < r < 3.77
    # negative control: uniform law, product (1+e^{-s/2^k})/2, normalisation 1/s, phase function constant
    x = np.log(200.)+np.arange(8)*np.log(2)/8; pr = np.ones(8)
    for k in range(1, 60): pr *= .5*(1+np.exp(-np.exp(x)*2.**-k))
    ctrl, rc = separated(pr*np.exp(x), np.full(8, 1e-12))
    print("  sampled max/min of P over one real period, (a,lambda):ratio  "+"  ".join(out))
    print("  smallest separation in units of the summed error estimates %.0f (heuristic estimates, not certified bounds)" % sep)
    print("  largest relative change of P over the last level %.1e, two integrators for the matrix entries differ by at most %.1e" % (emax, chk))
    print("  a=2, lambda=0.01: P(log 1500)/P(log 100) = %.4f, enclosure in the note (3.68, 3.77)" % r)
    print("  negative control (uniform law, constant phase function): separated=%s, max/min-1=%.1e" % (ctrl, rc-1))
    report(1, ok and chk < 1e-6 and known and not ctrl, "sampled values of P differ at 8 pairs beyond ten times a heuristic error estimate, known ratio reproduced, constant control rejected. All pairs: written proof")

# ---------------------------------------------------------------- claim 2
def claim2():
    rng = np.random.default_rng(7); worst = 0.; low = 1e300; tm = []; ed = 0.
    # Lemma 2 with C1 = 2 + pi/q on random intervals, integrals by Gauss-Legendre panels
    gx, gw = np.polynomial.legendre.leggauss(12)
    for _ in range(300):
        a = rng.choice([.1, .3, 1, 2]); q = math.exp(-math.pi*a)
        s = 10**rng.uniform(-1, 3.3)*np.exp(1j*rng.uniform(-1, 1)*math.pi/2*rng.choice([1, .999999]))
        if s.real < 0: s = 1j*s.imag
        Phi = lambda t: 2*(1-np.exp(-a*t)*(np.cos(t)+a*np.sin(t)))/(1+a*a)
        u1, u, v, v1 = np.sort(rng.uniform(0, math.pi, 4))
        if rng.random() < .3: u1 = u = 0.
        if rng.random() < .3: v = v1 = math.pi
        n = int(20+abs(s)*(v-u)/2); ed_ = np.linspace(u, v, n+1); m = (ed_[1:]+ed_[:-1])/2; hw = (v-u)/n/2
        w = m[:, None]+hw*gx; I1 = (np.exp(-s*(Phi(v1)-Phi(w)))*gw).sum()*hw; I2 = (np.exp(-s*(Phi(w)-Phi(u1)))*gw).sum()*hw
        worst = max(worst, max(abs(I1), abs(I2))*math.sqrt(abs(s))/(2+math.pi/q))
    for a, lam in [(1, 1), (.3, .5), (2, .01), (.5, 2)]:
        P = Par(a, lam); row = []
        for S in (50, 200, 800):     # boundary of the region D and one interior ray
            sr = np.array([2/P.M*math.log(S), .5*S]); s = sr+1j*np.sqrt(S*S-sr*sr); T, (A, B, C, D) = Tmat(np.log(s), P)
            row.append(math.sqrt(S)*abs(T-.5).sum(1).max()); ed = max(ed, abs((A*C-B*D)-np.exp(-s*P.M)).max())
        tm.append(row)
        # Lemma 1 with the constants of its proof.  The start minimum is sampled on q<=|s|<=1
        gr, gt = np.meshgrid(np.linspace(-P.h, 0, 7), np.linspace(0, math.pi/2, 7)); x0 = (gr+1j*gt).ravel()
        m0 = abs(chain(x0, P, 1)[0][1]).max(0).min()
        for S in (30., 300.):
            th = np.array([math.pi/2, math.pi/2-.02, math.pi/2-.2, .5]); x = math.log(S)+1j*th; u = abs(chain(x, P, 1)[0][1]).max(0)
            nst = math.ceil(math.log(S)/P.h); lb = np.log(m0)+nst*math.log(P.p**2/2)-2*P.X0*S*np.cos(th); low = min(low, (np.log(u)-lb).min())
    dec = all(r[2] < 1.5*r[0] for r in tm)
    print("  Lemma 2: largest ratio integral/bound on 300 random cases %.3f (must be <= 1)" % worst)
    print("  sqrt|s| |T_s-Pi| at |s|=50,200,800: "+"  ".join("[%.2f %.2f %.2f]" % tuple(r) for r in tm))
    print("  Lemma 1: smallest log(|u|/bound) %.3f (must be >= 0), determinant identity error %.1e" % (low, ed))
    report(2, worst <= 1 and dec and low >= 0 and ed < 1e-10, "sampled inequalities of Lemmas 1 and 2, bounded scaled error of T_s, determinant. Uniform statement: written proof")

# ---------------------------------------------------------------- claim 3
def claim3():
    e9 = e10 = eg = 0.; bad = 1e300
    npt = 0; big = 0
    for a, lam, dl, rmin in [(.3, .5, .3, 12.), (.3, .5, .02, 12.), (.5, .5, .2, 12.), (.5, .5, .01, 20.), (1, 1, .25, 12.), (1, 1, .003, 20.), (.4, .1, .15, 12.)]:
        P = Par(a, lam); x = math.log(rmin)+np.arange(5)*P.h/5+1j*(math.pi/2-dl)
        n = max(1, int(math.log(500/rmin)/P.h)); Y = [Yof(*chain(x, P, 1)[0], P)]
        Ts = [Tmat(x+k*P.h, P)[0] for k in range(1, n+1)]
        for T in Ts: Y.append(mul(T, Y[-1]))
        # dual solution started from e=(1,-1) at level n.  Then (9) holds with (Y_1+Y_2)/4 at level n in place of P
        top = Y[-1].sum(0)/4; Z = [None]*(n+1); Z[n] = np.array([np.ones(5), -np.ones(5)], complex)
        for k in range(n, 0, -1): Z[k-1] = mul(adj(Ts[k-1]), Z[k])
        for k in range(n+1):
            w = (Y[k][1]*Z[k][0]-Y[k][0]*Z[k][1])/4; size = (abs(Y[k][1]*Z[k][0])+abs(Y[k][0]*Z[k][1]))/4
            e9 = max(e9, float(np.max(abs(w-top)/size))); assert np.isfinite(w/size).all()
        lg = lambda x: x*x/(2*P.h)+(1j*math.pi-math.log(4*P.c**2))/P.h*x-2*P.X0*np.exp(x)
        ld = 1j*math.pi-P.h/2+x+P.h-math.log(4*P.c**2)-np.exp(x+P.h)*P.M      # a logarithm of det T_{s/q} from (6)
        df = (lg(x+P.h)-lg(x)-ld)/(2j*math.pi); eg = max(eg, float(np.max(abs(df-np.round(df.real)))))
        # (10) multiplied by det T_{s/q}, which avoids underflow
        lhs = Y[1][0]*Z[0][0]/(Y[0][0]*Z[1][0]); det = np.exp(ld); term = 4*Ts[0][0, 1]*top/(Z[1][0]*Y[0][0]); sz = abs(lhs)+abs(det)+abs(term)
        assert np.isfinite(lhs).all() and np.isfinite(term).all() and np.isfinite(det).all()
        e10 = max(e10, float(np.max(abs(lhs-det-term)/sz))); npt += 5; sel = abs(det) > .01*sz; big += int(sel.sum())
        if sel.any(): bad = min(bad, float(np.min((abs(lhs+det-term)/sz)[sel])))
    print("  (9) error %.1e, functional equation of g %.1e, (10) error %.1e.  Points %d, with both terms of (10) visible %d, control with det sign reversed %.1e" % (e9, eg, e10, npt, big, bad))
    report(3, max(e9, eg, e10) < 1e-9 and big >= 5 and .01 < bad < 1e300, "identities (9), (10) and the equation of g hold at %d complex points (dual solution truncated at a finite level)" % npt)

# ---------------------------------------------------------------- claim 4
def claim4():
    rows = {}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs", "growth.csv")) as fh:
        for r in csv.DictReader(fh): rows.setdefault((float(r["a"]), float(r["lambda"])), []).append((float(r["delta"]), float(r["L"]), float(r["max_log_abs_P"]), float(r["rel_change"])))
    ok = True; dif = 0.; nf = 0
    for (a, lam), R in sorted(rows.items()):
        R.sort(key=lambda r: r[1]); P = Par(a, lam)
        for d, L, m, e in [r for r in R if .02 < r[0] < .3][::3][:2]:      # recompute stored rows with this program
            r0 = max(300., 12/P.M*math.log(1/d+3)/math.sin(d)); x = math.log(r0)+np.arange(96)*P.h/96+1j*(math.pi/2-d)
            dif = max(dif, abs(math.log(abs(phase(x, P)[0]).max())-m))
        U = np.array([(r[1], r[2]) for r in R if r[1] > 4]); L = U[:, 0]
        if len(L) < 8: print("  a=%g lambda=%g: only %d rows with L>4, not fitted" % (a, lam, len(L))); continue
        plain = np.polyfit(L, U[:, 1], 2)[0]*4*P.h
        co = np.linalg.lstsq(np.stack([(L+np.log(L))**2/4/P.h, L, 1+0*L], 1), U[:, 1], rcond=None)[0][0]
        ok &= abs(co-1) < .15 and abs(co/2-1) > .15; nf += 1            # control: 1/(2h) in place of 1/(4h)
        print("  a=%g lambda=%g: %d rows, 4<L<=%.2f, last log G/(L^2/4h)=%.3f, coefficient times 4h: (L+log L)^2 fit %.3f, plain L^2 fit %.3f" % (a, lam, len(L), L[-1], U[-1, 1]/(L[-1]**2/4/P.h), co, plain))
    print("  stored rows recomputed, largest difference in log G %.1e" % dif)
    report(4, ok and nf >= 5 and dif < 1e-4, "stored growth data reproduced at sampled rows, corrected fit within 15 percent of 1/(4h) at 5 pairs, 1/(2h) rejected. The limit: written proof")

# ---------------------------------------------------------------- claim 5
def claim5():
    ok = True
    for a, lam in [(.3, .5), (.5, .5)]:
        P = Par(a, lam); K = 48; co = []; bd = True; n = np.arange(1, 7); t = np.arange(K)*P.h/K
        for y in (1.0, 1.3):                          # p_{-n} is amplified on the line Im x = y
            v, e = phase_damped(t+1j*y, P); co.append(np.array([(v*np.exp(2j*math.pi*m*(t+1j*y)/P.h)).mean() for m in n]))
            bd &= bool((abs(co[-1]) <= abs(v).max()*np.exp(-2*math.pi*n/P.h*y)*(1+1e-9)).all())
        rel = abs(co[0]/co[1]-1)
        ok &= rel[:4].max() < 1e-2 and bd and abs(co[1]).min() > 0
        print("  a=%g lambda=%g: |p_n| exp(pi^2 n/h), n=1..6: %s, two-line disagreement n<=4: %.1e" % (a, lam, " ".join("%.3g" % z for z in abs(co[1])*np.exp(math.pi**2*n/P.h)), rel[:4].max()))
    report(5, ok, "first harmonics computed on two lines of the strip agree and are nonzero. The upper limit 1/(4h): written proof")

# ---------------------------------------------------------------- claim 6
def moments(a, lam, N, dps):
    """E X^d (d even), E X^d sigma (d odd) for d<=N from the stationary two-state linear dynamics"""
    mp.mp.dps = dps; a = mp.mpf(a); lam = mp.mpf(lam); out = [mp.mpf(1)]; prev = [mp.mpc(1)]
    for d in range(1, N+1):
        cur = []
        for j in range(d+1):
            k = d-j; t = (prev[j] if k else 0)-(prev[j-1] if j else 0); cur.append(mp.mpc(0, .5)*t/mp.mpc(a*d+2*lam*(d % 2), k-j))
        out.append(mp.re(mp.fsum(cur))*mp.factorial(d)); prev = cur
    return out
def claim6():
    ok = True; dF = 0.
    for a, lam in [("1", "0.1"), ("0.5", "0.5"), ("2", "0.01")]:
        N = 300; m = moments(a, lam, N, 260); m2 = moments(a, lam, N, 320); P = Par(float(a), float(lam)); mp.mp.dps = 260
        ok &= all(abs(m[d]/m2[d]-1) < mp.mpf(10)**-30 for d in range(2, N+1, 2))
        X0 = mp.coth(mp.pi*mp.mpf(a)/2)/(1+mp.mpf(a)**2)
        for s in (mp.mpc(12, 9), mp.mpc(3, 25)):          # model check at complex s: series against half-period product
            val = mp.exp(-s*X0)*mp.fsum(m[d]*s**d/mp.factorial(d) for d in range(N+1)); u = chain(np.array([complex(mp.log(s))]), P, 1)[0][1][0, 0]
            dF = max(dF, abs(complex(val)-u)/abs(u))
        ns = np.array([20, 30, 45, 70, 100, 150]); sn = 2*ns/float(X0);
        ph = phase_damped(np.log(sn), P)[0].real
        rat = np.array([float(m[2*n]/X0**(2*n)/2) for n in ns])*np.exp(-logH(np.log(sn), P)); sc = np.sqrt(ns)*abs(rat/ph-1)
        ok &= bool(sc.max() < .5)
        print("  a=%s lambda=%s: normalised moments %s, phase values %s, sqrt(n)*rel.diff %s" % (a, lam, np.round(rat, 4), np.round(ph, 4), np.round(sc, 2)))
    print("  F_+ at complex s, moment series against half-period product: largest relative difference %.1e" % dF)
    report(6, ok and dF < 1e-8, "moment recursion agrees with the half-period system and with P(log s_n) up to O(n^-1/2) in the sampled range. Nonconvergence: written proof")

for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
good = all(OK.get(i) for i in range(1, 7))
print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
