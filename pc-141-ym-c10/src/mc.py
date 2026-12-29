# HMC for U(N) (or SU(N)) Wilson theory on L^4, exponent N*beta*sum ReTr U_p.
# usage: mc.py N beta special(0/1) L seconds seed
# observables: beta(1-u), even words with faces in several planes, the cubic cell observable
import numpy as np, sys, time
N=int(sys.argv[1]); beta=float(sys.argv[2]); sp=int(sys.argv[3]); L=int(sys.argv[4]); T=float(sys.argv[5]); rng=np.random.default_rng(int(sys.argv[6]))
eps=beta**-.5; I=np.eye(N)
H=lambda A:np.conj(np.swapaxes(A,-1,-2)); sh=lambda A,m:np.roll(A,-1,axis=m); bk=lambda A,m:np.roll(A,1,axis=m)
tr=lambda A:np.trace(A,axis1=-2,axis2=-1)/N
def proj(A): return A-tr(A)[...,None,None]*I if sp else A
J=lambda A:proj((A-H(A))/2j)
U=np.broadcast_to(np.eye(N,dtype=complex),(4,L,L,L,L,N,N)).copy()
def staple(m):
    s=0
    for n in range(4):
        if n==m: continue
        s=s+sh(U[n],m)@H(sh(U[m],n))@H(U[n]); s=s+bk(H(sh(U[n],m))@H(U[m])@U[n],n)
    return s
def force(): return np.stack([-N*beta*J(U[m]@staple(m)) for m in range(4)])
def rot(P,dt):
    w,v=np.linalg.eigh(P); return (v*np.exp(1j*dt*w)[...,None,:])@H(v)
plaq=lambda m,n:U[m]@sh(U[n],m)@H(sh(U[m],n))@H(U[n])
def act(): return -N*beta*N*sum(tr(plaq(m,n)).real.sum() for m in range(4) for n in range(m))
com=lambda a,b:a@b-b@a
def meas():
    P={(m,n):plaq(m,n) for m in range(4) for n in range(m+1,4)}
    F={k:J(x)/eps for k,x in P.items()}
    x=beta*(1-np.array([tr(v).real for v in P.values()]))
    f,g,h=F[0,1],F[0,2],F[1,2]
    cub=0;cq=0;d2=0;n=0
    for i in range(4):
        for j in range(i+1,4):
            for k in range(j+1,4):
                t=lambda a,m:U[m]@sh(a,m)@H(U[m])
                p=[F[i,j],t(F[i,k],j),F[j,k],t(F[j,k],i),F[i,k],t(F[i,j],k)]
                Q=-1j*(com(p[0],p[1])+com(p[0],p[2])+com(p[1],p[2])-com(p[3],p[4])-com(p[3],p[5])-com(p[4],p[5]))
                D=p[0]+p[1]+p[2]-p[3]-p[4]-p[5]
                cub+=tr(D@Q).real.mean()/eps; cq+=tr(Q@Q).real.mean()/2; n+=1
    fg=f@g
    return [x.mean(),(x**2).mean(),cub/n,cq/n,tr(fg@h@f).real.mean(),tr(fg@fg).real.mean(),(tr(fg)*tr(fg)).real.mean(),tr(f@f@g@g).real.mean(),tr(f@f@f@f).real.mean()]
t0=time.time(); rows=[]; acc=0; k=0; s0=1/np.sqrt(N*beta); fac=.115*(4/L); ns=int(round(10*L/4*(1.6 if N>4 else 1))); fac/=(1.6 if N>4 else 1)
while time.time()-t0<T:
    X=rng.normal(size=U.shape)+1j*rng.normal(size=U.shape); P=proj((X+H(X))/2); old=U.copy()
    h0=.5*(np.abs(P)**2).sum()+act(); dt=s0*fac*rng.uniform(.6,1.4); P=P+dt/2*force()
    for i in range(ns): U=rot(P,dt)@U; P=P+(dt if i<ns-1 else dt/2)*force()
    dh=.5*(np.abs(P)**2).sum()+act()-h0; k+=1
    if k>10 and np.log(rng.uniform())>-dh: U=old
    else: acc+=1
    if k>40: rows.append(meas())
R=np.array(rows); nb=12; B=np.array([b.mean(0) for b in np.array_split(R,nb)]); m=B.mean(0); e=B.std(0,ddof=1)/nb**.5
print('N',N,'beta',beta,'SU' if sp else 'U','L',L,'traj',k,'acc %.2f'%(acc/k), 'N2Var %.4f'%(N*N*(m[1]-m[0]**2)))
print('  '+' '.join('%s=%.4f(%.4f)'%t for t in zip(['b(1-u)','x2','cubic/eps','E trQ2/2','fghf','fgfg','tr(fg)^2','ffgg','ffff'],m,e)),flush=True)
