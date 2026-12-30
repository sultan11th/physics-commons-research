"""Independent stress test, not part of the proof. Discrete arrow list, no code shared with verify.py.
1. Lemma 8: box of side 9 sqrt(T), sinks at both ends, frequency of a surviving cluster (needs >= 1/2 at tiny q).
2. Part 2: h(infinity,t) sqrt(t) for small q. 3. Constants of the proof at 50 digits."""
import random, math
import mpmath as mp
rnd = random.Random(5)
def run(N, T, q, watch):
    st = [0]+[(-1 if rnd.random() < q else 1) for _ in range(N)]+[0]
    t = 0.0
    while True:
        t += rnd.expovariate(N)
        if t > T: return st, False
        x = rnd.randint(1, N)
        if st[x] != 1: continue
        y = x+rnd.choice((-1, 1)); st[x] = 0
        if y == 0:
            if watch: return st, True
        elif y <= N: st[y] = min(1, st[y]+1)
for T in (1, 16, 64):
    B = 9*int(math.sqrt(T))
    for q in (0.0, 0.05):
        n = 400
        hit = sum(1 in run(B-1, T, q, False)[0][1:B] for _ in range(n))
        print("box T=%d q=%.2f: survival frequency %.3f" % (T, q, hit/n))
for T in (4, 25, 100):
    for q in (0.0, 0.02):
        n = 1500
        m = sum(not run(6*int(math.sqrt(T))+4, T, q, True)[1] for _ in range(n))
        print("persistence T=%d q=%.2f: h=%.4f, h sqrt(T)=%.3f" % (T, q, m/n, m/n*math.sqrt(T)))
mp.mp.dps = 50
q = mp.mpf(10)**-27; k = mp.mpf(2)**25; r = 243; c = (r*k)**mp.mpf('0.6')
I = [q*c*(1+c**2*(2*mp.zeta(mp.mpf('1.2'))+r)), q*(1+c**2*(r*k+5*(r*k)**mp.mpf('0.4'))), mp.mpf(2)**-27,
     (2+mp.sqrt(2*mp.pi)*r*k/mp.sqrt(k*k-1))/k]
print("c", mp.nstr(c, 20), "terms", [mp.nstr(v, 6) for v in I], "sum", mp.nstr(sum(I), 8), "target", mp.nstr(k**mp.mpf('-0.6'), 8))
print("96/e", mp.nstr(96/mp.e, 10), "cosh1-1", mp.nstr(mp.cosh(1)-1, 8), "M bound", mp.nstr(11*(96/mp.e)**mp.mpf('.6')*2**mp.mpf('.1'), 10),
      "3.4 bound", mp.nstr((96/mp.e)**mp.mpf('.3')*2**mp.mpf('.2'), 10), "Y term", mp.nstr(mp.exp(.5)/(mp.exp(.5)-1)**2, 8))
print("max of (16 log B)^.3 (B-1)^-.2:", mp.nstr(max((16*mp.log(B))**mp.mpf('.3')*mp.mpf(B-1)**mp.mpf('-.2') for B in range(2, 3000)), 8))
print("2(4.2+101c^2)", mp.nstr(2*(mp.mpf('4.2')+101*c**2), 10), "alpha", mp.nstr(2*q*(mp.mpf('4.2')+c**2*mp.mpf('122.25')), 8))
