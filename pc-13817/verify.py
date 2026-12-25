"""Checker for the isolation theorem (real forms of the sparse AME(4,6) families).
Run: python3 -I verify.py [JOBS]   (from this folder, reads certificate.json. JOBS > 1 only splits claim 6 over processes)
Exact arithmetic: integers, fractions, Gaussian integers, Z[sqrt2], ranks modulo a prime (lower bounds for ranks in characteristic 0).
Floating point is used only for the sanity line of claim 6 that the constructed tensors are real."""
import json, itertools, sys, time
from fractions import Fraction as Fr
import numpy as np
t0=time.time(); FAILED=[]
def claim(n,ok,text):
  print("CLAIM %d: %s  %s  [%.0fs]"%(n,"PASS" if ok else "FAIL",text,time.time()-t0),flush=True)
  if not ok: FAILED.append(n)
W4=lambda s:[tuple(map(int,x)) for x in s.split()]
# ---------- data: words from the problem statement, signs of the source state on E ----------
ES="""0012 0021 0102 0120 0201 0210 1001 1010 1100 1154 1235 1243 1315 1332 1423 1441 1524 1552 2002 2020 2135 2143 2200 2254
2325 2331 2413 2442 2514 2551 3123 3141 3213 3242 3411 3422 4115 4132 4225 4231 4311 4322 5114 5151 5224 5252 5512 5521"""
NEG=set(W4("0012 0102 0201 1001 1010 1315 1332 1423 1524 2135 2254 2325 2413 3123 3141 3411 4132 5114"))
E={x:(-1 if x in NEG else 1) for x in W4(ES)}
P=W4("0344 0455 0533 3034 3350 3505 4053 4404 4540 5045 5303 5430")
PP=W4("0353 0434 0545 3055 3304 3530 4044 4450 4503 5033 5340 5405")
FLIP=["","0344 3505","5303","5430","5045","0533","0455","0344",
 "","0434 3055","0434 5340","0353 4044","0353","0434","0545","3055","0434 5405","5033","5340","5405"]
FACE=lambda c:(P,PP) if c<=8 else (PP,P)      # (used words, unused words) of class c
def signs(c): return [-1 if x in W4(FLIP[c-1]) else 1 for x in FACE(c)[0]]
CERT=json.load(open("certificate.json")); N=32
L=[0,3,4,5]; PAIRS=list(itertools.combinations(range(4),2))
FL=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
ix=lambda j,l:5*j+L.index(l)                   # phase unknowns: 4 labels and one block phase (index 5j+4) per party
# ---------- Smith form and integer linear algebra ----------
def snf(A):
  A=[list(map(int,r)) for r in A]; m,n=len(A),len(A[0]); A0=[r[:] for r in A]
  U=[[int(i==j) for j in range(m)] for i in range(m)]; W=[[int(i==j) for j in range(n)] for i in range(n)]; t=0
  while t<min(m,n):
    pv=[(abs(A[i][j]),i,j) for i in range(t,m) for j in range(t,n) if A[i][j]]
    if not pv: break
    _,i,j=min(pv); A[t],A[i]=A[i],A[t]; U[t],U[i]=U[i],U[t]
    for M in (A,W):
      for r in M: r[t],r[j]=r[j],r[t]
    for i in range(t+1,m):
      q=A[i][t]//A[t][t]
      if q: A[i]=[x-q*y for x,y in zip(A[i],A[t])]; U[i]=[x-q*y for x,y in zip(U[i],U[t])]
    for j in range(t+1,n):
      q=A[t][j]//A[t][t]
      if q:
        for M in (A,W):
          for r in M: r[j]-=q*r[t]
    if not any(A[i][t] for i in range(t+1,m)) and not any(A[t][j] for j in range(t+1,n)): t+=1
  d=[A[k][k] for k in range(t)]
  X=np.array(U,object)@np.array(A0,object)@np.array(W,object)
  assert all(X[i][j]==(d[i] if i==j and i<t else 0) for i in range(m) for j in range(n))
  return U,W,d
def solve1(F,b):
  """One solution y of A y = b mod 1 (Fractions), or None. F = snf(A)."""
  U,W,d=F; n=len(W); ub=[sum(u*x for u,x in zip(r,b) if u) for r in U]
  if any(Fr(x).denominator!=1 for x in ub[len(d):]): return None
  z=[Fr(ub[i])/d[i] for i in range(len(d))]
  return [sum(W[q][i]*z[i] for i in range(len(d))) for q in range(n)]
def in_rowspan(F,row):
  U,W,d=F; z=[sum(row[q]*W[q][i] for q in range(len(W))) for i in range(len(W))]
  return all(z[i]%d[i]==0 for i in range(len(d))) and not any(z[len(d):])
# ---------- Gaussian integer 2x2 matrices, entries (re,im) ----------
gm=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]); ga=lambda a,b:(a[0]+b[0],a[1]+b[1])
def mm(A,B): return tuple(tuple(ga(gm(A[i][0],B[0][j]),gm(A[i][1],B[1][j])) for j in (0,1)) for i in (0,1))
tr=lambda A:tuple(zip(*A)); dag=lambda A:tuple(tuple((z[0],-z[1]) for z in r) for r in tr(A))
toG=lambda B:tuple(tuple((int(z),0) for z in r) for r in B)
def canon(M):
  f=next(z for r in M for z in r if z!=(0,0)); n=f[0]**2+f[1]**2; out=[]
  for r in M:
    row=[]
    for z in r:
      w=gm(z,(f[0],-f[1])); assert w[0]%n==0 and w[1]%n==0; row.append((w[0]//n,w[1]//n))
    out.append(tuple(row))
  return tuple(out)
ANG={(1,0):0,(1,1):1,(0,1):2,(-1,1):3,(-1,0):4,(-1,-1):5,(0,-1):6,(1,-1):7}
def ratio(M,B):
  """If M = c B with c Gaussian and B a signed permutation matrix: (angle of c in 1/8 turns, |c|^2), otherwise None."""
  c=None
  for i in (0,1):
    for j in (0,1):
      if B[i][j]==(0,0):
        if M[i][j]!=(0,0): return None
      else:
        z=gm(M[i][j],B[i][j])
        if c is None: c=z
        if z!=c: return None
  if c==(0,0): return None
  s=max(abs(c[0]),abs(c[1])); u=(c[0]//s,c[1]//s)
  if (u[0]*s,u[1]*s)!=c or u not in ANG: return None
  return ANG[u],c[0]**2+c[1]**2
nrm=lambda M:sum(z[0]**2+z[1]**2 for z in M[0])          # V V^dagger = nrm * 1 for the matrices used
I2=toG([[1,0],[0,1]]);X2=toG([[0,1],[1,0]]);Y2=toG([[0,1],[-1,0]]);Z2=toG([[1,0],[0,-1]]); PAULI=dict(I=I2,X=X2,Y=Y2,Z=Z2)
CLIFF=[I2]
for M in CLIFF:
  for g in (toG([[1,1],[1,-1]]),(((1,0),(0,0)),((0,0),(0,1)))):
    K=canon(mm(g,M))
    if K not in CLIFF: CLIFF.append(K)
# ---------- blocks of E ----------
def make_blocks(Esg):
  bl={}
  for x,s in Esg.items():
    f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
    if len(f)!=2: return None
    bl.setdefault((g,f,x[g[0]],x[g[1]]),[[0,0],[0,0]])[x[f[0]]-1][x[f[1]]-1]=s
  return {k:toG(B) for k,B in bl.items()}
BL=make_blocks(E); BK=list(BL)
A=[[0]*20 for _ in BK]
for r,(g,f,l,m) in enumerate(BK):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r][q]+=1
wrow=lambda x:[int(any(q==ix(j,x[j]) for j in range(4))) for q in range(20)]
FA=snf(A)
def flat_ok(sg,words):
  """AME test for psi_E + sqrt2 sum(phase_x e_x), any phases: words alone in their rows and columns, integer Gram matrix of E."""
  for r,c in FL:
    M=np.zeros((36,36),int); D=np.zeros((36,36),int)
    for x,s in sg.items(): M[6*x[r[0]]+x[r[1]],6*x[c[0]]+x[c[1]]]=s
    for x in words: D[6*x[r[0]]+x[r[1]],6*x[c[0]]+x[c[1]]]=1
    S=abs(M)+D
    for i,j in zip(*np.nonzero(D)):
      if S[i].sum()!=1 or S[:,j].sum()!=1: return False
    if (M@M.T+2*D@D.T!=2*np.eye(36,dtype=int)).any(): return False
  return True

# ================= CLAIM 1: structure, supports, reduction of real tensors with the exact support =================
ok=flat_ok(E,P) and flat_ok(E,PP) and len(E)==48 and len(BK)==24
bad=dict(E); bad[(0,0,1,2)]*=-1
neg1=not flat_ok(bad,P)
for f in PAIRS:                                  # each pair f carries the four Paulis once, on label pairs disjoint from the words
  g=tuple(j for j in range(4) if j not in f)
  kinds=[next(k for k in PAULI if ratio(BL[b],PAULI[k])) for b in BK if b[1]==f]; lab={(b[2],b[3]) for b in BK if b[1]==f}
  ok&=sorted(kinds)==["I","X","Y","Z"]
  for Q in (P,PP): ok&={(x[g[0]],x[g[1]]) for x in Q}|lab==set(itertools.product(L,L)) and len(lab)==4
nsup=[]
for Q in (P,PP):
  s=np.arange(65536); bit=lambda j,l:(s>>(4*j+L.index(l)))&1
  wt=[sum(bit(j,x[j]) for j in range(4)) for x in Q]
  good=np.all([(w<=1)|(w==4) for w in wt],0); full=sum((w==4).astype(int) for w in wt)
  num=[sum(bit(j,l) for l in L) for j in range(4)]
  one=np.all([n<=1 for n in num],0); lone=sum((n>0).astype(int) for n in num)<=1
  a16=good&(s==65535); a1=good&(full==1)&np.all([n==1 for n in num],0); a0=good&(full==0)&(one|lone)
  ok&=int(good.sum())==int(a16.sum()+a1.sum()+a0.sum()) and int(a1.sum())==12; nsup.append(int(good.sum()))
  # connectivity: moduli equal inside a full word, so all 16 moduli are equal when all labels are present
  comp={(j,l):(j,l) for j in range(4) for l in L}
  def root(a):
    while comp[a]!=a: a=comp[a]
    return a
  for x in Q:
    for j in range(1,4): comp[root((j,x[j]))]=root((0,x[0]))
  ok&=len({root(a) for a in comp})==1
# real tensors with exact support: |entries| on E are forced, signs are ours up to a diagonal unitary
el=list(E); ei={x:i for i,x in enumerate(el)}; norm_rows=[]; eqs=[]
for r,c in FL:
  for u,w in ((r,c),(c,r)):
    rows={}
    for x in el: rows.setdefault((x[u[0]],x[u[1]]),{})[(x[w[0]],x[w[1]])]=ei[x]
    norm_rows+=[[int(i in d.values()) for i in range(48)] for d in rows.values()]
    for a,b in itertools.combinations(rows,2):
      sh=set(rows[a])&set(rows[b]); ok&=len(sh) in (0,2)
      if sh: eqs.append(sorted(q for k in sh for q in (rows[a][k],rows[b][k])))
def rank_p(R,p=2**31-1):
  piv={}
  for r in R:
    r={k:x%p for k,x in r.items() if x%p}
    while r:
      k=min(r)
      if k not in piv:
        i=pow(r[k],-1,p); piv[k]={j:x*i%p for j,x in r.items()}; break
      c=r[k]
      for j,x in piv[k].items():
        y=(r.get(j,0)-c*x)%p
        if y: r[j]=y
        else: r.pop(j,None)
  return len(piv)
ok&=rank_p([dict(enumerate(r)) for r in norm_rows])==48
ok&=all(np.prod([E[el[q]] for q in e])==-1 for e in eqs)
basis={}                                        # kernel over F2 of the homogeneous sign system
for e in eqs:
  r=0
  for q in e: r^=1<<q
  for b in sorted(basis,reverse=True):
    if r>>b&1: r^=basis[b]
  if r: basis[r.bit_length()-1]=r
for b in sorted(basis):                          # reduce completely
  for c in basis:
    if c!=b and basis[c]>>b&1: basis[c]^=basis[b]
free=[q for q in range(48) if q not in basis]; ker=[]
for q in free: ker.append({q}|{b for b in basis if basis[b]>>q&1})
FD=snf([[int(q in [6*j+x[j] for j in range(4)]) for q in range(24)] for x in el])
ok&=len(free)==20 and all(sum(q in k for q in e)%2==0 for k in ker for e in eqs)
ok&=all(solve1(FD,[Fr(int(i in k),2) for i in range(48)]) is not None for k in ker)
claim(1,ok and neg1,"AME for all word phases, Pauli blocks, %s label supports of the stated kinds, exact-support real tensors reduce to E signs (F2 dim %d). Control: flipped sign rejected"%(nsup,len(free)))

# ================= CLAIM 2: local maps S with S psi_E = psi_E that permute the words =================
def label_maps(Q):
  key={(x[0],x[1]):x for x in Q}; S4=[dict(zip(L,p)) for p in itertools.permutations(L)]; out=[]
  for a,b in itertools.product(S4,S4):
    c={};e={}
    for x in Q:
      y=key.get((a[x[0]],b[x[1]]))
      if y is None or c.setdefault(x[2],y[2])!=y[2] or e.setdefault(x[3],y[3])!=y[3]: break
    else:
      if len(set(c.values()))==4==len(set(e.values())): out.append((a,b,c,e))
  return out
def block_solutions(pi):
  """All projective (V_A..V_D) in the Clifford group mapping blocks to phases times blocks, with the phases in 1/8 turns."""
  tg=[BL.get((g,f,pi[g[0]][l],pi[g[1]][m])) for (g,f,l,m) in BK]
  if None in tg: return []
  out=[]
  for VA in CLIFF:
    V=[VA,None,None,None]
    for r,(g,f,l,m) in enumerate(BK):
      if f[0]==0 and V[f[1]] is None: V[f[1]]=canon(tr(mm(dag(mm(VA,BL[BK[r]])),tg[r])))
    ph=[]
    for r,(g,f,l,m) in enumerate(BK):
      q=ratio(mm(mm(V[f[0]],BL[BK[r]]),tr(V[f[1]])),tg[r])
      if q is None or q[1]!=nrm(V[f[0]])*nrm(V[f[1]]): break
      ph.append(Fr(-q[0],8))
    else: out.append((V,ph))
  return out
is_sym=lambda M:M==tr(M); is_anti=lambda M:all(ga(M[i][j],M[j][i])==(0,0) for i in (0,1) for j in (0,1))
ok=len(CLIFF)==24; info=[]; PAT={}; PART={}
for nm,Q in (("P",P),("P2",PP)):
  LM=label_maps(Q); ok&=len(LM)==12; cnt={}
  for pi in LM:
    triv=all(pi[j][l]==l for j in range(4) for l in L); inv=all(pi[j][pi[j][l]]==l for j in range(4) for l in L)
    for V,ph in block_solutions(pi):
      na=sum(map(is_anti,V)); ns=sum(map(is_sym,V)); kind="id" if triv else "involution" if inv else "order>2"
      cnt[kind]=cnt.get(kind,0)+1
      if kind=="involution": ok&=(na==1 and ns==3)           # never four symmetric factors
      if triv:
        s=next(k for k in PAULI if PAULI[k]==V[0]); ok&=all(M==V[0] for M in V)
        y=solve1(FA,ph); ok&=y is not None
        chi=[sum(y[ix(j,x[j])] for j in range(4))%1 for x in Q]; PART[(nm,s)]=(y,ph)
        PAT[(nm,s)]=[(c-chi[0])%1 for c in chi]
  ok&=cnt.get("id")==4 and cnt.get("involution")==12; info.append(cnt)
R0=wrow(P[0]); ok&=all(in_rowspan(FA,[a-b for a,b in zip(wrow(x),R0)]) for x in P+PP)
half=Fr(1,2); ok&=all(c in (0,half) for k in PAT for c in PAT[k])
ok&=all(not any(PAT[("P2",s)]) for s in PAULI) and not any(PAT[("P","I")]) and all(any(PAT[("P",s)]) for s in "XYZ")
neg2=is_anti(Y2) and not is_sym(Y2) and not in_rowspan(FA,R0)
claim(2,ok and neg2,"solutions per face %s, involutions always have exactly one antisymmetric factor, word characters are signs times a uniform phase"%info)

# ================= CLAIM 3: symmetry certificate, twenty representatives cover everything =================
def check_map(g,Q):
  s=g["party"]; pi=[dict(zip(L,p)) for p in g["label"]]; V=[tuple(tuple(tuple(z) for z in r) for r in M) for M in g["V"]]; th=g["phase"]
  if sorted(s)!=[0,1,2,3] or any(sorted(p)!=L for p in g["label"]) or any(M not in CLIFF for M in V): return None
  hit=set()
  for (gg,f,l,m) in BK:
    t={s[gg[0]]:pi[gg[0]][l],s[gg[1]]:pi[gg[1]][m]}; g2=tuple(sorted(t)); f2=tuple(k for k in range(4) if k not in t); k2=(g2,f2,t[g2[0]],t[g2[1]])
    if k2 not in BL: return None
    B=BL[k2] if s[f[0]]<s[f[1]] else tr(BL[k2])
    q=ratio(mm(mm(V[f[0]],BL[(gg,f,l,m)]),tr(V[f[1]])),B)
    if q is None or q[1]!=nrm(V[f[0]])*nrm(V[f[1]]): return None
    if (Fr(q[0],8)+Fr(th[ix(gg[0],l)]+th[ix(gg[1],m)]+th[5*f[0]+4]+th[5*f[1]+4],N)).denominator!=1: return None
    hit.add(k2)
  if len(hit)!=24: return None
  rho=[];chi=[]
  for x in Q:
    y=[0]*4
    for j in range(4): y[s[j]]=pi[j][x[j]]
    if tuple(y) not in Q: return None
    rho.append(Q.index(tuple(y))); chi.append(sum(th[ix(j,x[j])] for j in range(4))%N)
  return rho,chi
def step(m,t):
  o=[0]*12
  for i in range(12): o[m[0][i]]=(t[i]+m[1][i])%N
  return tuple((x-o[0])%N for x in o)
ok=True; info=[]
ALL=[(0,)+t for t in itertools.product((0,N//2),repeat=11)]
for nm,Q,cl in (("P",P,range(1,9)),("P2",PP,range(9,21))):
  mp=[check_map(g,Q) for g in CERT["generators"][nm]]; ok&=None not in mp
  comp={}
  for p in ALL:
    if p in comp: continue
    comp[p]=p; st=[p]
    while st:
      q=st.pop()
      for m in mp:
        z=step(m,q); ok&=all(c in (0,N//2) for c in z)
        if z not in comp: comp[z]=p; st.append(z)
  # a finite set mapped injectively into itself: forward orbits are full orbits
  rp=[]
  for c in cl:
    t=[0 if s>0 else N//2 for s in signs(c)]; rp.append(comp[tuple((x-t[0])%N for x in t)])
  ok&=len(set(rp))==len(rp)==len(set(comp.values())) and len(comp)==2048; info.append(len(rp))
hm={k:check_map(g,P) for k,g in CERT["half"].items()}; ok&=None not in hm.values(); done=0
for s in "XZ":                                   # phases = half of the character pattern, modulo signs and a uniform phase
  want=[int(c*N/2)%(N//2) for c in PAT[("P",s)]]
  done+=any(all((c-m[1][0]-w+want[m[0][0]])%(N//2)==0 for c,w in zip(m[1],[want[r] for r in m[0]])) for m in hm.values())
ok&=done==2
badg=json.loads(json.dumps(CERT["generators"]["P"][0])); badg["phase"][4]=(badg["phase"][4]+1)%N
neg3=check_map(badg,P) is None
claim(3,ok and neg3,"certified maps give %s orbits of 2048 sign patterns per face, one representative in each, and carry both half patterns to signs. Control: altered phase rejected"%info)

# ================= CLAIM 4: kernel of the complex linearization at the twenty representatives =================
IDX=[np.arange(1296).reshape((6,)*4).transpose(r+c).reshape(36,36) for r,c in FL]; fx=lambda x:216*x[0]+36*x[1]+6*x[2]+x[3]
def lin_rows(f,sg,p,extra=()):
  """Rows of h -> h V^T + sg V h^T (upper triangle). extra: diagonal columns appended, given as dicts x->coefficient of D."""
  out=[]
  for k,I in enumerate(IDX):
    nz=[{int(I[a,c]):(c,f[I[a,c]]) for c in range(36) if f[I[a,c]]} for a in range(36)]
    for a in range(36):
      for b in range(a if sg>0 else a+1,36):
        r={}
        for (c,x) in nz[b].values(): q=int(I[a,c]); r[q]=(r.get(q,0)+x)%p
        for (c,x) in nz[a].values(): q=int(I[b,c]); r[q]=(r.get(q,0)+sg*x)%p
        if a==b:
          for e,D in enumerate(extra):
            if D[k][a]: r[1296+e]=D[k][a]
        if r: out.append(r)
  return out
p1=2**31-1; S2=2**16; assert S2*S2%p1==2
def vec(c):
  a=[0]*1296;b=[0]*1296
  for x,s in E.items(): a[fx(x)]=s
  for x,s in zip(FACE(c)[0],signs(c)): b[fx(x)]=s
  return a,b
def orbit_rows(f,sg):
  R=[]; F=np.array(f,object).reshape((6,)*4)
  for j in range(4):
    G=np.moveaxis(F,j,0)
    for a in range(6):
      for b in range(a+1 if sg>0 else a):
        H=np.zeros_like(G); H[a]=H[a]+G[b]
        if a!=b: H[b]=H[b]+sg*G[a]
        h=np.moveaxis(H,0,j).ravel(); R.append({q:int(h[q]) for q in np.flatnonzero(h)})
  return R
ok=True; info={}; LINES={}
for c in range(1,21):
  a,b=vec(c); f=[(x+S2*y)%p1 for x,y in zip(a,b)]; Q,O=FACE(c); ln=CERT["lines"].get(str(c),[]); LINES[c]=ln
  nr=sum(l["kind"]=="real" for l in ln); ni=len(ln)-nr
  for l in ln:                                    # exact: L w = 0 over Z[sqrt2], separately on the two integer parts
    h=np.zeros(1296,int); h[[fx(x) for x in O]]=l["vec"]; sg=1 if l["kind"]=="real" else -1
    for part in (a,b):
      u=np.array(part)
      for I in IDX: M=h[I]@u[I].T; ok&=not (M+sg*M.T).any()
  rJ=rank_p(lin_rows(f,1,p1)); rK=rank_p(lin_rows(f,-1,p1))
  wr=[{fx(x):z for x,z in zip(O,l["vec"]) if z} for l in ln if l["kind"]=="real"]; wi=[{fx(x):z for x,z in zip(O,l["vec"]) if z} for l in ln if l["kind"]=="imag"]
  kr=rank_p(orbit_rows(f,-1)+wr); sy=orbit_rows(f,1); s81=rank_p(sy); ki=rank_p(sy+[{fx(x):1} for x in Q]+wi)
  ok&=kr==60+nr and s81==81 and ki==92+ni and rJ==1296-kr and rK==1296-ki
  info[c]=(1296-rJ,1296-rK)
ok&=sorted(c for c in LINES if LINES[c])==[1,2,9,10,11,12] and all(len(LINES[c])==3 for c in (1,2,9,10,11,12))
claim(4,ok,"ker L = orbit (60+81) + word phases (11) + 3 extra lines in classes 1,2,9,10,11,12. (real,imag) kernel dimensions %s"%sorted(set(info.values())))

# ================= CLAIM 5: second-order obstruction for every symmetric stabilizer element =================
ok=True; neg5=True; FIXED={}
for c in (1,2,9,10,11,12):
  a,b=vec(c); f=[(x+S2*y)%p1 for x,y in zip(a,b)]; Q,O=FACE(c); ln=LINES[c]; D=[]
  for l in ln:
    h=np.zeros(1296,int); h[[fx(x) for x in O]]=l["vec"]; G=[h[I]@h[I].T for I in IDX]
    ok&=all((g==np.diag(np.diag(g))).all() for g in G); D.append([[int(z) for z in np.diag(g)] for g in G])
  sup=[{i for i in range(12) if l["vec"][i]} for l in ln]; ok&=not (sup[0]&sup[1] or sup[0]&sup[2] or sup[1]&sup[2])
  for I in IDX:                                   # different unused words never share a row, so cross terms are off-diagonal, and never a column
    pos=[tuple(int(z[0]) for z in np.nonzero(I==fx(x))) for x in O]; ok&=len({q[0] for q in pos})==12==len({q[1] for q in pos})
  r0=1296-info[c][0]
  for i,j in ((0,1),(0,2),(1,2)): ok&=rank_p(lin_rows(f,1,p1,(D[i],D[j])))==r0+2
  neg5&=rank_p(lin_rows(f,1,p1,D))==r0+2          # all three together are dependent modulo this prime: the test can fail
  nm="P" if c<=8 else "P2"; FIXED[c]={}
  for s in (("I",) if c<=8 else ("I","X","Z")):
    y=PART[(nm,s)][0]; base=sum(y[ix(j,Q[0][j])] for j in range(4)); sg=[]
    for l,su in zip(ln,sup):
      ph={(sum(y[ix(j,O[i][j])] for j in range(4))-base)%1 for i in su}; ok&=len(ph)==1 and ph<={Fr(0),half}
      sg.append((1 if ph=={Fr(0)} else -1)*(1 if l["kind"]=="real" else -1))
    ok&=-1 in sg; FIXED[c][s]=sg
claim(5,ok and neg5,"obstructions pairwise independent, and every symmetric stabilizer element reverses at least one of the three lines. Control: three lines together are not independent")

# ================= CLAIM 6: direct rank at every real form, without the kernel analysis of claims 4 and 5 =================
p2=next(q for q in range(2**31-63,0,-64) if all(q%d for d in range(3,46342,2))) ; assert p2%64==1
z64=next(w for w in (pow(g,(p2-1)//64,p2) for g in range(2,99)) if pow(w,32,p2)==p2-1); inv2=pow(2,-1,p2)
tab={}; good=True; nforms={}; offs={}
c64=np.exp(2j*np.pi*np.arange(64)/64)
def realform(c,y,s,exact):
  """R v for S_j = diag(e(y_l)) + e(y_block) sigma_s, R_j the symmetric square root. y in units of 1/32 turn."""
  z=(lambda k:pow(z64,k%64,p2)) if exact else (lambda k:c64[k%64]); q=p2 if exact else None
  rt2=(z(8)+z(-8))%p2 if exact else 2**.5; hf=inv2 if exact else .5; out={}
  F=[]
  for j in range(4):
    M={l:{l:z(y[ix(j,l)])} for l in L}; w=y[5*j+4]
    if s=="I": M[1]={1:z(w)};M[2]={2:z(w)}
    if s=="Z": M[1]={1:z(w)};M[2]={2:z(w+16)}
    if s=="X": u=z(w)*(1+z(16))*hf; M[1]={1:u,2:u*z(-16)}; M[2]={2:u,1:u*z(-16)}
    F.append(M)
  src=[(x,v) for x,v in E.items()]+[(x,v*rt2) for x,v in zip(FACE(c)[0],signs(c))]
  for x,v in src:
    for a,b,e,g in itertools.product(*[F[j][x[j]].items() for j in range(4)]):
      k=fx((a[0],b[0],e[0],g[0])); t=v*a[1]
      if exact: t%=p2; t=t*b[1]%p2*e[1]%p2*g[1]%p2; out[k]=(out.get(k,0)+t)%p2
      else: out[k]=out.get(k,0)+t*b[1]*e[1]*g[1]
  return out
def direct(c):
  good=True; tab={}; count=0; offs=0
  Q,O=FACE(c); nm="P" if c<=8 else "P2"; FB=snf(A+[wrow(x) for x in Q]); d=[abs(x) for x in FB[2]]; good&=len(d)==17 and int(np.prod(d))==16
  pass
  for s in (("I",) if c<=8 else ("I","X","Z")):
    y0=solve1(FB,PART[(nm,s)][1]+[Fr(0)]*12); good&=y0 is not None
    for ks in itertools.product(*[range(x) for x in d]):
      y=[y0[q]+sum(Fr(FB[1][q][i]*ks[i],d[i]) for i in range(17) if ks[i]) for q in range(20)]
      yi=[int(t*32)%64 for t in y]; good&=all((t*32).denominator==1 for t in y)
      # yi is taken modulo 2 turns: a consistent choice of the square root of each scalar
      fl=realform(c,yi,s,False); good&=max(abs(t.imag) for t in fl.values())<1e-9; nz={k for k,t in fl.items() if abs(t)>1e-9}
      fe=realform(c,yi,s,True); f=[fe.get(k,0) for k in range(1296)]; good&={k for k in range(1296) if f[k]}==nz
      kd=1296-rank_p(lin_rows(f,1,p2),p2)
      pred=60+(sum(t>0 for t in FIXED[c][s]) if c in FIXED else 0); good&=kd==pred
      offs+=not set(map(fx,E))<=nz
      tab[kd]=tab.get(kd,0)+1; count+=1
  return good,tab,count,offs
JOBS=int(sys.argv[1]) if len(sys.argv)>1 else 1
if JOBS>1:
  import multiprocessing as mp
  with mp.get_context('fork').Pool(JOBS) as pool: RES=pool.map(direct,range(1,21),chunksize=1)
else: RES=[direct(c) for c in range(1,21)]
for c,(g,t,n,o) in enumerate(RES,1): good&=g; tab[c]=t; nforms[c]=n; offs[False]=offs.get(False,0)+o
good&=set(nforms[c] for c in range(1,9))=={16} and set(nforms[c] for c in range(9,21))=={48}
claim(6,good,"16 or 48 symmetric stabilizer elements per class, all %d real forms are real, direct kernel dimension as predicted (%s), %d forms leave the support E"%(sum(nforms.values()),{c:tab[c] for c in range(1,21)},offs.get(False,0)))
print("time %.0f s"%(time.time()-t0)); sys.exit(1 if FAILED else 0)
