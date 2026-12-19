"""Parallel scan: join test for every (target, tier, phase, L). Writes one JSON line per case."""
import sys, os, json, time
os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, sys.argv[1])
from multiprocessing import Pool
import lbcore as C

def work(job):
    name, eps, L, k = job
    import mpmath as mp
    at, bt = C.targets()[name]
    t = time.time()
    nA, nC, gen = C.join_case(at, bt, eps, L, k)
    g = [[[list(a[0]), list(a[1])], [list(c[0]), list(c[1])]] for a, c in gen]
    return dict(target=name, eps=eps, L=L, k=k, nA=nA, nC=nC, genuine=g, sec=round(time.time() - t, 1))

if __name__ == "__main__":
    out = sys.argv[2]
    specs = json.loads(sys.argv[3])      # list of [eps, L]
    nproc = int(sys.argv[4])
    jobs = [(n, e, L, k) for (e, L) in specs for n in C.TARGET_ORDER for k in (0, 1)]
    with Pool(nproc) as pool, open(out, "a") as f:
        for r in pool.imap_unordered(work, jobs):
            f.write(json.dumps(r) + "\n"); f.flush()
