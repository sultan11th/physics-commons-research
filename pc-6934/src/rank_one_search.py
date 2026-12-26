"""Search for large QFI/n with L=|g><e| (d=2, or d=3 with one non-radiating level) and piecewise constant drives.
Usage: python3 -I rank_one_search.py d SEGMENTS PROJECT(0/1) SEED SECONDS. A search, so its values are lower estimates of the best constant."""
import os, sys, time
a = sys.argv; sys.argv = ['x', '0']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verify.py')).read().split("if __name__")[0])
from scipy.optimize import minimize
d, m, pr, seed, sec = map(int, a[1:]); rng = np.random.default_rng(seed); L = np.zeros((d, d), complex); L[0, 1] = 1; t0 = time.time(); D = d*d
def ratio(x):
    segs = []
    for i in range(m):
        z = x[i*(D+1):(i+1)*(D+1)]; A = z[:D].reshape(d, d); segs.append((np.triu(A) + np.triu(A, 1).T + 1j*(np.tril(A, -1) - np.tril(A, -1).T), 30/(1 + np.exp(-z[D]))))
    y = x[m*(D+1):]; p = y[:d] + 1j*y[d:2*d]; f = y[2*d:3*d] + 1j*y[3*d:]; p = p/np.linalg.norm(p); f = f/np.linalg.norm(f)
    try: F, n, q = qfi(segs, L, np.outer(p, p.conj()), np.outer(f, f.conj()) if pr else None)
    except Exception: return 0.
    return F/n if np.isfinite(F) and n > 1e-4 and q > 1e-3 and np.abs(x).max() < 40 else 0.
best = 0
while time.time() - t0 < sec:
    x = max((rng.normal(size=m*(D+1) + 4*d)*rng.choice([.5, 1, 2]) for _ in range(20)), key=ratio); end = t0 + sec
    def fun(z):
        if time.time() > end: raise StopIteration
        global best; v = ratio(z); best = max(best, v); return -v
    try: minimize(fun, x, method="L-BFGS-B")
    except StopIteration: pass
print(f"d={d} segments={m} projection={pr} seed={seed}: largest QFI/n found {best:.3f}, proved bound 162.51", flush=True)
