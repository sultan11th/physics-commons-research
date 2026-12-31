"""tests of single error terms on coarse grids, where one term dominates. prints the largest (true error)/(bound), which must stay below 1.
usage from inside out/: python3 -I src/test_components.py SEED"""
import sys, importlib.util
sys.path.insert(0, 'src'); import reference as ind
sp = importlib.util.spec_from_file_location('v', 'verify.py'); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v); globals().update({k: x for k, x in vars(v).items() if not k.startswith('__')})
rng = np.random.default_rng(int(sys.argv[1])); worst = {}
def put(n, x): worst[n] = max(worst.get(n, 0.), float(x))
# 1. cell weight of the trapezoid rule against the exact value
for N in (48, 240, 720, 1440, 3600):
    h = 2 * pi / N; put('cell weight', (1 - h / 2 / np.tan(h / 2)) / (h * h / 12 * (1 + h * h / 50)) if N < 1000 else 0)
# 2. solver error on coarse grids
for N in (48, 96, 240):
    for eps in np.exp(rng.uniform(log(.1), log(50), 3)):
        try: o, eta = solve(np.array([1 / eps]), N)
        except AssertionError: print('grid too coarse, rejected by the solver check: N =', N, 'mu = %.3g' % (1 / eps)); continue
        t = ind.ref_T(eps, 2880)[:, 0]; put('solver', (np.abs(o[:-1, 0] - t[::2880 // N]).max() - 1e-12) / eta[0])
# 3. T_z on coarse grids, all blocks of one node object
for N in (240, 720):
    e = float(np.exp(rng.uniform(log(.1), log(20)))); th = np.array([.3, .8, 1.2, pi / 2]); n = node(e, th, N); s = np.sin(th); r = 2880 // N; d = 1e-4
    for i in range(4):
        ep = e / s[i] ** .75; T = [ind.ref_T(ep * exp(q), 2880)[:, 0] * s[i] ** .25 for q in (-d, d)]; z = np.abs(T[0] - T[1]) / (2 * d)       # d/d ln mu
        z = np.append(z, z[0]); put('T_z', max(z[j * 4 * r:(j + 1) * 4 * r + 1].max() / n.tz[i, j] for j in range(N // 4)))
# 4. F', Q, F'' at nodes: coarse in the angle (x), coarse in the latitude (theta), as used
for tag, N, NTH in (('x', 240, 300), ('theta', 720, 24), ('used', 720, 80)):
    for b in (0., float(rng.uniform(.3, 1.4)), float(rng.uniform(4, 9))):
        e = float(rng.uniform(.3, 2.)); B = Strip(e, e, N=N, NTH=NTH, NM=60, Nt=60); o = B.nodal(b); r = 2880 // N; w = b * b; db = 1e-2
        f = lambda w: ind.ref_F(e, np.sqrt(w), NT=60, N=2880); f0, F0, I0, _ = f(w)
        Q = -(f(w + db)[0] - f(w - db)[0]) / (2 * db) if w > db else -(-3 * f0 + 4 * f(db)[0] - f(2 * db)[0]) / (2 * db)
        F2 = np.roll(I0, -720) + np.roll(I0, 720) - F0
        for nm, val, (L, H) in (("F'", f0, o['B'][:2]), ('Q', Q, o['Q'][:2]), ("F''", F2, o['2'])):
            tol = 3e-6 if nm == 'Q' else 1e-7; put(nm + ' ' + tag, ((np.abs(val[::r] - (L + H) / 2) - tol) / ((H - L) / 2)).max())
        # Box.f with its own normalisation, observer cells
        for k in B.ks:
            lo, hi = B.f(b)[k]; c = float(np.exp(-b / k) * zq(b / k) ** 2) if b > 0 else 1.; F = np.append(f0, f0[0]) / c
            put('Box ' + tag, max(np.abs(F[i * r:(i + 1) * r + 1] - (lo[i] + hi[i]) / 2).max() / ((hi[i] - lo[i]) / 2) for i in range(N)))
print('seed', sys.argv[1], 'largest true error / bound:', {k: round(x, 3) for k, x in worst.items()}); bad = [k for k, x in worst.items() if x > 1]; print('violations', bad); sys.exit(len(bad) > 0)
