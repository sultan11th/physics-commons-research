# Fits of the quadruple precision data runs/response_quad_*.txt (100 digit QR, relative residuals).
# usage: python3 -I response_fit.py DATAFILE a b   (g = a/b)
# Every fit that is run is printed. No fit is selected.
# Family A: 1, d, d^2, ... (d = 1-(h/h_c)^2) and M^(lead + j/b), j = 0, 1, ..., lead = 2w for pairs, 3w-1-g for triples.
# Family A + free: the same with one more singular power left free.
# Family B: A with the legs of the first complex root of the exponent equation added, all powers below a cut.
import sys
from mpmath import mp, mpf, mpc, pi, sin, cos, sinh, cosh, exp, log, quad, findroot, matrix, qr_solve, nstr
mp.dps = 100
a, b = int(sys.argv[2]), int(sys.argv[3]); g = mpf(a)/b
D = sorted([mpf(x) for x in l.split()[2:6]] for l in open(sys.argv[1]) if l[0] != '#')
F = lambda z: sin(2*pi*z)/z-sin(2*pi*g)/g
w = findroot(F, (mpf('0.7151484'), mpf('0.99999')) if g < mpf('0.715148') else (mpf('0.5000001'), mpf('0.7151482')), solver='anderson')
wc = findroot(F, mpc('1.727', '0.22')); assert wc.imag > 0.1 and 1.6 < wc.real < 1.9 and abs(F(wc)) < mpf(10)**-60

def closed():
    mp.dps = 30
    f = lambda t: cosh(t)*sinh(w*t)**3/(sinh(g*t)*sinh(t)**2)
    p, q = 3*w-1-g, 3*w-1-3*g
    J = quad(lambda t: f(t)-(exp(p*t)+exp(q*t))/2, [mpf(10)**-12, .5, 1, 2, 4])
    def tail(t):
        r, z, A = exp(-2*t), exp(-2*g*t), exp(-2*w*t)
        return exp(p*t)/2*((-3*A+3*A*A-A**3)*(1+r)+3*r-r*r+z*z*(1-r)**2)/((1-z)*(1-r)**2)
    J += quad(tail, [4, 8, 16, 40, 100])-1/(2*p)-1/(2*q)
    S, C = cos(pi*g/2), sin(pi*g/2); L0 = mp.sqrt(8)*S/(1-g); K = 2*(L0/(4*S*S*C))/(4*L0)**g
    r = w**3/K*(sin(pi*w)**3/(g*sin(pi*g))-sin(2*pi*g)/(pi*g*g)*J)/abs(w*(cos(2*pi*w)-sin(2*pi*w)/(2*pi*w))/2)**1.5
    mp.dps = 100
    return r
T = closed()

def fit(E, col, na, fam):
    y = [r[col] for r in E]; M = [r[0] for r in E]; d = [1-(2*r[1])**2*(4-4*cos(pi*g)) for r in E]; m, n = len(E), na+len(fam)
    B, v = matrix(m, n), matrix(m, 1)
    for i in range(m):
        v[i] = 1; l = log(M[i])
        for j in range(na): B[i, j] = d[i]**j/y[i]
        for j, (e, k, im) in enumerate(fam): B[i, na+j] = exp(e*l)*(1 if k == 0 else cos(im*l) if k == 1 else sin(im*l))/y[i]
    sc = [max(abs(B[i, j]) for i in range(m)) for j in range(n)]
    for i in range(m):
        for j in range(n): B[i, j] /= sc[j]
    x, _ = qr_solve(B, v)
    return [x[j]/sc[j] for j in range(n)], max(abs(t) for t in B*x-v)

l2, l3 = 2*w, 3*w-1-g
print('g', nstr(g, 6), 'omega', nstr(w, 12), 'complex root', nstr(wc, 8), 'closed form', nstr(T, 10), 'points', len(D))
def show(lab, E, na, f2, f3, extra=''):
    try: (x2, e2), (x3, e3) = fit(E, 2, na, f2), fit(E, 3, na, f3)
    except (ValueError, ZeroDivisionError): print(lab, 'singular matrix'); return
    print('%s points %d terms %d+%d+%d b2 %s b3 %s ratio/closed %s residuals %s %s' % (lab, len(E), na, len(f2), len(f3), nstr(x2[na], 7), nstr(x3[na], 7), nstr(x3[na]/abs(x2[na])**mpf('1.5')/T, 7), nstr(e2, 2), nstr(e3, 2))
          + (' free/lead pairs %s triples %s' % (nstr(x2[-1]/x2[na], 3), nstr(x3[-1]/x3[na], 3)) if extra else ''), flush=True)
A = lambda lead, ns: [(lead+mpf(j)/b, 0, 0) for j in range(ns)]
for Mm in ('0.1', '0.25', '0.6'):
    E = [r for r in D if r[0] < mpf(Mm)]
    for na, ns in ((3, 8), (4, 12), (5, 16), (6, 20), (7, 24), (8, 28)):
        if na+ns+3 <= len(E): show('A M<%s' % Mm, E, na, A(l2, ns), A(l3, ns))
E = [r for r in D if r[0] < mpf('0.6')]
if w > g:
    for nm, p2, p3 in (('g+w', g+w, g+w-1), ('corr', 4*g-1, 4*g-2)):
        for na, ns in ((5, 16), (6, 20), (7, 24)): show('A+free %s (%s, %s)' % (nm, nstr(p2, 5), nstr(p3, 5)), E, na, A(l2, ns)+[(p2, 0, 0)], A(l3, ns)+[(p3, 0, 0)], 'x')
E = [r for r in D if r[0] < mpf('0.4')]
def famB(lead, cx, cut):
    o = [(lead, 0, 0)]; j = 1
    while lead+mpf(j)/b < cut: o.append((lead+mpf(j)/b, 0, 0)); j += 1
    j = 0
    while cx+mpf(j)/b < cut: o += [(cx+mpf(j)/b, 1, wc.imag), (cx+mpf(j)/b, 2, wc.imag)]; j += 1
    return o
for k in range(6, 14):
    cut = mpf(k)/2; na = int(cut/(2*g))+1; f2, f3 = famB(l2, w+wc.real, cut), famB(l3, 2*w+wc.real-1-g, cut-mpf('0.9'))
    if na+max(len(f2), len(f3))+2 <= len(E): show('B cut %s' % nstr(cut, 2), E, na, f2, f3)
