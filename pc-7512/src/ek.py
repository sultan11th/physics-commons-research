import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np, itertools
from setup2 import setup
from lb import cop
def EK(d,K,kj,S,sub,NP=24,parts=False):
    a,c,w,g,om,h,hp=[v[sub][:,None] if np.ndim(v) else v for v in S]
    t=1-2*a; al=(d-1)/om; G=-(hp-2*d*g*h); u=1+2*a*g; v=1-2*c*g; e=t+4*a*c*g
    LH=K-al*c*h; LJ=K+al*a*h; CT=K*d*(d-1)*g*g-al/2*G
    gp=None
    # gamma' : gamma=(c^b-a^b)/(2S), S'=(1+b)(a^b-c^b) = -2(1+b) gamma S -> gamma' = -(b/2)(c^{b-1}+a^{b-1})/S + 2(1+b)gamma^2
    b_=1/(d-1); SS=a**(1+b_)+c**(1+b_)
    gp=-(b_/2)*(c**(b_-1)+a**(b_-1))/SS+2*(1+b_)*g*g
    j=4*kj*g*g; jp=8*kj*g*gp
    ph=(np.linspace(0,1,NP+1)[None,:])**2; P=a*c*ph; B=np.sqrt(np.maximum(a*c-P,0)); sP=np.sqrt(P)
    D=jp-(2*d+4)*g*j
    M=np.zeros(P.shape+(4,4))
    M[...,0,0]=-4*CT/d**2+j*e+D*(2/d)*B*B
    M[...,1,1]=LH; M[...,2,2]=LJ; M[...,3,3]=-CT
    M[...,0,1]=-j*B*np.sqrt(c); M[...,0,2]=-j*B*np.sqrt(a); M[...,0,3]=-np.abs(D)*sP*B/2
    M=M+np.swapaxes(np.triu(M,1),-1,-2)
    kH=np.sqrt(d/(4*(d-1)*a))*u; kJ=np.sqrt(d/(4*(d-1)*c))*v
    Tm=np.zeros(P.shape+(4,4)); 
    for i in range(4): Tm[...,i,i]=1
    Tm[...,1,3]=kH; Tm[...,2,3]=kJ
    N=np.swapaxes(Tm,-1,-2)@M@Tm
    Dg=np.sqrt(np.maximum(np.abs(np.diagonal(N,axis1=-2,axis2=-1)),1e-300))
    return a[:,0],P,N/(Dg[...,:,None]*Dg[...,None,:])
def Kof(d,x): # x = d*log M
    if abs(x)<1e-9: return d/2
    return np.expm1(-x/d)/np.expm1(-2*x/d**2)
if __name__=="__main__":
    for d in map(int,sys.argv[2:]):
        S=setup(d); a=S[0]; n=len(a); sub=np.unique(np.concatenate([np.arange(1,n,6),[n-1]])); sub=sub[a[sub]>1e-300]
        for x in (-.3,0,.3,.55):
            K=Kof(d,x); r=[]
            for s in (1.,.9,.8,.6,.4):
                kj=s*(K-1.5); A,P,N=EK(d,K,kj,S,sub); m=cop(N); i=np.unravel_index(m.argmin(),m.shape)
                r.append(f"{s}:{m.min():.3f}@g{d*S[3][sub][i[0]]:.2f},{P[i]/A[i[0]]:.2f}")
            print(d,x,round(K-d/2,3),'  '.join(r),flush=True)
