"""finds subdivision trees (the certificate) for verify.py.  Usage: build.py OUTDIR"""
import numpy as np, time, sys, json
def grow(test, root, drop=None, maxlev=60, maxbox=60000, chunk=4000):
    """test(B) returns (certified, size1, size2) for an array B of boxes"""
    B = np.array([root], float); tree = []; tot = 0
    for lev in range(maxlev):
        code = np.zeros(len(B), int); todo = np.ones(len(B), bool)
        if drop is not None: o = drop(B); code[o] = 3; todo &= ~o
        idx = np.where(todo)[0]
        for i in range(0, len(idx), chunk):
            j = idx[i:i + chunk]; ok, s1, s2, _ = test(B[j]); code[j] = np.where(ok, 0, np.where(s1 >= s2, 1, 2))
        tree.append(''.join(map(str, code))); tot += len(B); nxt = []
        for ax in (1, 2):
            S = B[code == ax]
            if len(S):
                a, b = 2 * ax - 2, 2 * ax - 1; mid = 0.5 * (S[:, a] + S[:, b]); L = S.copy(); R = S.copy(); L[:, b] = mid; R[:, a] = mid; nxt += [L, R]
        if not nxt: return tree, tot
        B = np.concatenate(nxt)
        if len(B) > maxbox: break
    raise RuntimeError('not closed, level %d, %d boxes, e.g. %s' % (lev, len(B), B[len(B) // 2]))

def negative_list(T, W_bd, mean_low, IV, lo, hi):
    """consecutive intervals of d with a test point b where W < 0"""
    out = []; d = hi; bb = np.linspace(0.05, 3.0, 296)
    while d > lo:
        r = 0.7
        while True:
            e = max(lo, d * r); mid = 0.5 * (e + d); w = W_bd(T, IV(bb), IV(np.full(bb.shape, mid))).c[0].hi; b = float(bb[w.argmin()])
            L, _, _ = mean_low(lambda p, x: W_bd(T, p, x), IV(np.array([b])), IV(np.array([e]), np.array([d])), -1.0)
            if L[0] > 0: break
            r = 1 - (1 - r) * 0.6
            if r > 0.99999: raise RuntimeError('no negative value near %g' % d)
        out.append([e, b]); d = e
    return out[::-1]
if __name__ == '__main__':
    sys.path.insert(0, sys.argv[1]); import verify as v
    t = time.time(); T1 = v.Table(1, 1.3, v.NT1); T2 = v.Table(2, 1.0, v.NT2); R = v.Regions(T1, T2).R; cert = {}
    for name, (root, test, drop) in R.items():
        t0 = time.time(); cert[name], n = grow(test, root, drop); print(name, 'levels', len(cert[name]), 'boxes', n, 'time %.1f' % (time.time() - t0), flush=True)
    v.Jet.second = False; cert['negative'] = negative_list(T1, v.W_bd, v.mean_low, v.IV, v.D1, v.DF0); print('negative', len(cert['negative']))
    json.dump(cert, open(sys.argv[1] + '/certificate.json', 'w'), indent=0); print('total %.1f' % (time.time() - t))
