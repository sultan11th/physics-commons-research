"""Independent test, 50 digits, shares no code with verify.py. Random pairs near the lines |x|=|y| and elsewhere, x up to 3000.
The maxima over t>=x are replaced by values at chosen points t>=x, so the test can only be too strict."""
import mpmath as mp, random
mp.mp.dps = 50; random.seed(11)
s = lambda x: mp.sin(x)/x
sp = lambda x: (mp.cos(x) - s(x))/x
G = lambda x: s(x)**2 + 3*sp(x)**2
H = lambda x: 2*s(x)**2/(1 + s(2*x))
def F(x, y):                      # Gram-Schmidt form
    r = s(x - y); return s(x)**2 + (s(y) - r*s(x))**2/(1 - r*r)
def peak(k):                      # peak of G just below k*pi, by Newton from the asymptotic place
    return mp.findroot(lambda t: s(t) + 3*sp(t)/t, k*mp.pi - mp.mpf(4)/(3*k)*0.6 if k > 2 else mp.mpf("5.76"))
XI = mp.findroot(lambda t: mp.diff(H, t), 4.6016)
worst = {1: mp.mpf(-10), -1: mp.mpf(-10)}; arg = {}
for n in range(6000):
    x = mp.mpf(10)**random.uniform(-2, 3.4) if n % 3 else mp.mpf(random.uniform(1, 30))
    y = x + mp.mpf(10)**random.uniform(-12, 1.2)
    k = int(mp.ceil(x/mp.pi)); c = [G(x), H(x), G((x + y)/2), H((x + y)/2)]
    if x <= XI: c.append(H(XI))
    for q in (k, k + 1):
        if q >= 2:
            t = peak(q); assert abs(t - q*mp.pi) < 1
            if t >= x: c.append(G(t))
    M = max(c); scale = min(M, 1 - M)
    for e in (1, -1):
        v = (F(x, e*y) - M)/scale
        if v > worst[e]: worst[e] = v; arg[e] = (mp.nstr(x, 8), mp.nstr(y - x, 5))
print("largest (F-M)/min(M,1-M): same sign", mp.nstr(worst[1], 5), arg[1], " opposite sign", mp.nstr(worst[-1], 5), arg[-1])
