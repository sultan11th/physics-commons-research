"""Independent check with quarks: solve the integral equations (10) of arXiv:2508.00195 at finite coupling on a grid
(trapezoidal rule, fixed-point iteration, Richardson extrapolation) and compare with exp(gamma s) from the BER matrix.
The solver uses no expansion in the coupling and shares no code with verify.py or iterate_nf.py.
Criterion: relative distance to the expected solution below 1e-5, to the other one above 1e-3. The remaining distance is
discretization error of sixth order in the step, see runs/grid_convergence.txt. Run: python3 -I grid_check.py"""
import numpy as np
from math import factorial
ETA = 3.0
def cum(F, d, ax):
    F = np.moveaxis(F, ax, 0); o = np.zeros_like(F); o[1:] = np.cumsum((F[1:]+F[:-1])*d/2, axis=0); return np.moveaxis(o, 0, ax)
def solve(N, n, withE, ini):
    d = ETA/N; I = np.arange(N+1); S, T, B = np.meshgrid(I, I, I, indexing='ij'); ok = (S <= T) & (T <= B)
    g0, q0, k0, u0 = ini
    zero = np.zeros((N+1,)*3); Gt, Gb, G2n = zero+g0, zero+q0, zero+k0; Qt = np.zeros((N+1, N+1))+u0
    diag = lambda X: X[I, I, :]                                      # (s,e)
    def fixed_rho(P):                                                # P[...,a,b] -> P[...,a,rho], zero outside
        o = np.zeros_like(P)
        for r in range(N+1): o[..., I[:N+1-r], r] = P[..., I[:N+1-r], I[r:]]
        return o
    def dbl(K, lo):                                                  # K(s,a,b), a from lo (index array over s) to e
        K = np.where(T <= B, K, 0.0); C = cum(K, d, 2); C = C - C[:, I, I][:, :, None]; C = np.where(T <= B, C, 0.0)
        A1 = cum(fixed_rho(C), d, 1)                                 # int^t da int_a^{a+rho} db
        A2 = np.where(T <= B, C, 0.0); A2 = cum(A2, d, 1)            # int^t da int_a^e db at fixed e
        A1 = A1 - A1[I, lo, :][:, None, :]; full = A2[:, I, I][:, None, :]
        return np.where(T <= B, A1[S, T, np.maximum(B-T, 0)], 0.0) + full - A2
    def low(L):                                                      # int_0^s da int_a^{rho+a} db L(a,b)  -> [s,rho]
        C = cum(np.where(I[:, None] <= I[None, :], L, 0.0), d, 1); C = C - C[I, I][:, None]
        return cum(fixed_rho(C), d, 0)
    def E(X):
        X = np.where(ok, X, 0.0); C = cum(X, d, 0)                   # int^w da X(a,w,b)
        H = C[I, I, :][None, :, :] - C - (T-S)*d*X; H = np.where(ok, H, 0.0)
        A = cum(fixed_rho(H), d, 1); A = A - A[I, I, :][:, None, :]
        return np.where(ok, A[S, T, np.maximum(B-T, 0)], 0.0)
    for it in range(60):
        G, Q, G2 = diag(Gt), diag(Gb), diag(G2n); LQ, LG = Q+2*G2, G+2*G2
        KG = 3*G+2*G2-n/2*Qt + Gt + (2-n/2)*G2n - n/4*Gb
        KQ = 2*G+Q+2*G2 + 2*Gt - Gb + 2*G2n
        lq, lg = low(LQ), low(LG); R = np.maximum(B-T, 0)
        a = g0 + dbl(KG, I) - n/4*lq[S, R]; b = q0 + dbl(KQ, I) + 0.5*dbl(np.broadcast_to(LQ, KG.shape), 0*I)
        c = k0 + 2*lg[S, R]
        if withE: a, b, c = a+E(Gt), b+E(Gb), c+E(G2n)
        Qn = u0 - lq[I[:, None], np.maximum(I[None, :]-I[:, None], 0)]
        a, b, c = (np.where(ok, x, 0.0) for x in (a, b, c))
        err = max(np.abs(a-np.where(ok, Gt, 0)).max(), np.abs(b-np.where(ok, Gb, 0)).max(), np.abs(c-np.where(ok, G2n, 0)).max())
        Gt, Gb, G2n, Qt = a, b, c, Qn
        if err < 1e-11: break
    return G2n[I, I, :], Qt
def exact(n, shock, k0, s, rho, M=26):
    """(G2,-Qt/2) = exp(gamma s)(k0/w,0) back in rho, from the matrix series"""
    M0 = np.array([[4, -n], [1, .5]]); M8 = np.array([[2, -n/2], [1, 0]]); G0 = np.diag([1, .5]); C = M8-np.eye(2) if shock else M8
    Y = [np.eye(2)]; g = [M0]
    for k in range(1, M):
        Y.append(C@sum(Y[i]@Y[k-1-i] for i in range(k)) - (0 if shock else (2*k-1)*Y[k-1]))
        g.append(-4*G0@M8@Y[k-1] + sum(g[i]@g[k-1-i] for i in range(k)))
    v = {0: np.array([k0, 0.0])}; tot = v[0].copy()                 # v[m]: coefficient of 1/w^m in gamma^k v0
    for k in range(1, M):
        new = {}
        for m, x in v.items():
            for j in range(M):
                p = m+2*j+1
                if p+k <= 2*M-2: new[p] = new.get(p, 0) + g[j]@x
        v = new; tot = tot + s**k/factorial(k)*sum(rho**m/factorial(m)*x for m, x in v.items())
    return tot
if __name__ == '__main__':
    fails = 0
    for n in (0.4, 1.0, 2.0):
        for w in (False, True):
            sol = {}
            for N in (24, 48, 96): sol[N] = solve(N, n, w, (0., 0., 1., 0.))
            for s, e in ((1.0, 3.0), (0.5, 2.5)):
                v = [np.array([sol[N][0][round(s*N/ETA), round(e*N/ETA)], -sol[N][1][round(s*N/ETA), round(e*N/ETA)]/2]) for N in (24, 48, 96)]
                r1 = [(4*v[i+1]-v[i])/3 for i in (0, 1)]; r = (16*r1[1]-r1[0])/15
                b, k = exact(n, False, 1., s, e-s), exact(n, True, 1., s, e-s)
                db, dk = np.abs(r/b-1).max(), np.abs(r/k-1).max(); good = (db < 1e-5 and dk > 1e-3) if w else (dk < 1e-5 and db > 1e-3); fails += not good
                print(f"n={n} E={'yes' if w else 'no '} s={s} e={e} grid {r.round(6)}  BER {b.round(6)}  shock {k.round(6)}  relative distance to BER {db:.1e}, to shock {dk:.1e} {'ok' if good else 'BAD'}", flush=True)
    print('GRID CHECK', 'PASS' if not fails else 'FAIL')
    raise SystemExit(fails > 0)
