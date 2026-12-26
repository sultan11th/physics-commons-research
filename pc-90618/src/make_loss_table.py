"""Generates the certificate loss_table.npy (upper iteration of the operator F, then a factor 1.0001).
usage: python3 -I make_loss_table.py OUTPUT.npy   (about 3 minutes on one core, verify.py checks F(T)<=T independently of how T was found)"""
import numpy as np
from math import *
NR=20; IR=14*NR; rg=np.exp(np.arange(-IR,-NR+1)/NR); NG=20; IG=12*NG; gg=np.exp(np.arange(-IG,-int(.8*NG)+1)/NG)
h=.05; NL=600; jm=160      # l up to 30, L up to 8
UPR=1+1e-12
def theta(g): return np.minimum(2*np.sqrt(g)/(1+g)*UPR,.99999)
def nxt(r,th,l):
    """level change: bounds (r',g') after product exp(-l); ok=False means the lemma is not applied"""
    r,th,P=np.broadcast_arrays(r,th,np.exp(-np.asarray(l,float))*UPR)
    ok=P<=.3; P=np.where(ok,P,.1)
    D0=2*r/(1+r*r); G=np.minimum(D0+th*P/(1-th),D0+99.); ok&=G<.45; G=np.where(ok,G,.1)
    io=np.arctanh(P); ep=4*io/pi; Y=(np.arctanh(G)+io)/(1-ep); ok&=Y<.6; Y=np.where(ok,Y,.1)
    gp=np.tanh(Y/np.cos(2*Y))*UPR; Y1=np.arctanh(D0*P)/(1-ep); ok&=Y1<.3; Y1=np.where(ok,Y1,.1)
    return ok,np.sqrt(Y1/np.cos(2*Y1))*UPR,gp
def look(T,ok,r1,g1):
    i=np.ceil(np.log(np.maximum(r1,1e-300))*NR-1e-9).astype(int)+IR
    j=np.ceil(np.log(np.maximum(g1,1e-300))*NG-1e-9).astype(int)+IG
    i=np.where(rg[np.clip(i,0,len(rg)-1)]<r1,i+1,i); j=np.where(gg[np.clip(j,0,len(gg)-1)]<g1,j+1,j)  # safe rounding up
    good=ok&(i<len(rg))&(j<len(gg)); v=T[np.clip(i,0,len(rg)-1),np.clip(j,0,len(gg)-1)]
    return np.where(good,v*np.minimum(1,r1/rg[0]*UPR),1.)
def Lpos(g,u):
    D=2*u/(1+u*u); b=D*(1+g); disc=b*b-4*g; pos=(disc>0)&(D>2*np.sqrt(g)/(1+g))
    rho=np.where(pos,2*g/np.maximum(1e-300,b+np.sqrt(np.maximum(disc,0))),1.); d=np.where(pos,2*rho/(1+rho**2),1.)
    return -np.log(np.minimum(d*UPR,theta(g)))
def pmass(nu=4000):
    e=np.linspace(0,1,nu+1); cdf=2*e/(1+e*e); w=np.diff(cdf)*UPR; pm=np.zeros((len(gg),jm))
    for q,g in enumerate(gg):
        j=np.minimum((Lpos(g,e[:-1])/h*(1-1e-12)).astype(int),jm-1); np.add.at(pm[q],j,w)
    return pm
PM=pmass()
def step(T):        # the operator F
    nr,ng=len(rg),len(gg); H=np.zeros((ng,nr,NL+jm)); th=theta(gg)[:,None]; R=rg[None,:]; c=2*rg[None,:]*UPR
    o,r1,g1=nxt(R,th,NL*h); assert (r1[o]<=rg[0]).all()
    tail=np.where(o,np.minimum(1,c*look(T,o,r1,g1)/(1-np.sqrt(th))),1.); H[:,:,NL:]=tail[:,:,None]
    d=1/(1-np.minimum(PM[:,0],.999999))[:,None]; Q=PM[:,1:,None]
    for l in range(NL-1,-1,-1):
        H[:,:,l]=np.minimum(1,(c*look(T,*nxt(R,th,l*h))+np.matmul(H[:,:,l+1:l+jm],Q)[:,:,0])*d*UPR)
    return H[:,:,0].T
def start(B=32.):
    return np.where((rg[:,None]<=.012)&(theta(gg)[None,:]<=.62),np.minimum(1,B*rg[:,None]),1.)
def table(it):
    T=start()
    for n in range(it):
        N=step(T); T=np.minimum(T,N); T=np.maximum.accumulate(np.maximum.accumulate(T,0),1)
    return T
if __name__=="__main__":
    import time,sys; t=time.time(); T=table(4); print("time",time.time()-t); T1=step(T); print("F(T)<=T:",(T1<=T).all(),(T1/T).max())
    T=T*1.0001; T=np.minimum(T,1); T1=step(T); print("F(T)<=T:",(T1<=T).all(),(T1/T).max()); np.save(sys.argv[1],T)
    for r in(.1,.05,.02,.01,.001): print(r,[round(float(look(T,np.array(True),np.array(r),np.array(g))),4) for g in(.4,.3,.2,.1,.05,.02,.01,.001)])
