"""Exact arithmetic in Z[omega], omega = exp(i pi/5), and the Fibonacci braid representation.

Written from SPEC.md sections 2 to 4 of the problem materials (not copied code).
Element of Z[omega]: tuple (c0, c1, c2, c3) = c0 + c1 w + c2 w^2 + c3 w^3, with w^4 = w^3 - w^2 + w - 1.
Braid matrix: M = [[a, b*sqrt(tau)], [c*sqrt(tau), d]] stored as (a, b, c, d), tau = 1/phi = w^2 - w^3.
Generator codes: 0 = s1, 1 = s1^-1, 2 = s2, 3 = s2^-1.  U(w) = zeta20^{exp_sum} M(w) lies in SU(2).
"""
import mpmath as mp

Z0 = (0, 0, 0, 0)
Z1 = (1, 0, 0, 0)


def zadd(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])


def zsub(x, y):
    return (x[0] - y[0], x[1] - y[1], x[2] - y[2], x[3] - y[3])


def zneg(x):
    return (-x[0], -x[1], -x[2], -x[3])


def zmul(x, y):
    r = [0] * 7
    for i in range(4):
        if x[i]:
            for j in range(4):
                r[i + j] += x[i] * y[j]
    # w^4 = -1 + w - w^2 + w^3, w^5 = -1, w^6 = -w
    c0 = r[0] - r[4] - r[5]
    c1 = r[1] + r[4] - r[6]
    c2 = r[2] - r[4]
    c3 = r[3] + r[4]
    return (c0, c1, c2, c3)


def zconj(x):
    c0, c1, c2, c3 = x
    # w^-1 = 1 - w + w^2 - w^3, w^-2 = -w^3, w^-3 = -w^2
    return (c0 + c1, -c1, c1 - c3, -c1 - c2)


def zgal(x):
    """Galois automorphism w -> w^3."""
    c0, c1, c2, c3 = x
    # w -> w^3, w^2 -> w^6 = -w, w^3 -> w^9 = 1 - w + w^2 - w^3
    return (c0 + c3, -c2 - c3, c3, c1 - c3)


def zscal(k, x):
    return (k * x[0], k * x[1], k * x[2], k * x[3])


WP = [Z1]
for _ in range(19):
    WP.append(zmul(WP[-1], (0, 1, 0, 0)))
TAU = (0, 0, 1, -1)          # w^2 - w^3 = 2 cos(2 pi/5) = 1/phi
PHI = (1, 0, 1, -1)          # 1 + tau


def mmul(A, B):
    a1, b1, c1, d1 = A
    a2, b2, c2, d2 = B
    return (zadd(zmul(a1, a2), zmul(TAU, zmul(b1, c2))),
            zadd(zmul(a1, b2), zmul(b1, d2)),
            zadd(zmul(c1, a2), zmul(d1, c2)),
            zadd(zmul(TAU, zmul(c1, b2)), zmul(d1, d2)))


MID = (Z1, Z0, Z0, Z1)
FMAT = (TAU, Z1, Z1, zneg(TAU))                      # F = [[tau, sqrt tau], [sqrt tau, -tau]]
S1 = (WP[6], Z0, Z0, WP[3])                          # diag(w^-4, w^3)
S1I = (WP[4], Z0, Z0, WP[7])                         # diag(w^4, w^-3)
S2 = mmul(FMAT, mmul(S1, FMAT))
S2I = mmul(FMAT, mmul(S1I, FMAT))
GENS = (S1, S1I, S2, S2I)
assert mmul(S1, S1I) == MID and mmul(S2, S2I) == MID


def eval_word(word):
    M = MID
    e = 0
    for g in word:
        M = mmul(M, GENS[g])
        e += 1 if g % 2 == 0 else -1
    return M, e


def is_reduced(word):
    return all(word[i] ^ 1 != word[i + 1] for i in range(len(word) - 1))


def free_reduce(word):
    st = []
    for g in word:
        if st and st[-1] ^ 1 == g:
            st.pop()
        else:
            st.append(g)
    return st


def zc(x):
    return sum(x[j] * mp.expjpi(mp.mpf(j) / 5) for j in range(4))


def zf(x):
    import cmath
    return sum(x[j] * cmath.exp(1j * cmath.pi * j / 5) for j in range(4))


def to_su2(M, e):
    """mp complex SU(2) matrix (u00, u01, u10, u11) of the exact braid matrix."""
    ph = mp.expjpi(mp.mpf(e) / 10)
    st = mp.sqrt((mp.sqrt(5) - 1) / 2)
    a, b, c, d = M
    return (zc(a) * ph, zc(b) * st * ph, zc(c) * st * ph, zc(d) * ph)


def proj_err(U, V):
    tr = mp.conj(U[0]) * V[0] + mp.conj(U[1]) * V[1] + mp.conj(U[2]) * V[2] + mp.conj(U[3]) * V[3]
    x = 1 - abs(tr) / 2
    return mp.sqrt(x) if x > 0 else mp.mpf(0)


def mat(U):
    return mp.matrix([[U[0], U[1]], [U[2], U[3]]])


def unmat(A):
    return (A[0, 0], A[0, 1], A[1, 0], A[1, 1])


def rz(t):
    return (mp.expj(-t / 2), mp.mpc(0), mp.mpc(0), mp.expj(t / 2))


def ry(t):
    return (mp.cos(t / 2), -mp.sin(t / 2), mp.sin(t / 2), mp.cos(t / 2))


def targets():
    """The 8 targets from their closed forms (SPEC section 4)."""
    pi = mp.pi
    s = 1 / mp.sqrt(2)
    j = mp.mpc(0, 1)
    H = (j * s, j * s, j * s, -j * s)
    T = rz(pi / 4)
    X = (mp.mpc(0), j, j, mp.mpc(0))
    R3 = rz(pi / 3)
    c, sn = mp.cos(pi / 5), mp.sin(pi / 5)
    RPHI = (mp.mpc(c), -j * sn, -j * sn, mp.mpc(c))
    RY = ry(pi / 4)
    HT = unmat(mat(H) * mat(T))
    UE = unmat(mat(rz(pi / 7)) * mat(ry(pi / 5)) * mat(rz(pi / 11)))
    return {"H": H, "T": T, "X": X, "Rz_pi_3": R3, "R_phi": RPHI, "Ry_pi_4": RY, "H_T": HT, "U_euler": UE}


NAMES = ["H", "T", "X", "Rz_pi_3", "R_phi", "Ry_pi_4", "H_T", "U_euler"]
