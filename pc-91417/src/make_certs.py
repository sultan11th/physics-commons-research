"""Finite radius certificates by a refined linear program. usage: make_certs.py r out.json
Primal: atoms x, weights p with sum 1. Dual: band points t, signed weights y with sum |y| <= 1."""
import sys,json,numpy as np
from scipy.optimize import linprog
r=float(sys.argv[1]); a=np.arccosh(2); lo,hi=np.pi/3,2*np.pi/3
x=np.linspace(0,r,int(16*r)+1); u=(lo+hi)/2-(hi-lo)/2*np.cos(np.linspace(0,np.pi,int(14*r)+10))
def solve(x,u):
    A=np.cos(np.outer(u,x)); s=np.exp(-a*0)
    R=linprog(-np.ones(len(x)),A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(u)),method='highs-ds')
    p=R.x; l=-R.ineqlin.marginals; k=len(u); return p,l[:k]-l[k:]
for it in range(14):
    p,y=solve(x,u); F0=p.sum(); s=np.abs(y).sum()
    U=np.linspace(lo,hi,8001); X=np.linspace(0,r,8001)
    FU=np.cos(np.outer(U,x[p>0]))@p[p>0]; GX=np.cos(np.outer(X,u[y!=0]))@y[y!=0]
    up=np.abs(FU).max()/F0; dn=GX.min()/s
    if up/dn-1<3e-7: break
    # keep the active points, add local extrema of the violated constraints and midpoints near the active points
    du=6e-2*4.0**(-it); 
    ax=x[p>1e-12*p.max()]; au=u[np.abs(y)>1e-12*np.abs(y).max()]
    iu=np.where((np.abs(FU)>=np.roll(np.abs(FU),1))&(np.abs(FU)>=np.roll(np.abs(FU),-1))&(np.abs(FU)>1-1e-9))[0]
    ix=np.where((GX<=np.roll(GX,1))&(GX<=np.roll(GX,-1))&(GX<1+1e-9))[0]
    x=np.unique(np.clip(np.r_[ax,X[ix],(ax[:,None]+du*np.arange(-3,4)).ravel(),np.linspace(0,r,int(8*r)+1)],0,r).round(12))
    u=np.unique(np.clip(np.r_[au,U[iu],(au[:,None]+du*np.arange(-3,4)).ravel(),np.linspace(lo,hi,int(7*r)+5)],lo,hi))
k=p>1e-13*p.max(); q=np.abs(y)>1e-13*np.abs(y).max()
P=p[k]/p[k].sum(); Y=y[q]/np.abs(y[q]).sum()
c=np.cosh(a*r); print(r,'iterations',it,'C in',c*dn,c*up,'atoms',k.sum(),'contacts',q.sum(),flush=True)
json.dump(dict(r=sys.argv[1],x=['%.15g'%v for v in x[k]],p=['%.17g'%v for v in P],t=['%.15g'%v for v in u[q]],y=['%.17g'%v for v in Y]),open(sys.argv[2],'w'))
