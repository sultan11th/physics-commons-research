"""Direct iteration of a true map f=lambda*exp(z). No boxes, no chain, no code shared with verify.py.
Two different start boxes, two successive returns. With a plateau in |s_n| the second level forgets the start box.
Without a plateau it does not. Usage: python3 -I merging_true_map.py OUTFILE"""
import sys, random, bisect
from multiprocessing import Pool
import mpmath as mp
PREC = 2900
DATA = {}
def setup(kind):
    mp.mp.prec = PREC
    Y = [4.5, 8.0]+([10.0]*190 if kind == "plateau" else [10.0, 1900.0, 1900.0])
    k = [int(mp.ceil(mp.exp(v)/(2*mp.pi))) for v in Y]; n = len(k); T = 2j*mp.pi
    xi = [mp.log(mp.mpf(k[min(i+1, n-1)])/k[0]) for i in range(n)]
    base = list(xi)
    for sweep in range(5000):                  # solve s_{n+1}/s_1 = exp(xi_n) backwards, then fix s_1
        old = xi[0]; l1 = mp.log(1+old/(T*k[0]))
        for i in range(n-2, -1, -1): xi[i] = base[i]+mp.log(1+xi[i+1]/(T*k[i+1]))-l1
        if abs(xi[0]-old) < mp.mpf(2)**(-PREC+40): break
    lam = T*k[0]+xi[0]; s = [mp.mpc(0)]
    for i in range(n-1): s.append(lam*mp.exp(s[-1]))
    b = [mp.mpf(0)]
    for v in s[1:]: b.append(b[-1]+mp.log(abs(v)))
    return lam, s, b
def land(z, lam, s, bf):
    x = -z.real; n = bisect.bisect_left(bf, float(x))
    if n >= len(s): return None
    for _ in range(n+1): z = lam*mp.exp(z)
    return z, float(mp.log(abs(z-s[n]))), n
def job(a):
    kind, x, seed, cnt = a; lam, s, b = DATA[kind]; mp.mp.prec = PREC; bf = [float(v) for v in b]; r = random.Random(seed); out = []
    dev = max(abs(float(mp.log(abs(s[i])))-v) for i, v in ((1, 4.5), (2, 8.0), (3, 10.0)))
    for _ in range(cnt):
        z = mp.mpc(-x+mp.mpf(r.getrandbits(PREC))/2**PREC, 2*mp.pi*r.getrandbits(PREC)/mp.mpf(2)**PREC)
        q = land(z, lam, s, bf)
        if q is None or q[0].real > -26: continue          # second turn must be a left turn past s_3
        q2 = land(q[0], lam, s, bf)
        if q2: out.append((q[1], q2[1]))
    return kind, x, out, dev
def ks(a, b):
    a, b = sorted(a), sorted(b); return max(abs(bisect.bisect_right(a, t)/len(a)-bisect.bisect_right(b, t)/len(b)) for t in a+b)
if __name__ == "__main__":
    jobs = [(kd, x, 1000*i+int(10*x)+(kd == "plateau"), 300) for kd in ("plateau", "jump") for x in (10.5, 11.5) for i in range(7)]
    for kd in ('plateau', 'jump'): DATA[kd] = setup(kd)      # inherited by the forked workers
    D = {}
    with Pool(28) as p:
        for kd, x, o, dev in p.imap_unordered(job, jobs): D.setdefault((kd, x), []).extend(o)
    with open(sys.argv[1], "w") as f:
        for kd in ("plateau", "jump"):
            A, B = D[kd, 10.5], D[kd, 11.5]
            line = "%s: %d and %d samples, KS of first levels %.3f, KS of second levels %.3f, 1%% noise level %.3f" % (
                kd, len(A), len(B), ks([a[0] for a in A], [b[0] for b in B]), ks([a[1] for a in A], [b[1] for b in B]), 1.63*(1/len(A)+1/len(B))**.5)
            print(line); f.write(line+"\n")
