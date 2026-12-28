"""Builds certificate.json (time cells, boxes, levels) by floating point scans. The output is checked by verify.py.
Run: python3 -I build_certificate.py PATH_TO_OUT_FOLDER"""
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np

out = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location('verify', out / 'verify.py')
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
bar = v.Barrier(json.loads((out / 'barrier.json').read_text()))
D0, T12, T23, TE = float(v.DD), 1.14, 1.745, 1.9


def grid(a, b, tau):
    e = [a] + [x for x in bar.knf if a + 1e-9 < x < b - 1e-9] + [b]
    g = [a]
    for x, y in zip(e[:-1], e[1:]):
        n = int(np.ceil((y - x) / tau - 1e-9))
        g += [float(x + (y - x) * i / n) for i in range(1, n)] + [float(y)]
    return g


def V(t, z):
    n = len(z)
    return v.Sweep(bar, np.full(n, t), np.zeros(n), z, np.zeros_like(z)).V.c.m[:, 0]


def scan(t, lo, hi, m=.03, nl=81, no=7):
    k = len(lo)
    ax = [np.linspace(lo[i], hi[i], nl if i == k - 1 else no) for i in range(k)]
    Z = np.stack([q.ravel() for q in np.meshgrid(*ax, indexing='ij')], 1)
    val = V(t, Z)
    st = np.array([a[1] - a[0] for a in ax])
    ok = val <= m
    return np.maximum(lo, Z[ok].min(0) - st), np.minimum(hi, Z[ok].max(0) + st), float(val.min())


def phase(k, T, lo, hi, level, groups, every):
    cells, last = [], None
    lo, hi = np.array(lo, float), np.array(hi, float)
    for a, b in zip(T[:-1], T[1:]):
        if last is None or a - last >= every:
            groups.append(dict(k=k, t=a, b=max(0., -scan(a, lo, hi)[2]) + .012))
            last = a
        top = hi.copy()
        top[-1] = min(hi[-1] + (b - a), b)
        l2, h2, _ = scan(b, lo, top)
        for i in range(k - 1):
            if l2[i] - lo[i] < .06 * (top[i] - lo[i]):
                l2[i] = lo[i]
            if top[i] - h2[i] < .06 * (top[i] - lo[i]):
                h2[i] = top[i]
        cells.append(dict(k=k, a=a, b=b, lo=lo.tolist(), hi=top.tolist(), lev=level(a), g=len(groups) - 1, core_lo=l2.tolist(), core_hi=h2.tolist()))
        lo, hi = l2, h2
    return cells, lo, hi


G = []
c1, lo, hi = phase(1, grid(D0, 1.1, .004) + grid(1.1, T12, .002)[1:], [0.], [D0], lambda t: .01, G, .05)
s1 = .0009
c2, lo, hi = phase(2, grid(T12, 1.7, .004) + grid(1.7, T23, .002)[1:], [lo[0] - s1, T12 - s1], [hi[0], T12], lambda t: .01 if t < 1.6 else .005, G, .05)
s2 = .0015
c3, lo, hi = phase(3, grid(T23, TE, .002), [lo[0], lo[1] - s2, T23 - s2], [hi[0], hi[1], T23], lambda t: .006, G, .03)
l, h = lo.copy(), hi.copy()
for _ in range(6):
    ax = [np.linspace(a, b, 31) for a, b in zip(l, h)]
    Z = np.stack([q.ravel() for q in np.meshgrid(*ax, indexing='ij')], 1)
    ok = V(2.392, Z) <= .05
    st = (h - l) / 30
    l, h = np.maximum(l, Z[ok].min(0) - st), np.minimum(h, Z[ok].max(0) + st)
S = dict(cells=c1 + c2 + c3, groups=G, changes=[dict(k=1, t=T12, beta0=.0066, shift=s1), dict(k=2, t=T23, beta0=.0035, shift=s2)], TE=TE, beta_end=.0004,
         final_box=[l.tolist(), h.tolist()])
(out / 'certificate.json').write_text(json.dumps(S))
print(len(S['cells']), 'cells', len(G), 'groups, final box', l, h)
