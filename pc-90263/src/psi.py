import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fib, mpmath as mp
mp.mp.dps = 40
T = fib.targets()
args = []
for n in sys.argv[1:]:
    U = T[n]
    p0, p1 = mp.conj(U[0]), mp.conj(U[1])
    args += [mp.nstr(p0.real, 20), mp.nstr(p0.imag, 20), mp.nstr(p1.real, 20), mp.nstr(p1.imag, 20)]
print(" ".join(args))
