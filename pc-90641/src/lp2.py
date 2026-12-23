import sys; sys.path.insert(0,sys.argv[1]); from lp import *
Ts=ls(.01,30,9);f=fit3.fam([ls(.05,3,5),ls(.02,3,6)],[(0,.3),(0,.6),(0,1.2),(0,2.4),(2,.5),(2,1.),(2,2.)])
M=mats(Ts,f);r=lp(M,.3,1.);d=-r.ineqlin.marginals;i=np.argsort(-d)[:12];n=len(M[0])
for k in i: print("L" if k<n else "F","z %.5g q %.5g dual %.3g slack %.3g"%(M[0][k%n],M[1][k%n],d[k],r.slack[k]))
print(r.fun)
