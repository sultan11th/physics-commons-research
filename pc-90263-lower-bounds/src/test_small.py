"""Small tests of lbcore: brute force vs lattice enumerator, timing."""
import sys, time, itertools
sys.path.insert(0, sys.argv[1])
import mpmath as mp
import numpy as np
import lbcore as C

OM = mp.exp(1j * mp.pi / 5)
OM3 = mp.exp(3j * mp.pi / 5)


def val(u, v):
    return C.zp_val(u) + C.zp_val(v) * OM


def gval(u, v):
    return C.zp_gval(u) + C.zp_gval(v) * OM3


def brute(z, delta, N, B):
    pts = set()
    for u0, u1, v0, v1 in itertools.product(range(-B, B + 1), repeat=4):
        u, v = (u0, u1), (v0, v1)
        if abs(val(u, v) - z) <= delta and abs(gval(u, v)) <= N:
            pts.add((u, v))
    return pts


def lattice(z, delta, N):
    vlist = C.grid1d_exact((mp.im(z) - delta) / C.S1, (mp.im(z) + delta) / C.S1, -N / C.S3, N / C.S3)
    pts = set()
    for v in vlist:
        vr = C.zp_val(v); gv = C.zp_gval(v)
        y = vr * C.S1 - mp.im(z); Y = gv * C.S3
        if abs(y) > delta or abs(Y) > N:
            continue
        h = mp.sqrt(delta ** 2 - y ** 2); H = mp.sqrt(N ** 2 - Y ** 2)
        cu = mp.re(z) - vr * C.PHI / 2; cg = gv * C.TAU / 2
        for u in C.grid1d_exact(cu - h, cu + h, cg - H, cg + H):
            if abs(val(u, v) - z) <= delta and abs(gval(u, v)) <= N:
                pts.add((u, v))
    return pts


mp.mp.dps = 30
ok = True
for (z, d, N, B) in [(mp.mpc(0.3, 0.2), mp.mpf(0.7), mp.mpf(4), 6), (mp.mpc(-0.5, 0.9), mp.mpf(0.35), mp.mpf(6), 7),
                     (mp.mpc(0.1, -0.4), mp.mpf(0.05), mp.mpf(5), 10)]:
    t = time.time()
    b = brute(z, d, N, B)
    l = lattice(z, d, N)
    cnt, hs, _ = C.enum_list(z, d, N, 'a')
    print("brute", len(b), "lattice", len(l), "enum_list count", cnt, "equal", b == l, "time", round(time.time() - t, 1))
    ok &= (b == l)
mp.mp.dps = 50
print("SMALL_OK", ok)
