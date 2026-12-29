# Independent double precision amplitude of the projected state (numpy only). No code is shared with ev.hpp.
# CNN by FFT, Pfaffian by block elimination of lattice rows, physical modes last in spin-block order.
import numpy as np
N=256;L=16;NV=4
def load(path):
    f=open(path,'rb');A=[]
    while True:
        try:A.append(np.load(f,allow_pickle=False))
        except (EOFError,ValueError):break
    return [np.asarray(a,float) for a in A]
def gelu(x):return 0.5*x*(1+np.tanh(np.sqrt(2/np.pi)*(x+0.044715*x**3)))
def conv(w,b,h): # cross-correlation, circular padding
    k=np.zeros(w.shape[:2]+(L,L))
    for a in range(3):
        for c in range(3):k[:,:,(a-1)%L,(c-1)%L]=w[:,:,a,c]
    K=np.conj(np.fft.rfft2(k)).reshape(w.shape[0],w.shape[1],-1).transpose(2,0,1)
    H=np.fft.rfft2(h);s=H.shape;H=H.reshape(s[0],s[1],-1).transpose(2,1,0)
    R=np.matmul(K,H).transpose(2,1,0).reshape(s[0],w.shape[0],s[2],s[3])
    return np.fft.irfft2(R,s=(L,L))+(0 if b is None else b.reshape(1,-1,1,1))
def cnn(A,x): # x (B,2,16,16) of 0/1 -> upper triangles (B,16,16,153)
    emb=A[1][:,:,0,0].T;h=emb[x[:,0]+2*x[:,1]].transpose(0,3,1,2);p=2;nb=(len(A)-3)//4
    for b in range(nb):
        g=gelu(h/np.sqrt((h**2).mean((1,2,3),keepdims=True)+1e-5));g=gelu(conv(A[p],A[p+1],g))
        last=b==nb-1;h=h+conv(A[p+2],None if last else A[p+3],g);p+=3 if last else 4
    h=h/np.sqrt(nb+1);assert p+2==len(A)
    return np.einsum('ec,bcij->bije',A[p][:,:,0,0],h)+A[p+1][:,0,0]
def pfsmall(M): # signed log Pfaffian, full row pivoting
    M=M.copy();n=len(M);s=1.;l=0.
    for k in range(0,n,2):
        j=k+1+np.argmax(np.abs(M[k,k+1:]))
        if j!=k+1:M[[k+1,j]]=M[[j,k+1]];M[:,[k+1,j]]=M[:,[j,k+1]];s=-s
        a=M[k,k+1];s*=np.sign(a);l+=np.log(abs(a))
        if k+2<n:u=M[k,k+2:]/a;v=M[k+1,k+2:].copy();M[k+2:,k+2:]+=np.outer(v,u)-np.outer(u,v)
    return s,l
UP,LE,PH,DN,RI=0,NV,2*NV,2*NV+2,3*NV+2;MS=4*NV+2;TRI=np.triu_indices(MS,1)
def pf_state(Zt,x):
    G=np.zeros((N,MS,MS));z=Zt.reshape(N,-1);G[:,TRI[0],TRI[1]]=z;G-=G.transpose(0,2,1)
    vm=[m for m in range(MS) if m not in(PH,PH+1)];nv=len(vm);D=nv*L
    phys=[(s,PH+sp) for sp in range(2) for s in range(N) if x[sp].ravel()[s]];P=len(phys)
    T=np.zeros((N*nv+P,)*2);ix=lambda s,m:s*nv+vm.index(m)
    for s in range(N):T[s*nv:(s+1)*nv,s*nv:(s+1)*nv]=G[s][np.ix_(vm,vm)]
    for i in range(L):
        for j in range(L):
            for t in range(NV):
                for p,q in((ix(i*L+j,UP+t),ix(i*L+(j+1)%L,DN+t)),(ix(i*L+j,RI+t),ix(((i+1)%L)*L+j,LE+t))):T[p,q]+=1;T[q,p]-=1
    for k,(s,m) in enumerate(phys):
        c=G[s][vm,m];T[s*nv:(s+1)*nv,N*nv+k]=c;T[N*nv+k,s*nv:(s+1)*nv]=-c
    for k,(s,m) in enumerate(phys):
        for k2,(s2,m2) in enumerate(phys):
            if s2==s and m!=m2:T[N*nv+k,N*nv+k2]=G[s][m,m2]
    sg,lg=1.,0.;act=[np.arange(r*D,(r+1)*D) for r in range(L)]+[np.arange(N*nv,N*nv+P)]
    for r in range(L+1):
        a=act[r];A=T[np.ix_(a,a)];s,l=pfsmall(A);sg*=s;lg+=l
        if r==L:break
        nb=sorted({q for q in(r+1,L-1,L) if q>r});J=np.concatenate([act[q] for q in nb]);B=T[np.ix_(a,J)]
        S=B.T@np.linalg.solve(A,B);T[np.ix_(J,J)]+=0.5*(S-S.T)
    return sg,lg
def images(x): # 8 symmetry images of (2,16,16) with fermionic signs
    out=[]
    for g in range(8):
        y=x;s=1
        lab=np.arange(N).reshape(L,L)
        if g&1:lab=lab[::-1]
        if g&2:lab=lab[:,::-1]
        for sp in range(2):
            tgt=lab.ravel()[np.flatnonzero(x[sp].ravel())];s*=(-1)**int(np.sum(np.triu(tgt[:,None]>tgt[None],1)))
        if g&1:y=y[:,::-1]
        if g&2:y=y[:,:,::-1]
        if g&4:y=y[::-1] # sign (-1)^(112*112)=+1
        out.append((y.copy(),s))
    return out
def amp(A,x):
    im=images(x);Z=cnn(A,np.array([y for y,_ in im]).astype(int));r=[pf_state(Z[k],im[k][0]) for k in range(8)]
    m=max(l for _,l in r);q=sum(s*im[k][1]*np.exp(l-m) for k,(s,l) in enumerate(r));return np.sign(q),m+np.log(abs(q))
def eloc(A,x,U=8.,Er=-0.760115*256,pool=map): # local energy h psi/psi - Er, all hops
    js=[None]
    for sp in range(2):
        occ=x[sp].ravel()
        for i in np.flatnonzero(occ):
            a,b=divmod(int(i),L)
            for j in(((a+1)%L)*L+b,((a-1)%L)*L+b,a*L+(b+1)%L,a*L+(b-1)%L):
                if not occ[j]:js.append((sp,int(i),j,(-1)**int(occ[min(i,j)+1:max(i,j)].sum())))
    R=list(pool(_one,[(A,x,h) for h in js]));s0,l0=R[0];w=np.array([-h[3]*s*s0*np.exp(l-l0) for h,(s,l) in zip(js[1:],R[1:])])
    return U*(x[0]*x[1]).sum()+w.sum()-Er,np.abs(w).sum(),l0,s0,w,js[1:]
def _one(t):
    A,x,h=t;y=x.copy()
    if h:y=y.reshape(2,-1);y[h[0],h[1]]=0;y[h[0],h[2]]=1;y=y.reshape(2,L,L)
    return amp(A,y)
