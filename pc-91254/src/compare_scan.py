import sys,re; sys.path.insert(0,'.')
from verify import *
F=Fit('kernel_fit.json');C=Cert(F,certify_kernels(F)); n=bad=0; w=[0,0]
for l in open('runs/collocation_scan.log'):
    m=re.match(r"L=\s*([\d.]+) T=([\d.]+) gam=(\S+) D=(\S+)",l)
    if not m: continue
    L,T,g=float(m[1]),float(m[2]),float(m[3])
    if not .26<L<2500: continue
    g0,g1,lo,hi=C.gamma(L); n+=1
    # the log prints L with 3 decimals, so allow |dL|<=6e-4 through the derivatives (relative change <= 2 dL/L, or 2 dL for short tubes)
    tol=2*6e-4/max(L,1); 
    if not (2*lo*(1-tol)<=T<=2*hi*(1+tol) and g0*(1-tol)<=g<=g1*(1+tol)): bad+=1; print("off",L,T/2/lo-1,g/g0-1)
print("compared",n,"bad",bad)
for L in (.55,8.,3e4): print(L,test_residual(C,L,F))
