"""My own implementation of KBS-style R_z(theta) synthesis over Z[omega] (arXiv:1310.4150).

Steps: (1) find u in Z[omega] with Re(u * rot) >= 1 - eps^2 and |u| <= 1 and |gal(u)| >= 1 via a weighted
lattice (exact integer LLL) and a box enumeration around the Babai point, (2) xi = phi (1 - |u|^2) must have
prime norm p = 1 mod 10, solve |v|^2 = xi by LLL in the ideal (p, w - r), (3) exact synthesis by greedy
reduction of |gal(u)|^2 with moves s2^{+-1} s1^m, (4) peephole shortening.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import random
from fractions import Fraction
import mpmath as mp
import fib
from fib import zmul, zconj, zgal, zsub, zadd, zneg, Z0, Z1, WP, PHI, TAU, mmul, GENS, MID


def lll(B, delta=Fraction(99, 100)):
    n = len(B)
    B = [list(r) for r in B]
    U = [[int(i == j) for j in range(n)] for i in range(n)]

    def gso():
        Bs = []
        mu = [[Fraction(0)] * n for _ in range(n)]
        nr = []
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = sum(Fraction(B[i][k]) * Bs[j][k] for k in range(len(v))) / nr[j]
                v = [v[k] - mu[i][j] * Bs[j][k] for k in range(len(v))]
            Bs.append(v)
            nr.append(sum(x * x for x in v))
        return Bs, mu, nr

    Bs, mu, nr = gso()
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                B[k] = [B[k][t] - q * B[j][t] for t in range(len(B[k]))]
                U[k] = [U[k][t] - q * U[j][t] for t in range(n)]
                Bs, mu, nr = gso()
        if nr[k] >= (delta - mu[k][k - 1] ** 2) * nr[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            U[k], U[k - 1] = U[k - 1], U[k]
            Bs, mu, nr = gso()
            k = max(k - 1, 1)
    return B, U


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def zphi_ab(x):
    """x in Z[tau] subset Z[omega] -> (a, b) with x = a + b phi.  Requires x = (x0, 0, x2, -x2)."""
    assert x[1] == 0 and x[2] == -x[3], x
    return x[0] - x[2], x[2]


def solve_norm(xi):
    """Find v in Z[omega] with v * conj(v) = xi (xi in Z[tau], totally positive, prime norm p = 1 mod 10)."""
    a, b = zphi_ab(xi)
    p = a * a + a * b - b * b
    r = None
    for g in range(2, 200):
        t = pow(g, (p - 1) // 10, p)
        if pow(t, 5, p) == p - 1 and t != p - 1:
            for e in (1, 3, 7, 9):
                c = pow(t, e, p)
                if (xi[0] + xi[1] * c + xi[2] * c * c + xi[3] * c ** 3) % p == 0:
                    r = c
                    break
            break
    if r is None:
        return None
    basis = [(p, 0, 0, 0), (-r % p, 1, 0, 0), (-(r * r) % p, 0, 1, 0), (-(r ** 3) % p, 0, 0, 1)]
    with mp.workdps(60):
        x1 = mp.mpf(a) + b * mp.phi
        x3 = mp.mpf(a) + b * (1 - mp.phi)
        s1, s3 = 1 / mp.sqrt(x1), 1 / mp.sqrt(x3)
        SC = mp.mpf(2) ** 80
        rows = []
        for v in basis:
            z1 = fib.zc(v)
            z3 = fib.zc(zgal(v))
            rows.append([int(mp.nint(z1.real * s1 * SC)), int(mp.nint(z1.imag * s1 * SC)),
                         int(mp.nint(z3.real * s3 * SC)), int(mp.nint(z3.imag * s3 * SC))])
    _, U = lll(rows)
    for i in range(4):
        v = tuple(sum(U[i][k] * basis[k][j] for k in range(4)) for j in range(4))
        if zmul(v, zconj(v)) == xi:
            return v
    return None


# moves L = s2^g s1^m ; we left-multiply M by L ; word of L^-1 = s1^-m s2^-g
MOVES = []
for g in (2, 3):
    for m in range(-4, 6):
        L = MID
        for _ in range(abs(m)):
            L = mmul(GENS[0 if m > 0 else 1], L)
        L = mmul(GENS[g], L)
        inv = [1 if m > 0 else 0] * abs(m) + [g ^ 1]
        MOVES.append((L, inv))


def gnorm(x):
    import cmath
    y = zgal(x)
    z = y[0] + y[1] * cmath.exp(1j * cmath.pi / 5) + y[2] * cmath.exp(2j * cmath.pi / 5) + y[3] * cmath.exp(3j * cmath.pi / 5)
    return abs(z) ** 2


DIAG = {}
for m in range(-4, 6):
    D = MID
    for _ in range(abs(m)):
        D = mmul(D, GENS[0 if m > 0 else 1])
    for k in range(10):
        DIAG[(zmul(WP[k], D[0]), zmul(WP[k], D[3]))] = [0 if m > 0 else 1] * abs(m)


def exact_synth(M, beam=1):
    """Word w with eval(w) = M up to a root of unity.  Greedy / beam on |gal(u)|^2."""
    states = [(gnorm(M[0]), 0, M, [])]
    for _ in range(400):
        done = [s for s in states if s[2][2] == Z0]
        if done:
            best = None
            for _, _, D, wd in done:
                tail = DIAG.get((D[0], D[3]))
                if tail is None:
                    continue
                w = fib.free_reduce(wd + tail)
                if best is None or len(w) < len(best):
                    best = w
            return best
        nxt = []
        seen = set()
        for val, ln, cur, wd in states:
            for L, inv in MOVES:
                N2 = mmul(L, cur)
                v2 = gnorm(N2[0])
                if v2 < val - 1e-9 and N2 not in seen:
                    seen.add(N2)
                    nxt.append((v2, ln + len(inv), N2, wd + inv))
        if not nxt:
            return None
        nxt.sort(key=lambda t: (t[0] * (1 + 0.02 * t[1])) if beam > 1 else t[0])
        states = nxt[:beam]
    return None


def candidates_rz(theta, eps, r_mults=(2, 4, 8, 16, 32, 64, 128, 256, 512), box=3, kpar=(0, 1), limit=40, anti=False):
    if anti or os.environ.get("BOX"):
        box = int(os.environ.get("BOX", "4"))
    """Yield (u, k) with u in Z[omega], Re(u*rot_k) >= 1-eps^2, xi = phi(1-|u|^2) prime-norm 1 mod 10."""
    out = []
    with mp.workdps(80):
        theta = mp.mpf(theta)
        eps = mp.mpf(eps)
        for rm in r_mults:
            R = rm * eps ** mp.mpf(-1.5)
            w1, w2, w3 = 2 / eps ** 2, 1 / eps, 1 / R
            SC = mp.mpf(2) ** 110
            for k in kpar:
                rot = mp.expj(theta / 2 + k * mp.pi / 10)
                if anti:
                    rot = -1j * mp.sqrt((mp.sqrt(5) - 1) / 2) * mp.expj(-theta / 2 + k * mp.pi / 10)
                rows = []
                for j in range(4):
                    z1 = mp.expjpi(mp.mpf(j) / 5) * rot
                    z3 = mp.expjpi(mp.mpf(3 * j) / 5)
                    rows.append([int(mp.nint(z1.real * w1 * SC)), int(mp.nint(z1.imag * w2 * SC)),
                                 int(mp.nint(z3.real * w3 * SC)), int(mp.nint(z3.imag * w3 * SC))])
                Bred, U = lll(rows)
                A = mp.matrix([[mp.mpf(Bred[i][j]) for i in range(4)] for j in range(4)])
                tvec = mp.matrix([(1 - eps ** 2 / 2) * w1 * SC, 0, 0, 0])
                c = mp.lu_solve(A, tvec)
                c0 = [int(mp.nint(c[i])) for i in range(4)]
                offs = []
                rng = range(-box, box + 1)
                for d0 in rng:
                    for d1 in rng:
                        for d2 in rng:
                            for d3 in rng:
                                dd = [c0[0] + d0, c0[1] + d1, c0[2] + d2, c0[3] + d3]
                                offs.append((sum((dd[i] - float(c[i])) ** 2 for i in range(4)), dd))
                offs.sort(key=lambda t: t[0])
                for _, dd in offs:
                    u = tuple(sum(dd[i] * U[i][j] for i in range(4)) for j in range(4))
                    uz = fib.zc(u) * rot
                    if uz.real < 1 - eps ** 2:
                        continue
                    nu = zmul(u, zconj(u))
                    xi = zsub(Z1, zmul(TAU, nu)) if anti else zmul(PHI, zsub(Z1, nu))
                    a, b = zphi_ab(xi)
                    if a + b * mp.phi <= 0 or a + b * (1 - mp.phi) <= 0:
                        continue
                    p = a * a + a * b - b * b
                    if p % 10 == 1 and is_prime(p):
                        out.append((u, k, xi, float(1 - uz.real)))
                        if len(out) >= limit:
                            return out
    return out


def synth_rz(theta, eps, beam=1, limit=40, anti=False, **kw):
    """Return list of (len, word, k) for R_z(theta) (or R_z(theta) X if anti) within eps, shortest first."""
    res = []
    for u, k, xi, _ in candidates_rz(theta, eps, limit=limit, anti=anti, **kw):
        v = solve_norm(xi)
        if v is None:
            continue
        if anti:
            u, v = v, u
        det = WP[(-k) % 10]
        M = (u, zneg(zmul(det, zconj(v))), v, zmul(det, zconj(u)))
        w = exact_synth(M, beam=beam)
        if w is None:
            continue
        res.append((len(w), w, k))
    res.sort(key=lambda t: t[0])
    return res


if __name__ == "__main__":
    mp.mp.dps = 60
    import time
    t0 = time.time()
    name = sys.argv[3] if len(sys.argv) > 3 else "T"
    U = fib.targets()[name]
    anti = name == "X"
    th = mp.mpf(0) if anti else -2 * mp.arg(U[0])
    r = synth_rz(th, mp.mpf(sys.argv[4] if len(sys.argv) > 4 else "9.99e-9"), beam=int(sys.argv[1]) if len(sys.argv) > 1 else 1, limit=int(sys.argv[2]) if len(sys.argv) > 2 else 20, anti=anti)
    print("time", time.time() - t0, "n", len(r), [x[0] for x in r][:20])
    if r:
        w = r[0][1]
        M, e = fib.eval_word(w)
        with mp.workdps(200):
            print("eps", fib.proj_err(fib.to_su2(M, e), fib.targets()[name]))
        print("WORD", "".join(map(str, w)))
