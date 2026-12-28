import numpy as np, itertools, math
from fractions import Fraction as Fr
# ---- monomials of equivariant functions, multidegree n_i in Q_i: integer matrices with margins (1,n1..n4); index 0 = open slot
def margins(mar):
    k=len(mar);out=[]
    def rec(r,cols,rows):
        if r==k:
            if not any(cols): out.append(tuple(rows))
            return
        def fill(c,left,row):
            if c==k:
                if left==0: rec(r+1,tuple(cols[j]-row[j] for j in range(k)),rows+[tuple(row)])
                return
            for t in range(min(left,cols[c])+1): fill(c+1,left-t,row+[t])
        fill(0,mar[r],[])
    rec(0,tuple(mar),[]);return out
def evmon(mons,V):
    """V: (S,3,4) unit columns. value (mons,S,3,3). N[i][j] edges i->j = <v_i|v_j>; row0->j: ket... F = |v_j><v_i| for 0->j , i->0 reversed"""
    S=len(V);G=np.einsum('sai,saj->sij',V.conj(),V);out=np.empty((len(mons),S,3,3),complex);I=np.eye(3)
    K=np.einsum('sai,sbj->sijab',V,V.conj())
    pw=[np.ones_like(G),G,G*G,G**3]
    for m,N in enumerate(mons):
        c=np.ones(S,complex)
        for i in range(1,5):
            for j in range(1,5):
                if i!=j and N[i][j]: c=c*pw[N[i][j]][:,i-1,j-1]
        if N[0][0]: out[m]=c[:,None,None]*I
        else:
            j=N[0].index(1);i=[r[0] for r in N].index(1)
            # chain: F = |v_i> <v_i|..|v_j> <v_j| : i is first letter, j last. path 0->j ... wait orientation: edges a->b = <a|b>
            out[m]=c[:,None,None]*K[:,j-1,i-1]
    return out
def contr(N,y,n):
    """average over choice of in-edge/out-edge copies of node y, replace one Q_y by identity. returns dict monomial->coef (with a loop restoring degree)."""
    k=len(N);d={}
    for a in range(k):
        for b in range(k):
            ia=N[a][y];ob=N[y][b]
            if not ia or not ob: continue
            M=[list(r) for r in N]
            if a==y and b==y:
                L=N[y][y] # same loop: factor 3 (prob L/n^2), different loops: merge (prob L(L-1)/n^2)
                w=Fr(3*L+L*(L-1),n*n)
            else:
                w=Fr(ia*ob,n*n);M[a][y]-=1;M[y][b]-=1;M[a][b]+=1;M[y][y]+=1
            t=tuple(map(tuple,M));d[t]=d.get(t,0)+w
    return d
def Kmat(mons,y,n):
    ix={m:i for i,m in enumerate(mons)};K=np.zeros((len(mons),)*2)
    for j,m in enumerate(mons):
        for t,w in contr(m,y,n).items(): K[ix[t],j]+=float(w)
    return K
def samples(S,rng):
    V=rng.normal(size=(S,3,4))+1j*rng.normal(size=(S,3,4));return V/np.linalg.norm(V,axis=1,keepdims=True)
def ri(X): X=X.reshape(len(X),-1);return np.concatenate([X.real,X.imag],1)
def permmon(N,s): # s: relabel node i->s[i] (s[0]=0)
    k=len(N);M=[[0]*k for _ in range(k)]
    for i in range(k):
        for j in range(k): M[s[i]][s[j]]=N[i][j]
    return tuple(map(tuple,M))
