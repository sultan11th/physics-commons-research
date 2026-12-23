import sys; sys.path.insert(0,sys.argv[1]); from lp import *
C0=[(0,.3),(0,.6),(0,1.2),(0,2.4),(2,.5),(2,1.),(2,2.)]
nm=sys.argv[2];al=float(sys.argv[3])
Ts,f=(ls(.01,30,9),fit3.fam([ls(.05,3,5),ls(.02,3,6)],C0)) if nm=="a" else (np.array([.3,1,3,10]),[(0,.5,.3),(0,.5,1.),(0,0,.5),(0,0,1)])
M=mats(Ts,f);z,q,F,H=M;sig=np.hypot(z-.5,q)+np.hypot(z+.5,q);R=np.hypot(z,q);ref=1/np.hypot(z-.5,q)+1/np.hypot(z+.5,q);ref2=ref/(1+R)
bs=np.array([.25,.5,1,2,4,8,16.]);g=2/(sig+bs[:,None]);B=1/(bs[:,None]+bs)
a=np.zeros(7);a[3]=v*2
def phi(a):
    L=(H+(a@g-al/(2*sig))*F)/ref2;k=len(F);n=len(z)
    r=linprog(np.r_[np.zeros(k),-1],A_ub=np.vstack([np.hstack([-L.T,np.ones((n,1))]),np.hstack([-(F/ref).T,np.zeros((n,1))])]),b_ub=np.r_[np.zeros(n),-1e-3*np.ones(n)],bounds=[(-200,200)]*k+[(None,1)],method="highs")
    return r.x[:-1],-r.fun
def opt(c,a0,step):
    p=c@F;w=p/ref2;base=(c@H-al/(2*sig)*p)/ref2;cuts=[a0*v/np.sqrt(a0@B@a0)]
    for it in range(40):
        A=[np.r_[-(g[:,i]*w[i]),1] for i in range(0,len(z))];b=list(base)
        for u in cuts:A.append(np.r_[B@u,0]);b.append(v*v)
        r=linprog(np.r_[np.zeros(7),-1],A_ub=np.array(A),b_ub=b,bounds=[(x-step,x+step) for x in a0]+[(None,None)],method="highs");x=r.x[:-1]
        nr=np.sqrt(x@B@x)
        if nr<v*(1+1e-6):break
        cuts.append(x*v/nr)
    return x*min(1,v/nr),-r.fun
import time;t=time.time()
for it in range(30):
    c,s=phi(a);
    if it%3==0 or s>1e-3:print(it,"al",al,"slack %.3g"%s,"a",np.round(a,3),"maxc %.3g"%abs(c).max(),flush=True)
    if s>1e-3:al+=.005
    if time.time()-t>80:break
    a,s2=opt(c,a,.15/(1+it/6))
