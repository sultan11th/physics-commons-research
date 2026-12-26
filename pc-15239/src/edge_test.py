# usage: python3 -I edge_test.py SRC_DIR LAW N MATRICES SEED OUT    (28 worker processes)
# Mean eigenvalue density at the edge, all angles pooled, in bins of x = sqrt(N)(|lambda|-1).
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from laws import sample
from multiprocessing import Pool
E = np.arange(-1.5, 1.51, .5)
def job(a):
    law, N, n, seed = a
    rng = np.random.default_rng(seed); H = []
    for _ in range(n):
        l = np.linalg.eigvals(sample(law, N, rng)); x = np.sqrt(N)*(abs(l)-1)
        w = abs(x) < 1.5
        H.append(np.r_[np.histogram(x, E)[0], np.cos(3*np.angle(l[w])).sum(), np.cos(4*np.angle(l[w])).sum()]/np.sqrt(N))
    return np.array(H)
if __name__ == "__main__":
    law, N, n, seed, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    k = 4*7
    with Pool(7) as P: H = np.concatenate(P.map(job, [(law, N, n//k+1, seed+i) for i in range(k)]))
    m, s = H.mean(0), H.std(0)/np.sqrt(len(H))
    open(out, "w").write(f"{law} {N} {len(H)} " + " ".join("%.4f(%.4f)" % p for p in zip(m, s)) + "\n")
