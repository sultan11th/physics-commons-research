# exact exchange of closed-shell radial wells, one spin channel, H=-Lap/2+v(r), all states with E<mu filled
import numpy as np, sys
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import eigh
def solve(vf,mu,R,n):
    h=R/n; r=h*np.arange(1,n); i=np.arange(1,n)
    d=i[:,None]-i[None,:]; s=i[:,None]+i[None,:]
    with np.errstate(divide='ignore'):
        T=(np.pi/R)**2/4*(-1.)**d*(1/np.sin(np.pi*d/(2*n))**2-1/np.sin(np.pi*s/(2*n))**2)
    T[np.diag_indices(n-1)]=(np.pi/R)**2/4*((2*n*n+1)/3-1/np.sin(np.pi*i/n)**2)
    g=[];N=0;l=0;top=-1e9;low=1e9
    while True:
        e,u=eigh(T+np.diag(vf(r)+l*(l+1)/(2*r*r)))
        k=int((e<mu).sum()); low=min(low,e[k])
        if k==0: break
        top=max(top,e[k-1]); u=u[:,:k]/np.sqrt(h); g.append(u@u.T); N+=k*(2*l+1); l+=1
    return r,h,np.array(g),N,top,low
def exch(r,h,g):
    lm=len(g)-1; x,w=leggauss(2*lm+2); P=legvander(x,2*lm); L=np.arange(2*lm+1)
    c=(2*np.arange(lm+1)+1)/(4*np.pi)
    A=P[:,:lm+1]*c           # nodes x l
    B=(P*w[:,None]).T        # L x nodes : f_L=int P_L F^2 dx
    tot=0.;n=len(r)
    for i in range(n):
        F=(A@g[:,i,:i+1])**2            # r'<=r
        f=B@F                            # L x r'
        q=(r[:i+1]/r[i])
        K=(f*np.exp(np.outer(L,np.log(q)))).sum(0)/r[i]
        tot+=2*K[:-1].sum()+K[-1]
    n0=(g[:,np.arange(n),np.arange(n)]*c[:,None]).sum(0)   # r^2 * density
    tot*=8*np.pi**2*h*h
    # kink correction: trapezoid error h^2/12 * jump of slope in r' ; jump of kernel slope = -(2L+1)/r^2, sum_L (2L+1) f_L = 2 F(1)^2
    tot+= -8*np.pi**2*h*h/12*h*(2*n0**2/r**2).sum()
    return -tot/2, n0/r**2
def lda(r,h,den):
    k=(6*np.pi**2*den)**(1/3); W=4*np.pi*r*r*h
    # derivative of k by 4th-order differences
    kk=np.gradient(np.log(k),h,edge_order=2)*k
    return -(W*k**4).sum()/(8*np.pi**3), (W*kk**2).sum()
if __name__=="__main__":
    U=1/(144*np.pi**3)
    kind=sys.argv[1]
    for a in sys.argv[4:]:
        c=float(a);R=float(sys.argv[2]);n=int(float(sys.argv[3])*R)
        if kind=='gauss': vf=lambda r:-.5*c*c*np.exp(-2*r*r/3); mu=0.
        if kind=='trap': vf=lambda r:.5*r*r; mu=c+1.
        r,h,g,N,top,low=solve(vf,mu,R,n)
        E,den=exch(r,h,g); D,G=lda(r,h,den)
        print(kind,c,'R',R,'n',n,'N',N,'lmax',len(g)-1,'gap %.3f %.3f'%(top,low),'Ex %.6f LDA %.6f'%(E,D),'G/c2 %.5f'%(G/c**2),'coef %.4f'%((E-D)/(U*G)),flush=True)
        if kind=='trap':
            gm=.5772156649;c3=6*np.log(2)+gm+47/6
            print(' formula',-(1/np.pi**2)*(64*2**(2/3)*3**(1/6)/35*N**(7/6)+(5*np.log(6*N)+15*c3-176)/(30*3**.5)*N**.5))
