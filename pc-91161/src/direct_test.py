"""Direct search for self-contacts of X(t,.) in space. Uses only the tables of A and B, not the chord criterion.
Usage: python3 -I src/direct_test.py DIR_OF_VERIFY K q drift(1 or 0)"""
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, verify as V
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
K,q,dr=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); F=V.Finite(K,q,P=64); A=F.A.copy(); T=len(A)
if not dr:
    f=np.fft.fft(A,axis=0); k=np.abs(np.fft.fftfreq(T,1/T)); f[k<=F.N/2]=0; A=np.real(np.fft.ifft(f,axis=0))
g=np.arange(T+1)/T; a=CubicSpline(g,np.vstack([A,A[:1]]),bc_type='periodic'); nM=V.n*F.M
yy=np.arange(1025)/1024; b0=V.beta(yy); b0[-1]=b0[0]; b=CubicSpline(yy,b0,bc_type='periodic')
X=lambda t,s:(a((t+s)%1)+b((nM*(t-s))%1)/nM)/2
S=np.arange(16*F.N)/(16*F.N); rng=np.random.default_rng(3); cand=[]
def ratio(t,s1,s2):
    h=abs((s1-s2+.5)%1-.5); H=h*F.N; return F.N*np.linalg.norm(X(t,s1)-X(t,s2))/(abs(H-round(H))+F.eps*H+1e-300)
for t in rng.random(150):
    P=X(t,S); pr=cKDTree(P).query_pairs(0.06/F.N,output_type='ndarray')
    if len(pr)==0: continue
    h=np.abs((S[pr[:,0]]-S[pr[:,1]]+.5)%1-.5); pr=pr[h*F.N>.3]
    if len(pr)==0: continue
    d=np.linalg.norm(P[pr[:,0]]-P[pr[:,1]],axis=1)
    for i in np.argsort(d)[:3]: cand.append((ratio(t,S[pr[i,0]],S[pr[i,1]]),t,S[pr[i,0]],S[pr[i,1]]))
cand.sort(); best=(np.inf,)
for c in cand[:40]:
    z0=np.array(c[1:]); r=minimize(lambda z:ratio(*(z0+z/F.N)),np.zeros(3),method='Nelder-Mead',options=dict(initial_simplex=np.vstack([np.zeros(3),.05*np.eye(3)]),maxiter=500,xatol=1e-7,fatol=1e-9))
    if r.fun<best[0]: z=z0+r.x/F.N; best=(r.fun,abs((z[1]-z[2]+.5)%1-.5)*F.N)
print('K',K,'q',q,'drift',dr,'close pairs',len(cand),'min N|X1-X2|/(||H||+eps H) = %.2e at H=%.2f'%best if cand else 'none within 0.06/N')
