import sys;sys.path.insert(0,sys.argv[1])
from edger import raw,IV,DV
import edget
from edget import *
X0=3**-.5
def dif(P,L):
    a,b,dA,dB=P['al'],P['be'],P['dA'],P['dB'];return b-a,(b*6.+L*b*b-dB*4.)-(a*6.+L*a*a-dA*4.)
def away(xs,ls):
    xl,ll=[v.ravel() for v in np.meshgrid(xs[:-1],ls[:-1],indexing='ij')];xh,lh=[v.ravel() for v in np.meshgrid(xs[1:],ls[1:],indexing='ij')]
    hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));L=var((ll+lh)/2,hw(ll,lh),1);P=params(var((xl+xh)/2,hw(xl,xh),0),L);D=dif(P,L);s=np.where(xl>X0,-1,1)
    return min((np.where(s>0,d.lower()[...,0,0],-d.upper()[...,0,0])).min() for d in D)
def near(w,n,ls):
    xs=np.linspace(X0-w,X0+w,n+1);xl,ll=[v.ravel() for v in np.meshgrid(xs[:-1],ls[:-1],indexing='ij')];xh,lh=[v.ravel() for v in np.meshgrid(xs[1:],ls[1:],indexing='ij')]
    hw=lambda a,b:up(np.maximum(b-(a+b)/2,(a+b)/2-a));L=var((ll+lh)/2,hw(ll,lh),1);x=var((xl+xh)/2,hw(xl,xh),0);ta,da,tb,db,q=trd(DV(x,[x*0.+1.]),L)
    return max((D.c[1]+D.c[2]*L).g[0].upper().max() for D in (tb-ta,tb*tb-db*4.-ta*ta+da*4.))
def trd(x,L):
    z=x*0.;X=J([x,z,z],L);T=J([z+1.,z-1.,z],L);zz=x.v*0.;k3=TM((zz+1.).c*np.sqrt(3.),zz.R+4e-16);A,B=Rq(X,T,jsqrt,J([z+DV(k3,[zz]),z,z],L));tr=lambda M:M[0][0]+M[1][1];de=lambda M:M[0][0]*M[1][1]-M[0][1]*M[1][0]
    return tr(A),de(A),tr(B),de(B),None
if __name__=="__main__":
    ls=np.linspace(0,.08,9);print("left min",away(np.linspace(.3,X0-.01,29),ls),"right min",away(np.linspace(X0+.01,.9,33),ls));print("near max derivative",near(.0101,2,np.linspace(0,.08,9)))
