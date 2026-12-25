# series solution of [Q2,t(u)]=0 mod p, order by order.  usage: series.py L K znum zden out.npy
import sys, numpy as np, itertools
import os; p=int(os.environ.get("PP",2**31-1))
L,K,zn,zd=map(int,sys.argv[1:5]); out=sys.argv[5]
inv=lambda a: pow(int(a)%p,p-2,p)
z=zn*inv(zd)%p
a=2*z*z*inv(1-z*z)%p; b=-(1+z*z)*inv(z)%p; c=(1-7*pow(z,4,p)+2*pow(z,6,p))*inv(z*z*(z*z-1))%p; h2=(z*z-1)%p
ok=lambda s:all(not(s[i]&s[i+1]) for i in range(len(s)-1))
okp=lambda s:ok(s) and not(s[-1]&s[0])
# 4-site operators as dict (out,in)->coef, entries conserve s1,s4
# density h ; bit 1 = N (down)
B4=[s for s in itertools.product((0,1),repeat=4) if ok(s)]
def Hent(o,i):
    if o[0]!=i[0] or o[3]!=i[3] or i[0]==1: return 0
    v=0
    m=(i[1],i[2]); n=(o[1],o[2])
    if i[3]==0:
        if {m,n}=={(1,0),(0,1)}: v+=1
        if m==n==(0,0): v+=a
        if m[1]==n[1]==0 and m[0]!=n[0]: v+=z
        if m[0]==n[0]==0 and m[1]!=n[1]: v+=z
    if m[1]==n[1]==0:
        if m[0]!=n[0]: v+=b
        elif m[0]==0: v+=h2
        else: v+=c
    return v%p
ents=[(o,i) for i in B4 for o in B4 if o[0]==i[0] and o[3]==i[3]]
# phys config bases
C=[s for s in itertools.product((0,1),repeat=L) if okp(s)]; idx={s:n for n,s in enumerate(C)}; D=len(C)
def dens(o,i): # sum of translates of |o><i|
    M=np.zeros((D,D),dtype=np.int64)
    for s in C:
        for j in range(L):
            q=[(j+r)%L for r in range(4)]
            if tuple(s[x] for x in q)==i:
                t=list(s)
                for x,y in zip(q,o): t[x]=y
                t=tuple(t)
                if t in idx: M[idx[t],idx[s]]+=1
    return M
Hs=np.array([Hent(o,i) for o,i in ents],dtype=np.int64)
DS=[dens(o,i) for o,i in ents]
Q=sum(int(h)*M for h,M in zip(Hs,DS))%p
def mm(A,B):
    # mod p matmul via splitting
    A1=A>>16; A0=A&0xffff
    r1=(A1.astype(object)@B if False else mmf(A1,B)); r0=mmf(A0,B)
    return ((r1<<16)%p+r0)%p if False else (r1*65536+r0)%p
def mmf(A,B): # A<2^16,B<2^31 : products <2^47, sum of <2^15 terms ok
    return (A@B)%p
def comm(M): return (mm(Q,M)-mm(M,Q))%p
# L_{A j}=P_aj P_bj P_cj Lc_{abcj}. perms: (P_aj P_bj P_cj)|a b c j> -> P_cj: |a b j c> ; P_bj: |a c j b>; P_aj: |b c j a>
# so aux in (a,b,c),phys in j -> Lc gives (a',b',c',j') -> aux out (b',c',j'), phys out a'
A3=[s for s in itertools.product((0,1),repeat=3) if ok(s)]; ai={s:n for n,s in enumerate(A3)}
# t = tr_A L_{A,L}...L_{A,1}: site 1 first. Partial tensor T[(A0,A),(in prefix),(out prefix)] as dict-of-config -> index
# elements e: (aux_in, j_in)->(aux_out,j_out)
el=[(ai[i[:3]],i[3],ai[o[1:]],o[0]) for o,i in ents]
# list partial states
def build():
    layers=[]
    st={}  # (A0,A,inp,outp)->idx
    for A in range(5): st[(A,A,(),())]=len(st)
    layers.append((st,None))
    for n in range(L):
        new={}; tr=[[] for _ in ents]
        for (A0,A,ip,op),k in st.items():
            for e,(x,j,y,q) in enumerate(el):
                if x!=A: continue
                i2=ip+(j,); o2=op+(q,)
                if not ok(i2) or not ok(o2): continue
                if n==L-1 and (not okp(i2) or not okp(o2) or y!=A0): continue
                key=(A0,y,i2,o2)
                t=new.setdefault(key,len(new)); tr[e].append((k,t))
        layers.append((new,[np.array(t,dtype=np.int64).reshape(-1,2) for t in tr])); st=new
    return layers
lay=build(); print('dims',D,[len(l[0]) for l in lay],flush=True)
fin=[None]*len(lay[-1][0])
for (A0,A,ip,op),k in lay[-1][0].items(): fin[k]=(idx[op],idx[ip])
fin=np.array(fin)
W=np.zeros((K+1,len(ents)),dtype=np.int64)
for e,(o,i) in enumerate(ents): W[0,e]=int(o==i)
W[1]=Hs
V=[np.zeros((K+1,len(l[0])),dtype=np.int64) for l in lay]; V[0][0]=1
def order(k): # compute kth coefficient of all layers
    for n in range(1,L+1):
        r=np.zeros(V[n].shape[1],dtype=np.int64)
        for e,t in enumerate(lay[n][1]):
            if len(t)==0: continue
            w=W[k::-1,e] if k<K+1 else None   # W[k-m] for m=0..k
            nz=np.nonzero(w)[0]
            if len(nz)==0: continue
            sub=V[n-1][nz]; w=w[nz]
            # conv = sum_m w[m]*V[m]  mod p
            acc=((w&0xffff)@sub)%p+65536*(((w>>16)@sub)%p); acc%=p
            np.add.at(r,t[:,1],acc[t[:,0]])
        V[n][k]=r%p
    M=np.zeros((D,D),dtype=np.int64); np.add.at(M,(fin[:,0],fin[:,1]),V[L][k]); return M%p
U=order(0)
assert (U.sum(0)==1).all()
t1=order(1); 
assert not comm(t1).any(), 'Q2 not commuting with t1'
# linear map
rng=np.random.default_rng(1)
cols=[comm(mm(U,M)).ravel() for M in DS]
# determine whether t_k linear part is U*sum or sum*U: translation invariant so same
Mx=np.stack(cols,1); 
# random row compression
R=rng.integers(0,p,size=(60,Mx.shape[0]),dtype=np.int64)
def cmpr(X): 
    return ((R&0xffff)@X%p+65536*((R>>16)@X%p))%p if X.shape[0]<2**15 else sum(cm2(R[:,s:s+20000],X[s:s+20000]) for s in range(0,X.shape[0],20000))%p
def cm2(R,X): return ((R&0xffff)@X%p+65536*((R>>16)@X%p))%p
MC=cmpr(Mx)
# priority order of unknown columns: want to KEEP listed unknowns, free set to zero
def rref(A):
    A=A.copy()%p; piv=[]; r=0
    for c_ in range(A.shape[1]):
        nz=np.nonzero(A[r:,c_])[0]
        if len(nz)==0: continue
        A[[r,r+nz[0]]]=A[[r+nz[0],r]]
        A[r]=A[r]*inv(A[r,c_])%p
        for q in range(A.shape[0]):
            if q!=r and A[q,c_]: A[q]=(A[q]-A[q,c_]*A[r])%p
        piv.append(c_); r+=1
        if r==A.shape[0]: break
    return A,piv
lab=lambda e:''.join('PN'[x] for x in ents[e][0])+'<'+''.join('PN'[x] for x in ents[e][1])
pri=sorted(range(len(ents)),key=lambda e:(ents[e][0][0]==1, ents[e][0]==ents[e][1]==(0,0,0,0), ents[e][0]==ents[e][1]==(0,0,1,0), e))

import os
if os.environ.get('SUP'):
    sup=os.environ['SUP'].split(','); keep=[e for e in range(len(ents)) if lab(e) in sup]
    A,pv0=rref(MC[:,keep]); print('restricted unknowns',len(keep),'rank',len(pv0))
    piv=None
else: A,piv=rref(MC[:,pri]);
if piv is not None: print('unknowns',len(ents),'rank',len(piv)); keep=[pri[c_] for c_ in piv]
print('kept',[lab(e) for e in keep]); print('free',[lab(e) for e in range(len(ents)) if e not in keep])
for k in range(2,K+1):
    M=order(k); rhs=(-comm(M).ravel())%p
    Aug=np.concatenate([MC[:,keep],cmpr(rhs[:,None])],1)
    S,pv=rref(Aug)
    if len(keep) in pv: print('INCONSISTENT at order',k); break
    W[k,keep]=S[:len(keep),-1]
    M=order(k); 
    if comm(M).any(): print('residual nonzero',k); break
    if k<4 or k%20==0: print('order',k,'ok',flush=True)
np.save(out,W); np.save(out+'.t.npy',V[L]); np.save(out+'.fin.npy',fin); 
import json; json.dump([lab(e) for e in range(len(ents))],open(out+'.lab','w'))
