"""Newton polish of the real minimiser (search tool, not part of the proof). Prints integers psi*10^45."""
from mpmath import mp, mpf, matrix, sqrt, log, lu_solve, findroot
mp.dps = 80
x = sqrt(2 + sqrt(mpf(5))); N = 5 + sqrt(mpf(5)); I = 1j
V = [(x,1,1,1),(x,1,-1,-1),(x,-1,1,-1),(x,-1,-1,1),(I,x,1,-I),(I,x,-1,I),(-I,x,1,I),(-I,x,-1,-I),
     (I,I,x,-1),(I,-I,x,1),(-I,I,x,1),(-I,-I,x,-1),(I,1,-I,x),(I,-1,I,x),(-I,1,I,x),(-I,-1,-I,x)]
R = [[mp.re(t) for t in v] for v in V] + [[-mp.im(t) for t in v] for v in V]
def F(*y):   # tangential gradient of H at the real unit vector y, together with |y|=1 and a multiplier y[4]
    y, l = y[:4], y[4]; g = [mpf(0)] * 4
    a = [sum(r[j] * y[j] for j in range(4)) for r in R]
    for k in range(16):
        p = (a[k] ** 2 + a[k + 16] ** 2) / (4 * N); w = -2 * (log(p) + 1) / (4 * N)
        for j in range(4): g[j] += w * (a[k] * R[k][j] + a[k + 16] * R[k + 16][j])
    return [g[j] - l * y[j] for j in range(4)] + [sum(t * t for t in y) - 1]
s = [mpf(t) for t in (60207792, 39006652, -65044214, 24955025)]; n = sqrt(sum(t * t for t in s)); s = [t / n for t in s]
r = findroot(F, s + [mpf('2.7')], tol=1e-120, maxsteps=60)
print([int(mp.nint(r[j] * mpf(10) ** 45)) for j in range(4)], mp.nstr(r[4], 20))
