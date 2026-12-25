"""Floating point samples for the second reading of the spectrum (transition k against k+2n, two rounds later).
Usage: python3 two_rounds.py. Prints, per polygon, the largest difference and the fraction of starts with a difference >= 2, for both readings."""
import numpy as np
rng = np.random.default_rng(7); cr = lambda a, b: a[0]*b[1]-a[1]*b[0]
def sample(P, N=60000):
    n = len(P); S = []
    for i in range(n):
        e = P[(i+1) % n]-P[i]; h = [cr(e, q-P[i]) for q in P]; s = 1 if (e[1] > 1e-12 or (abs(e[1]) <= 1e-12 and e[0] > 0)) else -1
        S.append((np.arctan2(s*e[1], s*e[0]) % np.pi, s, e, P[i], P[int(np.argmax(h))], max(h)))
    S.sort(key=lambda t: t[0]); V = [2*((t+e)-f) if s == 1 else 2*(f-(t+e)) for _, s, e, t, f, h in S]
    H = lambda i, x: (S[i % n][2][0]*(x[1]-S[i % n][3][1])-S[i % n][2][1]*(x[0]-S[i % n][3][0]))/(2*S[i % n][5])
    e = S[0][2]; r = 2*S[0][5]/(e@e); c = rng.uniform(-300, 300, N)*max(1, r)
    x = S[0][3][:, None]+np.outer(e, c)+np.outer(np.array([-e[1], e[0]])*r, rng.uniform(0, 1, N)); m = []
    for k in range(4*n):
        v = V[k % n]; L = cr(S[(k+1) % n][2], v)/(2*S[(k+1) % n][5]); t = -np.floor(H(k+1, x))*np.round(L); x = x+np.outer(v, t); m.append(np.abs(t))
    m = np.array(m).reshape(4, n, -1); out = []
    for lag in (1, 2): d = np.abs(m[:2]-m[lag:lag+2]).max((0, 1)); out.append((int(d.max()), round(float((d >= 2).mean()), 4)))
    return out
print("polygon | one round later (max, fraction >=2) | two rounds later (max, fraction >=2)")
for n in (3, 5, 7, 9, 11, 13):
    a = 2*np.pi*np.arange(n)/n+.1; print(f"regular {n} |", *sample(np.stack([np.cos(a), np.sin(a)], 1)), sep="  ")
print("quadrilateral of the table |", *sample(np.array([(4, 0), (10, 0), (0, 10), (0, 9)], float)), sep="  ")
for A in (.3, .618034, 1.7): print(f"kite {A} |", *sample(np.array([(-1, 0), (0, -1), (A, 0), (0, 1)], float)), sep="  ")
