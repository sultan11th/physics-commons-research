"""Checker for: projective versus d-outcome simulation of Weyl-Heisenberg covariant measurements.
Run: python3 -I verify.py   (needs numpy for claims 3 and 6 only, d4_certificate.json in the same folder)
Claims 1, 2, 4, 5 use exact integers and fractions. Claims 3 and 6 are floating-point tests of statements proved in proof.md."""
import json, os, sys, itertools
from fractions import Fraction as Fr
from math import isqrt
HERE = os.path.dirname(os.path.abspath(__file__)); ok_all = True; LINES = {}
def report(n, ok, msg):
    global ok_all; ok_all &= bool(ok); LINES[n] = f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {msg}"

# ---------- exact Gaussian arithmetic, matrices of pairs (re, im) ----------
def mul(A, B):
    return [[(sum(A[i][k][0]*B[k][j][0]-A[i][k][1]*B[k][j][1] for k in range(len(B))),
              sum(A[i][k][0]*B[k][j][1]+A[i][k][1]*B[k][j][0] for k in range(len(B)))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[(A[i][j][0], -A[i][j][1]) for i in range(len(A))] for j in range(len(A[0]))]
def add(A, B): return [[(x[0]+y[0], x[1]+y[1]) for x, y in zip(r, s)] for r, s in zip(A, B)]
def scal(c, A): return [[(c*x[0], c*x[1]) for x in r] for r in A]
def eye(n): return [[(int(i == j), 0) for j in range(n)] for i in range(n)]
def eq(A, B): return all(x[0] == y[0] and x[1] == y[1] for r, s in zip(A, B) for x, y in zip(r, s))
def zero(n): return scal(0, eye(n))
def trace(A): return (sum(A[i][i][0] for i in range(len(A))), sum(A[i][i][1] for i in range(len(A))))
def frob(A, B): return sum(x[0]*y[0]+x[1]*y[1] for r, s in zip(A, B) for x, y in zip(r, s))
IP = [(1, 0), (0, 1), (-1, 0), (0, -1)]
X4 = [[(int(i == (j+1) % 4), 0) for j in range(4)] for i in range(4)]
Z4 = [[IP[j] if i == j else (0, 0) for j in range(4)] for i in range(4)]
def power(A, n):
    R = eye(4)
    for _ in range(n): R = mul(R, A)
    return R
U = [mul(power(X4, a), power(Z4, b)) for a in range(4) for b in range(4)]     # label g = 4a+b
SIG = [eye(2), [[(0,0),(1,0)],[(1,0),(0,0)]], [[(0,0),(0,-1)],[(0,1),(0,0)]], [[(1,0),(0,0)],[(0,0),(-1,0)]]]
def seedB(p, q): return [[p,(0,0)],[(0,0),p],[q,(0,0)],[(0,0),q]]             # columns span (p,q) tensor C^2
def shift(g, h): return ((g//4+h//4) % 4)*4+(g+h) % 4

# ---------- claim 1: t_4 = 1 for the d = 4 seed ----------
B = seedB((1,0), (1,1)); n2 = 3                                              # B^dag B = 3 I
BB = [mul(u, B) for u in U]; Q = [mul(b, dag(b)) for b in BB]               # Q_g = 3 P_{V_g}
S0 = [0, 1, 8, 9]                                                           # (0,0),(0,1),(2,0),(2,1)
def claim1(S):
    c = eq(mul(dag(B), B), scal(n2, eye(2))) and all(eq(mul(q, q), scal(n2, q)) for q in Q)
    tot = zero(4)
    for g in S: tot = add(tot, Q[g])
    c &= eq(tot, scal(2*n2, eye(4)))                                        # sum of P_{V_g}/2 over S is I
    acc = [zero(4) for _ in range(16)]                                      # uniform mixture of 16 translates
    for h in range(16):
        for g in S: acc[shift(g, h)] = add(acc[shift(g, h)], mul(mul(U[h], Q[g]), dag(U[h])))
    # mixture effect = acc/(16*2*3), target effect = P_{V_g}/8 = Q_g/24
    return c and all(eq(acc[g], scal(4, Q[g])) for g in range(16)) and trace(Q[0]) == (6, 0)
bad = claim1([0, 1, 8, 10])
report(1, claim1(S0) and not bad, "d=4 seed P_V/8 has trace 1/4 and equals a mixture of 16 four-outcome measurements, so t_4 = 1 (control: another label set fails)")

# ---------- claim 2: t_proj <= 249/250 for the d = 4 seed ----------
ETA = Fr(1, 125); K2 = Fr(29, 4)
def sqrt_up(x, s=10**12):
    x = Fr(x); r = Fr(isqrt((x*s*s).__ceil__())+1, s); assert r*r >= x; return r
def unpack(P): return [[(Fr(z[0], P["den"]), Fr(z[1], P["den"])) for z in r] for r in P["num"]]
def herm(Y): return eq(Y, dag(Y))
def comp(Y, g): return mul(mul(dag(BB[g]), Y), BB[g])                       # = 3 * compression of Y to V_g
def psd3(A):
    m = lambda i, j: A[i][i]*A[j][j]-A[i][j]*A[j][i]
    det = sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]-A[1][(i+2)%3]*A[2][(i+1)%3]) for i in range(3))
    return all(A[i][i] >= 0 for i in range(3)) and m(0,1) >= 0 and m(0,2) >= 0 and m(1,2) >= 0 and det >= 0
def check_entry(e):
    S = e["S"]
    if e["type"] == "inconsistent":
        Y = unpack(e["Y"])
        return herm(Y) and trace(Y) == (1, 0) and all(eq(comp(Y, g), zero(2)) for g in S) and frob(Y, Y) <= K2
    Ys = [unpack(p) for p in e["Y"]]
    for k, Y in enumerate(Ys):
        g0, s0 = S[k//4], k % 4
        if not (herm(Y) and trace(Y) == (int(s0 == 0), 0) and frob(Y, Y) <= K2): return False
        if not all(eq(comp(Y, g), scal(3, SIG[s0]) if g == g0 else zero(2)) for g in S): return False
    for i in range(4):                                                      # Gram matrix of Y_x, Y_y, Y_z at most 29/4
        T = Ys[4*i+1:4*i+4]
        if not psd3([[K2*(a == b)-frob(T[a], T[b]) for b in range(3)] for a in range(3)]): return False
    return True
def claim2(cert):
    # covariance U_h V_g = V_{g+h}, so one certificate per translation class is enough
    c = all(eq(mul(mul(U[h], Q[g]), dag(U[h])), Q[shift(g, h)]) for g in range(16) for h in range(16))
    covered = {tuple(sorted(shift(g, h) for g in e["S"])) for e in cert for h in range(16)}
    c &= covered == set(itertools.combinations(range(16), 4)) and len(covered) == 1820
    c &= all(check_entry(e) for e in cert)
    lhs = sqrt_up(K2)*(4*sqrt_up(ETA)+ETA)                                  # largest error term, must stay below 1-ETA
    return c and lhs+ETA < 1, lhs+ETA
cert = json.load(open(os.path.join(HERE, "d4_certificate.json")))
good, margin = claim2(cert)
broken = json.loads(json.dumps(cert)); e = next(x for x in broken if x["type"] == "inconsistent"); e["Y"]["num"][0][0][0] += 1
tbound = 1-ETA/2
# control: the vector (5, 1+2i) has Bloch components with y^2 = z^2, where the hand proof does not apply.
def rank_frac(M):
    M = [[Fr(x) for x in r] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r+1, len(M)):
            if M[i][c]: f = M[i][c]/M[r][c]; M[i] = [x-f*y for x, y in zip(M[i], M[r])]
        r += 1
    return r
def under(Bm):
    """number of label classes where I is reachable but the solution is not unique"""
    bb = [mul(u, Bm) for u in U]; num = 0
    vec = lambda A: [x for r in A for z in r for x in z]
    for e in cert:
        rows = [vec(mul(mul(bb[g], s), dag(bb[g]))) for g in e["S"] for s in SIG]; r = rank_frac(rows)
        num += r < 16 and rank_frac(rows+[vec(eye(4))]) == r
    return num
u_seed, u_ctrl = under(B), under(seedB((5,0), (1,2)))
report(2, good and not claim2(broken)[0] and tbound == Fr(249, 250) and u_seed == 0 and u_ctrl > 0,
       f"d=4: {len(cert)} exact dual certificates cover all 1820 label sets, error sum {float(margin):.4f} < 1, so t_proj <= {tbound} "
       f"(controls: altered certificate fails, non-unique classes {u_seed} for the seed and {u_ctrl} for the control vector)")

# ---------- claim 4: first-order overlap matrix for d >= 5, exact phases ----------
# numbers are dicts phase -> coefficient, phase a Fraction of a full turn modulo 1
def J(d): # J e_0 = 4 e_1 + e_2 + zeta e_3,  J e_1 = -(4 e_2 + e_3 + zeta e_4), zeta = exp(i pi/4)/2 (0 for d = 5)
    z = [] if d == 5 else [(3, Fr(1,2), Fr(1,8))]
    c0 = [(1, Fr(4), Fr(0)), (2, Fr(1), Fr(0))]+z
    return [c0, [(k+1, c, p+Fr(1,2)) for k, c, p in c0]]
def entry(d, a, a2, i, i2):
    """<J_g e_{b+i}|e_{b+2+i'}> + <e_{b+i}|J_g' e_{b+2+i'}> as list of (coefficient, phase), b = 0"""
    out = []
    for k, c, p in J(d)[i]:
        if (k-2-i2) % d == 0: out.append((c, (-(p-Fr(a*(k-i), d))) % 1))
    for k, c, p in J(d)[i2]:
        if (2+k-i) % d == 0: out.append((c, (p-Fr(a2*(k-i2), d)) % 1))
    return out
def mod2(t):
    if len(t) == 1: return t[0][0]**2
    if len(t) == 2:
        (c1, p1), (c2, p2) = t; q = (p1-p2) % 1
        assert q in (Fr(1,4), Fr(3,4)); return c1**2+c2**2                  # quarter-turn phase difference
    raise AssertionError
ok4 = True
for d in range(5, 41):
    c3 = Fr(1) if d == 5 else Fr(1,2) if d == 6 else Fr(1,4)                # squared modulus of entry (0,1)
    for a in range(d):
        for a2 in range(d):
            E = [[entry(d, a, a2, i, j) for j in (0, 1)] for i in (0, 1)]
            ok4 &= [[mod2(x) for x in r] for r in E] == [[1, c3], [16, 1]]
            if d == 5:                                                      # phases used in the exceptional case
                ok4 &= E[0][0] == [(1, Fr(2*a, 5) % 1)] and E[0][1] == [(1, (Fr(1,2)-Fr(2*a2, 5)) % 1)] and E[1][1] == [(1, (Fr(1,2)+Fr(2*a, 5)) % 1)]
ok4 &= all((Fr(2*s, 5)-Fr(1, 2)) % 1 != 0 for s in range(5))                # -1 is not a fifth root of unity
report(4, ok4, "d=5..40, all a, a': overlap matrix has moduli [[1,c],[4,1]] with c = 1 (d=5), 1/sqrt 2 (d=6), 1/2 (d>=7) (squares compared exactly), d=5 phases as stated")

# ---------- claim 5: the chain of constants in the proof for d >= 5 ----------
def constants(epsd2, etafac):
    """epsd2 = bound for d*eps^2, etafac = sqrt(eta)/eps. Worst case d = 5. Returns True if every step closes."""
    e = sqrt_up(epsd2/5); r = []
    rho = etafac*e+Fr(152,10)*e*e;               r.append(Fr(15125,1000)/(1-Fr(15125,1000)*e*e) <= Fr(152,10)); r.append(rho <= Fr(17,1000)*e)
    r.append(Fr(467,100)**2 >= Fr(2175,100))     # norm of J
    xn = (1+Fr(152,10)*e*e)/(1-Fr(467,100)*e);   r.append(xn <= Fr(101,100))
    de = Fr(48,10)*e;                            r.append(rho+Fr(467,100)*e*xn <= de); r.append(de*de < Fr(1,3))
    dd2 = Fr(2304,100)*epsd2
    tau = 2*sqrt_up(2)*de+2*dd2
    ga = 2*(tau*tau+2*de*de);                    r.append(ga <= Fr(1,10**4)); ga = Fr(1,10**4)
    r.append(2*ga+2*dd2 < 1); r.append(1+ga+2*de*de < 2 and 2-2*ga > 1)
    phi = (2+rho)*rho/e+Fr(2175,100)*e*xn*xn;    r.append(phi <= Fr(45,1000)); phi = Fr(45,1000)
    down = lambda x: sqrt_up(x)-Fr(3, 10**12)
    big, small = Fr(997,1000), Fr(122,10000);    r += [down(1-ga)-de >= big, sqrt_up(ga)+de <= small]
    lo, hi = Fr(704,1000), Fr(71,100);           r += [down((1-ga)/2)-de >= lo, sqrt_up((1+ga)/2)+de <= hi]
    q = hi/lo; c6 = sqrt_up(Fr(1,2))
    r.append(lo*lo*(4-2*q-q*q) > phi)                                       # both groups full, c3 <= 1
    r.append(big*big/2-6*small*Fr(101,100) > phi)                           # both groups single
    row = sqrt_up(17)*Fr(101,100)*small
    r.append(big*(lo-c6*hi)-row > phi)                                      # one single, one full, ratio at least sqrt 2
    m = (phi+row)/big                                                       # exceptional case d = 5
    ylo = (sqrt_up(2*(1-de)**2-m*m)-Fr(3,10**12)-m)/2                       # y0 <= y1+m and y0^2+y1^2 >= (1-de)^2
    yhi = (sqrt_up(2*Fr(101,100)**2-m*m)+m)/2                               # y0 >= y1-m and y0^2+y1^2 <= 1.01^2
    r.append(Fr(618,1000)*ylo*ylo > 2*m*yhi+m*m+Fr(201,100)*de)
    return all(r)
eta_ok = Fr(1,10**6)*Fr(1,100)**2 == Fr(1, 10**10)
report(5, constants(Fr(1,10**6), Fr(1,100)) and eta_ok and not constants(Fr(1,10**2), Fr(1,100)),
       "all inequalities of the d>=5 proof hold for eps = 1/(1000 sqrt d), eta = 1/(10^10 d), so t_proj <= 1 - 1/(10^10 d(d-2)) (control: eps = 1/(10 sqrt d) does not close)")

# ---------- claims 3 and 6: floating-point tests ----------
import numpy as np
def G5(d, eps, flat=False):
    j = np.arange(d); w = np.exp(2j*np.pi/d); z = 0 if d == 5 else np.exp(1j*np.pi/4)/2
    u = np.zeros(d) if flat else 4*w**j+w**(2*j)+z*w**(3*j); n = 1/np.sqrt(1+eps**2*abs(u)**2)
    return np.stack([n*(1+eps*u), n*w**j*(1-eps*u)], 1)/np.sqrt(2)
def act(d, a, b, M): return np.roll(np.exp(2j*np.pi*b*np.arange(d)/d)[:, None]*M, a, axis=0)
worst = 0; ctrl = 9
for d in range(5, 13):
    for eps in (1/(1000*np.sqrt(d)), .1):
        G = G5(d, eps); F = G@G.conj().T/d**2; worst = max(worst, abs(np.trace(F)-1/d))
        N = {(a, b): (lambda v: v@v.conj().T/d)(act(d, a, b, G)) for a in range(d) for b in range(d)}
        for a in range(d): worst = max(worst, abs(sum(N[a, b] for b in range(d))-np.eye(d)).max())
        Xm = np.roll(np.eye(d), 1, axis=0); Zm = np.diag(np.exp(2j*np.pi*np.arange(d)/d))
        for a in range(d):
            for b in range(d):
                V = np.linalg.matrix_power(Xm, a)@np.linalg.matrix_power(Zm, b)
                worst = max(worst, abs(V@F@V.conj().T-N[a, b]/d).max())     # mixture with weights 1/d
        H = G.copy(); H[0] *= 1.1; ctrl = min(ctrl, abs(sum((lambda v: v@v.conj().T/d)(act(d, 0, b, H)) for b in range(d))-np.eye(d)).max())
report(3, worst < 1e-12 and ctrl > .1, f"d=5..12: the seed is a mixture of d measurements with d outcomes each, so t_d = 1 (float error {worst:.1e}, control with a longer row {ctrl:.2f})")

def seesaw(Bs, d, M, it=400):
    for _ in range(it):
        c = np.einsum('gjr,ji->gri', Bs.conj(), M); val = (abs(c)**2).sum(1); lab = val.argmax(0)
        A = np.stack([Bs[lab[i]]@c[lab[i], :, i] for i in range(d)], 1); P, _, R = np.linalg.svd(A); M = P@R
    # deficit is summed from the small parts, to avoid cancellation
    return sum(np.linalg.norm(M[:, i]-Bs[lab[i]]@(Bs[lab[i]].conj().T@M[:, i]))**2 for i in range(d))
rng = np.random.default_rng(5); res = []; ok6 = True
up = lambda x, k: np.ceil(x*10**k)/10**k                                   # search minima are printed rounded up
def best(G, d, eps, starts):
    Qr = np.linalg.qr(G)[0]; Bs = np.array([act(d, a, b, Qr) for a in range(d) for b in range(d)]); m = 9
    F = np.array([[np.exp(2j*np.pi*j*k/d) for k in range(d)] for j in range(d)])/np.sqrt(d)
    for s in range(starts):
        R = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
        m = min(m, seesaw(Bs, d, np.linalg.qr(R if s % 2 else F+eps*R)[0]))
    return m
for d in (5, 6, 7, 8):
    eps = 1/(1000*np.sqrt(d)); m = best(G5(d, eps), d, eps, 16); f = best(G5(d, eps, True), d, eps, 6)
    ok6 &= m > 1e-10/d and f < 1e-20; res.append(f"d={d}: {up(m/eps**2, 2):.2f} eps^2")
Q4 = np.array([[complex(*z) for z in r] for r in B])/np.sqrt(3); m4 = best(Q4, 4, .1, 60); ok6 &= m4 > float(ETA)
report(6, ok6, "local searches over orthonormal bases never get below the proved deficits (smallest found, rounded up: "+", ".join(res)+f", and {up(m4, 4):.4f} for d=4, proved 0.008), control seed without perturbation reaches 0")
for n in sorted(LINES): print(LINES[n])
ok_all &= sorted(LINES) == [1, 2, 3, 4, 5, 6]
print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)
