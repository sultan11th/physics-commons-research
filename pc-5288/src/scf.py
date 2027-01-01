"""Self-consistent stationary solution of the gap process (damped iteration, Monte Carlo).
usage: scf.py WORKDIR phi lam dt T N iters procs tag   (units zeta = v0 = 1)"""
import sys, subprocess, os, numpy as np
wd, phi, lam, dt, T, N, iters, procs, tag = sys.argv[1], *map(float, sys.argv[2:6]), *map(int, sys.argv[6:9]), sys.argv[9]
here = os.path.dirname(os.path.abspath(__file__)); rho = phi/2; n = int(round(T/dt)); M = 2**int(np.ceil(np.log2(4*n)))
lag = np.arange(n+1)*dt; w = np.zeros(n+1); w[1] = phi/4/dt; MC = phi/4*np.array([__import__('math').erfc(t/2**.5) for t in lag])
k = np.arange(M); om = 2*np.pi*k/M
def free(w, MC):
    chi1 = (w*lag).sum(); c0 = dt/(1+chi1)
    ww = np.zeros(M); ww[:n+1] = w; ww[0] = 0
    L = (1-np.exp(-1j*om))/dt + ww.sum() - np.fft.fft(ww)
    C = np.zeros(M); C[:n+1] = MC; C[M-n:] = MC[1:][::-1]; S = np.maximum(np.fft.fft(C).real, 0)
    tr = np.ones(M, complex); tr[0] = c0; tr[1:] = (1-np.exp(-1j*om[1:]))/L[1:]
    Sd = S*abs(tr)**2; R = np.fft.ifft(Sd).real + c0**2
    D = np.zeros(n+1)   # D_j = half the variance of a sum of j increments
    cs = np.cumsum(R[:n+1]); D[1:] = np.cumsum(cs[:n]) - 0.5*R[0]*np.arange(1, n+1)
    return chi1, c0, np.sqrt(Sd/M), D, R[0]/dt**2
hist = []
for it in range(iters):
    chi1, c0, a, D, s2 = free(w, MC)
    inp = f"{wd}/in_{tag}.bin"; np.concatenate([[n, M, dt, 1.0, lam], w, D, [c0], a]).tofile(inp)
    ps = [subprocess.Popen([f"{wd}/gap", inp, f"{wd}/o_{tag}_{p}.bin", str(N//procs), str(1000*it+p+1)]) for p in range(procs)]
    for p in ps: assert p.wait() == 0
    CC = np.zeros(n+1); RR = np.zeros(n+1); bs = []
    for p in range(procs):
        r = np.fromfile(f"{wd}/o_{tag}_{p}.bin"); CC += r[:n+1]; RR += r[n+1:2*n+2]; bs.append(r[2*n+2:].reshape(20, 7))
    tot = (N//procs)*procs; CC *= rho/tot; RR *= rho/tot; bs = np.concatenate(bs)*rho*20*procs/tot
    m = bs.mean(0); e = bs.std(0, ddof=1)/len(bs)**.5
    c1 = (RR*lag).sum(); hist.append([c1, m[0], m[1], m[3]])
    print(f"it {it} chi1in {chi1:.4f} chi1out {c1:.4f} chi2 {m[0]:.5f}({e[0]:.5f}) chi3 {m[1]:.5f}({e[1]:.5f}) MC0 {m[3]:.4f}({e[3]:.4f}) p {m[2]:.4f} "
          f"E: s2*(1+chi1) {s2*(1+chi1):.4f} <f hdot> {m[5]:.4f}({e[5]:.4f}) kappa-chi0 {m[6]-m[2]-RR.sum():.3f} of {RR.sum():.1f} tail.25 {RR[lag>.25].sum():.4f} tail.5 {RR[lag>.5].sum():.4f}", flush=True)
    b = 1.0 if it < 3 else 0.5 if it < 6 else 0.25
    w = (1-b)*w + b*RR; w[0] = 0; MC = (1-b)*MC + b*CC
np.savez(f"{wd}/scf_{tag}.npz", lag=lag, w=w, MC=MC, hist=np.array(hist))
