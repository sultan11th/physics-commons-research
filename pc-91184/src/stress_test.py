#!/usr/bin/env python3
"""Extra tests of the certificate and of the chart. Not part of the proof. Run as  python3 -I stress_test.py  (about half a minute)."""
import os, sys, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location("verify", os.path.join(HERE, "..", "verify.py"))
v = importlib.util.module_from_spec(_s); _s.loader.exec_module(v)


def leaves(rng):
    """sample leaves of every kind at every level, and compare S at random points of the box with the certified bound"""
    d = np.load(os.path.join(HERE, "..", "cert", "cover.npz")); code = d["code"]; W = d["weights"]; Sl = d["slopes"]
    lo = v.ROOT_LO[:, None].copy(); hi = v.ROOT_HI[:, None].copy(); a = iw = isl = viol = tested = 0; vol = 0.0; top = -np.inf
    for n in d["sizes"]:
        c = code[a:a+n]; a += n; lv = (c >= 5) & (c <= 8); q = np.zeros((2, n), np.uint16); q[:, lv] = W[:, iw:iw+lv.sum()]; iw += lv.sum()
        sc = c == 8; s = np.zeros((2, 5, n)); s[:, :, sc] = Sl[:, :, isl:isl+sc.sum()]; isl += sc.sum(); vol += float(np.prod((hi-lo)[:, c >= 5], 0).sum())
        for kind in (5, 6, 7, 8):
            ix = np.nonzero(c == kind)[0]
            if len(ix) > 300: ix = rng.choice(ix, 300, replace=False)
            if not len(ix): continue
            L, H = lo[:, ix], hi[:, ix]; la0 = v.weights(q[:, ix]); sl = v.slopes(s[:, :, ix]); b = v.leaf_bound(kind, L, H, la0, sl, v.RLO); m, w = v.halfwidth(L, H)
            for _ in range(6):
                x = rng.uniform(-1, 1, m.shape); x = np.where(rng.random(m.shape) < .4, np.sign(x), x); y = np.clip(m+w*x, L, H); y[4] = np.minimum(y[4], 1-1e-12)
                la = la0+(np.einsum("ekn,kn->en", sl, y-m) if kind == 8 else 0); K, T = v.rchart(v.boxes(y, y), v.I(np.float64(v.RLO)), 0)
                S = v.S_up(v.lo_hi_q(v.qvec(v.vals(K), v.vals(T), [v.I(l) for l in la]))[1]); viol += int((S > b+1e-9).sum()); tested += len(ix); top = max(top, np.nanmax(S))
        p = c < 5; lo, hi = v.split(lo[:, p], hi[:, p], c[p].astype(int)) if p.any() else (lo[:, :0], hi[:, :0])
    ratio = vol/np.prod(v.ROOT_HI-v.ROOT_LO); print("leaves: %d sampled values, %d above the certified bound, largest S %.3g, leaf volume / root volume %.15f" % (tested, viol, top, ratio))
    return viol == 0 and top < 0 and abs(ratio-1) < 1e-12


def shapes(rng, n=2000000):
    """random gradient triples with the inner root pattern: the chart must reproduce slopes and tau from the vertices, inside the root box"""
    s = rng.normal(size=(3, 3, n))*10.0**rng.uniform(-1.5, 1.5, (3, 1, n)); g = np.concatenate([s, -s.sum(0)[None]]); dt = lambda i, j: (g[i]*g[j]).sum(0)
    k = [dt(0, 1)/dt(0, 0), dt(1, 2)/dt(1, 1), dt(3, 2)/dt(3, 3)]; o = (k[0] > 1000**-.5) & (k[1] > 0) & (k[2] > 1000**-.5); g = g[:, :, o]; x, t, z = [q[o] for q in k]
    e = g[0]+g[1]; ln = np.sqrt((e**2).sum(0)); u = (g[0]*e).sum(0)/ln; pu = np.sqrt((g[0]**2).sum(0)-u*u); w = -(g[3]*e).sum(0)/ln; pw = np.sqrt((g[3]**2).sum(0)-w*w)
    a = u/pu; c = w/pw; P = ((g[0]*g[3]).sum(0)+u*w)/(pu*pw); y = np.stack([x/(1+x), z/(1+z), a/c, a*c, P]); inside = ((y > v.ROOT_LO[:, None]) & (y < v.ROOT_HI[:, None])).all(0)
    K, T = v.chart(v.boxes(y, y), 0); G = g.transpose(2, 0, 1); ve = np.concatenate([np.linalg.inv(G[:, :3]), np.zeros((G.shape[0], 3, 1))], 2)
    L = np.sqrt(((ve[:, :, 1]-ve[:, :, 2])**2).sum(1)); err = abs(K[1].v.l-t).max(); good = P < 1-1e-5
    for f, (i, j) in enumerate(((0, 1), (1, 2), (3, 2))): err = max(err, abs(T[f].v.l/(np.linalg.norm(np.cross(G[:, i], G[:, j]), axis=1)*L/np.linalg.norm(G[:, i], axis=1))-1)[good].max())
    print("shapes: %d random shapes, %d inside the root box, largest error of the chart formulas %.2g" % (o.sum(), inside.sum(), err)); return inside.all() and err < 1e-7


if __name__ == "__main__":
    r = np.random.default_rng(5); A = leaves(r); B = shapes(r); print("PASS" if A and B else "FAIL"); sys.exit(0 if A and B else 1)
