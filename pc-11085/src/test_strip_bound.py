# Lemma 11: the policy functions on the complex strip against the bounds C w_S(x-tau) and 2 C Phi(-(x-tau)/S)
import sys,json,math; sys.path.insert(0,'..'); import numpy as np, verify as v
from scipy.special import wofz
def Ph(z): z=np.asarray(z,complex); u=-z/math.sqrt(2); e=np.where(u.real>=0,np.exp(-u*u)*wofz(1j*u),2-np.exp(-u*u)*wofz(-1j*u)); return e/2
def ph(z): return np.exp(-z*z/2)/math.sqrt(2*math.pi)
def w(z,s): return s*ph(z/s)-z*Ph(-z/s)
k=sys.argv[1]; c=json.load(open('../certificate.json'))['policies'][k]; D=list(c['D'])+[0.]; b,s=c['b'],c['s']; L=len(b); th=.25; y=th*min(s); ths=math.exp(th*th/2); S=math.sqrt(D[0]+max(s)**2)
C=[0]*(L+1); C[L]=math.exp(y*y/2/D[L-1])
for l in range(L-1,-1,-1): C[l]=b[l]*ths+(1+.8*th*ths*b[l]+1e-8)*C[l+1]
h=2*math.pi*y/40; X=np.arange(-14,14,h); xs=X[::max(1,len(X)//500)]; r1=r2=0; m=mp=None; tau=0
for l in range(L-1,-1,-1):
    sd=math.sqrt(D[l]-D[l+1]); tau+=b[l]*y*th
    def ev(z,m=m,mp=mp,l=l,sd=sd):
        be=b[l]*w(z,s[l]); bp=-b[l]*Ph(-z/s[l]); q=z+be
        if l==L-1: return -be-w(q,sd),-bp+(1+bp)*Ph(-q/sd)
        o=np.zeros((2,len(z)),complex)
        for i in range(0,len(z),400):
            G=ph((X[None,:]-q[i:i+400,None])/sd)*h/sd; o[0,i:i+400]=G@m; o[1,i:i+400]=G@mp
        return o[0]-be,-bp+(1+bp)*o[1]
    for f in (.5,.99):
        ok=(abs(xs)<7); z=xs[ok]+1j*f*y; A,B=ev(z); r1=max(r1,(abs(A)/(C[l]*w(z.real-tau,S).real)).max()); r2=max(r2,(abs(B)/(2*C[l]*Ph(-(z.real-tau)/S).real)).max())
    a,bb=ev(X+0j); m,mp=a.real,bb.real
print('strip test',k,'largest ratio to the bound: function %.3f, derivative %.3f (must be below 1), nodes %d'%(r1,r2,len(X)))
