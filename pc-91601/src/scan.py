"""Search for a trapezoid with a visible increase (floating point, not part of any proof).
Usage: python3 -I scan.py PATH_TO_verify.py PROCESSES. Half base 1, half top T, height H.
The second eigenvalue is the minimum over both symmetry classes."""
import sys, importlib.util
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sp = importlib.util.spec_from_file_location('v', sys.argv[1]); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
def one(a):
    T, H = a; o = []
    X = [v.Trap(1, T, H, 9, p, False, 3) for p in (0, 1)]; Y = [v.Trap(1, T, H, 9, p, True, 3) for p in (0, 1)]
    def R(S, al):
        l, m = S[0].solve(al)[0], S[1].solve(al)[0]; return min(l[1], m[0])/l[0], l[1]/m[0]
    R0, g = R(Y, 0); d, al = min((R(X, al)[0]/R0 - 1, al) for al in (20, 25, 30, 45))
    return d, al, T, H, R0, g
if __name__ == '__main__':
    P = [(round(T, 2), round(H, 2)) for T in np.arange(.05, .96, .05) for H in np.arange(1.0, 2.0, .05)]
    with ProcessPoolExecutor(int(sys.argv[2])) as ex: r = sorted(ex.map(one, P, chunksize=8))
    print('R(alpha)/R(Dirichlet)-1, alpha, T, H, Dirichlet ratio, second symmetric / first antisymmetric')
    for x in r[:20]: print(*(f'{float(y):.5f}' for y in x))
