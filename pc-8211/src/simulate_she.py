"""Lattice simulation of the Ito heat equation on the ring (illustration only, not part of the proof).
usage: simulate_she.py M lam t samples seed.  Splitting: exact lattice heat step, then exact noise step."""
import sys, math, numpy as np
M, lam, t, n, seed = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed); dt = 0.25/M**2; steps = round(t/dt); dt = t/steps
q = np.arange(M//2+1); heat = np.exp(-M*M*(1-np.cos(2*np.pi*q/M))*dt)
m = lam+lam**3/3; S = (-1.0, 0.5, 1.0, 2.0); out = {}
bs = 2000; H = {'stationary': [], 'flat': []}
for _ in range(n//bs):
    x = np.arange(M)/M; b = np.cumsum(rng.normal(size=(bs, M)), axis=1)/math.sqrt(M)
    b = np.concatenate([np.zeros((bs, 1)), b], axis=1); b = b[:, :M]-x*b[:, M:]
    Z = np.concatenate([np.exp(-2*lam*b), np.ones((bs, M))])
    for _ in range(steps):
        Z = np.fft.irfft(np.fft.rfft(Z, axis=1)*heat, n=M, axis=1)
        xi = rng.normal(size=(bs, M))*math.sqrt(M*dt)
        Z *= np.tile(np.exp(-2*lam*xi-2*lam*lam*M*dt), (2, 1))
    h = -np.log(Z[:, 0])/(2*lam); H['stationary'].append(h[:bs]); H['flat'].append(h[bs:])
def G(v): 
    k = np.arange(1, 200001); a = 2*np.pi**2*k**2; return float(np.sum(v*v/(a+v+np.sqrt(a*a+2*a*v))))
def rho(s): s = abs(s); return 1-s*math.sqrt(math.pi/8)*math.exp(s*s/8)*math.erfc(s/math.sqrt(8))
print(f"M={M} lam={lam} t={t} samples={n} m*t={m*t:.4f}")
for kd, h in H.items():
    h = np.concatenate(h)-m*t; se = h.std()/math.sqrt(len(h))
    print(f"{kd}: mean-m*t={h.mean():+.4f} (se {se:.4f}) var={h.var():.4f} (t={t}, upper for stationary {t*(1+lam**2/3)+1/3:.4f})")
    for s in S:
        if 2*lam*s < -math.pi**2: continue
        e = np.exp(s*h); lo = s*s*t/2-(abs(s)*math.sqrt(math.pi/8) if kd == 'flat' and s < 0 else 0)
        up = s*s*t/2+s*s/6+t*G(2*lam*s)-(math.log(rho(s)) if kd == 'flat' and s > 0 else 0)
        print(f"  s={s:+.1f}: lower {lo:+.4f}  log mgf {math.log(e.mean()):+.4f} (se {e.std()/e.mean()/math.sqrt(len(h)):.4f})  upper {up:+.4f}")
