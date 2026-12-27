"""Random attack on the two-site reduction: maximise 2|a9 k(9)-a8 k(8)| over 7-site step functions k under the limit constraints."""
import sys, json, numpy as np
from scipy.optimize import minimize
c = float(sys.argv[1]); seed = int(sys.argv[2]); rng = np.random.default_rng(seed)
a = [1.4142135624, 2.5064330865, 3.4601823055, 4.3332997320, 5.1512934166, 5.9280777501, 6.6723031164, 7.3898192091, 8.0848205711, 8.7604477651, 9.4191316302, 10.0628038867]
D = lambda x: x**4*(11*x**3+77*x*x+217*x+175)/210
C = (6*3**.5)**(1/3); K = 1024*C/(9*(2*D(8.))**(2/3)); w = lambda x: (1+x)**2/D(x)**(2/3)
def value(v, n=7):
    """sites x_i (two pinned at 8 and 9), jumps, n1,n2. k(8),k(9) may take any value on the path at the site. Scale k until the constraints are tight"""
    v = np.clip(v, -40, 40); x = 1+11/(1+np.exp(-v[:n])); x[0] = 8; x[1] = 9; n1, n2 = 1/(1+np.exp(-v[n:n+2])); J = v[n+2:2*n+2].copy(); up8, up9 = v[2*n+2], v[2*n+3]
    J -= J.mean()                                    # total rise equals total fall
    o = np.argsort(-x); x, J = x[o], J[o]; k = np.cumsum(J)
    # extra spikes at 8 and 9: rise and fall by |up| at the same site
    U = np.maximum(J, 0); V = np.maximum(-J, 0); i8, i9 = np.where(x == 8)[0][0], np.where(x == 9)[0][0]
    def edge(i, up):
        b = k[i-1] if i else 0.
        lo, hi = min(b, k[i]), max(b, k[i])
        U[i] += abs(up); V[i] += abs(up)
        return hi+abs(up), lo-abs(up)
    k8, k9 = edge(i8, up8), edge(i9, up9)
    obj = 2*max(abs(.729*b-(8/9)**3*a_) for a_ in k8 for b in k9)
    th = (3*c**(-2/3))**.25*np.sum(np.abs(k[:-1])**.25*2*(np.sqrt(1+x[:-1])-np.sqrt(1+x[1:])))
    y = np.sum((U/(C*w(x)))**.6)**2.5*n1**-1.5+np.sum((V/(C*w(x)))**.6)**2.5*n2**-1.5
    r1, r2 = 1-n1, 1-n2; m = min(r1, r2); psi = m*(a[0]+np.interp(max(r1, r2)/m-1, range(12), a))
    s = min(y**(-2/3), (psi/th)**4 if th > 0 else 9e9)
    return obj*s/K
# starts: the two-site optimum with random extra sites and jumps switched on (argv 4..7 = x1 n1 n2), and fully random starts
x1, m1, m2 = [float(z) for z in sys.argv[4:7]]; lg = lambda p: np.log(p/(1-p)); base = lambda x: lg(np.clip((x-1)/11, 1e-9, 1-1e-9))
best = 0; start = None
for it in range(int(sys.argv[3])):
    v = np.zeros(18); v[:7] = base(rng.uniform(1, 12, 7)); v[2] = base(x1); v[7:9] = lg(m1), lg(m2)
    v[9], v[11] = 1, -1
    if start is None: start = value(v)
    amp = rng.choice([1e-3, 1e-2, .1, .5]); v[9:16] += amp*rng.normal(size=7); v[16:] = amp*rng.normal(size=2)*rng.choice([0, 1], size=2)
    v[7:9] += amp*rng.normal(size=2)
    for _ in range(4):
        r = minimize(lambda z: -value(z), v, method=['Nelder-Mead', 'Powell'][_ % 2], options=dict(maxiter=4000, maxfev=4000)); v = r.x
    best = max(best, -r.fun)
print('c', c, 'seed', seed, 'two-site value', round(start, 6), 'best found from perturbed starts', round(best, 6))
