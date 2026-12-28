# Two-site DMRG for the twisted periodic clock ring with conserved Z_5 charge, equal block size X for each bond charge.
# usage: dmrg_ring.py f0,f1,f2,f3,f4 N Q D "X1:sweeps,X2:sweeps,..." seed outfile
import sys,time,numpy as np
f=np.array([float(x) for x in sys.argv[1].split(',')]);N,Q,D=map(int,sys.argv[2:5]);sched=[tuple(map(int,a.split(':'))) for a in sys.argv[5].split(',')]
rng=np.random.default_rng(int(sys.argv[6]));outf=sys.argv[7]
w=np.exp(2j*np.pi/5);c=np.array([sum(f[j]*w**(-j*m) for j in range(5))/5 for m in range(5)])
sh=f.max()+c[0].real                       # onsite shift, makes the spectrum negative
on=f+c[0].real-sh
# MPO index: 0 done, 1 start, 1+m pending neighbour hop m, 5+m pending wrap hop m (m=1..4). charge offset of the bra:
g=np.array([0,0,1,2,3,4,4,3,2,1])
def W(i):                                  # list of (wl, wr, m, coeff(p)) : operator |p+m><p| * coeff
    t=[(1,1,0,1.),(1,0,0,on)]
    if i<N-1: t+=[(1,1+m,m,c[m]) for m in range(1,5)]+[(0,0,0,1.)]
    if i>0: t+=[(1+m,0,-m,1.) for m in range(1,5)]
    if i==0: t+=[(1,5+m,-m,1.) for m in range(1,5)]
    elif i<N-1: t+=[(5+m,5+m,0,1.) for m in range(1,5)]
    else: t=[x for x in t if x[1]==0]+[(5+m,0,m,c[m]*w**(D*m)) for m in range(1,5)]+[(0,0,0,1.)]
    return t
Ws=[W(i) for i in range(N)];ch=np.arange(5)
def applyW(T,t,ax):                        # T[w,ql',p1,p2,.,.] physical axis ax (2 or 3)
    R=np.zeros_like(T)
    for a,b,m,co in t:
        x=T[a]
        if np.ndim(co): x=x*co.reshape([5 if k==ax-1 else 1 for k in range(x.ndim)])
        elif co!=1.: x=x*co
        R[b]+=np.roll(x,m,axis=ax-1) if m%5 else x
    return R
P1,P2=np.meshgrid(ch,ch,indexing='ij')
qr=(ch[:,None,None]+P1+P2)%5
def matvec(L,Rn,i,th):
    X=th.shape[-1];T=np.zeros((10,)+th.shape,complex);fl=th.reshape(5,5,5,X,X)
    big=np.ascontiguousarray(fl.transpose(0,3,1,2,4)).reshape(5,X,25*X)
    for a in range(10):
        if a==1 and i==0:
            T[1]=fl;continue
        if i==0: continue
        y=big if a==1 else L[a]@big        # L[a][ql]: bra charge ql+g, ket charge ql
        T[a]=np.roll(y.reshape(5,X,5,5,X).transpose(0,2,3,1,4),g[a],axis=0)
    T=applyW(T,Ws[i],2);T=applyW(T,Ws[i+1],3)
    out=T[0].copy()
    if i+2<N:
        for a in range(1,10):              # bra ql'.. right bra charge q=qr(ql',p1',p2') , ket right charge q-g... 
            out+=T[a]@Rn[a][qr]            # Rn[a][q]: ket index -> bra index for bra right charge q
    return out
def lan(L,Rn,i,th,k):
    V=[th/np.linalg.norm(th)];al=[];be=[]
    for j in range(k):
        x=matvec(L,Rn,i,V[-1]);a=np.vdot(V[-1],x).real;al.append(a)
        for v in V: x=x-np.vdot(v,x)*v
        b=np.linalg.norm(x);be.append(b)
        if b<1e-7 or j==k-1: break
        V.append(x/b)
    e,z=np.linalg.eigh(np.diag(al)+np.diag(be[:len(al)-1],1)+np.diag(be[:len(al)-1],-1))
    return e[0],sum(z[j,0]*V[j] for j in range(len(al)))
def split(th,X,right):
    Y=th.shape[-1];A=np.zeros((5,5,X,X),complex);B=np.zeros((5,5,X,X),complex);sv=[];err=0
    A=np.zeros((5,5,Y,X),complex);B=np.zeros((5,5,X,Y),complex)
    for q in range(5):
        l=(q-ch)%5                          # rows (p1, ql=q-p1)
        M=th[l,ch].transpose(0,2,1,3).reshape(5*Y,5*Y)
        try: U,s,V=np.linalg.svd(M,full_matrices=False)
        except np.linalg.LinAlgError: U,s,V=np.linalg.svd(M+1e-15*rng.normal(size=M.shape),full_matrices=False)
        err+=(s[X:]**2).sum();s=s[:X];k=s>1e-11;s=s*k;n=len(s);U=U[:,:n]*k;V=V[:n]*k[:,None];sv.append(s)
        if right: V=s[:,None]*V
        else: U=U*s
        A[l,ch,:,:n]=U.reshape(5,Y,n);B[q,:,:n]=V.reshape(n,5,Y).transpose(1,0,2)
    s=np.concatenate(sv);return A,B,s,err
def growL(L,A,i):                          # A[ql,p] Xl x Xr
    X=A.shape[-1];Y=A.shape[-2];T=np.zeros((10,5,5,1,Y,X),complex)
    for a in range(10):
        if i==0:
            if a==1: T[1,:,:,0]=A
        else: T[a,:,:,0]=np.roll(A if a==1 else L[a][:,None]@A,g[a],axis=0)
    T=applyW(T,Ws[i],2)[:,:,:,0];new=np.zeros((10,5,X,X),complex)
    for a in range(10):
        if a==1: continue
        for l in range(5):
            for p in range(5): new[a][(l+p-g[a])%5]+=A[l,p].conj().T@T[a,l,p]
    return new
def growR(Rn,B,i):                         # returns R[a][q]: (ket left index, bra left index), q bra left charge; ket charge q-g[a]
    X=B.shape[-2];Y=B.shape[-1];new=np.zeros((10,5,X,X),complex)
    # T[b][ket ql,p' , ...]: apply W on ket B then contract with bra
    for a,b,m,co in Ws[i]:
        if a==0: continue
        for q in range(5):
            for pk in range(5):
                k=(q-g[a])%5;pb=(pk+m)%5;x=B[k,pk]*(co[pk] if np.ndim(co) else co);qb=(q+pb)%5
                if i==N-1:
                    if b!=0: continue
                    y=x
                else: y=x if b==0 else x@Rn[b][qb]
                new[a][q]+=y@B[q,pb].conj().T
    return new
def main():
    X=sched[0][0];Bs=[]
    t0=time.time()
    for i in range(N):
        B=rng.normal(size=(5,5,X,X))+1j*rng.normal(size=(5,5,X,X))
        if i==N-1:
            for l in range(5):
                for p in range(5):
                    if (l+p)%5!=Q: B[l,p]=0
            B[:,:,:,1:]=0
        if i==0: B[1:]=0;B[:,:,1:]=0
        Bs.append(B)
    for i in range(N-1,0,-1):              # right canonical
        B=Bs[i];X_=B.shape[-1]
        for l in range(5):
            M=B[l].transpose(1,0,2).reshape(X,5*X);U,s,V=np.linalg.svd(M,full_matrices=False);k=s>1e-11*max(s[0],1e-300)
            Bs[i][l]=(V*k[:,None]).reshape(X,5,X).transpose(1,0,2);r=U*(s*k)
            for p in range(5): Bs[i-1][(l-p)%5,p]=Bs[i-1][(l-p)%5,p]@r
        Bs[i-1]/=np.linalg.norm(Bs[i-1])
    Rs=[None]*(N+1);Ls=[None]*(N+1)
    for i in range(N-1,1,-1): Rs[i]=growR(Rs[i+1],Bs[i],i)
    E=0;log=[]
    for X,ns in sched:
        d=X-Bs[0].shape[-1]
        if d>0:                            # enlarge all blocks with zero rows and columns
            Bs=[np.pad(B,((0,0),(0,0),(0,d),(0,d))) for B in Bs]
            Rs=[None if r is None else np.pad(r,((0,0),(0,0),(0,d),(0,d))) for r in Rs]
        for s in range(ns):
            err=0;S=None
            for i in list(range(N-1)):
                th=Bs[i][:,:,None]@np.stack([[Bs[i+1][(l+p)%5] for p in range(5)] for l in range(5)])
                E,th=lan(Ls[i],Rs[i+2],i,th,4);A,B,sv,er=split(th,X,True);err=max(err,er)
                Bs[i],Bs[i+1]=A,B;Ls[i+1]=growL(Ls[i],A,i)
                if i==N//2-1: p2=sv[sv>1e-14]**2;p2/=p2.sum();S=-(p2*np.log(p2)).sum()
            for i in range(N-2,-1,-1):
                th=Bs[i][:,:,None]@np.stack([[Bs[i+1][(l+p)%5] for p in range(5)] for l in range(5)])
                E,th=lan(Ls[i],Rs[i+2],i,th,4);A,B,sv,er=split(th,X,False);err=max(err,er)
                Bs[i],Bs[i+1]=A,B;Rs[i+1]=growR(Rs[i+2],B,i+1)
            print(N,Q,D,X,s,'%.8f'%(E+N*sh),'S %.5f err %.1e t %.0f'%(S,err,time.time()-t0),flush=True)
        log.append((X,E+N*sh,S,err))
    # translation expectation value <T_D>, T_D = w^{-D p_0} T, equals exp(-iP): bra site i carries the digit of ket site i-1
    X=Bs[0].shape[-1];tv=0
    for z in range(5):
        En=np.zeros((5,5,X,X),complex)         # [bra charge, ket charge] after bra site 0, before ket site 0
        En[z,0,:,0]=Bs[0][0,z][0].conj()*w**(-D*z)
        for i in range(1,N):
            Nw=np.zeros_like(En)
            for a in range(5):
                k=(a-z)%5
                for p in range(5): Nw[(a+p)%5,(k+p)%5]+=Bs[i][a,p].conj().T@En[a,k]@Bs[i-1][k,p]
            En=Nw
        k=(Q-z)%5
        tv+= (En[Q,k][0]@Bs[N-1][k,z])[0]
    nrm=np.vdot(Bs[0],Bs[0]).real
    tv/=nrm;mom=(-np.angle(tv)*N/(2*np.pi))%N
    print('T',abs(tv),'P*N/2pi',mom,flush=True)
    if len(sys.argv)>8: np.savez_compressed(sys.argv[8],B=np.array(Bs).astype(np.complex64),info=np.array([N,Q,D]))
    with open(outf,'a') as h:
        h.write(' '.join(map(str,(N,Q,D,sys.argv[6])))+' '+' '.join('%d %.8f %.5f %.1e'%x for x in log)+' # %.4f %.4f\n'%(abs(tv),mom))
main()
