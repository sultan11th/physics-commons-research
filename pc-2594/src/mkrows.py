# usage: python3 -I mkrows.py LIST.out.xz RID_DIR OUT.npz : ridge orbits of rows 1 and 2 as (orbit of the neighbour, relabeling that maps its listed representative to it)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
AP = [(p, s) for p in PERMS for s in SGN]; APX = np.array([[0] + [1 + q for q in p] for p, s in AP]); ASX = np.array([[1, *s] for p, s in AP])
P5 = np.array(list(itertools.permutations(range(5)))); RANK5 = {tuple(p): i for i, p in enumerate(P5.tolist())}
def act(e, X):                                                                 # e = 3840 g + 32 p + s. New block y = sign * (block p[y] after g)
    g, m = e // 3840, e % 3840; n = np.arange(len(X))[:, None, None]; Y = X.reshape(-1, 6, 5)[n, np.arange(6)[None, :, None], APX[g][:, None]] * ASX[g][:, None]
    H = np.take_along_axis(Y[:, :5], P5[m // 32][:, :, None], 1) * (1 - 2 * (((m % 32)[:, None] >> np.arange(5)) & 1))[:, :, None]; return np.concatenate([H, Y[:, 5:]], 1).reshape(-1, 30)
def code(H):                                                                   # blocks n x 5 x 5 -> code up to sign, and the sign
    q = packh(H); s = np.where(q < 0, -1, 1); return q * s, s
def packh(h): return ((h[..., 0] * 4096 + h[..., 1]) * 4096 + h[..., 2]) * 4096**2 + h[..., 3] * 4096 + h[..., 4]
if __name__ == '__main__':
    C, R = read_list(sys.argv[1]); F = functionals(prim(R[:, None] - C @ table().T)).astype(I64); out = {}
    for k in (1, 2):
        X = np.loadtxt(f'{sys.argv[2]}/h_{k}.rid', dtype=I64, ndmin=2); X = X[np.argsort(X[:, 0], kind='stable')]; j, N = X[:, 0], X[:, 2:]; e = np.full(len(X), -1); cn, sn = code(N[:, :25].reshape(-1, 5, 5)); on = np.argsort(cn, 1); cs = np.take_along_axis(cn, on, 1); left = np.arange(len(X))
        for g in range(384):
            T = F[j[left]].reshape(-1, 6, 5)[:, :, APX[g]] * ASX[g]; a = (T[:, 5] == N[left, 25:]).all(1); r, T = left[a], T[a]
            if not len(r): continue
            c, s = code(T[:, :5]); o = np.argsort(c, 1); ok = (np.take_along_axis(c, o, 1) == cs[r]).all(1); r, s, o = r[ok], s[ok], o[ok]; p = np.empty((len(r), 5), int); np.put_along_axis(p, on[r], o, 1)
            sg = np.take_along_axis(s, p, 1) * sn[r]; e[r] = g * 3840 + np.array([RANK5[tuple(q)] for q in p.tolist()], int) * 32 + ((sg < 0) << np.arange(5)).sum(1); left = np.setdiff1d(left, r, assume_unique=True)
        assert not len(left) and (act(e, F[j]) == N).all(); out[f'j{k}'], out[f'e{k}'] = j.astype(np.uint16), e.astype(np.int32); print(k, len(j), flush=True)
    np.savez_compressed(sys.argv[3], **out)
