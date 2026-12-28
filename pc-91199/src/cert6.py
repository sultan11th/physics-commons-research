import sys,time; sys.path.insert(0,sys.argv[1])
from core import S,L
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
n=int(sys.argv[2]); t0=time.time(); LIM=float(sys.argv[3]); MODE=sys.argv[4]  # MODE: DH restricted, full = no exemption
M=6*n+1; h=.5/n; nv=M*M; s=2*nv; vid=lambda p:p[0]*M+p[1]
# corner tests: (r, ids a,b,c, dirs) gradient from control net
T=[]
for i in range(0,6*n,2):
    for j in range(0,6*n,2):
        a,b,c,d=(i,j),(i+2,j),(i,j+2),(i+2,j+2); cu,cv=i//(2*n),j//(2*n)
        rs=sorted({S[m][cu]/S[m][cv] for m in S})
        for t in ((a,b,c),(d,c,b)):
            for k in range(3):
                p,q,w=t[k],t[(k+1)%3],t[(k+2)%3]; m1=((p[0]+q[0])//2,(p[1]+q[1])//2); m2=((p[0]+w[0])//2,(p[1]+w[1])//2)
                X=np.array([[m1[0]-p[0],m1[1]-p[1]],[m2[0]-p[0],m2[1]-p[1]]])*h; inv=np.linalg.inv(X) # grad=inv@(dm1,dm2)
                g=np.c_[-inv.sum(1),inv]
                for r in rs: T.append((r,[vid(p),vid(m1),vid(m2)],g))
r_=np.array([t[0] for t in T]); ids=np.array([t[1] for t in T]); g_=np.array([t[2] for t in T]); q_=np.sqrt(r_)
def cuts(sel,x,y): # x,y scaled unit direction
    dx=x/q_[sel]; w=g_[sel,0]*dx[:,None]+g_[sel,1]*y[:,None]
    v=np.c_[(q_[sel]*x)[:,None]*w, y[:,None]*w]; col=np.c_[ids[sel],nv+ids[sel]]; k=len(sel)
    return csr_matrix((v.ravel(),(np.repeat(np.arange(k),6),col.ravel())),shape=(k,2*nv+1))
def termrows(lams):
    R,C,V,B=[],[],[],[]; row=0
    for P0,F0,G0,sd in (((0,3),0,0,[lambda k:(2*n,4*n+k),lambda k:(k,4*n)]),((3,0),1,1,[lambda k:(4*n+k,2*n),lambda k:(4*n,k)])):
        for f in sd:
            for k in range(0,2*n,2):
                c=[f(k),f(k+1),f(k+2)]
                for l in lams:
                    b=[(1-l)**2,2*l*(1-l),l*l]; u=(c[0][0]*(1-l)+c[2][0]*l)*h; v=(c[0][1]*(1-l)+c[2][1]*l)*h
                    for a in S:
                        d0=L(a,u)-L(a,P0[0]); d1=L(a,v)-L(a,P0[1]); m=max(abs(d0),abs(d1)); d0/=m;d1/=m
                        for z in range(3):
                            R+= [row,row]; C+=[vid(c[z]),nv+vid(c[z])]; V+=[d0*b[z],d1*b[z]]
                        R.append(row);C.append(s);V.append(-d1*G0); B.append(d0*F0); row+=1
    return csr_matrix((V,(R,C)),shape=(row,2*nv+1)),np.array(B)
if MODE=='DH': At,bt=termrows(np.linspace(0,1,49))
else:
    R,C,V=[],[],[]; bt=[]
    for q,(p,F0) in enumerate((((0,6*n),0),((6*n,0),1))):
        for sg in(1,-1):
            R.append(len(bt));C.append(vid(p));V.append(sg);bt.append(sg*F0)
            R.append(len(bt));C.append(nv+vid(p));V.append(sg)
            if F0: R.append(len(bt));C.append(s);V.append(-sg)
            bt.append(0)
    At=csr_matrix((V,(R,C)),shape=(len(bt),2*nv+1)); bt=np.array(bt)

from scipy.sparse import hstack
s0=float(sys.argv[5]); K=int(sys.argv[6]); al=np.arange(len(T))
one=np.ones(len(al)); tr=cuts(al,one,0*one)+cuts(al,0*one,one); fac=(np.cos(np.pi/K)-1)/2
blocks=[cuts(al,one*np.cos(np.pi*k/K),one*np.sin(np.pi*k/K))+fac*tr for k in range(K)]
lo=np.r_[np.full(nv,-.3),np.full(nv,-1.5),s0,-1]; hi=np.r_[np.full(nv,1.3),np.full(nv,s0+1.5),s0,1]
c=np.zeros(2*nv+2); c[-1]=-1; wt=0.0
for it in range(1):
    A=vstack([At]+blocks).tocsr(); b=np.r_[bt,np.zeros(A.shape[0]-len(bt))]
    mcol=np.r_[np.full(len(bt),.3),np.ones(A.shape[0]-len(bt))][:,None]
    r=linprog(c,A_ub=hstack([A,csr_matrix(mcol)]).tocsr(),b_ub=b,bounds=np.c_[lo,hi],method='highs-ipm',options=dict(time_limit=max(5,LIM-time.time()+t0)))
    if r.x is None or r.status: print('status',r.status,r.message[:80]); break
    z=r.x[:-1]; F=z[:nv][ids]; G=z[nv:2*nv][ids]; gF=(g_*F[:,None,:]).sum(2); gG=(g_*G[:,None,:]).sum(2)
    a11=gF[:,0]; a22=gG[:,1]; a12=(q_*gF[:,1]+gG[:,0]/q_)/2
    lam=(a11+a22)/2+np.sqrt(((a11-a22)/2)**2+a12**2); ph=np.arctan2(lam-a11,a12)
    Ad,bd=termrows(np.linspace(0,1,101)); tv=(Ad@z-bd).max()
    print(n,'s0',s0,'round',it,'rows',A.shape[0],'margin %.3e'%r.x[-1],'maxeig %.3e'%lam.max(),'termmax %.2e'%tv,round(time.time()-t0),flush=True)
    if lam.max()<0 and tv<0: np.savez(f'runs/CERT_{n}_{s0}.npz',z=z); print('CERTIFICATE (floating point)'); break
    zs=globals().setdefault('zs',[]); zs.append(z)
    for m in range(2,min(len(zs),7)+1):
        za=np.mean(zs[-m:],0); F=za[:nv][ids]; G=za[nv:2*nv][ids]; f=(g_*F[:,None,:]).sum(2); e=(g_*G[:,None,:]).sum(2); o=(q_*f[:,1]+e[:,0]/q_)/2
        la=((f[:,0]+e[:,1])/2+np.sqrt(((f[:,0]-e[:,1])/2)**2+o**2)).max(); ta=(Ad@za-bd).max()
        if la<0 and ta<0: np.savez(f'runs/CERT_{n}_{s0}.npz',z=za); print('CERTIFICATE by averaging',m,la,ta,flush=True); sys.exit()
    print('   avg',la if len(zs)>1 else '',flush=True)
    if r.x[-1]<=0 or time.time()-t0>LIM: break
    sel=np.where(lam>-.5*r.x[-1])[0]
    for dd in (-.07,-.02,0,.02,.07): blocks.append(cuts(sel,np.cos(ph[sel]+dd),np.sin(ph[sel]+dd)))
