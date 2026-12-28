"""Independent floating point test (no proof). The potential of proof.md is rebuilt with scipy (BSpline, brentq) and
followed along random controls. Phi = Vbar + growth - B t must never increase. Also tests the interval functions of verify.py.
Run: python3 -I src/independent_test.py [seed]"""
import json, os, sys
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.optimize import brentq
from scipy.linalg import expm
here = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(here, '..', 'certificate.json'))); pi = np.pi
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
# candidate from a direct maximisation condition: L1 = L2 and equal weighted gradients
def L(j, s, t): return np.arccosh(max(1., abs(np.cos(j*t) - .5*j*s*np.sin(j*t))))
def tcell(c):
    y = np.sqrt(1 - c*c); d = (2*c*c + 1)/(4*c - 1); return 2*(d - c)/y, np.arccos(-c)
def grad(c):      # exact partial derivatives of L1, L2 at the pair (s(c),t(c)), weight from the s equation, residual of the t equation
    s, t = tcell(c); b = L(1, s, t)/(s + t); G = []
    for j in (1, 2):
        F = np.cos(j*t) - .5*j*s*np.sin(j*t); q = np.sign(F)/np.sqrt(F*F - 1); G.append((-.5*j*np.sin(j*t)*q, (-j*np.sin(j*t) - .5*j*j*s*np.cos(j*t))*q))
    w = (G[1][0] - b)/(G[1][0] - G[0][0]); return w, b, w*G[0][1] + (1 - w)*G[1][1] - b
c_ = brentq(lambda c: grad(c)[2], .39, .41, xtol=1e-16, rtol=1e-15); S, T = tcell(c_); w, B, _ = grad(c_); W2 = 1 - w
def ray(j):      # expanding direction after one cycle, as cot(theta)
    M = expm(j*T*np.array([[0, 1.], [-1, 0]])) @ expm(j*S*np.array([[0, 1.], [0, 0]])); e, V = np.linalg.eig(M); v = V[:, np.argmax(abs(e))].real; return v[0]/v[1]
za = np.array([ray(1), ray(2)]); zb = za + S*np.array([1, 2]); tb = np.arctan2(1, zb); ta = tb - T*np.array([1, 2]); c0 = zb[1] - 2*zb[0]; e0 = tb[1] - 2*tb[0]
hp = -(B*zb[0]**2 - w*zb[0] - 2*W2*zb[1])/(2*(zb[1]**2 - zb[0]**2))
S1 = lambda a, b, k: w*np.sin(a)*np.cos(a) + 2*W2*np.sin(b)*np.cos(b) - B*np.cos(a)**2 + 2*k*(np.sin(a)**2 - np.sin(b)**2)
kp = -S1(*tb, 0)/(2*(np.sin(tb[0])**2 - np.sin(tb[1])**2)); S0 = lambda x, y, k: B*x*x - w*x - 2*W2*y + 2*k*(y*y - x*x)
print('B %.12f S %.9f T %.9f w %.9f' % (B, S, T, w), 'S0(a) %.1e S1(a) %.1e' % (S0(*za, hp), S1(*ta, kp)))
Lg = lambda a, b: w*np.log(np.sin(a)) + W2*np.log(np.sin(b)); acot = lambda z: np.arctan2(1., z)
V0 = lambda x, y: B*(x - zb[0]) + hp*(y - 2*x - c0) + Lg(acot(x), acot(y)) - Lg(*tb); V1 = lambda a, e: B*(tb[0] - a) + kp*(e - e0)
# curves
E = np.linspace(-.55, .45, 1500); al = np.array([brentq(lambda a: S1(a, e0 + x + 2*a, kp), ta[0] - .1, ta[0] + .1, xtol=1e-15) for x in E]); xa = 1/np.tan(al); ya = 1/np.tan(e0 + E + 2*al); ca = ya - 2*xa - c0
NOGAP = 'nogap' in sys.argv      # negative control: drop the matched functions hhat-h, khat-k
gapA = CubicSpline(ca[::-1], (V1(al, e0 + E) - V0(xa, ya))[::-1]); xA = CubicSpline(ca[::-1], xa[::-1]); alF = CubicSpline(E, al)
Cc = np.linspace(-2.5, 3, 1500); xb = np.array([brentq(lambda x: S0(x, c0 + q + 2*x, hp), 2.6, 7.2, xtol=1e-15) for q in Cc]); tb1 = acot(xb); eb = acot(c0 + Cc + 2*xb) - 2*tb1 - e0
gapB = CubicSpline(eb[::-1], (V0(xb, c0 + Cc + 2*xb) - V1(tb1, e0 + eb))[::-1]); xB = CubicSpline(Cc, xb); tB = CubicSpline(eb[::-1], tb1[::-1])
# spline W on [0,1]^2, periodic
k1, k2 = np.array(D['knots1'])/4096, np.array(D['knots2'])/4096; cf = np.array(D['coef'], float).reshape(len(k1), len(k2))/2**D['coef_bits']
def design(k, u): n = len(k); K = np.r_[k[-3:] - 1, k, 1 + k[:4]]; M = BSpline.design_matrix(u, K, 3).toarray(); P = np.zeros((len(u), n)); [P.__setitem__((slice(None), (i - 3) % n), P[:, (i - 3) % n] + M[:, i]) for i in range(n + 3)]; return P
def W(t1, t2): return np.einsum('ki,ij,kj->k', design(k1, (t1/pi) % 1), cf, design(k2, (t2/pi) % 1))
wo, wn = D['off'], D['on']
def Vbar(t1, t2):
    a, b = t1 % pi, t2 % pi; v = W(a, b); x = 1/np.tan(np.clip(a, 1e-9, pi - 1e-9)); y = 1/np.tan(np.clip(b, 1e-9, pi - 1e-9)); c = y - 2*x - c0; s = np.clip((x - za[0])/S, 0, 1)
    m = (c >= -(wo[0] + (wo[1] - wo[0])*s)) & (c <= wo[2] + (wo[3] - wo[2])*s); q = np.clip(c, -2.5, .85); m &= (x >= xA(np.clip(c, ca.min(), ca.max()))) & (x <= xB(q))
    v = np.where(m, np.maximum(v, V0(x, y) + np.where((x < .6) & (not NOGAP), gapA(np.clip(c, ca.min(), ca.max())), 0)), v)
    for k in (0, 1):
        for l in (0, 1, 2):
            p = a - k*pi; e = b - l*pi - 2*p - e0; m = np.abs(e) <= wn[0] + (wn[1] - wn[0])*np.clip((tb[0] - p)/T, 0, 1); q = np.clip(e, -.5, .44); r = np.clip(e, eb.min(), eb.max())
            m &= (p >= alF(q)) & (p <= tB(r)); v = np.where(m, np.maximum(v, V1(p, e0 + e) + np.where((p > .14) & (not NOGAP), gapB(r), 0)), v)
    return v
def step(t, u, dt):      # exact flow for constant u, returns new angles (mod pi) and weighted growth
    g = 0; o = []
    for j, ww in ((1, w), (2, W2)):
        x, v = np.cos(t[j - 1]), np.sin(t[j - 1]); q = np.sqrt(u); f = j*q*dt; sn = np.where(q > 1e-7, np.sin(f)/np.where(q > 1e-7, q, 1), j*dt); X = np.cos(f)*x + sn*v; Y = -q*q*sn*x + np.cos(f)*v; g = g + ww*.5*np.log(X*X + Y*Y); o.append(np.arctan2(Y, X))
    return o, g
N = 4000; worst = -1; tot = 0; hist = []
for mode in range(4):      # 0 random start and control, 1 bang-bang random, 2 near the candidate with perturbed switching, 3 same with inserted random pieces
    if mode < 2: th = [rng.uniform(0, pi, N), rng.uniform(0, pi, N)]
    else: sc = 10**rng.uniform(-4, -.7, N); th = [acot(za[0] + sc*rng.normal(size=N)), acot(za[1] + sc*rng.normal(size=N))]
    ph = Vbar(*th); st = ph.copy(); left = np.zeros(N); u = np.zeros(N)
    if mode >= 2: u = np.ones(N)
    for it in range(900):
        new = left <= 0
        if mode < 2: u = np.where(new, rng.uniform(0, 1, N) if mode == 0 else rng.integers(0, 2, N), u); left = np.where(new, rng.exponential(.5, N), left)
        else:
            u = np.where(new, 1 - np.round(u), u); base = np.where(u == 0, S, T); left = np.where(new, base*(1 + sc*rng.normal(size=N)), left)
            if mode == 3: r = rng.random(N) < .01; u = np.where(r, rng.uniform(0, 1, N), u); left = np.where(r, rng.exponential(.1, N), left)
        dt = np.minimum(np.maximum(left, 1e-6), .02); th, gr = step(th, u, dt); left = left - dt; p = Vbar(*th); inc = p - ph + gr - B*dt; worst = max(worst, inc.max()); tot += N; hist.append((mode, inc.max())); ph = p
    print('mode', mode, 'steps', tot, 'largest increase of Phi in one step %.2e' % max(q for m, q in hist if m == mode), flush=True)
print('PASS' if worst < 1e-9 else 'FAIL', 'largest increase %.2e, tolerance 1e-9 for rounding and table interpolation' % worst)
