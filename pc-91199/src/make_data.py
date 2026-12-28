# Writes design.txt (physical units, exact) and certificate.txt (integers) from the search output.
# usage: make_data.py lower_design.txt CERT_7_4.5.npz outdir
import sys, numpy as np
from fractions import Fraction as Fr
from math import lcm, gcd
KN = [Fr(0), Fr(16,21), Fr(17,21), Fr(1)]; BA = {'A':1,'B':4,'C':16}
def phys(t):
    i = min(int(t), 2); return KN[i]+(t-i)*(KN[i+1]-KN[i])
R = []
for l in open(sys.argv[1]):
    a, *x = l.split(); x = [Fr(c) for c in x]; R.append((a, *[phys(t) for t in x[:4]], x[4]/BA[a]))
m = lcm(*[r[5].denominator for r in R]); g = [int(r[5]*m) for r in R]; d = gcd(*g)
with open(sys.argv[3]+'/design.txt', 'w') as f:
    f.write('# material, theta_plus and theta_minus of end 1, theta_plus and theta_minus of end 2, geometry factor (integer)\n')
    for r, w in zip(R, g): f.write(' '.join([r[0], *map(str, r[1:5]), str(w//d)])+'\n')
z = np.load(sys.argv[2])['z']; n = 7; M = 6*n+1
with open(sys.argv[3]+'/certificate.txt', 'w') as f:
    f.write('# n=7 squares per band. Control net times 10^7. First 43 lines F, next 43 lines G. Row i, column j: node (i/14, j/14).\n')
    for c in (0, 1):
        for i in range(M): f.write(' '.join(str(int(round(z[c*M*M+i*M+j]*10**7))) for j in range(M))+'\n')
