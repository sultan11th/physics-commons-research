"""Builds certificate.json: best base-centred monoclinic shapes, rounded to rationals. usage: make_cert.py OUTDIR"""
import sys, json, numpy as np
from fractions import Fraction as F
from scipy.optimize import minimize
out=sys.argv[1]; sys.path.insert(0,out); import verify as v
I=v.IDX
def best(n,m,V):
    def G(p):
        a,b,x=p; M=lambda c:np.array([[a,a/2,x],[a/2,b,x/2],[x,x/2,c]])
        return M((V*V-np.linalg.det(M(0.)))/(a*b-a*a/4))
    def E(p):
        if p[0]<.3 or p[1]<.3 or np.linalg.eigvalsh(G(p))[0]<.1: return 1e3
        q=np.einsum('ij,jk,ik->i',I,G(p),I); return float(np.sum(m*q**(-n/2)-n*q**(-m/2))/(n-m))
    r=min((minimize(E,[1.02,1.02,x],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-14,maxiter=5000)) for x in (-.05,-.1,-.2,-.3,-.4)),key=lambda r:r.fun)
    return G(r.x)/V**(2/3)
def rat(G):
    R=lambda x:F(round(x*100000),100000); a,b,c,x=R(G[0,0]),R(G[1,1]),R(G[2,2]),R(G[0,2])
    return [[str(t) for t in r] for r in ((a,a/2,x),(a/2,b,x/2),(x,x/2,c))]
cert=[]
for n,m,a,b,step in ((24,12,8720,8880,5),(48,24,8035,8645,20)):
    rows=[]; stack=[(F(k,10000),F(min(k+step,b),10000)) for k in range(a,b,step)][::-1]
    while stack:
        l,h=stack.pop(); g=rat(best(n,m,float(l+h)/2)); r=v.check_row(m,l,h,g)
        print(n,m,float(l),float(h),r,flush=True)
        if r[0]: rows.append(dict(V=[str(l),str(h)],gram=g))
        elif h-l>F(1,30000): stack+=[((l+h)/2,h),(l,(l+h)/2)]
        else: sys.exit('fail')
    cert.append(dict(n=n,m=m,V=[str(F(a,10000)),str(F(b,10000))],rows=rows))
json.dump(cert,open(out+'/certificate.json','w'),indent=0)
