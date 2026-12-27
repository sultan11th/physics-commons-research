"""Radial maximizer of the scale-invariant quotient C/G at Z=1. y=log r, g=log(r u), psi=r*phi.
g''+g'^2-g'+k e^g psi=0, psi''-psi'=(4/(3 pi)) e^{3g}, k=1/(2 pi^2 I) unknown, normalization g(-20)=-20.
Right end: slow manifold g'=k e^g psi (up to second order), psi'=-(4/(3 pi)) e^{3g}."""
import numpy as np, sys
from scipy.linalg import solve_banded
C3=4/(3*np.pi)
def solve(Y,n1,n2,A=8.):
    u=np.linspace(0,1,n2); x=A*(np.exp(u*np.log(1+Y/A))-1); h=np.concatenate([np.full(n1,20./n1),np.diff(x)]); y=np.concatenate([np.linspace(-20,0,n1,endpoint=False),x])
    n=len(y); hm,hp=h[:-1],h[1:]; r=np.exp(np.minimum(y,300)); g=y-np.where(y<300,np.log1p(r/3),y-np.log(3))-np.log1p(np.maximum(y,0)*.5); g=g-g[0]-20; q=(1+0*y)/(1+r/3)-.46*r/(3+r); k=1.265
    def D(v):
        a=(v[1:-1]-v[:-2])/hm; b=(v[2:]-v[1:-1])/hp; return (a*hp+b*hm)/(hm+hp),2*(b-a)/(hm+hp)
    def res(g,q,k):
        g1,g2=D(g); q1,q2=D(q); R=np.zeros((n,2),dtype=np.result_type(g,q,k,float)); e=np.exp(g)
        R[1:-1,0]=g2+g1*g1-g1+k*e[1:-1]*q[1:-1]; R[1:-1,1]=q2-q1-C3*e[1:-1]**3
        R[0,0]=(g[1]-g[0])/h[0]-1; R[0,1]=(q[1]-q[0])/h[0]-((q[0]+q[1])/2-1)
        gm=np.exp((g[-1]+g[-2])/2); qm=(q[-1]+q[-2])/2; z=k*gm*qm
        R[-1,0]=(g[-1]-g[-2])/h[-1]-(z+2*z*z); R[-1,1]=(q[-1]-q[-2])/h[-1]+C3*gm**3
        return R.ravel()
    for it in range(200):
        ab=np.zeros((7,2*n)); R=res(g,q,k)
        for c in range(3):
            j=np.arange(c,n,3)
            for v in range(2):
                gg=g.astype(complex); qq=q.astype(complex); (gg if v==0 else qq)[c::3]+=1e-30j
                J=res(gg,qq,k).imag/1e-30
                for di in (-1,0,1):
                    i=j+di; ok=(i>=0)&(i<n)
                    for w in range(2): row=2*i[ok]+w; col=2*j[ok]+v; ab[3+row-col,col]=J[row]
        X=solve_banded((3,3),ab,np.column_stack([-R,-res(g,q,k+1e-30j).imag/1e-30])); dk=(-(g[0]+20)-X[0,0])/X[0,1]; d=X[:,0]+dk*X[:,1]
        m=max(np.abs(d).max(),abs(dk)); t=min(1,.5/m); g=g+t*d[::2]; q=q+t*d[1::2]; k+=t*dk
        if t==1 and m<1e-9: break
    else: return None
    T=lambda f:float(np.sum(h*(f[1:]+f[:-1])/2)); e=np.exp(g); w=np.exp(-y); gp=np.gradient(g,y)
    Aa=T(C3*e**3*w); Dd=.5*T(C3*e**3*w*(1-q)); G=4*np.pi*T((gp-1)**2*e**2*w)
    Qt=-q[-1]; tail=C3*e[-1]**2/(2*k*Qt)
    return dict(y=y,g=g,q=q,k=k,I=1/(2*np.pi**2*k),A=Aa,D=Dd,G=G,N_end=1-q[-1],N=1-q[-1]+tail,Nquad=T(C3*e**3)+tail,wend=e[-1])
if __name__=='__main__':
    for Y in (30,100,1e3,1e4):
        for m in (1,2,4):
            s=solve(Y,1000*m,2000*m)
            if s is None: print(Y,m,'no'); continue
            print('Y %g m %d k %.7f I %.7f (A-D)/G %.7f A/D %.6f N %.7f Nquad %.7f w_end %.2e'%(Y,m,s['k'],s['I'],(s['A']-s['D'])/s['G'],s['A']/s['D'],s['N'],s['Nquad'],s['wend']),flush=True)
