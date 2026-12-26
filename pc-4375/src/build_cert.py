"""Build exact rational spectra (c=1, m_rho=1) that satisfy every null constraint up to order n_max with an exact gap.
Usage: build_cert.py N_MAX X0 DIGITS_J OUTFILE"""
import sys, json
from fractions import Fraction as F
from math import comb, factorial
from mpmath import mp, mpf, matrix, lu_solve, legenq, polyroots
mp.dps = 400
sys.set_int_max_str_digits(0)

def C(J, q):
    Z = J*(J+1); r = 1
    for i in range(q): r *= Z - i*(i+1)
    return F(r, factorial(q)**2)

def rows(nmax):
    R = []
    for n in range(2, nmax+1):
        for b in range(1, (n-1)//2+1): R.append(('X', n, b))
        for k in range(1, n//2+1): R.append(('Y', n, k))
    return R

def numer(row, J):
    """constraint value times x^(n-1), unit weight"""
    t, n, k = row
    if t == 'X': return C(J, n-k) - C(J, k)          # m_{k,n-k} - m_{n-k,k}
    lhs = F(0)
    for a in range(0, n+1):
        b = n-a
        if k-a < 0 or k-a > b: continue
        m = C(J, b) if a >= 1 else F(1)              # m_{0n} := m_{n0}
        lhs += m*(-1)**b*comb(b, k-a)
    rhs = C(J, n-k) + sum((-1)**(n-i)*comb(n-i, k)*C(J, i) for i in range(0, n-k+1))
    return lhs - (-1)**J*rhs

def vec(R, x, J):
    return [numer(r, J)/x**(r[1]-1) for r in R]

def solve(A, b):
    n = len(A); M = [list(A[i])+[b[i]] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        iv = 1/M[i][i]; M[i] = [v*iv for v in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i]; M[r] = [u-f*v for u, v in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]

def gauss(N):
    """nodes y_i and masses nu_i with sum nu_i y_i^q=(q!)^2, q=1..2N"""
    if N == 0: return [], []
    s = [mpf(factorial(j+1))**2 for j in range(2*N+1)]
    A = matrix(N, N); b = matrix(N, 1)
    for i in range(N):
        for j in range(N): A[i, j] = s[i+j]
        b[i] = -s[i+N]
    a = lu_solve(A, b)
    nodes = [mp.re(r) for r in polyroots([mpf(1)]+[a[j] for j in range(N-1, -1, -1)], maxsteps=500, extraprec=400)]
    B = matrix(N, N); d = matrix(N, 1)
    for q in range(N):
        d[q] = s[q]
        for i in range(N): B[q, i] = nodes[i]**(q+1)
    return nodes, list(lu_solve(B, d))

def rat(v, D): return F(int(mp.nint(v*mpf(10)**D)), 10**D)

PR = (1 << 61) - 1
def modp(f): return f.numerator % PR * pow(f.denominator, -1, PR) % PR

def pick(cols, D, order):
    """greedy choice of D independent columns, modulo a prime (a lower bound of the exact rank)"""
    ech = []; keep = []
    for j in order:
        v = [modp(a) for a in cols[j]]
        for p, e in ech:
            if v[p]: f = v[p]; v = [(a-f*b) % PR for a, b in zip(v, e)]
        p = next((k for k, a in enumerate(v) if a), None)
        if p is None: continue
        iv = pow(v[p], -1, PR); ech.append((p, [a*iv % PR for a in v])); keep.append(j)
        if len(keep) == D: break
    return keep

def fl(v): return mpf(v.numerator)/mpf(v.denominator)

def lsq(A, W, b):
    """minimal weighted correction d with A d = b (A: list of columns)"""
    D = len(b); G = matrix(D, D)
    for col, w in zip(A, W):
        cw = [w*a for a in col]
        for i in range(D):
            for k in range(i, D): G[i, k] += cw[i]*col[k]
    for i in range(D):
        for k in range(i): G[i, k] = G[k, i]
    lam = lu_solve(G, matrix(b))
    return [w*mp.fsum(lam[i]*col[i] for i in range(D)) for col, w in zip(A, W)]

def main():
    nmax, X0, dj, out = int(sys.argv[1]), F(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    R = rows(nmax); D = len(R); N = (nmax-1)//2
    nodes, nu = gauss(N); J0 = 10**dj; st = []
    for y, m in zip(nodes, nu):
        st.append((F(J0*(J0+1))/rat(y, 60), J0, 2*rat(m, 60)))
    if nmax % 2 == 0:                                 # one more atom for the odd top moment q=2N+1
        q = 2*N+1; d = factorial(q)**2 - sum(m*y**q for y, m in zip(nodes, nu)); Y = 10**(dj//3)
        st.append((F(J0*(J0+1), Y), J0, 2*rat(d, 60)/F(Y)**q))
    Jm = 30+3*nmax
    masses = [X0*k for k in range(1, nmax+1)]
    sc = [X0**(r[1]-1) for r in R]
    cols = [(x, J) for x in masses for J in range(1, Jm+1)]
    unit = {J: vec(R, F(1), J) for J in range(1, Jm+1)}
    V = [[a*s/x**(r[1]-1) for a, s, r in zip(unit[J], sc, R)] for x, J in cols]
    Vf = [[fl(a) for a in v] for v in V]
    w0 = [mpf(2*J+1)*mp.re(legenq(J, 0, 3, type=3)) for x, J in cols]
    # basis columns first: they also give the row selection when the rows are dependent
    order = sorted(range(len(cols)), key=lambda j: -w0[j])
    basis = pick(V, D, order); assert len(basis) == D, len(basis)
    W = [w*w for w in w0]
    r0 = [-mp.fsum(w*v[i] for w, v in zip(w0, Vf)) for i in range(D)]
    z = [a+b for a, b in zip(w0, lsq(Vf, W, r0))]; assert min(z) > 0
    viol = vec(R, F(1), 1)
    for (x, J, w) in st: viol = [a+w*b for a, b in zip(viol, vec(R, x, J))]
    viol = [a*s for a, s in zip(viol, sc)]
    dl = lsq(Vf, W, [-fl(v) for v in viol])
    t = 2*max(abs(d)/zz for d, zz in zip(dl, z)) + mpf(10)**-60; w = [d+t*zz for d, zz in zip(dl, z)]
    # short rationals off the basis, exact solve on the basis
    K = int(-mp.log10(min(w)))+25; bs = set(basis); q = {}
    for j in range(len(cols)):
        if j not in bs: q[j] = rat(w[j], K)
    rhs = [-v for v in viol]
    for j, qq in q.items(): rhs = [a-qq*b for a, b in zip(rhs, V[j])]
    sol = solve([[V[j][i] for j in basis] for i in range(D)], rhs)
    for j, qq in zip(basis, sol): q[j] = qq
    allst = st+[(cols[j][0], cols[j][1], q[j]) for j in sorted(q)]
    tot = vec(R, F(1), 1)
    for (x, J, ww) in allst: tot = [a+ww*b for a, b in zip(tot, vec(R, x, J))]
    G = sum(ww for _, _, ww in allst)
    ok = all(a == 0 for a in tot) and min(ww for _, _, ww in allst) > 0 and min(x for x, _, _ in allst) >= X0
    print(nmax, str(X0), 'rank', D, 'exact', ok, 'b2 =', mp.nstr(mp.sqrt(2/(1+fl(G))), 16), 'limit', mp.nstr(mp.sqrt(2/(1+2*mp.fsum(nu))), 16), flush=True)
    if ok: json.dump({'n_max': nmax, 'gap_mass_squared': str(X0), 'rho_weight': '1', 'states_mass2_spin_weight': [[str(x), str(J), str(ww)] for x, J, ww in allst]}, open(out, 'w'))
main()
