# fixed well v=-c^2 exp(-2r^2/3)/2, all E<0 states filled: beyond-LDA exchange at the exact density of the well
import numpy as np, sys
sys.path.insert(0,sys.argv[1])
from exx import exch
from invert import kin
from scipy.linalg import eigh
U=1/(144*np.pi**3)
def go(c,R=9.,d=2.4):
    n=int(R*max(d*c/np.pi,8)); h=R/n; r=h*np.arange(1,n); T=kin(R,n); v=-.5*c*c*np.exp(-2*r*r/3)
    O=[];l=0;N=0
    while True:
        e,u=eigh(T+np.diag(v+l*(l+1)/(2*r*r)),subset_by_value=(-np.inf,0.))
        if len(e)==0: break
        O.append(u/np.sqrt(h)); N+=(2*l+1)*len(e); l+=1
    E=[]
    for f in (2,3):
        nf=f*n; hf=R/nf; rf=hf*np.arange(1,nf)
        S=2/n*np.sin(np.pi*np.outer(np.arange(1,nf),np.arange(1,n))/nf)@np.sin(np.pi*np.outer(np.arange(1,n),np.arange(1,n))/n)
        x,den=exch(rf,hf,np.array([(S@o)@(S@o).T for o in O])); E.append(x)
    E=E[1]-(E[0]-E[1])/(1.5**4-1)
    lda=-(4*np.pi*rf**2*hf*(6*np.pi**2*den)**(4/3)).sum()/(8*np.pi**3)
    L=np.pi**1.5*(1.5)**2.5*1.5*4/9*c*c      # int |grad k|^2, k=c exp(-r^2/3)
    print(c,N,l-1,E,lda,(E-lda)/(U*L),flush=True)
for c in np.linspace(float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])): go(c)
