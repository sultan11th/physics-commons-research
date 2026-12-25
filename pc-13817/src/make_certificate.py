"""Search for the symmetry generators and the extra kernel lines, and write ../certificate.json.
Floating point is used here. Everything written is checked in exact arithmetic by ../verify.py.
Usage: python3 -I make_certificate.py OUTPUT.json"""
import sys, json, itertools, random
import numpy as np
T={0:["-12+21","-02+20","-01+10","*44","*55","*33"],1:["-01-10","+00+54","+35+43","-15-32","-23+41","-24+52"],
2:["+02+20","-35+43","+00-54","-25+31","-13+42","+14+51"],3:["*34","-23-41","+13+42","*50","-11+22","*05"],
4:["*53","+15-32","+25+31","+11+22","*04","*40"],5:["*45","-14+51","+24+52","*03","*30","+12+21"]}
E={};P=[]
for a in T:
  for b,s in enumerate(T[a]):
    if s[0]=='*': P.append((a,b,int(s[1]),int(s[2])))
    else:
      for k in (0,3): E[(a,b,int(s[k+1]),int(s[k+2]))]=1 if s[k]=='+' else -1
words=lambda s:[tuple(map(int,x)) for x in s.split()]
PP=words("0353 0434 0545 3055 3304 3530 4044 4450 4503 5033 5340 5405")
F1=["","0344 3505","5303","5430","5045","0533","0455","0344"]
F2=["","0434 3055","0434 5340","0353 4044","0353","0434","0545","3055","0434 5405","5033","5340","5405"]
P=sorted(P); L=[0,3,4,5]; ix=lambda j,l:5*j+L.index(l)
# Cliffords as matrices with entries in {0,1,i,-1,-i}, first nonzero entry 1
def canon(M):
  f=[z for z in M.ravel() if abs(z)>1e-9][0]; return np.round(M/f)
G=[np.eye(2,dtype=complex)]
for M in G:
  for g in (np.array([[1,1],[1,-1]]),np.diag([1,1j])):
    N=canon(g@M)
    if not any((N==X).all() for X in G): G.append(N)
assert len(G)==24
unit=lambda M:M/np.sqrt((abs(M)**2).sum()/2)
blocks={}
for x in E:
  f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
  blocks.setdefault((g,f,x[g[0]],x[g[1]]),np.zeros((2,2)))[x[f[0]]-1,x[f[1]]-1]=E[x]
bl=list(blocks); A=np.zeros((24,20),int)
for r,(g,f,l,m) in enumerate(bl):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r,q]+=1
def snf(A):
  A=[list(map(int,r)) for r in A]; m,n=len(A),len(A[0])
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
  return np.array(U),np.array(W),[A[k][k] for k in range(t)]
U,W,d=snf(A); rk=len(d); N=32
def group(Q):
  Qi={x:i for i,x in enumerate(Q)}; S4=[dict(zip(L,p)) for p in itertools.permutations(L)]
  for s in itertools.permutations(range(4)):
    key={(y[s[0]],y[s[1]]):y for y in Q}
    for a,b in itertools.product(S4,S4):
      c={};e={};ok=True
      for x in Q:
        y=key.get((a[x[0]],b[x[1]]))
        if y is None or c.setdefault(x[2],y[s[2]])!=y[s[2]] or e.setdefault(x[3],y[s[3]])!=y[s[3]]: ok=False;break
      if not ok: continue
      pi=(a,b,c,e); rho=[]
      for x in Q:
        y=[0]*4
        for j in range(4): y[s[j]]=pi[j][x[j]]
        rho.append(Qi[tuple(y)])
      tg=[]
      for (g,f,l,m) in bl:
        t={s[g[0]]:pi[g[0]][l],s[g[1]]:pi[g[1]][m]}; g2=tuple(sorted(t)); f2=tuple(k for k in range(4) if k not in t)
        B=blocks.get((g2,f2,t[g2[0]],t[g2[1]]))
        if B is None: break
        tg.append(B if s[f[0]]<s[f[1]] else B.T)
      if len(tg)<24: continue
      for VA in G:
        V=[VA,None,None,None]
        for r,(g,f,l,m) in enumerate(bl):
          if f[0]==0 and V[f[1]] is None: V[f[1]]=canon((np.linalg.inv(VA@blocks[bl[r]])@tg[r]).T)
        bb=[]
        for r,(g,f,l,m) in enumerate(bl):
          z=np.vdot(unit(V[f[0]])@blocks[bl[r]]@unit(V[f[1]]).T,tg[r])/2
          if abs(abs(z)-1)>1e-9: break
          bb.append(np.angle(z)/(2*np.pi))
        if len(bb)<24: continue
        ub=U@np.array(bb)
        if abs(ub[rk:]-np.round(ub[rk:])).max()>1e-7: continue
        y=np.zeros(20); y[:rk]=ub[:rk]/np.array(d); th=W@y*N
        ti=np.round(th).astype(int)%N
        if abs(th-np.round(th)).max()>1e-6: continue
        chi=[int(sum(ti[ix(j,x[j])] for j in range(4)))%N for x in Q]
        yield dict(party=list(s),label=[[pi[j][l] for l in L] for j in range(4)],
          V=[[[[int(z.real),int(z.imag)] for z in row] for row in M] for M in V],phase=[int(z) for z in ti],rho=rho,chi=chi)
def step(g,t):
  o=[0]*12
  for i in range(12): o[g['rho'][i]]=(t[i]+g['chi'][i])%N
  return tuple((x-o[0])%N for x in o)
def orbits(gens):
  left=set((0,)+t for t in itertools.product((0,N//2),repeat=11)); reps=[]
  while left:
    p=min(left); reps.append(p); left.discard(p); st=[p]
    while st:
      q=st.pop()
      for g in gens:
        z=step(g,q)
        if z in left: left.discard(z); st.append(z)
  return len(reps)
out=dict(phase_unit="1/32 turn",generators={},half={})
random.seed(1)
SG=None
for nm,Q,goal in (("P",P,8),("P2",PP,12)):
  g=list(group(Q)); print(nm,"maps",len(g))
  sg=[x for x in g if all((c-x['chi'][0])%16==0 for c in x['chi'])]; random.shuffle(sg)
  gens=[];cur=2048
  for x in sg:
    n=orbits(gens+[x])
    if n<cur: gens.append(x);cur=n
    if cur==goal: break
  for x in list(gens):
    rest=[y for y in gens if y is not x]
    if rest and orbits(rest)==goal: gens=rest
  print(nm,"generators",len(gens),"orbits",cur); out["generators"][nm]=gens
  if nm=="P":
    # maps that send sign patterns to the half patterns of the X and Z characters
    for x in g:
      q=[(c-x['chi'][0])%N for c in x['chi']]
      if any(c%16 for c in q) and all(c%8 for c in q)==False and all(c%8==0 for c in q):
        key="".join(str((c//8)%2) for c in q)
        out["half"].setdefault(key,x)
    print("half patterns",list(out["half"]))
# extra kernel lines
PM=((0,1,2,3),(0,2,1,3),(0,3,1,2)); idx=[np.arange(1296).reshape((6,)*4).transpose(p).reshape(36,36) for p in PM]
out["lines"]={}
for c in (1,2,9,10,11,12):
  Q,fl,O=(P,F1[c-1],PP) if c<=8 else (PP,F2[c-9],P); v=np.zeros((6,)*4)
  for x,s in E.items(): v[x]=s
  for x in Q: v[x]=2**.5*(-1 if x in words(fl) else 1)
  v=v.ravel(); oi=[int(np.ravel_multi_index(x,(6,)*4)) for x in O]; res=[]
  for kind,sg in (("real",1),("imag",-1)):
    C=[]
    for o in oi:
      col=[]
      for I in idx:
        h=np.zeros(1296); h[o]=1; X=h[I]@v[I].T; col.append((X+sg*X.T).ravel())
      C.append(np.concatenate(col))
    _,s,Vt=np.linalg.svd(np.array(C).T); K=Vt[(s>1e-9).sum():]; Pj=K.T@K; seen=set()
    for b in range(12):
      w=Pj[b]
      if abs(w).max()<1e-9: continue
      w=np.round(w/w[np.argmax(abs(w)>1e-9)]).astype(int); assert (abs(w).sum())==4
      seen.add(tuple(int(z) for z in w))
    res+=[dict(kind=kind,vec=list(w)) for w in sorted(seen,reverse=True)]
  out["lines"][str(c)]=res; print(c,[r["kind"] for r in res])
json.dump(out,open(sys.argv[1],"w"))
