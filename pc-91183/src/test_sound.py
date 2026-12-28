# soundness: for canonical events (random, and perturbed optimum) find the leaf that contains them, compute the
# multipliers used there, and check kappa*L <= B on the event itself.  A violation would disprove the leaf bound.
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); import verify as V
rng = np.random.default_rng(int(sys.argv[2])); NE = int(sys.argv[3])
G, err, kind, _, _ = V.expand(V.read_tree(sys.argv[1] + "/tree.txt.xz")); d = json.load(open(sys.argv[1] + "/event.json"))
star = np.array(V.rows([float(v) for v in d["x"]], 0.0)); rec = []
real = V.certificate
def spy(G, err, y, c, w1, w2, o):
    r = real(G, err, y, c, w1, w2, o); nn = lambda a: np.sqrt((a * a).sum(-1)); Y = .5 * V.S.T @ y + c[:, None]
    Y[:, 1:] += w1; Y[:, 2:] += w2; Y[:, 2:5, 2] -= o; Y[:, 3:6, 2] += o; m = (Y[:, V.OWN] * G).sum(2); m[:, 0] -= nn(w1).sum(1); m[:, 1:3] -= nn(w2).sum(1)[:, None]
    rec.append((nn(y).sum(1) / np.where(m.min(1) > 0, m.min(1), np.nan))[0]); return r
V.certificate = spy; gap = []; nl = 0; viol = 0; tight = 0; high = 0
for t in range(NE):
    if t % 2: p = star + rng.normal(size=(6, 3)) * 10 ** rng.uniform(-3, -.7)
    else: p = rng.normal(size=(6, 3)) * rng.uniform(.05, 1, (6, 1))
    p -= p.mean(0); p = V.canonical(p); L = np.linalg.norm(p, axis=1).sum(); h = np.nonzero(V.inside(G, p))[0]; assert len(h)
    for j in h[:3]:
        if kind[j] == -2: nl += 1; continue
        rec.clear(); V.solve_batch(G[[j]], err[[j]]); b = np.array(rec); b = b[np.isfinite(b)]; viol += int((b < L - 1e-9).sum()); gap.append(b.min() - L); high += L > 3.7
g = np.array(gap); print("events %d, cells tested %d (events with L > 3.7: %d), in marked cells %d, violations %d, smallest bound - L %.2e, below 0.01: %d" % (NE, len(g), high, nl, viol, g.min(), (g < .01).sum()))
