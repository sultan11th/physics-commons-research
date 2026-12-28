#!/usr/bin/env python3
"""Search for the cover certificate. Not part of the proof: verify.py checks the result without this program.

Run as  python3 -I make_cover.py OUTPUT.npz [CUBE [THETA]]. CUBE is the relative half-width of the excluded cube (0.001), THETA scales the weight slopes (0.3). Boxes are split breadth first. For each box the program looks for weights
(plain floating point, damped Newton on a convex function) and keeps them when a bound of verify.py is negative.
"""
import os, sys, time, importlib.util
from collections import Counter
import numpy as np
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py")
_s = importlib.util.spec_from_file_location("verify", _p); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
R1 = 999.0


def chart0(y, r):
    X, Z, q, k, P = y; t = (P*(1-X)*(1-Z) - Z/q - X*q - k*X*Z - 1/k) / (1/q + 1/k + X*X*(q+k))
    L2 = 1 + k*(q+1/q+2*P)/(1-P*P); a2 = k*q; c2 = k/q; w = (1+c2*Z*Z)/(1+c2) - t*t*(1+a2*X*X)/(1+a2)
    return np.stack([X/(1-X), t, Z/(1-Z)]), r*np.sqrt(np.maximum(L2*np.stack([1/(1+a2), np.maximum(w, 0), 1/(1+c2)]), 0))
def phi0(q):
    f = np.zeros(q.shape[1]); g = np.zeros_like(q); d = q[:, None] - q[None, :]; pos = q > 0
    for i in range(4):
        js = [j for j in range(4) if j != i]; e = [1/d[i, j] for j in js]; t = np.where(pos[i], q[i]**4*e[0]*e[1]*e[2], 0.0); f += t
        for j, x in zip(js, e): g[j] += np.where(pos[i], t*x, 0.0)
        g[i] += np.where(pos[i], t*(4/q[i]-e[0]-e[1]-e[2]), 0.0)
    return f, g
def F(K, T, la):
    t = (la*T).sum(0); q = np.stack([la[0]*K[0]-t, la[1]*K[1]-la[0]-t, -la[1]-la[2]-t, la[2]*K[2]-t]); f, g = phi0(q); m = 1+R1*g; M = m.sum(0)
    return q.sum(0)+R1*f, np.stack([K[0]*m[0]-m[1]-T[0]*M, K[1]*m[1]-m[2]-T[1]*M, K[2]*m[3]-m[2]-T[2]*M]), q
START = np.array([.27, .60, .13])
def optla(K, T, la, iters=6, FL=1e-4):
    """minimise F over the weight simplex (active set, damped Newton, difference Hessian)"""
    n = K.shape[1]; f, g, _ = F(K, T, la); u = START[:, None]*np.ones(n); f2, g2, _ = F(K, T, u); b = (f2 < f) | ~np.isfinite(f)
    la = np.where(b, u, la); f = np.where(b, f2, f); g = np.where(b, g2, g); act = np.arange(n)
    for _ in range(iters):
        if len(act) == 0: break
        k, t, l, gg, ff = K[:, act], T[:, act], la[:, act], g[:, act], f[act]; z = np.arange(len(act)); h = 1e-6
        c = l.argmax(0); i = (c+1) % 3; j = (c+2) % 3; r1 = gg[i, z]-gg[c, z]; r2 = gg[j, z]-gg[c, z]
        def at(ix): u = l.copy(); u[c, z] -= h; u[ix, z] += h; return F(k, t, u)[1]
        ga = at(i); gb = at(j)
        h0 = np.maximum((ga[i, z]-ga[c, z]-r1)/h, 0)*(1+1e-6)+1e-7; h1 = np.maximum((gb[j, z]-gb[c, z]-r2)/h, 0)*(1+1e-6)+1e-7
        o = ((ga[j, z]-ga[c, z]-r2)/h+(gb[i, z]-gb[c, z]-r1)/h)/2; mx = .999999*np.sqrt(h0*h1); o = np.clip(o, -mx, mx); de = h0*h1-o*o
        a1 = (l[i, z] <= FL*1.001) & (r1 > 0); a2 = (l[j, z] <= FL*1.001) & (r2 > 0)
        s0 = np.where(a1, 0, np.where(a2, -r1/h0, -(h1*r1-o*r2)/de)); s1 = np.where(a2, 0, np.where(a1, -r2/h1, -(h0*r2-o*r1)/de))
        done = np.maximum(abs(s0)/l[i, z], abs(s1)/l[j, z]) < 1e-7; a = np.ones(len(act)); imp = np.zeros(len(act), bool)
        for _ in range(8):
            if done.all(): break
            w = np.nonzero(~done)[0]; cc, ii, jj = c[w], i[w], j[w]; y = np.arange(len(w)); u = np.empty((3, len(w)))
            u[ii, y] = np.maximum(l[ii, w]+a[w]*s0[w], FL); u[jj, y] = np.maximum(l[jj, w]+a[w]*s1[w], FL); u[cc, y] = 1-u[ii, y]-u[jj, y]
            f2, g2, _ = F(k[:, w], t[:, w], np.maximum(u, 1e-9)); ok = (u[cc, y] >= FL) & (f2 < ff[w]); v = w[ok]
            l[:, v] = u[:, ok]; gg[:, v] = g2[:, ok]; ff[v] = f2[ok]; done[v] = True; imp[v] = True; a[w] *= .3
        la[:, act] = l; g[:, act] = gg; f[act] = ff; act = act[imp]
    return la
def slope(c, la, r):
    """slope of the best weights with respect to the shape (implicit function theorem, differences)"""
    n = c.shape[1]; h = 1e-6; dirs = [(0, 1), (2, 1)]
    def gl(la, y): g = F(y[0], y[1], la)[1]; return np.stack([g[a]-g[b] for a, b in dirs])
    y0 = chart0(c, r); H = np.empty((2, 2, n)); out = np.zeros((2, 5, n))
    for d, (a, b) in enumerate(dirs):
        e = np.minimum(h, la.min(0)/4); u = la.copy(); u[a] += e; u[b] -= e; v = la.copy(); v[a] -= e; v[b] += e; H[:, d] = (gl(u, y0)-gl(v, y0))/(2*e)
    o = (H[0, 1]+H[1, 0])/2; h0 = np.maximum(H[0, 0], 1e-12); h1 = np.maximum(H[1, 1], 1e-12); de = np.maximum(h0*h1-o*o, 1e-9*h0*h1)
    for k in range(5):
        e = h*c[k] if k < 4 else h*(1-c[4]); c1 = c.copy(); c1[k] += e; c2 = c.copy(); c2[k] -= e
        b = (gl(la, chart0(c1, r))-gl(la, chart0(c2, r)))/(2*e); out[0, k] = -(h1*b[0]-o*b[1])/de; out[1, k] = -(h0*b[1]-o*b[0])/de
    return np.nan_to_num(out, nan=0, posinf=0, neginf=0)
def qla(la):
    a = np.clip(np.round(la[0]*32768), 0, 32767); b = np.clip(np.round(la[2]*32768), 0, 32767); s = np.maximum(a+b-32768, 0); a -= np.minimum(s, a)
    return np.stack([a, b]).astype(np.uint16)
MARG = -1e-9
THETA = 0.3


def step(lo, hi, la, r, st):
    """returns code per box, stored weights, stored slopes, updated weights"""
    n = lo.shape[1]; c, w = V.halfwidth(lo, hi); rel = w/np.stack([c[0], c[1], c[2], c[3], 1-lo[4]]); code = np.argmax(rel, 0).astype(np.uint8)
    Q = qla(la); S = np.zeros((2, 5, n), np.float16); la = la.copy(); open_ = np.ones(n, bool); Kh, Tl = V.natural(lo, hi, r)
    def close(idx, kind, q=None): code[idx] = kind; open_[idx] = False; st[kind] += len(idx)
    for e in range(3):
        u = np.zeros((3, n)); u[e] = 1; k = np.nonzero(open_ & (V.bound_crude(Kh, Tl, u) < MARG))[0]; Q[:, k] = [[32768*(e == 0)], [32768*(e == 2)]]; close(k, V.CRUDE)
    k = np.nonzero(open_)[0]
    if not len(k): return code, Q, S, la
    lb = optla(Kh[:, k], Tl[:, k], la[:, k]); qb = qla(lb); g = V.bound_crude(Kh[:, k], Tl[:, k], V.weights(qb)) < MARG; Q[:, k[g]] = qb[:, g]; close(k[g], V.CRUDE); k = k[~g]; lb = lb[:, ~g]
    if not len(k): return code, Q, S, la
    rI = V.I(np.float64(r)); dc = V.rchart(V.boxes(c[:, k], c[:, k]), rI, 1); db = V.rchart(V.boxes(lo[:, k], hi[:, k]), rI, 1)
    a, b = V.improved(lo[:, k], hi[:, k], w[:, k], r, dc, db); lb = optla(a, b, lb); qb = qla(lb); g = V.bound_crude(a, b, V.weights(qb)) < MARG
    Q[:, k[g]] = qb[:, g]; close(k[g], V.MVAL); sub = lambda d, s: tuple([x[s] for x in y] for y in d); dc, db = sub(dc, ~g), sub(db, ~g); k = k[~g]
    if not len(k): return code, Q, S, la
    y0 = chart0(c[:, k], r); l = optla(y0[0], y0[1], la[:, k]); la[:, k] = l; qb = qla(l); lq = V.weights(qb); Q[:, k] = qb
    t, sc = V.bound_first(w[:, k], lq, dc, db); g = t < MARG; fi = np.isfinite(sc).all(0); code[k[fi]] = np.argmax(sc[:, fi], 0); close(k[g], V.FIRST)
    dc = sub(dc, ~g); lq = lq[:, ~g]; k = k[~g]
    if not len(k): return code, Q, S, la
    s = slope(c[:, k], lq, r)*THETA; full = np.stack([s[0], -(s[0]+s[1]), s[1]]); t = (abs(full)*w[None][:, :, k]).sum(1)
    s = np.clip(s*np.minimum(1, (0.95*lq/np.maximum(t, 1e-300)).min(0)), -6e4, 6e4).astype(np.float16); S[:, :, k] = s
    t, ok, sc = V.bound_second(w[:, k], lq, V.slopes(s), dc, V.rchart(V.boxes(lo[:, k], hi[:, k]), rI, 2)); g = t < MARG
    q = ok & ~g & np.isfinite(sc).all(1); code[k[q]] = np.argmax(sc[q], 1); st["ok2"] += int(ok.sum()); st["try2"] += len(k); close(k[g], V.SECOND)
    return code, Q, S, la


def run(r, lo, hi, cube=None, batch=8192, tmax=1e9, verbose=True):
    la = np.full((3, lo.shape[1]), 1/3); st = Counter(); C = []; QQ = []; SS = []; t0 = time.time(); lev = 0
    while lo.shape[1]:
        n = lo.shape[1]; code = np.empty(n, np.uint8); Q = np.zeros((2, n), np.uint16); S = np.zeros((2, 5, n), np.float16); nl = la.copy()
        inc = ((lo >= cube[0][:, None]) & (hi <= cube[1][:, None])).all(0) if cube is not None else np.zeros(n, bool); code[inc] = V.CUBE; todo = np.nonzero(~inc)[0]
        for i in range(0, len(todo), batch):
            k = todo[i:i+batch]; code[k], Q[:, k], S[:, :, k], nl[:, k] = step(lo[:, k], hi[:, k], la[:, k], r, st)
        C.append(code); QQ.append(Q[:, (code >= 5) & (code <= 8)]); SS.append(S[:, :, code == V.SECOND]); p = code < 5; lev += 1
        lo, hi = V.split(lo[:, p], hi[:, p], code[p].astype(int)) if p.any() else (lo[:, :0], hi[:, :0]); la = np.concatenate([nl[:, p]]*2, 1)
        if verbose and lev % 5 == 0: print(lev, n, "open", int(p.sum()), "%.0f s" % (time.time()-t0), flush=True)
        if time.time()-t0 > tmax: print("stopped, open", lo.shape[1]); return None
    print("boxes", sum(map(len, C)), "levels", lev, "leaves", {str(k): v for k, v in st.items()}, "%.0f s" % (time.time()-t0), flush=True)
    return dict(code=np.concatenate(C), sizes=np.array([len(x) for x in C]), weights=np.concatenate(QQ, 1), slopes=np.concatenate(SS, 2))
Y0 = np.array([0.14756923, 0.06561359, 1.42829728, 8.81273392, 0.95097339]); SC = np.array([Y0[0], Y0[1], Y0[2], Y0[3], 1-Y0[4]])
if __name__ == "__main__":
    W0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.001; r = 0.00049336069996607; cube = (Y0-W0*SC, Y0+W0*SC)
    if len(sys.argv) > 3: THETA = float(sys.argv[3])
    res = run(r, V.ROOT_LO[:, None].copy(), V.ROOT_HI[:, None].copy(), cube)
    if res: np.savez_compressed(sys.argv[1], cube=np.array(cube), r=np.array(r), **res); print("bytes", os.path.getsize(sys.argv[1]))
