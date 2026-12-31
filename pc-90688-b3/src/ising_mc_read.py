"""Reads runs/ising_mc.txt (16 independent runs, L=48, beta=0.22165463) and prints R^5 |G(x)-G(y)|/X_R for spin and energy.
Illustration on the Ising model itself. Not part of any proof. Usage: python3 -I ising_mc_read.py ../runs/ising_mc.txt"""
import sys, numpy as np
a = np.loadtxt(sys.argv[1]); w = a[:, 3]; w = w/w.sum(); n = len(w)
R = [3, 5, 6, 9]
def est(a, w):
    m = w@a[:, 4]; v = w@a[:, 5:]
    G, H, X, Y = v[:8], v[8:16], v[16:20], v[20:24]
    sp = [R[i]**5*(G[2*i]-G[2*i+1])/X[i] for i in range(4)]
    en = [R[i]**5*(H[2*i]-H[2*i+1])/(Y[i]-(2*R[i]+1)**3*m*m) for i in range(4)]
    rs = [R[i]**2*(G[2*i]/G[2*i+1]-1) for i in range(4)]
    return np.array([sp, en, rs])
c = est(a, w); J = np.array([est(np.delete(a, i, 0), np.delete(w, i)/np.delete(w, i).sum()) for i in range(n)])
err = np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0))
print("sweeps", int(a[:, 3].sum()))
for name, x, e in zip(("spin   R^5 dG/X_R", "energy R^5 dG/X_R", "spin   R^2 (G(x)/G(y)-1)"), c, err):
    print(name, " ".join(f"R={r}: {p:.4f}({q:.4f})" for r, p, q in zip(R, x, e)))
