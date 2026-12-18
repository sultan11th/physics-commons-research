"""Write query states psi = U^dag g |0> for U = g Rz(alpha) C, and target rows for the 1-D (1e-10) search."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, mpmath as mp
mp.mp.dps = 40
names = sys.argv[3].split(",")
G = [[], [2], [3], [2, 2], [3, 3], [0, 2], [1, 3]]
T = fib.targets()
with open(sys.argv[1], "w") as f, open(sys.argv[1] + ".tags", "w") as ft:
    for n in names:
        U = fib.mat(T[n])
        for gi, g in enumerate(G):
            M, e = fib.eval_word(g)
            gm = fib.mat(fib.to_su2(M, e))
            v = U.H * gm * mp.matrix([[1], [0]])
            f.write("%s %s %s %s\n" % tuple(mp.nstr(x, 20) for x in (v[0].real, v[0].imag, v[1].real, v[1].imag)))
            ft.write("%s %s\n" % (n, "".join(map(str, g)) or "-"))
with open(sys.argv[2], "w") as f:
    for n in names:
        U = T[n]
        f.write("%s %s %s %s\n" % tuple(mp.nstr(x, 20) for x in (U[0].real, U[0].imag, U[1].real, U[1].imag)))
