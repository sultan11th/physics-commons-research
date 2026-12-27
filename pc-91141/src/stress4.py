"""Adversarial search for small E/d^8 at n=4: hill climbing in logarithmic parameters, all five families.
usage: python3 -I stress4.py VERIFY_PY OUT_FILE SECONDS   (E is replaced by a maximum over 8 triples, a lower bound for E)"""
import sys, random, time, importlib.util, math
from decimal import Decimal as De, getcontext
from multiprocessing import Pool
def load(p):
    sp = importlib.util.spec_from_file_location("v", p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def member(v, ty, z):
    e = lambda x: De(x).exp(); L = 1 / (1 + e(z[0]))
    if ty == 0:
        y = De(1) / (2 + e(z[3])); p, r = e(z[1]), e(z[2]); xs = [De(0), y, 1 - y, De(1)]; U = [De(1), p, r, p * r]; W = [r, p * r, De(1), p]
    else:
        if ty == 1:
            b2 = e(z[2]); C, B = [De(1), e(z[1])], [De(1), De(z[3]) * b2.sqrt(), b2]
        elif ty == 2: t = 1 / (1 + e(z[1])); C, B = [De(1), t], [De(1), -t, De(1), e(z[2])]
        elif ty == 3: b, c = 1 + e(z[1]), 1 / (1 + e(z[2])); k = (1 + b * c).sqrt(); C, B = [De(1), k, c], [De(1), -k, b]
        else: s = De(2).sqrt() + e(z[1]); C, B = [De(1), -s, s * s - 1], [De(1), s, De(1), 1 / s]
        U, W = v.conv(C, B), v.conv(C, B[::-1])
        if min(U) < -De(10) ** -40 or min(W) < -De(10) ** -40: return None
        xs = [De(i) / (len(U) - 1) for i in range(len(U))]
    S = sum(U); U = [abs(u) / S for u in U]; W = [abs(w) / S for w in W]
    mu = sum(a * x for a, x in zip(U, xs)); mw = sum(a * x for a, x in zip(W, xs)); R = max(mu, 1 - mu, mw, 1 - mw)
    xu = [(x - mu) * L / R for x in xs]; xw = [(x - mw) * L / R for x in xs]     # L->1 fills the unit interval
    d = min(v.W1(U, xu, W, xw), v.W1(U, xu, W[::-1], [-x for x in xw[::-1]]))
    if d < De(10) ** -7: return None
    return v.Esample(U, xu, W, xw) / d ** 8
def run(a):
    path, ty, seed, sec = a; v = load(path); getcontext().prec = 90; random.seed(1000 * ty + seed); t0 = time.time(); best = None
    while time.time() - t0 < sec:
        z = [random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-6, 6)]
        f = member(v, ty, z)
        if f is None: continue
        st = 2.0
        while st > 1e-4 and time.time() - t0 < sec:
            y = [x + random.gauss(0, st) * (random.random() < .6) for x in z]; g = member(v, ty, y)
            if g is not None and g < f: z, f = y, g; st *= 1.3
            else: st *= 0.93
        if best is None or f < best[0]: best = (f, z)
    return ty, best
if __name__ == "__main__":
    path, out, sec = sys.argv[1], sys.argv[2], float(sys.argv[3])
    with Pool(25) as p: r = p.map(run, [(path, ty, s, sec) for ty in range(5) for s in range(5)], chunksize=1)
    with open(out, "w") as f:
        for ty, nm in enumerate(("2x2", "grid", "F1", "F2", "F3")):
            for t, b in r:
                if t == ty: f.write("%s smallest E/d^8 found %.4e at %s\n" % (nm, b[0], " ".join("%.3f" % x for x in b[1])))
