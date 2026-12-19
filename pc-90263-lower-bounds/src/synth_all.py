"""For every genuine candidate in scan files: true error, p-displacement bound, beam synthesis of a braid word."""
import sys, json, time, os
os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, sys.argv[1])
from multiprocessing import Pool
import mpmath as mp
import zw, lbcore as C
mp.mp.dps = 40
TABLE = None

def uv_to4(u, v):
    u0, u1 = u; v0, v1 = v
    return (u0 + u1 + v1, v0, u1 + v1, -u1)

def zconj(x):
    r = (x[0], 0, 0, 0)
    for k, cf in zip((9, 8, 7), (x[1], x[2], x[3])):
        r = zw.zadd(r, tuple(cf * e for e in zw.wpow(k)))
    return r

W = mp.exp(1j * mp.pi / 5)
def cval(x):
    return x[0] + x[1] * W + x[2] * W ** 2 + x[3] * W ** 3

def word_error(word, at, bt):
    """Projective error of the exact word matrix against target first column (at, bt)."""
    M = zw.word_matrix(word)
    e = sum(1 if g in (0, 2) else -1 for g in word)
    ph = mp.exp(1j * mp.pi * e / 10)
    A = cval(M[0]) * ph
    B = cval(M[2]) * mp.sqrt(C.TAU) * ph
    # SU(2) target (at, -conj bt; bt, conj at); tr(U_b^dag U_t) = 2 Re(conj(A) at + conj(B) bt)
    t = abs(mp.re(mp.conj(A) * at + mp.conj(B) * bt))
    return mp.sqrt(max(1 - t, 0))

def init(K):
    global TABLE
    TABLE = zw.bfs_table(K)

def work(job):
    name, eps, L, k, ca, cc, width = job
    at, bt = C.targets()[name]
    a = uv_to4(*ca); c = uv_to4(*cc)
    j = (-k) % 10
    det = zw.wpow(j)
    M = (a, zw.zneg(zw.zmul(det, zconj(c))), c, zw.zmul(det, zconj(a)))
    pb = zw.disp_p(M) / float(C.D0)
    t = time.time()
    w = zw.beam_synth(M, TABLE, width=width)
    ok = w is not None and zw.canon(zw.word_matrix(w)) == zw.canon(M)
    err = word_error(w, at, bt) if ok else None
    return dict(target=name, eps=eps, L=L, k=k, pbound=round(pb, 2), len=None if w is None else len(w), ok=ok,
                err=None if err is None else mp.nstr(err, 6), word=w, sec=round(time.time() - t, 1))

if __name__ == "__main__":
    out = sys.argv[2]; width = int(sys.argv[3]); files = sys.argv[4:]
    jobs = []; seen = set()
    for fn in files:
        for l in open(fn):
            r = json.loads(l)
            for (ua, va), (uc, vc) in r["genuine"]:
                key = (r["target"], r["eps"], str(ua), str(va))
                if key in seen: continue
                seen.add(key)
                jobs.append((r["target"], r["eps"], r["L"], r["k"], (tuple(ua), tuple(va)), (tuple(uc), tuple(vc)), width))
    with Pool(min(40, len(jobs)), initializer=init, initargs=(12,)) as pool, open(out, "w") as f:
        for res in pool.imap_unordered(work, jobs):
            f.write(json.dumps(res) + "\n"); f.flush()
