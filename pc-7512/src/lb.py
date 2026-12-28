import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np, itertools
from scal import setup
def forms(d,K,mr,NP=40,sub=None):
    a,c,w,g,om,h,hp=setup(d)
    idx=np.unique(np.concatenate([np.linspace(1,30000,150).astype(int),np.linspace(30000,150000,120).astype(int)]))
    a,c,w,g,h,hp=[v[idx][:,None] for v in (a,c,w,g,h,hp)]
    ph=np.sin(np.linspace(0,1,NP+1)*np.pi/2)[None,:]**2; P=a*c*ph; b=np.sqrt(a*c-P)
    t=1-2*a; G=-(hp-2*d*g*h); u=1+2*a*g; v=1-2*c*g
    kH=np.sqrt(d/(4*(d-1)*a))*u; kJ=np.sqrt(d/(4*(d-1)*c))*v
    def lb(LH,LJ,CT,m):   # LH p^2+LJ q^2 - CT*(x^2+4P/d^2)+ m S1lower ; variables (w=sqrtP,p,q,x)
        o=np.ones_like(P); sP=np.sqrt(P); m=m*o
        M=np.zeros(P.shape+(4,4))
        CP=-4*CT/d**2+m*(2*(d-1)/d)*(2*g*t-8*a*c*g*g/d+8*g*g*P*(d+1)/d)
        M[...,0,0]=CP
        M[...,1,1]=LH-2*m*P; M[...,2,2]=LJ-2*m*P
        M[...,3,3]=-CT+m*4*(d+1)*g*g*P
        M[...,1,2]=-m*sP
        RX=m*(d+2)*g; RB=m*(2*(d-2)/d)*g*b
        M[...,1,3]=-RX*sP*np.sqrt(c); M[...,2,3]=-RX*sP*np.sqrt(a)
        M[...,0,1]=-RB*np.sqrt(c); M[...,0,2]=-RB*np.sqrt(a)
        M[...,0,3]=-m*(4/d)*(d-2)*(d+1)*g*g*b*sP
        M=(M+np.swapaxes(np.triu(M,1),-1,-2))
        # substitute p=kH x+p', q=kJ x+q'
        Tm=np.zeros(P.shape+(4,4)); 
        for i in range(4): Tm[...,i,i]=1
        Tm[...,1,3]=kH; Tm[...,2,3]=kJ
        N=np.swapaxes(Tm,-1,-2)@M@Tm
        D=np.sqrt(np.maximum(np.abs(np.diagonal(N,axis1=-2,axis2=-1)),1e-300))
        return N/(D[...,:,None]*D[...,None,:])
    al=(d-1)/om
    N2=lb(K-al*c*h,K+al*a*h,-al/2*G+K*d*(d-1)*g*g,mr*K)
    N1=lb(1.,1.,d*(d-1)*g*g,.5)
    return a[:,0],P,N1,N2
def cop(N):
    best=np.full(N.shape[:2],9.)
    for r in (1,2,3,4):
        for S in itertools.combinations(range(4),r):
            s=N[...,S,:][...,:,S]; ev,V=np.linalg.eigh(s)
            pos=(V>=-1e-12).all(-2)|(V<=1e-12).all(-2)
            best=np.minimum(best,np.where(pos,ev,9.).min(-1))
    return best
if __name__=="__main__":
    d=int(sys.argv[2])
    out=[]
    for k0 in (.1,.2,.3,.4,.5):
        for mr in (.5,.4,.3,.6):
            a,P,N1,N2=forms(d,d/2-k0,mr); m2=cop(N2); i=np.unravel_index(m2.argmin(),m2.shape)
            out.append(f"{k0},{mr}:{m2.min():.3f}@a={a[i[0]]:.3g},P/ac={P[i]/(a[i[0]]*(1-a[i[0]])):.2f}")
    m1=cop(N1);i=np.unravel_index(m1.argmin(),m1.shape)
    print(d,'I1',m1.min(),a[i[0]],P[i],'\n  ','\n   '.join('  '.join(out[j:j+4]) for j in range(0,len(out),4)))
