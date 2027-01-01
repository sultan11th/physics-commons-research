"""Checks for the theorem on higher response moments (see proof.md). Units zeta = v0 = 1 in all numerical parts.
Run from inside this folder: python3 -I verify.py   (numpy only, one core, about a minute)
What a PASS line means is written in the line. The theorem itself rests on proof.md, not on these numbers."""
import sys, os, math, numpy as np
from fractions import Fraction as Q
HERE = os.path.dirname(os.path.abspath(__file__)); res = {}
def claim(n, ok, text): res[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)

# ---------- exact interval arithmetic for the test path q(s) = -s/2 + sin s ----------
PI = (Q(314159265358979, 10**14), Q(314159265358980, 10**14))
def sin_iv(x):                       # enclosure of sin at a rational x, |x| <= 13, Taylor with remainder
    t, s, k = x, x, 1
    while True:
        t = -t*x*x/((2*k)*(2*k+1)); s += t; k += 1
        if k > 20 and abs(t) < Q(1, 10**15): return s-abs(t), s+abs(t)   # alternating and decreasing from here on
def q_iv(a, b):                      # enclosure of q on [a,b], |q'| <= 3/2
    m = (a+b)/2; lo, hi = sin_iv(m); r = Q(3, 2)*(b-a)/2; return -m/2+lo-r, -m/2+hi+r
def cover(a, b, h=Q(1, 200)):        # bounds of q on [a,b], a and b rational
    n = int((b-a)/h)+1; st = (b-a)/n; L = [q_iv(a+i*st, a+(i+1)*st) for i in range(n)]
    return min(l for l, _ in L), max(u for _, u in L)
def path_table(level=Q(2), tol=Q(6, 100), w=Q(1, 10), verbose=True):
    lo, hi = PI; r0 = Q(1, 20); ok = []
    early = cover(Q(-12), hi/3)[0] + level - tol                  # before the descent: no contact
    m = q_iv(5*lo/3, 5*hi/3); qmin_hi = m[1]                      # upper bound of the first minimum
    glo = cover(Q(-12), Q(13, 5)*hi)[0]                           # lower bound up to 2.6 pi
    fl = cover(2*lo-r0, Q(5, 2)*hi)[0]                            # flight, including the last piece before the cut
    end = cover(Q(11, 3)*lo-r0, Q(11, 3)*hi)[1]                   # end of the second contact
    ok += [early > 0, qmin_hi+level+tol+w < 0, fl-tol > qmin_hi+tol+w, end+tol < glo-tol-w]
    # far past, s <= -12: -s/2 >= 6 and |omega0 psi| <= 2
    ok += [Q(6)-2+level > 0]
    if verbose: print("  margins: early %.3f, contact %.3f, flight minus shift %.3f, second contact %.3f" % (early, -(qmin_hi+level+tol+w), fl-2*tol-w-qmin_hi, glo-2*tol-w-end))
    return all(ok)

# ---------- pathwise solver for an arbitrary memory kernel (implicit Euler, its response is exact for the discrete equation) ----------
def solve(F, w, lam, dt, shift=None, prehist=0):
    """zeta z' = lam (F+z)^- - sum_j w_j [z_i - z_{i-j}], z = 0 before the start. Returns z, V''."""
    n = len(F); J = len(w)-1; z = np.zeros(n+J); K = np.zeros(n); wr = w[1:][::-1]; A = 1/dt+w[1:].sum()
    for i in range(1, n):
        b = z[J+i-1]/dt + wr@z[i:i+J]; zz = b/A
        if F[i]+zz < 0: zz = (b-lam*F[i])/(A+lam); K[i] = lam
        z[J+i] = zz
    return z[J:], K
def respond(K, P, w, dt):
    n = len(K); J = len(w)-1; u = np.zeros(n+J); wr = w[1:][::-1]; A = 1/dt+w[1:].sum()
    for i in range(1, n): u[J+i] = (u[J+i-1]/dt + wr@u[i:i+J] + K[i]*P[i])/(A+K[i])
    return u[J:]
def kernel(shape, width, chi1, dt):
    J = max(3, int(round(8*width/dt))); t = np.arange(J+1)*dt; w = shape(t/width); w[0] = 0; return w*chi1/(w*t).sum()
SH = [lambda x: np.exp(-x), lambda x: np.exp(-10*(x-1)**2), lambda x: 10*np.exp(-10*x)+0.1*(x < 3)]

def recollision(lam, sh, chi1, path):
    dt = 0.2/lam; t = np.arange(-3, 11*np.pi/3+dt/2, dt); w = kernel(sh, 5/lam, chi1, dt)
    P = np.clip((2.2*np.pi-t)/(0.2*np.pi), 0, 1); z, K = solve(path(t), w, lam, dt); u = respond(K, P, w, dt)
    return (K*u)[t >= 2.5*np.pi].sum()*dt

def lemmas(seed, trials):
    rng = np.random.default_rng(seed); worst = 0; conv = 0
    for k in range(trials):
        errs = []
        c = rng.uniform(0.1, 3); sh = SH[k % 3]; a = rng.normal(size=6); ph = rng.uniform(0, 6.28, 6); dr = rng.uniform(0.2, 1)
        path = lambda t: 1.0 - dr*t + sum(a[j]*(np.sin((j+1)*t+ph[j])-math.sin(ph[j]))/(j+1)**2 for j in range(6))
        for lam in (40, 400):
            dt = 0.25/lam; t = np.arange(0, 6, dt); F = path(t); w = kernel(sh, 3/lam, c, dt); z, K = solve(F, w, lam, dt)
            M = np.maximum.accumulate(np.maximum(-F, 0)); errs.append(abs(z-M).max())
            if lam == 40:
                P = np.clip(np.sin(2*t+ph[0]), 0, 1); h = 0.05; u = respond(K, P, w, dt)
                conv = max(conv, ((z-solve(F+h*P, w, lam, dt)[0])/h-u).max(), (u-(solve(F-h*P, w, lam, dt)[0]-z)/h).max())
        worst = max(worst, errs[1]/max(errs[0], 1e-12)) if errs[0] > 1e-9 else worst
    return worst, conv

# ---------- independent Monte Carlo sweep of the stationary pair process (exact discrete adjoint) ----------
def sweep(w, MC, phi, lam, dt, N, rng, group=2000, chunk=250):
    """One Monte Carlo sweep. Returns input chi1, free velocity variance, means and standard errors over samples.
    The energy entry is the exact balance of the discrete scheme: with B >= 0 the convexity loss of one implicit step,
    sum_{j>=1} r_j (D_j-D_{j-1}+D_1)/dt + p D_1/dt - sum_j k_j c_j - rho <B>/dt = 0. It tends to the continuous one as dt -> 0."""
    n = len(w)-1; lag = np.arange(n+1)*dt; M = 2**int(np.ceil(np.log2(4*n))); om = 2*np.pi*np.arange(M)/M; e = 1-np.exp(-1j*om)
    chi1 = (w*lag).sum(); ww = np.zeros(M); ww[1:n+1] = w[1:]; L = e/dt+ww.sum()-np.fft.fft(ww); c0 = dt/(1+chi1)
    C = np.zeros(M); C[:n+1] = MC; C[M-n:] = MC[1:][::-1]; SC = np.maximum(np.fft.fft(C).real, 0)
    K = np.full(M, c0, complex); K[1:] = e[1:]/L[1:]; Sd = SC*abs(K)**2; R = np.fft.ifft(Sd).real+c0**2
    D = np.zeros(n+1); D[1:] = np.cumsum(np.cumsum(R[:n+1])[:n])-0.5*R[0]*np.arange(1, n+1)
    wr = w[1:][::-1]; A = 1/dt+w[1:].sum(); rho = phi/2; stats = []; psi = np.zeros(n+1); psi[1:] = (np.diff(D)+D[1])/dt
    kern = np.fft.ifft(K/dt).real[:n+1]                            # velocity response to a force, per step
    for _ in range(N//(2*group)):
        g = np.fft.fft((rng.normal(size=(group, M))+1j*rng.normal(size=(group, M)))*np.sqrt(Sd/M), axis=1)[:, :n]
        g = np.concatenate([g.real, g.imag]); g += c0*rng.normal(size=(2*group, 1)); u = -rng.exponential(size=2*group)
        F = np.empty((n+1, 2*group)); F[n] = u; F[:n] = (u[:, None]-np.cumsum(g[:, ::-1], axis=1)).T[::-1]+D[1:][::-1, None]
        first = np.argmax(F < 0, axis=0); order = np.argsort(first)        # nothing happens before the first contact
        for q in range(0, 2*group, chunk):
            ix = order[q:q+chunk]; i0 = max(first[ix[0]]-1, 0); Fc = F[i0:, ix]; nn = n-i0; sh = Fc.shape
            z = np.zeros(sh); Kk = np.zeros(sh)
            if i0 == 0: Kk[0] = lam*(Fc[0] < 0)
            for i in range(1, nn+1):
                b = z[i-1]/dt+wr[n-i:]@z[:i]; zz = b/A; c = Fc[i]+zz < 0
                z[i] = np.where(c, (b-lam*Fc[i])/(A+lam), zz); Kk[i] = lam*c
            h = Fc+z; f = np.where(Kk > 0, -lam*h, 0); y = np.zeros(sh); y[nn] = 1/(A+Kk[nn])
            for i in range(nn-1, -1, -1): y[i] = (y[i+1]/dt+w[1:nn-i+1]@y[i+1:])/(A+Kk[i])
            r = rho*(Kk[nn]*y*Kk)[::-1]; cc = rho*(f[nn]*f)[::-1]; l = lag[:nn+1, None]; V = lambda x: lam/2*np.minimum(x, 0)**2
            B = V(h[nn-1])-V(h[nn])+f[nn]*(h[nn-1]-h[nn])
            stats.append(np.array([(r*l).sum(0), (r*l**2).sum(0), cc[0],
                psi[:nn+1]@r + rho*f[nn]*D[1]/dt - kern[:nn+1]@cc - rho*B/dt, rho*(Kk[nn]-f[nn])-r.sum(0), (r*l*(l > 0.25)).sum(0)]))
    s = np.concatenate(stats, axis=1); return chi1, R[0]/dt**2, s.mean(1), s.std(1, ddof=1)/math.sqrt(s.shape[1])
# means: chi1, chi2, M_C(0), energy balance, kappa-chi0, first moment of lags above 1/4

def one_collision(phi, lam, K=4001, smax=9.0):
    """Exact finite-stiffness one-sweep values from free kernels (no memory, constant noise), by quadrature.
    Free path u + xi t + t^2/2, seen from the observation time 0. First contact at time -a with speed -c (c>0):
    weight e^{u} N(xi) du dxi = c N(c) dc da, then h' = -c+s+lam*h^-, s = time since contact."""
    N = lambda c: np.exp(-c*c/2)/math.sqrt(2*math.pi)
    def simp(y, x): h = x[1]-x[0]; return h/3*(y[0]+y[-1]+4*y[1:-1:2].sum(0)+2*y[2:-1:2].sum(0))
    c = np.linspace(0, 9, 1201); out = np.zeros((3, len(c)))
    for i, ci in enumerate(c[1:], 1):
        def g(s): return (ci+1/lam)*(1-np.exp(-lam*s))/lam-s/lam      # overlap h^-
        lo, hi = ci, ci+2/lam+1e-9
        while g(hi) > 0: hi += 1/lam
        for _ in range(80): mid = (lo+hi)/2; lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
        x = np.linspace(0, 1, 2001); s = hi*x**3; J = 3*hi*x**2          # finer near the impact
        E = np.exp(-lam*s)
        o1 = simp((1-E*(1+lam*s))*J, x); o2 = simp((2/lam-E*(lam*s*s+2*s+2/lam))*J, x)   # int lam^2 e^{-lam r} r^n dr
        out[:, i] = np.array([o1, o2, simp(lam**2*g(s)**2*J, x)])*ci*N(ci)
    return phi/2*np.array([simp(o, c) for o in out])

if __name__ == "__main__":
    print("Part A. Test path used in the recollision step, exact rational intervals")
    a = path_table(); neg = path_table(level=Q(4), verbose=False)
    claim(1, a and not neg, "the explicit path q(s)=-s/2+sin s has contact, flight and second contact with the margins used in proof.md Section 8 (interval proof). A wrong level is rejected. The theorem itself rests on proof.md.")
    print("Part B. Weight of a second hit on that path, memory kernels of width 5/lambda")
    path = lambda t: -t/2+np.sin(t)+2; W = []
    for lam in (50, 200):
        for sh in SH:
            for c in (0.3, 2.0): W.append((lam, c, recollision(lam, sh, c, path)))
    for lam, c, x in W: print(f"  lambda {lam} chi1 {c}: weight {x:.4f}, limit {1+c:.4f}")
    nc = recollision(200, SH[0], 0.3, lambda t: 2-t/2); print(f"  control, path without flight: weight {nc:.1e}")
    claim(2, all(abs(x-1-c) < 0.01 for l, c, x in W) and nc < 1e-6, "delayed response weight equals zeta+chi1 within 0.01 on the test path for three kernel shapes, and vanishes on a path without flight (numerical test of Lemma 7 and Section 8).")
    r, cv = lemmas(1, 12); print(f"  random paths: largest error ratio lambda 400 against 40 is {r:.3f}, largest violation of the convexity bounds {cv:.1e}")
    claim(3, r < 0.35 and cv < 1e-9, "stability and convexity lemmas on 12 random smooth paths with random kernels (numerical test of Lemmas 7 and 8).")
    print("Part C. Exact identities at finite stiffness"); ok = True
    for lam in (10, 100, 1000):
        x = one_collision(1, lam); ok &= abs(x[0]-x[2]) < 1e-5; print(f"  one collision, lambda {lam}: chi1 {x[0]:.7f}  M_C(0) {x[2]:.7f}  chi2*lambda {x[1]*lam:.4f}")
    rng = np.random.default_rng(5); dt = 0.02; lg = np.arange(401)*dt; w = kernel(SH[0], 0.15, 0.6, dt); w = np.r_[w, np.zeros(401-len(w))]
    _, _, m, e = sweep(w, 0.5*np.exp(-lg), 1.5, 25, dt, 60000, rng)
    print(f"  arbitrary input kernels: energy balance {m[3]:.5f}({e[3]:.5f}), kappa-chi0 {m[4]:.4f}({e[4]:.4f})")
    claim(4, ok and abs(m[3]) < 4*e[3] and abs(m[4]) < 4*e[4], "energy balance and kappa=chi0: agreement to 1e-5 by quadrature for one collision, and within 4 standard errors by Monte Carlo for arbitrary kernels.")
    print("Part D. Self-consistent solution at scaled density 1, lambda 100 (stored kernels, independent code)")
    d = np.loadtxt(os.path.join(HERE, "runs", "kernel_phi1_lam100.csv"), delimiter=","); w, MC = d[:, 0], d[:, 1]; lg = np.arange(len(w))*0.004
    c1, s2, m, e = sweep(w, MC, 1.0, 100, 0.004, 60000, rng)
    i2 = (w*lg**2).sum(); tl = (w*lg)[lg > 0.25].sum()
    for nm, i, o, er in (("chi1", c1, m[0], e[0]), ("chi2", i2, m[1], e[1]), ("M_C(0)", MC[0], m[2], e[2]), ("first moment above lag 1/4", tl, m[5], e[5])): print(f"  {nm}: stored {i:.4f}, recomputed {o:.4f}({er:.4f})")
    print(f"  velocity variance times (1+chi1): {s2*(1+c1):.4f}, theorem 1"); fz = [one_collision(1, l)[1] for l in (100, 200)]
    print(f"  control without force noise: chi2 {fz[0]:.5f} at lambda 100, {fz[1]:.5f} at lambda 200")
    good = all(abs(i-o) < 4*er for i, o, er in ((c1, m[0], e[0]), (i2, m[1], e[1]), (MC[0], m[2], e[2]), (tl, m[5], e[5])))
    claim(5, good and abs(s2*(1+c1)-1) < 0.02 and m[5] > 4*e[5] and fz[1] < 0.55*fz[0], "stored kernels are a fixed point within 4 standard errors, with nonzero first moment above lag 1/4. Without force noise chi2 falls as 1/lambda (Monte Carlo illustration, not part of the proof).")
    sys.exit(0 if all(res.values()) and len(res) == 5 else 1)
