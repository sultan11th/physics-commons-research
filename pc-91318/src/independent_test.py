"""Random tests with 50 digits. Shares no code with verify.py. usage: independent_test.py certificate.json
1. HJB inequality of the limit problem for all real v.  2. Loss formula against its definition.
3. The original-model inequality S >= -(2 zeta + eps^2 + eps^4 u^2/theta-type terms), printed as the worst ratio."""
import sys, json, random, mpmath as mp
mp.mp.dps = 50; rnd = random.Random(11); C = json.load(open(sys.argv[1])); X, m = C['X'], C['per_unit']
cw = [[mp.mpf(int(v)) / mp.mpf(2)**C['scale_bits'] for v in c][::-1] for c in C['W']]
cz = [[mp.mpf(int(v)) / mp.mpf(2)**C['z_bits'] for v in c][::-1] for c in C['z']]
def W(y, d=0):
    y = abs(y)
    if y >= X: return -mp.log(y)/2 - 1/(8*y**4) + mp.mpf(5)/(16*y**8) if not d else -1/(2*y) + 1/(2*y**5) - mp.mpf(5)/(2*y**9)
    j = int(y * m); t = 2*m*y - (2*j + 1)
    if not d: return mp.polyval(cw[j], t)
    return mp.polyval(cw[j], t, derivative=1)[1] * 2 * m
def zh(y): j = int(y * m); return mp.polyval(cz[j], 2*m*y - (2*j + 1))
U = lambda a, b: mp.mpf(rnd.uniform(a, b))
worst = mp.inf
for k in range(20000):
    x = U(0, 1) * 10**U(-3, 1.5) if k % 2 else U(0, 31.9)
    v = (x + zh(x))/2 * (1 + 10**U(-8, 0) * rnd.choice([-1, 1])) if k % 3 else rnd.choice([-1, 1]) * 10**U(-5, 2)
    H = 2*v*W(x, 1) + W(x - 2*v) - W(x) + (v*(x - v))**2 + 1
    worst = min(worst, H / (1 + abs(v)))
print('limit inequality, worst scaled value', mp.nstr(worst, 5))
A = mp.sqrt(1 - mp.exp(-4)); th = mp.mpf('0.1'); err = 0
for eps in ('0.05', '0.01', '0.001', '0.00001'):
    eps = mp.mpf(eps); bad = mp.inf
    for k in range(5000):
        t = U(0, .95) * rnd.choice([1, eps**2]); x = min(eps * 10**U(-2, 1.4), mp.mpf('.99')) if k % 3 else U(0, .99)
        y = x/eps; v0 = eps*(y + zh(y))/2 if y < X else x + eps**4/x**3
        v = v0 * (1 + 10**U(-9, 0) * rnd.choice([-1, 1])) if k % 2 else rnd.choice([-1, 1]) * 10**U(-9, 3)
        u = 1/v; q = 1 - x*x; tau = mp.exp(-4*(1 - t)); lam = 1 + u*u - 2*u*x; xp = (x*(1 + u*u) - 2*u)/lam
        Vf = lambda x: mp.sqrt(1 - (1 - x*x)*tau); V = Vf(x); a = q*tau; c = 1 - u*u
        l0 = -(-2*a/V + 2*u*q*x*tau/V + lam*(Vf(xp) - V))/2
        l1 = 2*a*(1 - u*x)**2/(V*(lam + a*c + V*mp.sqrt(lam**2 - a*c*c))); err = max(err, abs(l0 - l1)/(1 + u*u))
        rho = 1/tau - 1; f = lambda x: mp.log(rho + x*x)/4 + W(x/eps)
        S = -(rho + 1)/(rho + x*x) + 2*u*q*(x/(2*(rho + x*x)) + W(y, 1)/eps) + lam*(f(xp) - f(x)) + u*u + (1 + th)*A**3*mp.exp(4)/eps**4*l1
        bad = min(bad, S / (y*W(y, 1) + mp.mpf(1)/2 + eps**2 + eps*u*u))
    print('eps', mp.nstr(eps, 3), 'worst S/(zeta+eps^2+eps u^2)', mp.nstr(bad, 5))
print('loss formula, worst relative error', mp.nstr(err, 3))
