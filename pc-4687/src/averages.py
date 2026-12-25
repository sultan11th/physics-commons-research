"""Floating point illustration of Theorem C (not part of the proof). Usage: python3 averages.py SEED N_MIN N_MAX
For random polygons: mean of D over far starts for transitions with eps_i != eps_(i+1) and with eps_i = eps_(i+1),
fraction of starts with a difference >= 2, and the largest difference seen."""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); cr = lambda a, b: a[0]*b[1]-a[1]*b[0]
for n in range(int(sys.argv[2]), int(sys.argv[3])+1):
    mo = []; ms = []; fr = []; top = 0
    for _ in range(12):
        while True:                                   # random edge vectors of a convex polygon, closed by sorting by angle
            E = rng.normal(size=(n, 2)); E -= E.mean(0); E = E[np.argsort(np.arctan2(E[:, 1], E[:, 0]))]; P = np.cumsum(E, 0) - E
            th = np.sort(np.arctan2(E[:, 1], E[:, 0]) % np.pi)
            if min(np.diff(th)) > 1e-3: break
        A = P @ rng.normal(size=(2, 2)).T
        if np.sum(A[:, 0]*np.roll(A[:, 1], -1)-A[:, 1]*np.roll(A[:, 0], -1)) < 0: A = A[::-1]
        P = A; E = np.roll(P, -1, 0)-P; S = []
        for i in range(n):
            h = [cr(E[i], q-P[i]) for q in P]; eps = 1 if (E[i][1] > 0) else -1
            S.append((np.arctan2(eps*E[i][1], eps*E[i][0]), eps, E[i], P[i], P[int(np.argmax(h))], max(h)))
        S.sort(key=lambda s: s[0]); V = []
        for i in range(n):                            # V_i = 2(b_i-a_i), Lemma 1
            _, eps, e, t, far, h = S[i]; V.append(2*((t+e)-far) if eps == 1 else 2*(far-(t+e)))
        H = lambda i, x: (S[i % n][2][0]*(x[1]-S[i % n][3][1])-S[i % n][2][1]*(x[0]-S[i % n][3][0]))/(2*S[i % n][5])
        N = 40000; e = S[0][2]; l2 = e@e; r = 2*S[0][5]/l2
        c = rng.choice([-1, 1], N)*rng.uniform(2000, 4000, N)*max(1, r)
        x = S[0][3][:, None]+np.outer(e, c)+np.outer(np.array([-e[1], e[0]])*r, rng.uniform(0, 1, N)); m = []
        for k in range(2*n):
            i = k % n; v = V[i]*(1 if k < n else -1); L = cr(S[(k+1) % n][2], v)/(2*S[(k+1) % n][5])
            t = -np.floor(H(k+1, x))*np.round(L); x = x+np.outer(v, t); m.append(t)
        m = np.array(m); D = m[:n]-m[n:]; d = np.abs(np.abs(m[:n])-np.abs(m[n:])); top = max(top, d.max()); fr.append((d.max(0) >= 2).mean())
        for i in range(n): (mo if S[i][1] != (S[i+1][1] if i < n-1 else -S[0][1]) else ms).append((D[i].mean(), S[i][1]))
    a = [abs(q-e) for q, e in mo]; b = [abs(q) for q, e in ms]
    print(f"n={n}: opposite transitions: max |mean D - eps_i| = {max(a):.3f}, equal transitions: max |mean D| = {max(b, default=0):.3f}, "
          f"violating fraction {min(fr):.3f}..{max(fr):.3f}, largest difference {int(top)}", flush=True)
