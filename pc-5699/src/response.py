#!/usr/bin/env python3
"""Backbone two- and three-point sums of the FK-decorated planar map at finite coupling, without any scaling assumption.
Uses the closed form of Lemma 8a for W and solves the linear response condition of Theorem 1(a) for all Laurent coefficients.
usage: response.py g T1 T2 ...      prints  g T M h Phi''(1) Phi'''(1)  (u = 1)"""
import sys
import numpy as np
def run(g, T, N=None):
    a = 1-g; S, C = np.cos(np.pi*g/2), np.sin(np.pi*g/2); n = -2*np.cos(np.pi*g)
    R = int(42/(2*T*min(a, g)))+2; ms = np.arange(-R, R+1); mp_ = np.arange(1, R+1)
    BT = a+2*np.sum(np.sinh(2*a*mp_*T)/np.sinh(2*mp_*T)); v = 2*mp_*T
    DT = a*a/2+2*np.sum((a*np.sinh(a*v)*np.sinh(v)-(np.cosh(a*v)-1)*np.cosh(v))/np.sinh(v)**2)
    L0 = 2*S/np.sqrt(DT); c = L0/(4*S*S*C); s = C*L0*BT/S; h = 1/(2*s)
    tm = lambda t: t[:, None]-(2*ms+1)*T
    X = lambda t: L0*np.sum(1/np.cosh(tm(t)), 1)
    dX = lambda t: -L0*np.sum(np.sinh(tm(t))/np.cosh(tm(t))**2, 1)
    W = lambda t: X(t)/(4*S*S)+s/(4*C*C)-c*np.sum(np.cosh(a*tm(t))/np.cosh(tm(t)), 1)
    M = X(np.array([0j]))[0].real; L = X(np.array([T+0j]))[0].real
    aX = -(M+L)/2; rho = (L-M)/4
    zm = (-aX/rho+np.sqrt((aX/rho)**2-4))/2            # image of X=0, the mirror cut starts a little further out
    xm = (M-aX)/rho; zm = (xm+np.sqrt(xm**2-4))/2      # image of X=M, start of the mirror cut
    r1, r2 = zm**(1/3), zm**(2/3)
    if N is None: N = int(2*34/np.log(zm)*3)//2*2; N = max(N, 128)
    def tof(z):
        """t with X(t) = aX + rho(z+1/z), upper half plane, by continuation from the real case"""
        x = aX+rho*(z+1/z); t = np.empty(len(z), complex)
        # start on the positive real axis: X in (-M, M) is t = i phi, 0 < phi < pi
        lo, hi = 0.0, np.pi
        for _ in range(60):
            mid = (lo+hi)/2
            if X(np.array([1j*mid]))[0].real > x[0].real: lo = mid
            else: hi = mid
        cur = 1j*lo; t[0] = cur
        for i in range(1, len(z)):
            steps = 4; x0 = x[i-1]
            for q in range(1, steps+1):
                xx = x0+(x[i]-x0)*q/steps
                for _ in range(4):
                    ar = np.array([cur]); cur = cur-(X(ar)[0]-xx)/dX(ar)[0]
            t[i] = cur
        return t
    out = []
    for r in (r1, r2):
        th = 2*np.pi*np.arange(N//2+1)/N; z = r*np.exp(1j*th); z[-1] = -r+0j
        t = tof(z[:-1]); x = aX+rho*(z+1/z)
        # last point: X < -L on the real axis, t = T + i phi with pi/2 < phi < pi
        lo, hi = np.pi/2+1e-9, np.pi
        for _ in range(60):
            mid = (lo+hi)/2
            if X(np.array([T+1j*mid]))[0].real < x[-1].real: lo = mid
            else: hi = mid
        t = np.append(t, T+1j*lo); err = np.max(np.abs(X(t)-x))
        Wx = W(t); Wm = W(t-1j*np.pi*np.sign(t.imag+1e-300))   # W(X) and W(-X)
        full = lambda f: np.concatenate([f, np.conj(f[1:-1][::-1])])
        z = full(z); out.append((z, full(x)+s, full(Wx), n*full(Wm), err))
    (z1, x1, W1, G1, e1), (z2, x2, W2, G2, e2) = out
    y1, y2 = x1-W1, x2-W2; thx1, thx2 = rho*(z1-1/z1), rho*(z2-1/z2)
    w2 = G2*thx2/N                                   # (1/2 pi i) G' dx on the outer circle
    Ker = 1/(y2[None, :]-y1[:, None]); k = Ker@w2; kp = (Ker**2)@w2; del Ker
    coef = lambda f, j: np.mean(f*z1**(-j))
    # consistency of the input: V' = x - G' has constant term 0 and [z^-1] = 1/rho
    Vp = x1-G1; chk = max(abs(coef(Vp, 0)), abs(coef(Vp, -1)*rho-1), e1, e2)
    K = N//2-1; q = k/thx1; ph = np.fft.fft(q)/N; kk = np.arange(N); lr = np.log(r1)
    # Laurent coefficients q_j, -N/2 <= j < N/2, scaled by r^j
    jj = np.where(kk < N//2, kk, kk-N); qs = np.zeros(N, complex); qs[:] = ph
    get = lambda j: np.where(np.abs(j) < N//2, qs[j % N], 0)   # q_j r^j
    J = np.arange(1, K+1); n_ = J[None, :]; j_ = J[:, None]
    # equation j: q_j + sum_n n e_n q_{j+n} + e_j = 0,  unknown E_n = e_n r^n, multiply by r^j
    A = np.eye(K)+(n_*get(j_+n_)*np.exp(-2*n_*lr)).real; E = np.linalg.solve(A, -get(J).real); e = E*np.exp(-J*lr)
    Ad = 1+(z1[:, None]**(-J[None, :]))@(J*e) if N < 3000 else 1+np.array([np.sum(J*E*np.exp(-J*(lr+np.log(zz)))) for zz in z1])
    Wd = Ad/thx1; F2 = np.log(rho**2)-coef(k*Wd, 0).real
    Vc = (np.fft.fft(Vp)/N)[1:K+1].real*np.exp(-J*lr)           # coefficient of z^j equals that of z^-j
    F3 = -1+np.mean(kp*Wd**3*thx1).real
    for sg in (1, -1):
        Aq = 1+np.sum(J*e*float(sg)**J); thW = -np.sum(J*Vc*float(sg)**J)
        # T = - Res A^3/(theta x theta W) dz/z at z = sg, theta x = rho (z-1/z), residue of 1/theta x dz/z is sg/(2 rho)
        F3 -= Aq**3/thW*sg/(2*rho)
    return M, h, F2, F3, N, chk, n
if __name__ == "__main__":
    g = float(eval(sys.argv[1]))
    for T in sys.argv[2:]:
        M, h, F2, F3, N, chk, n = run(g, float(T)); print("%.6f %s %.15e %.15e %.15e %.15e %d %.1e" % (g, T, M, h, F2, F3, N, chk), flush=True)
