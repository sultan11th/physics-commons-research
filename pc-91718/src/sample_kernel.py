"""SIMULATION. Exact sequential sampling (rank-one updates) of the weighted spanning tree on a random cubic
multigraph, conductances N^X with P(X>s)=1/(1+s). argv: N seed mode. mode "bumped": the network of section 4.1 with
every edge of H_* reset and none contracted. mode "raw": X cut at 2.5. Needs numpy."""
import sys
import numpy as np
N, seed, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = np.random.default_rng(seed)
dl, eta = 0.2, 0.1
h = rng.permutation(np.repeat(np.arange(N), 3)).reshape(-1, 2)
X = 1 / (1 - rng.random(len(h))) - 1


def comp(keep):
    lab = np.arange(N)

    def f(x):
        while lab[x] != x:
            lab[x] = lab[lab[x]]
            x = lab[x]
        return x
    for (u, v), k in zip(h, keep):
        if k:
            lab[f(u)] = f(v)
    return np.array([f(x) for x in range(N)])


if len(set(comp(X > -1))) > 1:
    sys.exit("graph not connected, skip")
c = comp(X > 1 - dl)
W = c == np.bincount(c, minlength=N).argmax()
inner = W[h[:, 0]] & W[h[:, 1]]
Y = np.where(inner, np.minimum(X, 1 + dl), np.minimum(X, 1 - dl - eta)) if mode == "bumped" else np.minimum(X, 2.5)
w = float(N) ** Y
Lap = np.zeros((N, N))
for (u, v), a in zip(h, w):
    if u != v:
        Lap[u, u] += a; Lap[v, v] += a; Lap[u, v] -= a; Lap[v, u] -= a
G = np.zeros((N, N))
G[1:, 1:] = np.linalg.inv(Lap[1:, 1:])
tree = []
for i in np.argsort(-w):
    u, v = h[i]
    if u == v:
        continue
    g = G[:, u] - G[:, v]
    R = g[u] - g[v]
    p = w[i] * R
    if rng.random() < p:                # contract: weight to infinity
        tree.append(i)
        if R > 1e-14:
            G -= np.outer(g, g / R)
    else:                               # delete: weight to zero
        G += np.outer(g, g * (w[i] / (1 - p)))
assert len(tree) == N - 1, len(tree)
adj = [[] for _ in range(N)]
for i in tree:
    u, v = h[i]
    adj[u].append((v, i)); adj[v].append((u, i))


def bfs(s, ok=lambda i: True):
    d, q = {s: 0}, [s]
    for x in q:
        for y, i in adj[x]:
            if y not in d and ok(i):
                d[y] = d[x] + 1; q.append(y)
    return d, q[-1]


assert len(bfs(0)[0]) == N
diam = max(bfs(bfs(0)[1])[0].values())
most = depth = 0
for s in np.flatnonzero(W):
    d, _ = bfs(s, lambda i: not inner[i])
    most = max(most, sum(1 for x in d if W[x])); depth = max(depth, max(d.values()))
print(f"N={N} seed={seed} mode={mode} diam={diam} diam/sqrt(N)={diam/N**.5:.2f} giant={W.sum()} max_W_in_outer_component={most} max_outer_path={depth}")
