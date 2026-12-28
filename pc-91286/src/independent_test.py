"""Independent floating point test of the finite bound, straight from the problem statement.
Random infinite-type words, every prefix N, direct transfer matrices, midpoint rule for G_N."""
import numpy as np
rng = np.random.default_rng(7)
M = 40000
th = (np.arange(M) + .5) * np.pi / M
c, s, w = np.cos(th), np.sin(th), np.cos(th / 2)
Gam = np.log(9 / 8)
worst, tests = np.inf, 0
for trial in range(60):
    kind, seq, cur, k = trial % 5, [], int(rng.integers(1, 3)), 0
    while len(seq) < 260:
        g = [int(rng.integers(1, 4)), int(1.5 ** k) + 1, 3, int(rng.choice([1, 1, 1, 1, 40])), int(1.12 ** k) + int(rng.integers(0, 2))][kind]
        seq += [cur] * g
        cur, k = 3 - cur, k + 1
    seq = seq[:260]
    P = [np.ones(M), np.zeros(M), np.zeros(M), np.ones(M)]
    for N in range(1, 261):
        a = seq[N - 1]
        P = [c * P[0] + s / a * P[2], c * P[1] + s / a * P[3], -a * s * P[0] + c * P[2], -a * s * P[1] + c * P[3]]
        if N % 13 and N > 12:
            continue
        T = 4 / (2 + sum(p * p for p in P))
        G = .5 * np.mean(T * w) * np.pi
        full = [1] + seq[:N] + [1]
        x = [i for i in range(N + 1) if full[i] != full[i + 1]]
        J = len(x)
        if J < 2:
            continue
        best = 0
        for i in range(1, J):
            m = Gam * i + 2 * np.log(2) * (x[i - 1] - x[0]) / (x[i] - x[i - 1])
            best = max(best, min(np.exp(-m - 1), .5 ** (J - i)) / (2 * (m + 1)))
        worst = min(worst, G / (np.pi / 4 * best))
        tests += 1
        assert abs(np.mean(np.log(T)) + Gam * J) < 1e-2 * J
print("prefixes tested", tests, "smallest G_N / bound", worst)
