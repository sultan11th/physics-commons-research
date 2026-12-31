"""Independent floating point test of the passage lemma (Lemma 23) for the quadratic family, 40 digits, own code."""
from mpmath import mp, mpf, mpc, sqrt
mp.dps = 40
lam = mpc('0.0006', '-0.0007'); z0, z1 = mpf(-7)/10, mpf(5)/7
A = lambda z: 1+z/1000
def zs(n):                       # backward orbit of z1 with negative signs
    out = [z1]
    for _ in range(n): out.append(-sqrt((1+out[-1]/35)/2) if len(out) < 60 else z0)
    return out
def orbit(base, w0):             # base = itinerary orbit [zeta_n,...,zeta_0], point of the invariant tube with given w0
    n = len(base)-1; z = list(base)
    for _ in range(8):           # contraction: recompute w forward, z backward
        w = [w0]
        for i in range(n): w.append(A(z[i])*w[i]+w[i]**2)
        for i in range(n-1, -1, -1):
            r = sqrt(mpf(1)/2+(z[i+1]-lam*w[i]**2)/70); z[i] = r if base[i] > 0 else -r
    return z, w
w0 = mpc('-0.004', '0.009'); a = A(z0)
def ratio(n):
    zz = zs(n); base = zz[::-1]; z, w = orbit(base, w0); P = mpf(1)
    for t in zz[1:]: P *= A(t)
    res = max(abs(70*z[i]**2-35+lam*w[i]**2-z[i+1]) for i in range(n))
    return w[-1]/P, res, P/a**n
N = 60000; _, w = orbit([z0]*(N+1), w0); psi = w[-1]/a**N
print("psi", mp.nstr(psi, 12))
for n in (4000, 12000, 30000):
    q, res, C = ratio(n); print(n, "relative error", mp.nstr(abs(q/psi-1), 5), "orbit residual", mp.nstr(res, 3), "Pi_n/a^n", mp.nstr(C, 12))
