# independent O(4) order-d^2 flow by brute force: scalar propagators, 2D quadrature at finite external momentum, finite differences
import numpy as np
from math import pi
def bf(v,eta,alpha=2.,N=4,nq=90,nm=40,qmax=6.):
    mu,q,t,z1,y0=v
    V1=lambda x:mu+2*q*x+3*t*x*x; V2=lambda x:2*q+6*t*x; V3=6*t
    Z=lambda x:1+z1*x
    r=lambda s:alpha*s/np.expm1(s)
    dr=lambda s:alpha*(np.expm1(s)-s*np.exp(s))/np.expm1(s)**2
    a,w=np.polynomial.legendre.leggauss(nq); Q=(a+1)*qmax/2; w=w*qmax/2*Q**2/(4*pi**2)
    m,wm=np.polynomial.legendre.leggauss(nm)
    q_,m_=np.meshgrid(Q,m,indexing='ij'); W=np.outer(w,wm); s=q_**2; Rd=(2-eta)*r(s)-2*s*dr(s)
    def props(s,x):
        gt=1/(Z(x)*s+r(s)+V1(x)); gl=1/((Z(x)+2*x*y0)*s+r(s)+V1(x)+2*x*V2(x)); return gt,gl
    def pot(x): gt,gl=props(s,x); return .5*(W*Rd*((N-1)*gt+gl)).sum()
    # potential Taylor coefficients by a complex circle
    n=16; rad=.05; xs=rad*np.exp(2j*pi*np.arange(n)/n); f=np.array([pot(x) for x in xs]); co=[(f*xs**-k).mean().real for k in range(4)]
    # two-point function of transverse and longitudinal modes, background phi e_1, L=V+Z(dL)^2/2+y0(L.dL)^2/2
    def G2(p,phi):
        x=phi**2/2; gt,gl=props(s,x); s2=s+2*q_*m_*p+p*p; ht,hl=props(s2,x)
        pq=p*q_*m_; pr=-p*p-pq; qr=-s-pq
        zp=z1*phi; y=y0*phi                       # Z_{ab,c}: Z'phi_c d_ab + y0(d_ac phi_b+phi_a d_bc)
        # vertices (a;c(q),d(r)); T=transverse
        def V(a,c,d):
            kd=lambda i,j:float(i==j); ph=lambda i:phi if i==0 else 0.
            pot3=V2(x)*(kd(a,c)*ph(d)+kd(a,d)*ph(c)+kd(c,d)*ph(a))+V3*ph(a)*ph(c)*ph(d)
            zc=lambda i,j,k:z1*ph(k)*kd(i,j)+y0*(kd(i,k)*ph(j)+ph(i)*kd(j,k))
            return pot3-(zc(a,c,d)*pq+zc(a,d,c)*pr+zc(c,d,a)*qr)
        g=[gl]+[gt]*(N-1); h=[hl]+[ht]*(N-1); out=[]
        for a in (0,1):
            b=sum((W*Rd*g[c]**2*h[d]*V(a,c,d)**2).sum() for c in range(N) for d in range(N) if a in (c,d) or c==d)
            # tadpole p^2 part: Z_{aa,cc} p^2 , Z_{ab,cd}=z1 d_ab d_cd + y0(d_ac d_bd + d_ad d_bc)
            tad=sum((W*Rd*g[c]**2).sum()*(z1+2*y0*(a==c)) for c in range(N))*p*p
            out.append(b-.5*tad)                   # momentum independent tadpoles drop in the difference below
        return np.array(out)
    def Zf(phi):
        d=lambda p:(G2(p,phi)-G2(1e-9,phi))/p**2
        h=.12; a,b,c=d(h),d(h/2),d(h/4); a1=(4*b-a)/3;b1=(4*c-b)/3; return (16*b1-a1)/15
    z0=Zf(0.); h=.04; A=(Zf(h)-z0)/h**2; B=(Zf(h/2)-z0)/(h/2)**2; C=(4*B-A)/3   # coefficients of phi^2
    # Z_T = z1 phi^2/2 , Z_L-Z_T = y0 phi^2
    return co[1],co[2],co[3],z0[1],2*C[1],C[0]-C[1]
if __name__=='__main__':
    print(bf([-0.49609224,1.78331501,2.19132166,0.1069945,0.30948333],0.0436988599))
    print(bf([-0.3,1.1,2.0,0.3,-0.2],0.1))
