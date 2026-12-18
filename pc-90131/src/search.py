"""Search code for PC-90131 (writes certificate files; verify.py never reruns this).

Usage (from out/):  python3 -I src/search.py <task> <seed> [args]
  frames   : exact rational frames and anti-Hermitian matrices for claim 1
  one      : one certified-candidate solution for exact controlled gates, d = 2..6
  many d n : as many distinct solution orbits as possible for one exact controlled gate (n starts)
  phase    : phase vector z with W z a phase vector, exact W, d = 6 and 10
Exact unitaries come from the Cayley transform V = (m I - K)(m I + K)^{-1}, K anti-Hermitian with
Gaussian-integer entries, computed in exact Gaussian-rational arithmetic.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction as Fr

import numpy as np

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, OUT)
import verify as V  # noqa: E402  (exact helpers and the equation builders)


def cdiv(a, b):
    den = b[0] * b[0] + b[1] * b[1]
    n = V.cmul(a, V.cconj(b))
    return (n[0] / den, n[1] / den)


def exact_inverse(M):
    d = len(M)
    A = [row[:] + [V.CONE if i == j else V.CZERO for j in range(d)] for i, row in enumerate(M)]
    for c in range(d):
        p = next(i for i in range(c, d) if A[i][c] != V.CZERO)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [cdiv(x, piv) for x in A[c]]
        for i in range(d):
            if i != c and A[i][c] != V.CZERO:
                f = A[i][c]
                A[i] = [V.csub(x, V.cmul(f, y)) for x, y in zip(A[i], A[c])]
    return [row[d:] for row in A]


def random_antiherm_int(d, rng, amp):
    K = [[V.CZERO] * d for _ in range(d)]
    for i in range(d):
        K[i][i] = (Fr(0), Fr(int(rng.integers(-amp, amp + 1))))
        for j in range(i + 1, d):
            a, b = int(rng.integers(-amp, amp + 1)), int(rng.integers(-amp, amp + 1))
            K[i][j] = (Fr(a), Fr(b))
            K[j][i] = (Fr(-a), Fr(b))
    return K


def cayley(d, rng, amp=3, m=None):
    if m is None:
        m = int(rng.integers(1, 4))
    K = random_antiherm_int(d, rng, amp)
    P = [[V.csub((Fr(m) if i == j else Fr(0), Fr(0)), K[i][j]) for j in range(d)] for i in range(d)]
    Q = [[V.cadd((Fr(m) if i == j else Fr(0), Fr(0)), K[i][j]) for j in range(d)] for i in range(d)]
    U = V.mmul(P, exact_inverse(Q))
    assert V.is_exact_unitary(U)
    return U


def to_cert(M):
    q = 1
    for row in M:
        for z in row:
            for t in z:
                q = q * t.denominator // math.gcd(q, t.denominator)
    N = [[[int(z[0] * q), int(z[1] * q)] for z in row] for row in M]
    return N, q


def to_float(M):
    return np.array([[float(z[0]) + 1j * float(z[1]) for z in row] for row in M])


class FloatSys:
    def __init__(self, eqs, n):
        self.n = n
        self.c = np.array([float(e[0]) for e in eqs])
        self.L = np.zeros((len(eqs), n))
        K, Li, Mi, co = [], [], [], []
        for k, (c, lin, quad) in enumerate(eqs):
            for l, a in lin.items():
                self.L[k, l] += float(a)
            for (l, m), a in quad.items():
                K.append(k); Li.append(l); Mi.append(m); co.append(float(a))
        self.K, self.Li, self.Mi, self.co = map(np.array, (K, Li, Mi, co))

    def f(self, x):
        out = self.c + self.L @ x
        np.add.at(out, self.K, self.co * x[self.Li] * x[self.Mi])
        return out

    def J(self, x):
        Jm = self.L.copy()
        np.add.at(Jm, (self.K, self.Li), self.co * x[self.Mi])
        np.add.at(Jm, (self.K, self.Mi), self.co * x[self.Li])
        return Jm


def gauss_newton(S, x, iters=80, tol=1e-14):
    for _ in range(iters):
        fx = S.f(x)
        if np.max(np.abs(fx)) < tol:
            return x, np.max(np.abs(fx))
        dx = np.linalg.lstsq(S.J(x), -fx, rcond=None)[0]
        x = x + dx
        if np.max(np.abs(x)) > 10:
            return x, np.inf
    return x, np.max(np.abs(S.f(x)))


def haar(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / np.abs(np.diag(r)))


def A_to_x(A):
    d = A.shape[0]
    x = np.zeros(2 * d * d)
    x[0::2] = A.real.ravel()
    x[1::2] = A.imag.ravel()
    return x


def x_to_A(x, d):
    return (x[0::2] + 1j * x[1::2]).reshape(d, d)


def dyadic(x, e=52):
    return [[int(round(v * (1 << e))), e] for v in x]


def orbit_key(A):
    return np.concatenate([np.outer(a, a.conj()).ravel() for a in A])


def solve_controlled(Vex, rng, nstarts, want=None, tmax=None):
    d = len(Vex)
    S = FloatSys(V.controlled_system(Vex), 2 * d * d)
    Vf = [to_float(M) for M in Vex]
    found, keys = [], []
    t0 = time.time()
    for s in range(nstarts):
        x, res = gauss_newton(S, A_to_x(haar(d, rng)))
        if res < 1e-13:
            A = x_to_A(x, d)
            B = np.array([Vf[i] @ A[i] for i in range(d)])
            assert np.allclose(A @ A.conj().T, np.eye(d), atol=1e-10)
            assert np.allclose(B @ B.conj().T, np.eye(d), atol=1e-10)
            k = orbit_key(A)
            if all(np.max(np.abs(k - kk)) > 1e-6 for kk in keys):
                keys.append(k)
                found.append(x)
        if want is not None and len(found) >= want:
            break
        if tmax is not None and time.time() - t0 > tmax:
            break
    return found, s + 1


def main():
    task = sys.argv[1]
    seed = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    os.makedirs(os.path.join(OUT, "certs"), exist_ok=True)
    if task == "frames":
        data = []
        for d in range(2, 7):
            Q = cayley(d, rng)
            X = random_antiherm_int(d, rng, 4)
            Y = random_antiherm_int(d, rng, 4)
            NQ, qQ = to_cert(Q)
            NX, qX = to_cert(X)
            NY, qY = to_cert(Y)
            data.append(dict(d=d, Q=NQ, qQ=qQ, X=NX, qX=qX, Y=NY, qY=qY))
        with open(os.path.join(OUT, "certs", "frames.json"), "w") as fh:
            json.dump(data, fh)
        print("frames written")
    elif task == "one":
        data = []
        for d in range(2, 7):
            Vex = [cayley(d, rng) for _ in range(d)]
            sols, tries = solve_controlled(Vex, rng, 200, want=1)
            print("d", d, "found", len(sols), "in", tries, "starts", flush=True)
            certs = [to_cert(M) for M in Vex]
            data.append(dict(d=d, N=[c[0] for c in certs], q=[c[1] for c in certs],
                             solutions=[dyadic(sols[0])]))
        with open(os.path.join(OUT, "certs", "controlled_one.json"), "w") as fh:
            json.dump(data, fh)
    elif task == "many":
        d = int(sys.argv[3])
        n = int(sys.argv[4])
        Vex = [cayley(d, rng) for _ in range(d)]
        sols, tries = solve_controlled(Vex, rng, n, tmax=float(sys.argv[5]) if len(sys.argv) > 5 else None)
        print("d", d, "distinct orbits", len(sols), "from", tries, "starts", flush=True)
        certs = [to_cert(M) for M in Vex]
        out = dict(d=d, seed=seed, starts=tries, N=[c[0] for c in certs], q=[c[1] for c in certs],
                   solutions=[dyadic(x) for x in sols])
        with open(os.path.join(OUT, "runs", "many_d%d_seed%d.json" % (d, seed)), "w") as fh:
            json.dump(out, fh)
    elif task == "phase":
        data = []
        for d in (6, 10):
            W = cayley(d, rng)
            Wf = to_float(W)
            S = FloatSys(V.phase_system(W), 2 * d)
            best = None
            for _ in range(200):
                z = np.exp(2j * np.pi * rng.random(d))
                for _ in range(300):  # alternating phase projections
                    z = np.exp(1j * np.angle(Wf.conj().T @ np.exp(1j * np.angle(Wf @ z))))
                x = np.zeros(2 * d)
                x[0::2], x[1::2] = z.real, z.imag
                x, res = gauss_newton(S, x)
                if res < 1e-13:
                    best = x
                    break
            z = best[0::2] + 1j * best[1::2]
            print("d", d, "phase residuals", np.max(np.abs(np.abs(z) - 1)), np.max(np.abs(np.abs(Wf @ z) - 1)))
            N, q = to_cert(W)
            data.append(dict(N=N, q=q, z=dyadic(best)))
        with open(os.path.join(OUT, "certs", "phase.json"), "w") as fh:
            json.dump(data, fh)


if __name__ == "__main__":
    main()
