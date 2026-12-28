"""Floating point tests of the hand-proved lemmas 5, 6, 10 and of the switching rule (not part of the proof). Argument: seed."""
import sys
import numpy as np
rng = np.random.default_rng(int(sys.argv[1]))
R, X = (1., 4 / 15), .5529
E, Z = np.array([[0, 0], [1., 0]]), np.diag([-1., 1.])


def step(r, u, h):
    if u <= 1e-15:
        return np.array([[1, r * h], [0, 1.]])
    q = np.sqrt(u)
    c, s = np.cos(q * r * h), np.sin(q * r * h)
    return np.array([[c, s / q], [-q * s, c]])


def bb(u, h, s, ends):
    """equal mass rearrangement on the stages; returns switches"""
    z = []
    for i in range(len(ends) - 1):
        k = (s[:-1] >= ends[i] - 1e-12) & (s[1:] <= ends[i + 1] + 1e-12)
        m = (u * h)[k].sum()
        z.append(ends[i] + m / 4 if i % 2 == 0 else ends[i + 1] - m / 4)
    return np.array(z)


def wfun(u, s, ends, z, x):
    """tilde U at the points x"""
    def cum(vals, br, y):
        c = np.r_[0, np.cumsum(vals * np.diff(br))]
        return np.interp(y, br, c)
    br, vals = [0.], []
    for i in range(len(ends) - 1):
        br += [z[i], ends[i + 1]]
        vals += [4., 0.] if i % 2 == 0 else [0., 4.]
    return cum(u, s, x) - cum(np.array(vals), np.array(br), x)


worst = dict(gauge=0., firstrow=0., norms=0., w1=0., w2=0., shift=0., mass=np.inf, area=np.inf)
for it in range(200):
    k = int(rng.integers(1, 3))
    B = (1., 1.7)[k - 1]
    t = B + (0. if it % 10 == 0 else rng.uniform(1e-3, .2))
    s = np.unique(np.concatenate([np.linspace(0, t, 121), [1., 1.7] if t > 1.7 else [1.] if t > 1 else []]))
    s = s[s <= t]
    h = np.diff(s)
    u = np.where(rng.random(len(h)) < .5, rng.choice([0., 4.], len(h)), rng.uniform(0, 4, len(h)))
    if it % 10 == 1:
        u[:] = 4. * (k - 1)                         # extreme: zero mass, or full mass, on the last stage
    if it % 3 == 0:                                 # close to the pattern 4,0,4
        u = np.where(s[1:] < .357, 4., np.where(s[1:] < 1.4817, 0., 4.)) + rng.choice([0, 0, 1], len(h)) * rng.normal(size=len(h))
        u = np.clip(u, 0, 4)
    old = [0., t] if k == 1 else [0., 1., t]
    z = bb(u, h, s, old)
    x = np.linspace(0, t, 4001)
    U = wfun(u, s, old, z, x)
    w = np.abs(U)
    for i in range(len(old) - 1):
        q = (x >= old[i]) & (x <= old[i + 1])
        worst['area'] = min(worst['area'], w[q].sum() * (x[1] - x[0]) - w[q].max()**2 / 4)
    # lemma 10
    if z[-1] < B < t:
        new = [0., 1., t] if k == 1 else [0., 1., 1.7, t]
        zn = bb(u, h, s, new)
        wn = np.abs(wfun(u, s, new, zn, x))
        m = abs(float(wfun(u, s, old, z, B)))
        worst['shift'] = max(worst['shift'], abs(zn[-2] - (z[-1] - m / 4)), abs(zn[-1] - (t - m / 4)))
        worst['w1'] = max(worst['w1'], (wn - w)[x <= B].max())
        worst['w2'] = max(worst['w2'], wn[x >= B].max() - m)
        q = (x >= z[-1]) & (x <= B)
        worst['mass'] = min(worst['mass'], (w[q].sum() - m * q.sum()) * (x[1] - x[0]))
    # lemma 6: integrate kappa with RK4 on the exact Phi
    br = np.unique(np.concatenate([s, z, np.linspace(0, t, 401)]))
    for r in R:
        M = np.array([[1, r * X], [0, 1.]])
        Ph, ka = M.copy(), np.eye(2)
        for a, b in zip(br[:-1], br[1:]):
            c = (a + b) / 2
            uc = u[min(np.searchsorted(s, c) - 1, len(u) - 1)]
            j = np.searchsorted(old, c) - 1
            ub = 4. if (c < z[j]) == (j % 2 == 0) else 0.

            def f(y, K):
                P = step(r, ub, y - a) @ Ph
                Ut = wfun(u, s, old, z, y)
                Pi = np.array([[P[1, 1], -P[0, 1]], [-P[1, 0], P[0, 0]]])
                return Pi @ (r * r * Ut * Z - r**3 * Ut**2 * E) @ P @ K
            d = b - a
            k1 = f(a, ka)
            k2 = f(c, ka + d / 2 * k1)
            k3 = f(c, ka + d / 2 * k2)
            k4 = f(b, ka + d * k3)
            ka = ka + d / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Ph = step(r, ub, d) @ Ph
            M = step(r, uc, d) @ M
            Ub = wfun(u, s, old, z, b)
            K = (np.eye(2) + r * Ub * E) @ M
            worst['gauge'] = max(worst['gauge'], np.abs(Ph @ ka - K).max())
            worst['firstrow'] = max(worst['firstrow'], np.abs((Ph @ ka)[0] - M[0]).max())
        S = Ph @ Ph.T
        Pi = np.linalg.inv(Ph)
        worst['norms'] = max(worst['norms'], abs(np.linalg.norm(Pi @ Z @ Ph, 2) - abs(S[0, 1]) - np.sqrt(1 + S[0, 1]**2)), abs(np.linalg.norm(Pi @ E @ Ph, 2) - S[0, 0]))
print({k: float('%.2e' % v) for k, v in worst.items()})
# switching rule at the reference: null vector of g at the switches, sign pattern, stationarity in all measurable directions
a, b = .357316692864464703, 1.125364460527359539
sw = [a, a + b, 2 * a + b]


def g(t):
    out = []
    for r in R:
        M, p = np.array([[1, r * X], [0, 1.]]), 0.
        for i, e in enumerate(sw + [9.]):
            M = step(r, 4. * (i % 2 == 0), min(e, t) - p) @ M
            p = min(e, t)
            if e >= t:
                break
        out += [M[0, 0]**2 - M[0, 1]**2, 2 * M[0, 0] * M[0, 1]]
    return np.array(out)


N = np.linalg.svd(np.array([g(q) for q in sw]))[2][3]
tt = np.linspace(0, 2 * a + b + X, 4001)
ph = np.array([N @ g(q) for q in tt])
ph *= np.sign(ph[0])
print('reference: sign changes of phi', int((np.diff(np.sign(ph[np.abs(ph) > 1e-9])) != 0).sum()), 'at', [round(float(tt[i]), 3) for i in np.where(np.diff(np.sign(ph)) != 0)[0]])
