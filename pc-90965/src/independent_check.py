"""Second implementation, shares no code for the bounds with verify.py (only the part mp loads verify.py, to test its enclosures). Floating point consistency tests, not part of the proof.
usage: python3 independent_check.py DIR_WITH_CERTIFICATES PART     PART = residual 0..2 | weak SEED | finite FLOOR | mp"""
import json, sys, os
import numpy as np
D, part = sys.argv[1], sys.argv[2]; pi = np.pi
lc = json.load(open(os.path.join(D, "lower_cert.json"))); uc = json.load(open(os.path.join(D, "upper_cert.json"))); SC = lc["scale"]
def series(a): return lambda t: (lambda th: (np.sin(np.outer(th, 2*np.arange(len(a))+1))@a/pi, np.cos(np.outer(th, 2*np.arange(len(a))+1))@a))(np.arccos(np.clip(2*t, -1, 1)))
def kap(b):
    p = np.array(b["p"])/SC
    return lambda t: (lambda th: np.sin(th)*(np.cos(2*np.outer(th, np.arange(len(p))))@p)/(2*pi))(np.arccos(np.clip(2*t, -1, 1)))
x, w = np.polynomial.legendre.leggauss(2400); th = (x+1)*pi/2; t = np.cos(th)/2; dt = w*pi/2*np.sin(th)/2      # quadrature in t
def pv(ft, fy, y):   # principal value of int f(u)/(y-u) du on the band by subtraction, ft=f(nodes), fy=f(y)
    return ((ft-fy)/(y-t)*dt).sum() + fy*np.log((.5+y)/(.5-y))
if part == "residual":
    ys = np.array([0.0123, -0.0987, 0.2017, 0.2991, -0.3456, 0.4321, 0.4803])
    for b in lc["blocks"][int(sys.argv[3]):int(sys.argv[3])+1]:
        al = b["alpha"]/SC*pi; k = kap(b)
        for e in b["ends"]:
            a = np.array(e["a"])/SC; s = 2*pi*float(e["sigma"]); m0 = e["m0"]/SC; g = series(a)
            rh, Hr = g(t); kt = k(t)
            err = max(abs(pv(rh, g(np.array([y]))[0][0], y)-g(np.array([y]))[1][0]) for y in ys)
            grid = np.cos((np.arange(3001)+.5)*pi/3001)/2; wt = pi/3001*np.sqrt(.25-grid**2)
            rg, Hg = g(grid); kg = k(grid); r = 2/(1-4*grid**2)+2*al*rg+2*np.array([pv(kt*Hr, kg[i]*Hg[i], y) for i, y in enumerate(grid)])-2*pi**2*kg*rg+s*kg-m0
            F0 = (2/(1-4*t*t)*rh*dt).sum()+al*((rh**2*dt).sum()-10/9)-(kt*(Hr**2+pi**2*rh**2-s*rh)*dt).sum()
            neg = np.maximum(-r, 0); beta = al-2*pi**2*kt.max()
            v = F0-(np.maximum(r, 0)*rg*wt).sum()-(neg**2*wt).sum()/4/beta
            print("M=%.6f  H-check %.1e  cost bound by direct quadrature %.7f" % (1/s, err, v/2/s), flush=True)
if part == "weak":  # random pairs without symmetry: F_s(rho) must exceed the certified D(s), costs of feasible pairs must exceed L
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1); nm = 2*len(uc["a"]); base = np.zeros(nm); base[0::2] = np.array(uc["a"])/uc["scale"]
    L = 3000; tt = (np.arange(L)+.5)*pi/L; n = np.arange(1, nm+1); S = np.sin(np.outer(tt, n)); C = np.cos(np.outer(tt, n)); d = pi/L*np.sin(tt)/2; y = np.cos(tt)/2
    ends = [(b["alpha"]/SC*pi, kap(b)(y), 2*pi*float(e["sigma"])) for b in lc["blocks"] for e in b["ends"]]
    cb = [0.122352802, 0.115521715, 0.115515735, 0.115515452, 0.115518243, 0.116692335]
    feas = 0; tried = 0; mc = 9; mF = [9e9]*6
    while tried < 2500:
        tried += 1; a = np.array(base) if tried % 3 else np.eye(nm)[0]*4
        m = rng.integers(4, 40); z = np.zeros(nm); z[1:m] = rng.normal(size=m-1)/np.arange(2, m+1)**rng.uniform(0, 2); z[1] = 0
        if tried % 2: z[1::2] *= .1
        a = a+z*10**rng.uniform(-5, 0); rho = S@a/pi
        if tried % 3 == 2: a = .97*a+.03*4*np.eye(nm)[0]; rho = S@a/pi
        if rho.min() < 0: continue
        g2 = (C@a)**2+(S@a)**2; r2 = (rho**2*d).sum(); q = (rho/g2).max(); edge = max(a.sum(), -(a*(-1.)**n).sum())
        for i, (al, k, s) in enumerate(ends):
            F = (a.sum()-(a*(-1.)**n).sum())/2+al*(r2-10/9)-(k*(g2-s*rho)*d).sum(); mF[i] = min(mF[i], F/2/s-cb[i])
        if r2 <= 10/9: feas += 1; mc = min(mc, q*edge/2)
    print("random pairs with rho>=0 kept, feasible:", feas, " least cost %.8f (must be >= 0.115515)" % mc); print("least F_s/(2s) minus certified value, six ends:", " ".join("%.2e" % v for v in mF))
if part == "finite":
    a = np.array(uc["a"])/uc["scale"]; edge = a.sum()
    for N in (500, 1000, 2000, 4000):
        tj = -.5+(np.arange(N)+.5)/N; rh, Hr = series(a)(tj); q = rh/(Hr**2+pi**2*rh**2); sg = float(sys.argv[3])*2/edge; aj = q+sg/np.log(N)
        A = np.zeros((N+1, N+1)); A[np.arange(1, N+1), np.arange(1, N+1)] = tj; A[0, 1:] = A[1:, 0] = np.sqrt(aj/N)
        w2 = np.linalg.eigh(A)[1][0]**2; print("N=%d contrast/log N=%.5f (limit %.5f)  (N+1)R_N=%.5f  outer part %.4f  feasible at this N: %s  bound 10/9=%.5f floor fraction %s" % (N, aj.max()/aj.min()/np.log(N), q.max()/sg, (N+1)*(w2**2).sum(), (N+1)*(w2[0]**2+w2[-1]**2), 'yes' if (N+1)*(w2**2).sum() <= 10/9 else 'NO', 10/9, sys.argv[3]), flush=True)
if part == "mp":    # enclosures of verify.py against 50 digit values
    import mpmath as mp, importlib.util; mp.mp.dps = 50
    sp = importlib.util.spec_from_file_location("v", os.path.join(D, "verify.py")); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v); v.SC % SC == 0 or sys.exit(1)
    assert v.PL < v.Fr(str(mp.pi)[:48]) + v.Fr(1, 10**45) and v.PU > v.Fr(str(mp.pi)[:48]) - v.Fr(1, 10**45); rng = np.random.default_rng(3)
    print("table error", max(abs(mp.mpf(float(v.TAB[i]))-mp.cos(mp.pi*int(i)/(2*v.N))) for i in list(rng.integers(0, 4*v.N, 3000))+[0, 1, v.N-1, v.N, v.N+1, 2*v.N, 3*v.N, 4*v.N-1]) < mp.mpf(2)**-53)
    Fr = v.Fr; b = lc["blocks"][1]; e = b["ends"][0]; m = v.Multiplier(Fr(b["alpha"], SC), [Fr(z, SC) for z in b["p"]]); R, C, G2 = v.from_a([Fr(z, SC) for z in e["a"]])
    f = R.scale(2*m.al)+v.conj(m.lam*C)-m.lam*R; val, er = f.nodes(); lo = f.lower_cells(); up = f.upper_cells(); worst = 0; bad = 0
    ev = lambda th: mp.fsum(mp.mpf(z.numerator)/z.denominator*mp.cos(k*th) for k, z in f.c.items())+mp.fsum(mp.mpf(z.numerator)/z.denominator*mp.sin(k*th) for k, z in f.s.items())
    for i in list(rng.integers(0, v.N, 150))+[0, v.N-1]:
        i = int(i); hh = mp.pi/2/v.N; worst = max(worst, abs(ev(i*hh)-mp.mpf(float(val[i])))/er)
        z = ev((i+mp.mpf(rng.random()))*hh); bad += not (lo[i] <= z <= up[i])
    print("node error / stated bound %.3f, cell enclosures violated: %d" % (worst, bad))
    # exact integrals against quadrature
    q1 = mp.mpf(0); th = [mp.pi*(j+mp.mpf(1)/2)/3000 for j in range(3000)]; aa = [mp.mpf(z)/SC for z in e["a"]]
    RR = [mp.fsum(z*mp.sin((2*k+1)*y) for k, z in enumerate(aa)) for y in th[:1500]]; I = 2*mp.fsum(r*r*mp.sin(y) for r, y in zip(RR, th))*mp.pi/3000; J = v.int_sq(R); print("int R^2 sin: exact %.10f quadrature %.10f" % (float(J), float(I)))
