"""Relaxation (measure on quadruples, conditional barycentre I/3 given the other three) on a finite Clifford-closed vector set."""
import numpy as np, itertools, sys, time
t0=time.time();w=np.exp(2j*np.pi/3);X_=np.roll(np.eye(3),1,0).astype(complex);Zm=np.diag([1,w,w*w])
F_=np.array([[w**(a*b) for b in range(3)] for a in range(3)])/3**.5;Sg=np.diag([1,1,w]).astype(complex)
sets=sys.argv[1]
vec=[np.eye(3,dtype=complex)[i] for i in range(3)]+[np.array([w**(b*r*r+a*r) for r in range(3)])/3**.5 for b in range(3) for a in range(3)]
if sets=='21':
    f=np.array([0,1,-1],complex)/2**.5
    vec+=[np.linalg.matrix_power(X_,i)@np.linalg.matrix_power(Zm,j)@f for i in range(3) for j in range(3)]
V=np.array(vec);n=len(V);Pj=np.einsum('ai,aj->aij',V,V.conj());print('n',n,'frame',abs(Pj.sum(0)-n/3*np.eye(3)).max())
def perm(U,cc):
    W=(V.conj() if cc else V)@U.T;G=abs(W.conj()@V.T);p=G.argmax(1);assert G.max(1).min()>1-1e-9;return tuple(p)
gens=[(X_,0),(Zm,0),(F_,0),(Sg,0),(np.eye(3,dtype=complex),1)]
grp={tuple(range(n)):(np.eye(3,dtype=complex),0)};q=list(grp)
while q:
    p=q.pop();U,c=grp[p]
    for g,gc in gens:
        U2=g@(U.conj() if gc else U);c2=c^gc;p2=perm(U2,c2)
        if p2 not in grp: grp[p2]=(U2,c2);q.append(p2)
els=list(grp.items());GP=np.array([e[0] for e in els]);GU=np.array([e[1][0] for e in els]);Gc=np.array([e[1][1] for e in els]);print('group',len(els))
B=[np.diag(e).astype(complex) for e in np.eye(3)]
for i,j in [(0,1),(0,2),(1,2)]:
    M=np.zeros((3,3),complex);M[i,j]=M[j,i]=2**-.5;B.append(M);M=np.zeros((3,3),complex);M[i,j]=1j*2**-.5;M[j,i]=-1j*2**-.5;B.append(M)
B=np.array(B)
# action on hermitian coords
AB=np.array([[ (U@(b.conj() if c else b)@U.conj().T) for b in B] for U,c in zip(GU,Gc)]);R=np.einsum('kij,gmji->gkm',B,AB).real   # coords(new)=R coords(old)
code=lambda Q:((Q[...,0]*n+Q[...,1])*n+Q[...,2])*n+Q[...,3]
allq=np.array(list(itertools.product(range(n),repeat=4)));N=n**4
def orbs(sp):
    rep=-np.ones(N,int);el=np.zeros((N,2),int);reps=[];stab=[]
    for i in range(N):
        if rep[i]>=0: continue
        im=GP[:,allq[i]] # g,4
        k=len(reps);reps.append(i);A=np.zeros((9,9))
        for si,s in enumerate(sp):
            c=code(im[:,list(s)]);rep[c]=k;el[c,0]=np.arange(len(GP));el[c,1]=si;A+=R[c==i].sum(0)
        A/=A[0:].trace()/max(1,round(1)) if False else 1
        m=sum((code(im[:,list(s)])==i).sum() for s in sp);A/=m;e,Q=np.linalg.eigh((A+A.T)/2);stab.append(Q[:,e>.5])
    return rep,el,reps,stab
S4=list(itertools.permutations(range(4)));S3=[s for s in S4 if s[0]==0]
r3,e3,rp3,st3=orbs(S3);r4,e4,rp4,st4=orbs(S4);print('orbits S3',len(rp3),'S4',len(rp4),'%.0fs'%(time.time()-t0),flush=True)
o3=np.cumsum([0]+[s.shape[1] for s in st3]);o4=np.cumsum([0]+[s.shape[1] for s in st4]);n1,n0=o3[-1],o4[-1];nv=n1+n0;print('vars',n1,n0)
def row1(i): # coords of N1 at quad index i as 9 x nv
    M=np.zeros((9,nv));k=r3[i];M[:,o3[k]:o3[k+1]]=R[e3[i,0]]@st3[k];return M
def row0(i):
    M=np.zeros((9,nv));k=r4[i];M[:,n1+o4[k]:n1+o4[k+1]]=R[e4[i,0]]@st4[k];return M
cQ=np.einsum('kij,aji->ak',B,Pj-np.eye(3)/3).real
eq=[];seen=set()
for i in range(N):
    a=allq[i]
    if a[3]: continue
    for y,rf,rr,tag in [(3,row1,r3,1),(3,row0,r4,0)]:
        js=[i+v for v in range(n)];key=(tag,tuple(sorted(rr[js])))
        im=GP[:,a[:3]];ck=(tag,min(tuple(sorted(r[1:]) if False else r) for r in map(tuple,im)))
        if ck in seen: continue
        seen.add(ck);T=sum(np.einsum('kv,l->klv',rf(j),cQ[v]) for v,j in enumerate(js));eq.append(T.reshape(81,nv))
E=np.vstack(eq);u,s,vt=np.linalg.svd(E.T@E);rk=(s>1e-10*s[0]).sum();Nl=vt[rk:].T;print('eq',E.shape,'free',Nl.shape[1],'%.0fs'%(time.time()-t0),flush=True)
LM=[row1(i) for i in rp3]
cyc=[(0,1,2,3),(1,0,2,3),(2,1,0,3),(3,1,2,0)]
for i in rp4:
    M=row0(i)
    for s in cyc: M=M-row1(code(allq[i][list(s)]))
    LM.append(M)
LM=np.array(LM)@Nl
sz3=np.bincount(r3);sz4=np.bincount(r4)
norm=sum(sz3[k]*(np.einsum('kij,ji->k',B,Pj[allq[i][0]]).real@row1(i)) for k,i in enumerate(rp3))@Nl*4
obj=sum(sz4[k]*(np.trace(B,axis1=1,axis2=2).real@row0(i)) for k,i in enumerate(rp4))@Nl
x1=np.zeros(nv)
for k,i in enumerate(rp3): x1[o3[k]:o3[k+1]]=st3[k].T@np.trace(B,axis1=1,axis2=2).real
for k,i in enumerate(rp4): x1[n1+o4[k]:n1+o4[k+1]]=5*st4[k].T@np.trace(B,axis1=1,axis2=2).real
z=Nl.T@x1;print('start resid',abs(Nl@z-x1).max());z/=norm@z
# minimise obj.z s.t. norm.z=1, LM z >=0
def mats(z): return np.einsum('akv,v,kij->aij',LM,z,B,optimize=True)
mu=1.
while mu>1e-10:
    for it in range(40):
        i=np.linalg.inv(mats(z));T=np.einsum('aij,kjl->akil',i,B);g=obj/mu-np.einsum('ak,akv->v',np.einsum('akii->ak',T).real,LM)
        Hb=np.einsum('akil,amli->akm',T,T).real;H=np.einsum('akv,aku->vu',LM,np.einsum('akm,amu->aku',Hb,LM),optimize=True);H+=1e-14*np.trace(H)/len(H)*np.eye(len(H))
        K=np.block([[H,norm[:,None]],[norm[None],np.zeros((1,1))]]);d=np.linalg.solve(K,np.r_[-g,0])[:-1];dec=-g@d;s=1.
        val=lambda z:(np.inf if (e:=np.linalg.eigvalsh(mats(z))).min()<=0 else obj@z/mu-np.log(e).sum());v0=val(z)
        while s>1e-9 and not val(z+s*d)<=v0-1e-4*s*dec+1e-10*abs(v0): s*=.5
        if s<=1e-9: break
        z=z+s*d
        if dec<1e-3: break
    if mu<1e-2 : print('mu %.0e eta %.8f'%(mu,obj@z/3),flush=True)
    mu*=.15
print('c',(3+5**.5)/8,'%.0fs'%(time.time()-t0))
x=Nl@z
for k,i in enumerate(rp3):
    t=np.einsum('k,kii->',row1(i)@x,B).real*sz3[k]
    if t>1e-4: print(allq[i],'mass %.4f'%t,end=' ; ')
