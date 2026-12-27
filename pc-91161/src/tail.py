"""Size of the two factors at high harmonics by distance of the direction from each tangent image.
Usage: python3 -I src/tail.py DIR_OF_VERIFY u_index log2_grid directions l1,l2,... (a grid that is too coarse gives aliasing)"""
import sys; sys.path.insert(0,sys.argv[1]); a=sys.argv[2:]; sys.argv=sys.argv[:1]
import numpy as np, verify as V
iu,lg=int(a[0]),int(a[1]); L=V.L; NP=2**lg; lam,w=L.tilt(np.zeros((L.NU,3)))
def prim(G): return np.fft.irfft(V.primitive(np.fft.rfft(G,axis=0)/NP)*NP,NP,axis=0)
def series(F,N): return np.fft.irfft(np.concatenate([F,np.zeros((N//2+1-len(F),3),complex)])*N,N,axis=0)
# alpha: integrate in theta directly (theta grid is uniform, phase p(theta)), so no inversion of p is needed
NT=L.NT; f=np.fft.rfft(w[iu]*NT)/NT; fc=np.fft.rfft(L.c[iu],axis=0)/NT
up=lambda F:np.fft.irfft(np.concatenate([F,np.zeros(NP//2+1-len(F),complex)])*NP,NP)
rho=up(f); c=np.stack([up(fc[:,k]) for k in range(3)],1); g=np.fft.rfft(rho)/NP; g=g*1; k=np.arange(len(g)); k[0]=1; q=g/(2j*np.pi*k); q[0]=0; t=np.arange(NP)/NP
p=t+np.fft.irfft(q*NP,NP); al=prim(c*rho[:,None])
# beta: same, in the curve parameter
v=V.beta_d(V.CB)(t); sp=np.linalg.norm(v,axis=1); Lb=sp.mean(); r2=sp/Lb; h=np.fft.rfft(r2)/NP; q=h/(2j*np.pi*k); q[0]=0; y=t+np.fft.irfft(q*NP,NP); be=prim(v/Lb); 
om=V.sphere(int(a[2])); chi=np.linspace(-L.chim,L.chim,2001); arc=np.stack([np.sin(chi),0*chi,np.cos(chi)],-1)
da=np.sqrt(np.maximum(0,2-2*np.array([(L.c[iu]@o).max() for o in om]))); db=np.sqrt(np.maximum(0,2-2*(om@arc.T).max(1)))
print('u',iu,'rho max %.1f min %.1e'%(rho.max(),rho.min()),'speed err',abs(np.linalg.norm(c,axis=1)-1).max())
for l in map(int,a[3].split(',')):
    La=l*V.n
    if 2*La>NP//4: break
    A=[];B=[]
    for o in om:
        A.append(np.linalg.norm(np.exp(2j*np.pi*La*(p-al@o))@(c*rho[:,None]))/NP); B.append(np.linalg.norm(np.exp(2j*np.pi*l*(y-be@o))@(v/Lb))/NP)
    A=np.array(A);B=np.array(B); far=lambda x,d,lo,hi:'%.0e'%x[(d>lo)&(d<=hi)].max() if ((d>lo)&(d<=hi)).any() else '-'
    print('l',l,'L',La,'max min %.1e'%np.minimum(A,B).max(),'max prod*L^2 %.1e'%(A*B*La**2).max(),'| |I_a| by distance .1-.3 .3-.6 .6-2:',far(A,da,.1,.3),far(A,da,.3,.6),far(A,da,.6,2),'| |I_b|:',far(B,db,.1,.3),far(B,db,.3,.6),far(B,db,.6,2),flush=True)
