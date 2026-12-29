# exact quotient (mod ideal T1,T2) data for all Gram blocks. output w/quot.pkl
import sys; sys.path.insert(0,sys.argv[1])
import lift,random,pickle,time
from lift import *
from lib2 import SEL,cub
from multiprocessing import Pool
P=(1<<1279)-1; lift.p=P
t=lambda F,G,r:tv(F,G,r,P)
QO={0:18,2:14,4:10,6:6,8:2}; QA=[0,2,4,6,8]
G2=[(L,i,j) for L in (1,2) for i in range(15) for j in range(i,15) if abs(SEL[i][0]-SEL[j][0])<=2*L<=SEL[i][0]+SEL[j][0]]
B22={}  # (J,'S'/'D') -> list of (a,b)
for J in range(0,37,2):
    for a in QA:
        for b in QA:
            if a<=b and abs(QO[a]-QO[b])<=J<=QO[a]+QO[b]:
                r=(QO[a]+QO[b]-J)//2
                if a<b or r%2==0: B22.setdefault((J,'S'),[]).append((a,b))
                if a<b or r%2==1: B22.setdefault((J,'D'),[]).append((a,b))
B31={}
for J in range(0,37,2):
    for i,(o,_) in enumerate(SEL):
        if abs(o-9)<=J<=o+9: B31.setdefault((J,'C'),[]).append(i)
def b22(f,g):
    qf={a:t(f,f,a) for a in QA}; qg={a:t(g,g,a) for a in QA}; out={}
    for (J,s),L in B22.items():
        H=[]
        for a,b in L:
            r=(QO[a]+QO[b]-J)//2; x=t(qf[a],qg[b],r); y=t(qf[b],qg[a],r); sg=(-1)**r*(1 if s=='S' else -1)
            H.append([(u+sg*v)%P for u,v in zip(x,y)])
        out[J,s]=[(1 if s=='S' else -1)*t(H[i],H[j],J)[0]%P for i in range(len(H)) for j in range(i,len(H))]
    return out
def b31(f,g,A,B):
    out={}; mf=[-x%P for x in f]
    for (J,s),L in B31.items():
        X=[t(A[i],g,(SEL[i][0]+9-J)//2) for i in L]; Y=[t(B[i],mf,(SEL[i][0]+9-J)//2) for i in L]
        out[J,s]=[(t(X[i],Y[j],J)[0]+t(X[j],Y[i],J)[0])%P for i in range(len(L)) for j in range(i,len(L))]
    return out
def ideal(f,g,A,B):
    T={L:t(f,g,9-L) for L in (1,2)};S={L:t(g,f,9-L) for L in (1,2)}; r=[]
    for L,i,j in G2:
        c=(SEL[i][0]+SEL[j][0]-2*L)//2
        r.append((t(T[L],t(A[i],B[j],c),2*L)[0]+t(S[L],t(B[i],A[j],c),2*L)[0])%P)
    return r
def row(seed):
    R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    A,B=cub(f),cub(g); N=t(f,g,9)[0]; T3=t(f,g,6)
    return ideal(f,g,A,B),[pow(N,4,P),-t(T3,T3,6)[0]*N*N%P],b22(f,g),b31(f,g,A,B)
if __name__=='__main__':
    t0=time.time()
    with Pool(12) as pool: R=pool.map(row,range(96),chunksize=4)
    print('rows',time.time()-t0,flush=True)
    keys=[('T',0),('T',1)]+[(k,q) for k in R[0][2] for q in range(len(R[0][2][k]))]+[(k,q) for k in R[0][3] for q in range(len(R[0][3][k]))]
    ng=len(G2); M=[r[0]+r[1]+[v for k in r[2] for v in r[2][k]]+[v for k in r[3] for v in r[3][k]] for r in R]
    print('cols',len(M[0]),flush=True); RR,pv=rref(M,ng+2+sum(len(v) for v in R[0][2].values()))
    q=[c for c in pv if c>=ng]; print('ideal rank',sum(c<ng for c in pv),'quotient',len(q),[keys[c-ng] for c in q],time.time()-t0,flush=True)
    rowsq=[r for r,c in zip(RR,pv) if c>=ng]
    assert all(not any(r[ng+2+sum(len(v) for v in R[0][2].values()):]) for r in [])  
    co={keys[c-ng]:[rat(r[c]) for r in rowsq] for c in range(ng,len(M[0]))}
    mx=max(max(len(str(x.numerator)),len(str(x.denominator))) for v in co.values() for x in v); print('digits',mx,time.time()-t0)
    pickle.dump(dict(keys=keys,basis=[keys[c-ng] for c in q],co=co,B22=B22,B31=B31),open(sys.argv[1]+'/quot.pkl','wb'))
