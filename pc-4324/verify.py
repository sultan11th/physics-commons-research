#!/usr/bin/env python3
"""Checks for the balancing conditions of biaxial near-horizon geometries (5D minimal supergravity).
Run: python3 -I verify.py      (needs sympy and mpmath, one core, well under 10 minutes)

Rational variables used throughout:  psi^i = -sqrt3 nu_i,  chi = sqrt3 mu,  zeta^i = zeta_i.
Charges: Q = (sqrt3 pi/4) X,  J_i = (pi/4) j_i,  D = sqrt3 d,  F = (pi^2/16) B.
Part A: exact algebra of the proof.  Part B: exact solutions with rational data.
Part C: the full 5D field equations by exact Taylor jets (shares no code with parts A and B).
"""
import itertools, random, sys, time, multiprocessing
from fractions import Fraction as Q
import sympy as sp
import mpmath as mp

R = sp.Rational
RESULT = {n: [] for n in range(1, 7)}
WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 1      # optional number of processes, only for speed
T0 = time.time()

def check(claim, name, ok):
    ok = bool(ok)
    RESULT[claim].append(ok)
    print(f"  [{'ok' if ok else 'FAILED'}] ({claim}) {name}", flush=True)

# ---------------------------------------------------------------- Part A: algebra
def mat(d):
    m = sp.zeros(7, 7)
    for (i, j), v in d.items():
        m[i-1, j-1] = v
    return m

T1 = mat({(1,7):2, (5,3):-1, (6,2):1, (7,4):1})
T2 = mat({(2,7):2, (4,3):1, (6,1):-1, (7,5):1})
XX = mat({(1,5):-1, (2,4):1, (6,7):-2, (7,3):-1})
Z1 = mat({(1,3):-1, (6,4):1})
Z2 = mat({(2,3):-1, (6,5):1})
eta = mat({(1,4):-1, (4,1):-1, (2,5):-1, (5,2):-1, (3,6):-1, (6,3):-1, (7,7):2})
etai = eta.inv()
D0 = sp.diag(1, 1, 1, 1, 1, 1, R(1, 2))
PHI = {}
for t in ((1,2,3), (1,4,7), (2,5,7), (3,6,7), (4,5,6)):
    for p in itertools.permutations(range(3)):
        PHI[tuple(t[k]-1 for k in p)] = int(sp.LeviCivita(*p))

def zero(A): return all(sp.expand(t) == 0 for t in A)
def comm(A, B): return A*B - B*A
def gl2(a11, a12, a21, a22):
    A = sp.Matrix([[a11, a12], [a21, a22]]); m = sp.zeros(7, 7); tr = a11 + a22
    for i in (0, 1):
        for j in (0, 1):
            m[i, j] = A[i, j]; m[3+i, 3+j] = -A[j, i]
    m[2, 2] = -tr; m[5, 5] = tr
    return m
LOW = [T1, T2, XX, Z1, Z2]
OPP = [D0*g.T*D0.inv() for g in LOW]
GL = [gl2(1,0,0,0), gl2(0,1,0,0), gl2(0,0,1,0), gl2(0,0,0,1)]
G2 = LOW + OPP + GL

def expn(A):
    S = sp.eye(7); P = sp.eye(7)
    for k in range(1, 7):
        P = (P*A/k).applyfunc(sp.expand); S += P
    return S.applyfunc(sp.expand)
def N(n1, n2, m, z1, z2):
    return (expn(z1*Z1 + z2*Z2)*expn(m*XX)*expn(n1*T1 + n2*T2)).applyfunc(sp.expand)
def W(p, a):
    n = N(*p); return sp.Matrix.hstack(n[:, 2], n[:, 3]*a[0] + n[:, 4]*a[1])
def Bpair(pp, ap, pm, am): return sp.expand((W(pp, ap).T*eta*W(pm, am)).det())
def cross(x, y):
    v = sp.zeros(7, 1)
    for (i, j, k), s in PHI.items(): v[k] += s*x[i]*y[j]
    return etai*v
def lie_phi_zero(g):
    # (g.phi)(e_i,e_j,e_k) = 0 for all i<j<k
    for i, j, k in itertools.combinations(range(7), 3):
        s = 0
        for l in range(7):
            s += g[l, i]*PHI.get((l, j, k), 0) + g[l, j]*PHI.get((i, l, k), 0) + g[l, k]*PHI.get((i, j, l), 0)
        if s != 0: return False
    return True

def part_A():
    print("Part A: exact algebra")
    flat = lambda g: list(g)
    basis = sp.Matrix([flat(g) for g in G2])
    closed = basis.rank() == 14
    aug = [flat(comm(a, b)) for a, b in itertools.combinations(G2, 2)]
    closed &= sp.Matrix([flat(g) for g in G2] + aug).rank() == 14
    check(3, "14 generators span a Lie algebra of dimension 14 that preserves eta and phi",
          closed and all((g.T*eta + eta*g).is_zero_matrix and lie_phi_zero(g) for g in G2))
    # stabiliser of D0 has dimension 6
    cs = sp.symbols('c0:14'); Y = sum((c*g for c, g in zip(cs, G2)), sp.zeros(7, 7))
    eqs = list((Y*D0 + D0*Y.T).applyfunc(sp.expand))
    rk = sp.Matrix([[sp.diff(e, c) for c in cs] for e in eqs if e != 0]).rank()
    check(3, "orbit of D0 has dimension 8 (stabiliser 6)", rk == 8)
    # -D0 eta preserves phi, so A(s) = -M(s) eta is an automorphism
    C = -D0*eta; ok = True
    for i, j, k in itertools.combinations(range(7), 3):
        s = sum(v*C[a, i]*C[b, j]*C[c, k] for (a, b, c), v in PHI.items()); ok &= (s == PHI.get((i, j, k), 0))
    check(3, "-D0 eta preserves phi and D0 eta D0 = eta^-1", ok and (D0*eta*D0 - etai).is_zero_matrix)
    check(3, "commutators [T1,T2]=-2X, [Ti,X]=3Zi, Z central", comm(T1, T2) == -2*XX and comm(T1, XX) == 3*Z1 and comm(T2, XX) == 3*Z2 and
          all(comm(z, y).is_zero_matrix for z in (Z1, Z2) for y in LOW))
    # Maurer-Cartan form and target metric
    P = sp.symbols('n1 n2 m z1 z2'); dP = sp.symbols('dn1 dn2 dm dz1 dz2')
    n = N(*P)
    ninv = (expn(-P[0]*T1 - P[1]*T2)*expn(-P[2]*XX)*expn(-P[3]*Z1 - P[4]*Z2)).applyfunc(sp.expand)
    om = (ninv*sum((n.diff(P[i])*dP[i] for i in range(5)), sp.zeros(7, 7))).applyfunc(sp.expand)
    w = P[0]*dP[1] - P[1]*dP[0]; U = dP[2] + w; Th = [dP[3+i] - P[i]*(3*dP[2] + w) for i in (0, 1)]
    check(1, "N^-1 dN = dnu.T + Upsilon' X + Theta.Z", zero(om - dP[0]*T1 - dP[1]*T2 - U*XX - Th[0]*Z1 - Th[1]*Z2))
    l11, l12, l22, k11, k12, k22, u, t1, t2 = sp.symbols('l11 l12 l22 k11 k12 k22 u t1 t2')
    lam = sp.Matrix([[l11, l12], [l12, l22]]); dl = sp.Matrix([[k11, k12], [k12, k22]]); tau = lam.det(); li = lam.inv()
    dtau = l11*k22 + l22*k11 - 2*l12*k12
    DD = sp.diag(lam, 1/tau, li, tau, R(1, 2)); dD = sp.diag(dl, -dtau/tau**2, -li*dl*li, dtau, 0)
    o = dP[0]*T1 + dP[1]*T2 + u*XX + t1*Z1 + t2*Z2; Di = sp.diag(li, tau, lam, 1/tau, 2)
    E = (Di*dD + Di*o*DD + o.T).applyfunc(sp.together)
    lhs = sum(E[i, j]*E[j, i] for i in range(7) for j in range(7))
    dn = sp.Matrix(dP[:2]); th = sp.Matrix([t1, t2]); q = li*dl
    G = (dtau/tau)**2/8 + (q*q).trace()/8 + (th.T*li*th)[0]/(4*tau) + 3*u**2/(4*tau) + 3*(dn.T*li*dn)[0]/4
    check(1, "tr (M^-1 dM)^2 = 16 G with G the target metric (3.28)", sp.cancel(sp.together(lhs - 16*G)) == 0)
    # trace identity on the Lie algebra
    ring, *g = sp.ring('g0:14', sp.QQ)
    A = [[ring(0)]*7 for _ in range(7)]
    for c, Yk in zip(g, G2):
        for i in range(7):
            for j in range(7):
                if Yk[i, j] != 0: A[i][j] = A[i][j] + c*sp.QQ(int(Yk[i, j].p), int(Yk[i, j].q))
    A2 = [[sum((A[i][k]*A[k][j] for k in range(7)), ring(0)) for j in range(7)] for i in range(7)]
    t2_ = sum((A2[i][i] for i in range(7)), ring(0)); t4 = sum((A2[i][j]*A2[j][i] for i in range(7) for j in range(7)), ring(0))
    check(1, "4 tr Y^4 = (tr Y^2)^2 on the whole Lie algebra", 4*t4 - t2_**2 == 0 and t2_ != 0)
    # graded lemma for the pair (span(e3,e4), span(e6,e1))
    e = [sp.Matrix([int(i == j) for i in range(7)]) for j in range(7)]
    H = gl2(-1, 0, 0, 0); q1, q2 = -e[5], -e[0]     # eta-dual to p1=e3, p2=e4
    ok = (e[2].T*eta*q1)[0] == 1 and (e[3].T*eta*q2)[0] == 1 and H == sp.diag(-1, 0, 1, 1, 0, -1, 0)
    gr = {}
    for d in range(-2, 3):
        sol = sp.Matrix([[sp.diff(x_, c) for c in cs] for x_ in (comm(H, Y) - d*Y).applyfunc(sp.expand) if x_ != 0]).nullspace()
        gr[d] = [sum((v[i]*G2[i] for i in range(14)), sp.zeros(7, 7)) for v in sol]
    ok &= [len(gr[d]) for d in range(-2, 3)] == [1, 4, 4, 4, 1]
    img = sp.Matrix([list(y*q1) + list(y*q2) for y in gr[1]])
    V0 = [e[1], e[4], e[6]]; rows = []
    for v in V0: rows.append(list(cross(v, q2)))      # v1 = v
    for v in V0: rows.append(list(cross(q1, v)))      # v2 = v
    con = sp.Matrix(rows).T; sols = con.nullspace()
    pairs = sp.Matrix([list(sum((s[i]*V0[i] for i in range(3)), sp.zeros(7, 1))) + list(sum((s[3+i]*V0[i] for i in range(3)), sp.zeros(7, 1))) for s in sols])
    ok &= img.rank() == 4 and pairs.rank() == 4 and sp.Matrix.vstack(img, pairs).rank() == 4
    Y2 = gr[2][0]; ok &= (Y2*q1).T*e[2] == sp.zeros(1, 1) and not (Y2*q1).is_zero_matrix and (Y2*q1)[3] == -(Y2*q2)[2]
    check(3, "graded lemma: null planes opposite to a given one are moved to standard form", ok)
    ok = sp.Matrix([[(y*e[2])[2], (y*e[2])[3], (y*e[3])[2], (y*e[3])[3]] for y in gr[0]]).rank() == 4
    rot = sp.simplify((sp.pi*gl2(0, 1, -1, 0)).exp())
    ok &= rot == sp.diag(-1, -1, 1, -1, -1, 1, 1)
    check(3, "the grade zero part acts on span(e3,e4) as the full gl(2), and exp(pi g(e12-e21)) flips one axis", ok)
    check(3, "e3 x e4 = 0", cross(e[2], e[3]).is_zero_matrix)
    pq = ([e[2], e[3]], [q1, q2]); zz = [[cross(pq[0][i], pq[1][j]) for j in (0, 1)] for i in (0, 1)]
    P0 = etai - sum((pq[0][i]*pq[1][i].T + pq[1][i]*pq[0][i].T for i in (0, 1)), sp.zeros(7, 7))
    ok = P0 == sum((zz[i][j]*zz[j][i].T for i in (0, 1) for j in (0, 1)), sp.zeros(7, 7))
    ok &= sp.Matrix.hstack(*[zz[i][j] for i in (0, 1) for j in (0, 1)], e[1], e[4], e[6]).rank() == 3 and sp.Matrix.hstack(*[zz[i][j] for i in (0, 1) for j in (0, 1)]).rank() == 3
    check(3, "standard pair: products p_i x q_j span the zero space and sum z_ij z_ji^T is its inverse form", ok)
    # B polynomials
    X, j1, j2, d1, d2, d, p, q_, r, s_ = sp.symbols('X j1 j2 d1 d2 d p q r s')
    S3 = Bpair((0, r, X, j1, j2), (1, 0), (s_, 0, 0, 0, 0), (0, 1))
    LE = Bpair((0, r, X, j1, j2), (1, 0), (p*s_, -q_*s_, 0, 0, 0), (q_, p))
    RI = Bpair((d, 0, X, j1, j2), (1, 0), (0, s_, 0, 0, 0), (1, 0))
    RM = Bpair((0, r, X, j1, j2), (1, 0), (-d, 0, 0, 0, 0), (1, 0))
    check(1, "S^3:  B = j1 j2 + X^3, free of the pole moduli", sp.expand(S3 - j1*j2 - X**3) == 0)
    check(1, "lens: B = j1 (q j1 + p j2) + p X^3, free of the pole moduli", sp.expand(LE - j1*(q_*j1 + p*j2) - p*X**3) == 0)
    check(1, "ring: B = j1^2 - 3 d X j1 + 3 d^2 X^2 - d^3 j2, free of the pole modulus", sp.expand(RI - j1**2 + 3*d*X*j1 - 3*d**2*X**2 + d**3*j2) == 0)
    check(1, "ring, mirror gauge: sign of the term d X j1 flips", sp.expand(RM - j1**2 - 3*d*X*j1 - 3*d**2*X**2 + d**3*j2) == 0)
    a = sp.symbols('a1 a2'); b = sp.symbols('b1 b2')
    GE = Bpair((-r*a[1], r*a[0], X, j1, j2), a, (-s_*b[1], s_*b[0], 0, 0, 0), b)
    check(1, "arbitrary rods, canonical gauge: B = (a+.j)(a-.j) + det(a+,a-) X^3", sp.expand(GE - (a[0]*j1 + a[1]*j2)*(b[0]*j1 + b[1]*j2) - (a[0]*b[1] - a[1]*b[0])*X**3) == 0)
    # conversion to Q, J, D
    q0, J1, J2, Dd = sp.symbols('Q J1 J2 D'); conv = {X: 4*q0/(sp.sqrt(3)*sp.pi), j1: 4*J1/sp.pi, j2: 4*J2/sp.pi, d: Dd/sp.sqrt(3)}
    f = lambda e_: sp.expand(sp.pi**2/16*e_.subs(conv, simultaneous=True))
    check(1, "conversion to F(Q,J1,J2,D)", sp.simplify(f(LE) - J1*(q_*J1 + p*J2) - 4*p*q0**3/(3*sp.sqrt(3)*sp.pi)) == 0 and
          sp.simplify(f(RI) - J1**2 + Dd*q0*J1 - Dd**2*q0**2/3 + sp.pi*Dd**3*J2/(12*sp.sqrt(3))) == 0)
    # general gauge
    a = sp.symbols('a1 a2'); b = sp.symbols('b1 b2'); det = a[0]*b[1] - a[1]*b[0]
    al = a[0]*d1 + a[1]*d2; be = b[0]*d1 + b[1]*d2; ja = a[0]*j1 + a[1]*j2; jb = b[0]*j1 + b[1]*j2
    master = det*X**3 + 3*al*be*X**2 + ja*jb - (3*det*X + 8*al*be)*(d1*j2 - d2*j1)
    BC = Bpair((d1, d2, X, j1, j2), a, (-d1, -d2, 0, 0, 0), b)
    check(5, "centred gauge: master formula for all rod vectors at once", sp.expand(BC - master) == 0)
    u1, u2 = a[0]*sp.Symbol('y1') + a[1]*sp.Symbol('y2'), b[0]*sp.Symbol('y1') + b[1]*sp.Symbol('y2'); y1, y2 = sp.symbols('y1 y2')
    FS = (a[0]*J1 + a[1]*J2)*(b[0]*J1 + b[1]*J2) + 4*det*q0**3/(3*sp.sqrt(3)*sp.pi) + u1*u2*q0**2/3 + (det*q0 + 2*sp.pi*u1*u2/(3*sp.sqrt(3)))*(y1*J2 - y2*J1)
    FM = sp.pi**2/16*master.subs({**conv, d1: -y1/sp.sqrt(3), d2: -y2/sp.sqrt(3)}, simultaneous=True)
    check(5, "master formula in the variables Q, J, psi", sp.simplify(sp.expand(FS - FM)) == 0)
    c1, c2 = sp.symbols('c1 c2'); n1, n2, m, z1, z2 = P; ww = c1*n2 - c2*n1
    sh = (n1 + c1, n2 + c2, m - ww, z1 + 3*c1*m - (n1 + 2*c1)*ww, z2 + 3*c2*m - (n2 + 2*c2)*ww)
    check(5, "constant shift of the potentials is left multiplication by N(c,0,0)", zero(N(c1, c2, 0, 0, 0)*n - N(*sh)))
    M2 = sp.symbols('m1 m2 mm w1 w2'); wm = c1*M2[1] - c2*M2[0]
    shm = (M2[0] + c1, M2[1] + c2, M2[2] - wm, M2[3] + 3*c1*M2[2] - (M2[0] + 2*c1)*wm, M2[4] + 3*c2*M2[2] - (M2[1] + 2*c2)*wm)
    G0 = W(P, a).T*eta*W(M2, b); G1 = W(sh, a).T*eta*W(shm, b)
    check(5, "B is invariant under constant shifts", zero(G0 - G1))
    # closed form of b^i, a
    ni = (ninv*XX*n).applyfunc(sp.expand); ok = zero(ni - XX + 3*n1*Z1 + 3*n2*Z2) and all(zero(ninv*z*n - z) for z in (Z1, Z2))
    ok &= zero(n.diff(m) - XX*n) and zero(n.diff(z1) - Z1*n) and zero(n.diff(z2) - Z2*n)
    Zs = (Z1, Z2)
    ok &= all(sp.cancel((DD*Zs[j].T*Di*Zs[i]).trace() - 2*li[i, j]/tau) == 0 for i in (0, 1) for j in (0, 1))
    ok &= sp.cancel((DD*XX.T*Di*XX).trace() - 6/tau) == 0
    ok &= all(sp.cancel((DD*g.T*Di*z).trace()) == 0 for g, z in [(T1, Z1), (T1, Z2), (T2, Z1), (T2, Z2), (XX, Z1), (XX, Z2), (T1, XX), (T2, XX), (Z1, XX), (Z2, XX)])
    check(4, "trace identities behind b^i = 2 dlog|F|/dzeta^i(1), a = 2 dlog|F|/dchi(1)", ok)

# ---------------------------------------------------------------- Part B: exact solutions
x = sp.symbols('x')
def cc(f): return sp.cancel(sp.together(f))

def geodesic(pp, ap, pm, am, sig):
    """S+, S0, S- of M = (1+x)/(1-x) S+ + S0 + (1-x)/(1+x) S-  from the end data and a positive matrix sig"""
    Wp = W(pp, ap); Wt = W(pm, am); G = Wp.T*eta*Wt; B = G.det()
    if B == 0: return None
    Wm = Wt*G.inv(); si = sig.inv()
    z = [[cross(Wp[:, i], Wm[:, j]) for j in (0, 1)] for i in (0, 1)]
    S0 = sp.zeros(7, 7)
    for i, j, k, l in itertools.product((0, 1), repeat=4): S0 += si[k, i]*sig[l, j]*z[l][k]*z[j][i].T
    return B, Wp*sig*Wp.T, S0, Wm*si*Wm.T

def fields(S):
    B, Sp, S0, Sm = S
    M = (Sp*(1 + x)**2 + S0*(1 - x**2) + Sm*(1 - x)**2).applyfunc(sp.expand)
    tau = cc((1 - x**2)/M[2, 2]); v = [cc(M[i, 2]/M[2, 2]) for i in range(7)]
    n1, n2, m = -v[4], v[3], -v[6]; z1 = cc(m*n1 - v[0]); z2 = cc(m*n2 - v[1]); n = (n2, -n1)
    Li = [[cc(M[3+i, 3+j]/(1 - x**2) - n[i]*n[j]/tau) for j in (0, 1)] for i in (0, 1)]
    lam = sp.Matrix([[cc(tau*Li[1][1]), cc(-tau*Li[0][1])], [cc(-tau*Li[0][1]), cc(tau*Li[0][0])]])
    return lam, tau, (n1, n2), m, (z1, z2)

def nh_data(lam, tau, nu, m, z):
    D = lambda f: sp.diff(f, x); w = nu[0]*D(nu[1]) - nu[1]*D(nu[0])
    U = cc(D(m) + w); Th = [cc(D(z[i]) - nu[i]*(3*D(m) + w)) for i in (0, 1)]; Xi = cc((1 - x**2)/tau)
    b = [cc(Xi*(lam[1-i, 1-i]*Th[i] - lam[0, 1]*Th[1-i])/tau) for i in (0, 1)]
    return Xi, b, cc(Xi*U - nu[0]*b[0] - nu[1]*b[1])

def cone(lam, tau, a, end):
    q = sum(lam[i, j]*a[i]*a[j] for i in (0, 1) for j in (0, 1))
    return cc((1 - x**2)**2/(tau*q)).subs(x, end)

def canonical(kind, X, j1, j2, d=0, p=1, q=0, k=0):
    """end data in the canonical gauge. k is nu_2(1) (S^3, lens)"""
    if kind == 'ring': return (d, 0, X, j1, j2), (1, 0), (0, 0, 0, 0, 0), (1, 0)
    return (0, k, X, j1, j2), (1, 0), (0, 0, 0, 0, 0), (q, p)
def Bcan(kind, X, j1, j2, d=0, p=1, q=0, k=0):
    return j1**2 - 3*d*X*j1 + 3*d**2*X**2 - d**3*j2 if kind == 'ring' else j1*(q*j1 + p*j2) + p*X**3

def posdef(A):
    A = [[A[i, j] for j in range(A.shape[0])] for i in range(A.shape[0])]; n = len(A)
    for i in range(n):
        if A[i][i] <= 0: return False
        for k in range(i+1, n):
            f = A[k][i]/A[i][i]; A[k] = [u - f*v for u, v in zip(A[k], A[i])]
    return True

def frac(e): e = R(e); return Q(int(e.p), int(e.q))

def part_B():
    print("Part B: exact rational solutions")
    rnd = random.Random(4324); rr = lambda: R(rnd.randint(-4, 4), rnd.randint(1, 3))
    rods = [('S^3', (1, 0), (0, 1)), ('L(2,1)', (1, 0), (1, 2)), ('L(5,2)', (1, 0), (2, 5)), ('L(7,-3)', (1, 0), (-3, 7)),
            ('ring', (1, 0), (1, 0)), ('S^3, other basis', (2, 1), (1, 1)), ('ring, other basis', (3, 2), (3, 2))]
    store = []
    for name, ap, am in rods:
        for rep in range(2):
            while True:
                pp = [rr() for _ in range(5)]; pm = [rr() for _ in range(5)]
                sig = sp.Matrix([[R(rnd.randint(1, 5), 3), R(rnd.randint(-2, 2), 4)], [0, R(rnd.randint(1, 5), 2)]]); sig[1, 0] = sig[0, 1]
                S = geodesic(pp, ap, pm, am, sig) if sig.det() > 0 else None
                if S is not None: break
            B, Sp, S0, Sm = S; ok = True
            for t in (1, R(3, 2)):
                M = t*Sp + S0 + Sm/t; A = -M*eta
                ok &= (M*eta*M - etai).is_zero_matrix and (M - M.T).is_zero_matrix and posdef(M)
                for i, j in itertools.combinations(range(7), 2):
                    ei = sp.eye(7); ok &= (A*cross(ei[:, i], ei[:, j]) - cross(A[:, i], A[:, j])).is_zero_matrix
            F = fields(S); lam, tau, nu, m, z = F
            ok &= cc(lam.det() - tau) == 0 and all(posdef(lam.subs(x, R(k, 4))) for k in (-3, 0, 3))
            av = sp.Matrix(ap); bv = sp.Matrix(am)
            ok &= (lam.subs(x, 1)*av).is_zero_matrix and (lam.subs(x, -1)*bv).is_zero_matrix and lam.subs(x, 1).trace() > 0 and lam.subs(x, -1).trace() > 0
            # prescribed ideal points are reached: actual end potentials span the same planes
            endp = [nu[0], nu[1], m, z[0], z[1]]
            for end, a, pt in ((1, ap, pp), (-1, am, pm)):
                Wa = W([t.subs(x, end) for t in endp], a); ok &= sp.Matrix.hstack(Wa, W(pt, a)).rank() == 2
            check(3, f"{name}: explicit solution is positive, lies in the orbit and has the prescribed poles (B={B})", ok)
            Lp, Lm = cone(lam, tau, ap, 1), cone(lam, tau, am, -1)
            Bend = (W([t.subs(x, 1) for t in endp], ap).T*eta*W([t.subs(x, -1) for t in endp], am)).det()
            check(1, f"{name}, B={B}: L+ = 16 det sigma, L- = 16/(B^2 det sigma), L+ L- = 256/B^2", Lp == 16*sig.det() and Lp*Lm == 256/B**2 and Bend == B)
            store.append((name, ap, am, pp, pm, B, F))
    # F = 0
    ok = True
    for args in [('S', 0, 0, 3), ('S', -1, 1, 1), ('ring', 0, 0, 5, 0), ('ring', 1, 1, 1, 1)]:
        pp, ap, pm, am = canonical(*args)
        ok &= Bcan(*args) == 0 and geodesic(pp, ap, pm, am, sp.eye(2)) is None
    check(3, "F = 0 examples (vacuum S^3 with J1=0, charged S^3, rings): planes are not opposite", ok)
    # perturbation control: the construction needs matching sigma in S-
    S = geodesic(*canonical('S', 1, 2, 3), sp.eye(2)); M = S[1] + S[2] + 2*S[3]
    check(3, "negative control: a wrong S- leaves the orbit", not (M*eta*M - etai).is_zero_matrix)

    print("  balanced examples")
    ex = [('S', dict(X=0, j1=4, j2=4)), ('S', dict(X=2, j1=2, j2=4, k=R(1, 2))), ('S', dict(X=-2, j1=2, j2=-4, k=-1)), ('S', dict(X=1, j1=3, j2=5, k=1)),
          ('L', dict(X=1, j1=1, j2=6, p=2, q=1, k=R(1, 3)) ), ('L', dict(X=1, j1=1, j2=R(9, 5), p=5, q=2)), ('L', dict(X=1, j1=1, j2=R(13, 2), p=2, q=1, k=-1)), ('L', dict(X=-1, j1=2, j2=R(3, 14), p=7, q=-3)),
          ('ring', dict(X=0, j1=4, j2=7, d=0)), ('ring', dict(X=1, j1=2, j2=-15, d=1)), ('ring', dict(X=1, j1=2, j2=17, d=1)), ('ring', dict(X=R(1, 2), j1=1, j2=0, d=2))]
    n_bal = 0
    for kind, a in ex:
        B = Bcan(kind, **a); pp, ap, pm, am = canonical(kind, **a); balanced = abs(B) == 16
        for l in (1, R(9, 4)):                       # l = lambda_22(1), sigma = diag(t, l t), det sigma = 1/16
            t = 1/(4*sp.sqrt(l)); S = geodesic(pp, ap, pm, am, sp.diag(t, l*t)); lam, tau, nu, m, z = F = fields(S)
            Lp, Lm = cone(lam, tau, ap, 1), cone(lam, tau, am, -1)
            if balanced:
                n_bal += 1
                dX = (m.subs(x, 1) - m.subs(x, -1)); dj = [f.subs(x, 1) - f.subs(x, -1) for f in z]
                ok = Lp == 1 and Lm == 1 and dX == a['X'] and dj == [a['j1'], a['j2']]
                dot = lambda v, e_: sum(v[i]*nu[i].subs(x, e_) for i in (0, 1))
                if kind == 'ring': ok &= nu[0].subs(x, -1) == 0 and nu[1].subs(x, 1) == 0 and nu[0].subs(x, 1) == a['d']
                else: ok &= dot(ap, 1) == 0 and dot(am, -1) == 0
                check(2, f"{kind} {a}, lambda_22(1)={l}: |B|=16 and both limits are exactly 1 with the stated charges", ok)
                ok6 = lam[1, 1].subs(x, 1) == l and (kind == 'ring' or nu[1].subs(x, 1) == a.get('k', 0))
                check(6, f"{kind} {a}, lambda_22(1)={l}: moduli are read back from the geometry", ok6)
                store.append((kind, ap, am, pp, pm, S[0], F))
            else:
                # translation e^{2 s0}=k: L+ -> k^2 L+, L- -> L-/k^2. Both 1 iff product 1
                check(2, f"negative control {kind} {a}, lambda_22(1)={l}, B={B}: product of limits is {Lp*Lm}, no translation helps", Lp == 1 and Lp*Lm == R(256)/B**2 != 1)
    check(2, "balanced examples cover all topologies and both signs of B", n_bal >= 12)
    # translation law, exactly
    pp, ap, pm, am = canonical('L', X=1, j1=1, j2=6, p=2, q=1); ok = True
    Bv = Bcan('L', X=1, j1=1, j2=6, p=2, q=1)
    for k in (R(1, 3), 5):
        F1 = fields(geodesic(pp, ap, pm, am, k*sp.Matrix([[1, 0], [0, 2]]))); F0 = fields(geodesic(pp, ap, pm, am, sp.Matrix([[1, 0], [0, 2]])))
        mob = ((k-1) + (k+1)*x)/((k+1) + (k-1)*x)    # (1+x')/(1-x') = k (1+x)/(1-x)
        ok &= all(cc(u - v.subs(x, mob)) == 0 for u, v in zip(list(F1[0]) + list(F1[2]) + [F1[3]], list(F0[0]) + list(F0[2]) + [F0[3]]))
        ok &= cone(F1[0], F1[1], ap, 1) == k**2*cone(F0[0], F0[1], ap, 1) and cone(F1[0], F1[1], am, -1)*k**2 == cone(F0[0], F0[1], am, -1)
    check(2, "scaling sigma by k is the translation of artanh(x) by log(k)/2, limits scale by k^2 and k^-2, charges fixed", ok)
    # scaling weights of F (area law with units)
    k, X, j1, j2, d, p, q = sp.symbols('k X j1 j2 d p q')
    ok = all(sp.expand(Bcan(kd, k**2*X, k**3*j1, k**3*j2, k*d, p, q) - k**6*Bcan(kd, X, j1, j2, d, p, q)) == 0 for kd in ('ring', 'S'))
    check(2, "F has weight 6 under length scaling, so A_H = 8 pi^2 L^3 = 8 pi sqrt|F|", ok)
    return store

def part_B_ring_gauge(store):
    # gauge invariant master formula evaluated on the actual end values of every stored solution
    ok = True
    for name, ap, am, pp, pm, B, (lam, tau, nu, m, z) in store:
        e = lambda f, s: f.subs(x, s)
        mid = [(e(f, 1) + e(f, -1))/2 for f in nu]; dl = [(e(f, 1) - e(f, -1))/2 for f in nu]; c = [-t for t in mid]
        w = lambda s: c[0]*e(nu[1], s) - c[1]*e(nu[0], s)
        X = e(m, 1) - e(m, -1) - w(1) + w(-1)
        jh = [e(z[i], 1) - e(z[i], -1) + 3*c[i]*(e(m, 1) - e(m, -1)) - (e(nu[i], 1) + 2*c[i])*w(1) + (e(nu[i], -1) + 2*c[i])*w(-1) for i in (0, 1)]
        det = ap[0]*am[1] - ap[1]*am[0]; al = ap[0]*dl[0] + ap[1]*dl[1]; be = am[0]*dl[0] + am[1]*dl[1]
        val = det*X**3 + 3*al*be*X**2 + (ap[0]*jh[0] + ap[1]*jh[1])*(am[0]*jh[0] + am[1]*jh[1]) - (3*det*X + 8*al*be)*(dl[0]*jh[1] - dl[1]*jh[0])
        ok &= val == B
        if name == 'S^3': ok &= (val + 1 != B)
    check(5, f"master formula with shift invariant charges equals B on all {len(store)} exact solutions", ok)

def part_lens_family():
    """black lens family, arXiv:1712.01764, (D.3) to (D.7), for symbolic n, alpha, beta. x = -cos(theta), rods (n/2, 1) and (n/2, -1)"""
    print("Published area laws: black lens family L(n,1) with symbolic n, alpha, beta, and the ring at Q = 0")
    al, be, n = sp.symbols('alpha beta n', positive=True); c = -x; h = R(1, 2); jj = 2*al**3 - be**2      # jj = j^2
    k = 4*jj/(n**2*al**2); s2 = 1 - x**2
    lam = sp.Matrix([[k, k*n*c/2], [k*n*c/2, k*n**2*c**2/4 + 2*al*s2]]); tau = cc(lam.det())
    nu = (-2*be/(n*al), -be*c/al); m = -4*al*c/n; z = (16*be*c/n**2, -4*be*s2/n)                         # psi = -sqrt3 nu, chi = sqrt3 mu
    ap, am = (n/2, sp.Integer(1)), (n/2, sp.Integer(-1)); e = lambda f, s: sp.sympify(f).subs(x, s)
    pp, pm = [[e(f, s) for f in (*nu, m, *z)] for s in (1, -1)]
    ok = all(cc(sum(a[i]*q[i] for i in (0, 1))) == 0 for a, q in ((ap, pp), (am, pm)))
    ok &= all((lam.subs(x, s)*sp.Matrix(a)).applyfunc(cc).is_zero_matrix for a, s in ((ap, 1), (am, -1)))
    check(1, "rods (n/2,1), (n/2,-1), and the printed potentials are in the canonical gauge", ok)
    X, j1, j2 = cc(pp[2] - pm[2]), cc(pp[3] - pm[3]), cc(pp[4] - pm[4])                                  # Q = (sqrt3 pi/4) X, J = (pi/4) j
    ok = cc(X - 8*al/n) == 0 and cc(j1 + 32*be/n**2) == 0 and j2 == 0
    check(1, "potentials give Q = 2 sqrt3 pi alpha/n, J_1 = -8 pi beta/n^2, J_2 = 0", ok)
    B = cc((W(pp, ap).T*eta*W(pm, am)).det()); det = ap[0]*am[1] - ap[1]*am[0]; jp = n*j1/2
    ok = cc(B + 256*jj/n**2) == 0 and cc(B - jp**2 - det*X**3) == 0
    check(1, "B = (a+.j)(a-.j) + det(a+,a-) X^3 = -256 (2 alpha^3 - beta^2)/n^2, so F = -16 pi^2 (2 alpha^3 - beta^2)/n^2", ok)
    Lp, Lm = cone(lam, tau, ap, 1), cone(lam, tau, am, -1)
    check(1, "limits of the metric (D.3): L+ = L- and L+ L- = 256/B^2 for every n", cc(Lp - Lm) == 0 and cc(Lp*Lm*B**2 - 256) == 0)
    # det gamma = 2 alpha det lam = c0 sin^2(theta) with constant c0, so A^2 = (4 pi^2 * 2)^2 c0. In units of pi^4: A^2 = 64 c0 and 64 pi^2 |F| = 4 |B|
    A2 = 64*cc(2*al*tau/s2)
    ok = cc(A2 - 1024*jj/n**2) == 0 and cc(A2 + 4*B) == 0
    check(2, "area of the metric (D.3): A = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n = 8 pi sqrt|F|", ok)
    # printed formula 8 pi sqrt(4 n Q^3/(3 sqrt3 pi) - n^2 J^2), in the units of B: n X^3 - n^2 jJ^2 with J = (pi/4) jJ
    pr = lambda jJ: cc(4*(n*X**3 - n**2*jJ**2) - A2)
    check(2, "printed formula (D.7) with the printed J_1 = -4 pi beta/n^2 gives the same area, and |a+.J| = |a-.J| = n |printed J_1|", pr(-16*be/n**2) == 0 and cc(jp - n*(-16*be/n**2)) == 0)
    check(2, "negative control: (D.7) with the value -8 pi beta/n^2 of the potentials misses the area", pr(j1) != 0)
    # Theorem 2.2 there: at Q = 0 the area is 8 pi sqrt(J_2^2 - pi J_1 D^3/(12 sqrt3)), J_1 the S^1 spin and J_2 the S^2 spin
    Js1, Js2, D_ = sp.symbols('Js1 Js2 D_'); f0 = sp.pi**2/16*Bcan('ring', 0, 4*Js2/sp.pi, 4*Js1/sp.pi, d=D_/sp.sqrt(3))
    check(1, "ring at Q = 0: F = J_S2^2 - pi J_S1 D^3/(12 sqrt3), as in arXiv:1712.01764, (2.11), (2.12), with the labels swapped", sp.simplify(f0 - Js2**2 + sp.pi*Js1*D_**3/(12*sp.sqrt(3))) == 0)
    # the family is an instance of the general solution: read sigma from the leading coefficient at x = 1
    Ni = N(*nu, m, *z); Dg = sp.diag(lam, sp.Matrix([[1/tau]]), lam.inv(), sp.Matrix([[tau]]), sp.Matrix([[h]]))
    M = (Ni*Dg*Ni.T*(1 - x**2)).applyfunc(cc); Sp = (M.subs(x, 1)/4).applyfunc(cc)
    w = W(pp, ap); g = (w.T*w).inv(); sig = (g*w.T*Sp*w*g).applyfunc(cc)
    _, S1, S0, S2 = geodesic(pp, ap, pm, am, sig)
    ok = (sig - sp.diag(al*n**2/(32*jj), 1/(8*al))).applyfunc(cc).is_zero_matrix      # positive because alpha > 0 and j^2 > 0
    ok &= (S1*(1 + x)**2 + S0*(1 - x**2) + S2*(1 - x)**2 - M).applyfunc(cc).is_zero_matrix
    check(3, "the family, with all its potentials, is the general solution for its end data and sigma = diag(alpha n^2/(32 j^2), 1/(8 alpha)) > 0", ok)

# ---------------------------------------------------------------- Part C: 5D field equations, exact jets
KX = sp.QQ.frac_field(x)
def num_x(p, q=1): return p/KX.from_sympy(R(q)) if isinstance(p, type(KX.one)) else KX.from_sympy(R(int(Q(p).numerator), int(Q(p).denominator))/q)
num = Q                      # number type of the jets: Fraction (one point) or Q(x) (identity in x)

class J:
    """Taylor polynomial in (dr, dx) up to total degree 2 with coefficients in the field of num"""
    __slots__ = ('c',)
    def __init__(s, c): s.c = c
    @staticmethod
    def k(v): return J([num(v)] + [num(0)]*5)
    def __add__(s, o): o = o if isinstance(o, J) else J.k(o); return J([a + b for a, b in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return J([-a for a in s.c])
    def __sub__(s, o): return s + (-(o if isinstance(o, J) else J.k(o)))
    def __mul__(s, o):
        if not isinstance(o, J): return J([a*o for a in s.c])
        a, b = s.c, o.c
        return J([a[0]*b[0], a[0]*b[1] + a[1]*b[0], a[0]*b[2] + a[2]*b[0], a[0]*b[3] + a[1]*b[1] + a[3]*b[0],
                  a[0]*b[4] + a[1]*b[2] + a[2]*b[1] + a[4]*b[0], a[0]*b[5] + a[2]*b[2] + a[5]*b[0]])
    __rmul__ = __mul__
    def inv(s):
        i = J.k(1/s.c[0])
        for _ in range(2): i = i*(J.k(2) - s*i)
        return i
    def d(s, m):
        a = s.c; z = num(0)
        if m == 1: return J([a[1], 2*a[3], a[4], z, z, z])
        if m == 2: return J([a[2], a[4], 2*a[5], z, z, z])
        return J.k(0)

def psign(p):
    s = 1
    for i in range(len(p)):
        for j in range(i):
            if p[j] > p[i]: s = -s
    return s

def field_equations(Xi, tau, lam, nu, b, a, r0):
    """Coordinates (v,r,x,phi1,phi2), metric (3.8), F = sqrt3 f with f = d(a r dv + nu_i (dphi^i + b^i r dv)).
    Scalars are given as (value, first, second x-derivative), at one rational point or as elements of the field Q(x).
    Returns (Einstein ok, Maxwell-Chern-Simons ok, Ricci tensor nonzero, densities of Q/sqrt3, J_1, J_2)."""
    X = lambda t: J([num(t[0]), num(0), num(t[1]), num(0), num(0), num(t[2])/2]); r = J([num(r0), num(1), num(0), num(0), num(0), num(0)]); I = range(5)
    Xi = X(Xi); tau = X(tau); l = [[X(lam[i][j]) for j in (0, 1)] for i in (0, 1)]; n = [X(t) for t in nu]
    g = [[J.k(0) for _ in I] for _ in I]; lb = [l[i][0]*b[0] + l[i][1]*b[1] for i in (0, 1)]
    g[0][0] = (lb[0]*b[0] + lb[1]*b[1] - Xi)*r*r; g[0][1] = g[1][0] = Xi; g[2][2] = tau.inv()
    for i in (0, 1):
        g[0][3+i] = g[3+i][0] = lb[i]*r
        for j in (0, 1): g[3+i][3+j] = l[i][j]
    A = [row[:] + [J.k(int(i == j)) for j in I] for i, row in enumerate(g)]
    for i in I:
        p = next(k for k in range(i, 5) if A[k][i].c[0] != 0); A[i], A[p] = A[p], A[i]
        iv = A[i][i].inv(); A[i] = [t*iv for t in A[i]]
        for k in I:
            if k != i: f_ = A[k][i]; A[k] = [u - f_*t for u, t in zip(A[k], A[i])]
    gi = [row[5:] for row in A]
    dg = [[[g[i][j].d(m) for m in I] for j in I] for i in I]
    low = [[[(dg[i][j][k] + dg[i][k][j] - dg[j][k][i])*num(1, 2) for k in I] for j in I] for i in I]
    Ga = [[[sum((gi[i][l_]*low[l_][j][k] for l_ in I), J.k(0)) for k in I] for j in I] for i in I]
    pot = [(J.k(a) + n[0]*b[0] + n[1]*b[1])*r, J.k(0), J.k(0), n[0], n[1]]
    f = [[pot[j].d(i) - pot[i].d(j) for j in I] for i in I]
    fu = [[sum((gi[i][k]*gi[j][l_]*f[k][l_] for k in I for l_ in I), J.k(0)) for j in I] for i in I]
    f2 = sum((f[i][j]*fu[i][j] for i in I for j in I), J.k(0)).c[0]
    ein = True; size = False
    for i in I:
        for j in I:
            ric = sum((Ga[k][i][j].d(k) - Ga[k][i][k].d(j) for k in I), J.k(0)) + sum((Ga[k][k][l_]*Ga[l_][i][j] - Ga[k][j][l_]*Ga[l_][i][k] for k in I for l_ in I), J.k(0))
            ff = sum((f[i][k]*gi[k][l_]*f[j][l_] for k in I for l_ in I), J.k(0)).c[0]
            ein &= ric.c[0] == num(3, 2)*ff - num(1, 4)*f2*g[i][j].c[0]; size |= ric.c[0] != 0
    det = J.k(0)
    for p in itertools.permutations(I):
        t = J.k(psign(p))
        for i in I: t = t*g[i][p[i]]
        det = det + t
    ein &= all(u == 0 for u in (det + Xi*Xi).c)          # sqrt(-g) = Xi
    mx = True
    for q in I:
        dv = sum(((Xi*fu[k][q]).d(k) for k in I), J.k(0)).c[0]; cs = num(0)
        for p in itertools.permutations([k for k in I if k != q]): cs += psign((q,) + p)*f[p[0]][p[1]].c[0]*f[p[2]][p[3]].c[0]
        mx &= dv == num(1, 4)*cs                            # d*f + f^f = 0 for the orientation (v,r,x,phi1,phi2)
    # densities on a horizon section, orientation (x,phi1,phi2), integrands of
    # Q = (1/16 pi) int *F + A^F/sqrt3  and  J_i = (1/16 pi) int *d eta_i + A(eta_i)(*F + 2 A^F/(3 sqrt3))
    flux = (Xi*fu[0][1]).c[0]; w = (n[0]*n[1].d(2) - n[1]*n[0].d(2)).c[0]; dens = [flux - w]
    for i in (0, 1):
        de = [[g[k][3+i].d(j) - g[j][3+i].d(k) for k in I] for j in I]
        kom = sum((gi[0][k]*gi[1][l_]*de[k][l_] for k in I for l_ in I), J.k(0))
        dens.append((Xi*kom).c[0] + n[i].c[0]*(3*flux - 2*w))
    return ein, mx, size, dens

def identity_in_x(F, db=0):
    """all 5D equations for one solution as identities in x, at r = 2/3. The isometry (v,r) -> (v/k, k r) gives all other r. db changes b^1"""
    global num
    lam, tau, nu, m, z = F; Xi, b, a = nh_data(*F); num = num_x; el = KX.from_sympy
    tr = lambda f: tuple(el(cc(sp.diff(f, x, k))) for k in (0, 1, 2))
    try:
        ein, mx, _, dens = field_equations(tr(Xi), tr(tau), [[tr(lam[i, j]) for j in (0, 1)] for i in (0, 1)], [tr(f) for f in nu], [el(b[0] + db), el(b[1])], el(a), Q(2, 3))
    finally: num = Q
    return ein, mx, dens == [el(cc(sp.diff(t, x))) for t in (m, z[0], z[1])]

STORE = []
def job(i): return identity_in_x(STORE[abs(i) - 1][6], R(1, 7) if i < 0 else 0)
def part_C_identities(store):
    print("Part C, continued: the same equations over the field Q(x)")
    STORE[:] = store; jobs = list(range(1, len(store) + 1)) + [-3, -9]                 # negative index: b^1 changed by 1/7
    if WORKERS > 1:
        with multiprocessing.get_context('fork').Pool(WORKERS) as pool: res = pool.map(job, jobs, chunksize=1)
    else: res = [job(i) for i in jobs]
    for i, r_ in zip(jobs, res):
        name, B = STORE[abs(i) - 1][0], STORE[abs(i) - 1][5]
        if i > 0: check(4, f"solution {i} ({name}, B={B}): all 5D equations and the charge densities are identities in x", all(r_))
        else: check(4, f"negative control, solution {-i} ({name}) with b^1 changed: both 5D equations fail as identities", not r_[0] and not r_[1])

def part_C(store):
    print("Part C: 5D field equations R_ab = F_ac F_b^c/2 - g_ab F^2/12, d*F + F^F/sqrt3 = 0")
    v = sp.symbols('n1 n2 m z1 z2'); bad = 0; tried = 0
    for idx, (name, ap, am, pp, pm, B, F) in enumerate(store):
        lam, tau, nu, m, z = F; Xi, b, a = nh_data(*F)
        const = all(not t.has(x) for t in (b[0], b[1], a))
        endp = [nu[0], nu[1], m, z[0], z[1]]; e1 = [t.subs(x, 1) for t in endp]; e2 = [t.subs(x, -1) for t in endp]
        Bs = Bpair(v, ap, e2, am); g = [sp.diff(Bs, t).subs(dict(zip(v, e1)))/B for t in v[2:]]
        closed = b[0] == 2*g[1] and b[1] == 2*g[2] and a == R(2, 3)*g[0]
        ok = const and closed
        vac = all(sp.diff(t, x) == 0 for t in (nu[0], nu[1], m))     # vacuum solutions are Ricci flat
        for x0 in (R(1, 3), R(-3, 5)):
            tr = lambda f: tuple(frac(sp.diff(f, x, k).subs(x, x0)) for k in (0, 1, 2))
            arg = dict(Xi=tr(Xi), tau=tr(tau), lam=[[tr(lam[i, j]) for j in (0, 1)] for i in (0, 1)], nu=[tr(f) for f in nu], r0=Q(2, 3))
            ein, mx, size, dens = field_equations(b=[frac(t) for t in b], a=frac(a), **arg); ok &= ein and mx and size == (not vac)
            ok &= dens == [frac(sp.diff(t, x).subs(x, x0)) for t in (m, z[0], z[1])]
        check(4, f"solution {idx+1} ({name}, B={B}): b, a constant with the closed form, all 5D equations and the charge densities hold exactly at two points", ok)
        if idx % 5 == 0 and not vac:                # f = 0 has no Maxwell equation to violate
            tried += 1
            e, mx, *_ = field_equations(b=[frac(b[0]) + Q(1, 7), frac(b[1])], a=frac(a), **arg)
            bad += (not e) and (not mx)
    check(4, "negative control: a changed b^1 violates both equations", bad == tried >= 4)

def published_family():
    """Published three parameter S^3 family (arXiv:2606.26263, eqs. (4.21), (4.22)): rebuild it from its charges and two moduli."""
    mp.mp.dps = 50; worst = mp.mpf(0); area = mp.mpf(0); wrong = mp.inf
    for c1, c2, q1 in ((2, 1, R(1, 2)), (R(3, 2), R(5, 3), 1), (R(1, 2), 3, R(4, 5))):      # q = sqrt3 q1
        c1, c2, q1 = [mp.mpf(int(R(t).p))/int(R(t).q) for t in (c1, c2, q1)]; s = mp.sqrt(c1*c2 - q1**2)
        X, j1, j2 = c1*c2, c1**2*s, -c2**2*s                      # from Q = sqrt3 pi c1 c2/4, J1, J2
        Lc = c1*c2*q1/4                                            # L^3 = A_H/(8 pi^2), A_H = 4 S
        L = mp.cbrt(Lc); area = max(area, abs(abs(j1*j2 + X**3)/16 - Lc**2))
        gam = lambda y: (c1*y + c2*(1 - y))**2
        l22 = lambda y: c2**2*(c2**2*(1 - y) + q1**2*y)*y/gam(y); l11 = lambda y: c1**2*(c1**2*y + q1**2*(1 - y))*(1 - y)/gam(y)
        l12 = lambda y: c1*c2*(c1*c2 - q1**2)*y*(1 - y)/gam(y)
        errs = []
        for sg in (1, -1):
            k = sg*s*c2/c1
            pp = [0, k/L, X/L**2, j1/L**3, j2/L**3]
            P = sp.symbols('n1 n2 m z1 z2'); Wf = sp.lambdify(P, W(P, (1, 0)), 'mpmath')
            Wp = Wf(*pp); Wt = mp.matrix(W((0,)*5, (0, 1)).tolist()); E = mp.matrix(eta.tolist()); Ei = mp.matrix([[mp.mpf(int(R(t).p))/int(R(t).q) for t in row] for row in etai.tolist()])
            G = Wp.T*E*Wt; Wm = Wt*mp.inverse(G); l = l22(mp.mpf(1))/L**2; t = 1/(4*mp.sqrt(l)); sig = [t, l*t]
            def cr(u, w):
                r = mp.matrix(7, 1)
                for (i, j, kk), sgn in PHI.items(): r[kk] += sgn*u[i]*w[j]
                return Ei*r
            z = [[cr(Wp[:, i], Wm[:, j]) for j in (0, 1)] for i in (0, 1)]; S0 = mp.zeros(7)
            for i in (0, 1):
                for j in (0, 1): S0 += sig[j]/sig[i]*z[j][i]*z[j][i].T
            Sp = Wp*mp.diag(sig)*Wp.T; Sm = Wm*mp.diag([1/sig[0], 1/sig[1]])*Wm.T; err = mp.mpf(0)
            for y in ('0.1', '0.37', '0.5', '0.83'):
                y = mp.mpf(y); r = y/(1 - y); M = r*Sp + S0 + Sm/r; ta = 1/M[2, 2]; n = (M[3, 2]*ta, M[4, 2]*ta)
                Li = mp.matrix(2, 2)
                for i in (0, 1):
                    for j in (0, 1): Li[i, j] = M[3+i, 3+j] - n[i]*n[j]/ta
                err = max(err, abs(ta*Li[1, 1]*L**2 - l11(y)), abs(ta*Li[0, 0]*L**2 - l22(y)), abs(-ta*Li[0, 1]*L**2 - l12(y)))
            errs.append(err)
        worst = max(worst, min(errs)); wrong = min(wrong, max(errs))
    check(6, f"published S^3 family: area law holds (error {mp.nstr(area, 2)}), and its metric is rebuilt from charges and moduli (error {mp.nstr(worst, 2)})", area < 1e-40 and worst < 1e-35)
    check(6, f"negative control: the wrong sign of the modulus psi^2(1) misses the metric by {mp.nstr(wrong, 2)}", wrong > 1e-3)

def part_param():
    """dimension count: the map (charges, moduli) -> (value of the fields at x=0) has rank 5 in each topology"""
    for kind in ('S', 'ring'):
        base = dict(X=R(1), j1=R(3), j2=R(5)); names = ['X', 'j1', 'j2'] + (['d'] if kind == 'ring' else ['k']) + ['l']
        base.update({'d': R(1)} if kind == 'ring' else {'k': R(1, 2)}); base['l'] = R(1)
        P = 10**12
        def inv(vals):
            v = dict(vals); l = v.pop('l'); B = Bcan(kind, **v); pp, ap, pm, am = canonical(kind, **v)
            # smooth representative of any area: normalise with the scale L^6 = |B|/16 (floating point, 40 digits)
            L = sp.Float(abs(R(B)/16), 40)**R(1, 6); w = {'X': 2, 'j1': 3, 'j2': 3, 'd': 1, 'k': 1}
            u = {a: sp.Float(b, 40)/L**w[a] for a, b in v.items()}; pp, ap, pm, am = canonical(kind, **u); ll = sp.Float(l, 40)/L**2
            t = 1/(4*sp.sqrt(ll)); B_, Sp, S0, Sm = geodesic(pp, ap, pm, am, sp.diag(t, ll*t)); M = Sp + S0 + Sm
            ta = 1/M[2, 2]; n = (M[3, 2]*ta, M[4, 2]*ta); Li = [[M[3+i, 3+j] - n[i]*n[j]/ta for j in (0, 1)] for i in (0, 1)]
            # metric data: L^2 lambda(0), L^3 = A_H/(8 pi^2), and L^2 lambda_11(1/2)
            M = 3*Sp + S0 + Sm/3; tb = 1/M[2, 2]
            return [ta*Li[1][1]*L**2, ta*Li[0][0]*L**2, ta*Li[0][1]*L**2, L**3, tb*(M[4, 4] - (M[4, 2]*tb)**2/tb)*L**2]
        b0 = inv(base); rows = []
        for nme in names:
            v = dict(base); v[nme] = v[nme] + R(1, P); rows.append([(a - b)*P for a, b in zip(inv(v), b0)])
        det = sp.Matrix(rows).det()
        check(6, f"{'ring' if kind == 'ring' else 'S^3'}: five parameters act independently on the metric at x=0 and x=1/2 (Jacobian {sp.N(det, 5)})", abs(det) > R(1, 10**6))

def main():
    part_A(); store = part_B(); part_B_ring_gauge(store); part_lens_family(); part_C(store); part_C_identities(store); published_family(); part_param()
    text = {1: "L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring",
            2: "both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|",
            3: "solutions exist iff F != 0, and all of them are given by the explicit formula",
            4: "the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form",
            5: "one gauge invariant formula for F covers all rod vectors",
            6: "smooth horizons form exactly five parameter families, labelled by charges and moduli"}
    print(); good = True
    for n in range(1, 7):
        ok = bool(RESULT[n]) and all(RESULT[n]); good &= ok
        print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  ({len(RESULT[n])} checks) {text[n]}")
    print(f"time {time.time() - T0:.0f} s"); return 0 if good else 1

if __name__ == '__main__':
    sys.exit(main())
