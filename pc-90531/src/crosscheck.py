"""Independent floating-point check on the full 36-dimensional two-copy space. usage: crosscheck.py SRC_DIR OUT_DIR"""
import sys, json; sys.path[:0]=[sys.argv[1],sys.argv[2]]
import numpy as np, verify as v
from fns import f_nh
fl=lambda M:np.array([[float(x) for x in r] for r in M]); S,D1,D2=map(fl,(v.S,v.D1,v.D2)); K=np.kron
c=json.load(open(sys.argv[2]+'/cert_two_copies.json')); X=[np.zeros((36,36)) for _ in range(2)]; nh=0; a=np.array(c['a'])
R2=K(S,S); G=[K(D,S)+K(S,D) for D in (D1,D2)]
for sg,z in zip((1,-1),c['sectors']):
    V=[]
    for i in range(6):
        for j in range(i,6):
            if i==j and sg<0: continue
            M=np.zeros((6,6)); M[i,j]+=1; M[j,i]+=sg; V.append(M.ravel()/np.linalg.norm(M))
    V=np.array(V); n=len(V)
    for k in range(2):
        M=np.zeros((n,n)); M[np.triu_indices(n)]=z['X%d'%(k+1)]; X[k]+=V.T@(M+np.triu(M,1).T)@V
w,U=np.linalg.eigh(X[0]+.37*X[1]); x=np.array([np.einsum('ik,ij,jk->k',U,M,U) for M in X])
print('min spectral spacing',np.diff(w).min(),'joint diagonal defect',max(abs(U.T@M@U-np.diag(q)).max() for M,q in zip(X,x)))
pr=np.einsum('ik,ij,jk->k',U,R2,U); dp=np.array([np.einsum('ik,ij,jk->k',U,M,U) for M in G])
print('min prob',pr.min(),'sum',pr.sum(),'mean',x@pr,'bias matrix',(x@dp.T).round(12).tolist())
print('trace of covariance of the projective measurement',np.sum(pr*x**2),' trace of its inverse Fisher matrix',np.trace(np.linalg.inv((dp/pr)@dp.T)),' a11+a22',np.trace(a))
o=np.kron(S,np.eye(6))+np.kron(np.eye(6),S); L=[np.linalg.solve(o,2*D.ravel()).reshape(6,6) for D in (D1,D2)]
F=np.array([[np.sum(S*(p@q+q@p))/2 for q in L] for p in L]); print('SLD bound, one and two copies',np.trace(np.linalg.inv(F)),np.trace(np.linalg.inv(F))/2)
# NH side by smooth maximisation of the concave Nagaoka function at the multiplier a, no use of the certificate
import itertools
idxB,idxA=[0,1],[2,3,4,5]; tot=0
def sec(vecs):
    V=np.array(vecs); r,t1,t2=(V@M@V.T for M in (R2,G[0],G[1])); return f_nh(a[0,0]*t1+a[0,1]*t2,a[1,0]*t1+a[1,1]*t2,r,eps=(1e-3,1e-5,1e-7,1e-9))[0]
e=np.eye(6); np.random.seed(0)
tot+=2*sec([K(e[i],e[j]) for i in idxB for j in idxA])
for I in (idxB,idxA):
    tot+=sec([(K(e[i],e[j])+K(e[j],e[i]))/(2 if i==j else 2**.5) for i in I for j in I if i<=j]); tot+=sec([(K(e[i],e[j])-K(e[j],e[i]))/2**.5 for i in I for j in I if i<j])
print('NH value from direct maximisation: 2 tr a - f(a) =',2*np.trace(a)-tot)
