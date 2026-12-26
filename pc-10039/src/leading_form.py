"""Lowest eigenvalue of the leading form B_al(f) = int nu f_p^2 - 2 al nu^2 f^2 relative to int f_p^2+f^2,
on even-even functions with zero mean on every circle and zero wall values. (Numerical illustration of Lemma 4.)"""
import sys, numpy as np
from scipy.special import eval_jacobi
from scipy.linalg import eigh
def rad(n,m,r):
    k=(n-m)//2; z=2*r*r-1; p=eval_jacobi(k,0,m,z); d=.5*(k+m+1)*eval_jacobi(k-1,1,m+1,z) if k else 0*r
    return r**m*p, m*r**(m-1)*p+r**m*d*4*r
def low(al,N,parity='ee'):
    g,w=np.polynomial.legendre.leggauss(N+10); r=(g+1)/2; w=w/2
    nt=2*N+20; t=(np.arange(nt)+.5)*2*np.pi/nt
    R,T=np.meshgrid(r,t,indexing='ij'); W=(w[:,None]*R*2*np.pi/nt).ravel(); R=R.ravel(); T=T.ravel()
    V=[];Vp=[]
    for m in (range(2,N+1,2) if parity=='ee' else range(1,N+1,2)):
        v0,d0=rad(m,m,R)
        for n in range(m+2,N+1,2):
            v,d=rad(n,m,R); v=v-v0; d=d-d0
            V.append(v*np.cos(m*T)); Vp.append(d*np.sin(T)*np.cos(m*T)-v/R*m*np.sin(m*T)*np.cos(T))
    V=np.array(V);Vp=np.array(Vp); nu=1/(1-al+al*R*R)
    A=(Vp*(W*nu))@Vp.T-(V*(W*2*al*nu**2))@V.T; B=(Vp*W)@Vp.T+(V*W)@V.T
    return eigh(A,B,eigvals_only=True,subset_by_index=[0,1])
if __name__=='__main__':
    for al in (0.,.25,.5,.55,.6,.7):
        print(al,[np.round(low(al,N),4).tolist() for N in (16,28,44)],'odd',np.round(low(al,28,'oe'),4).tolist())
