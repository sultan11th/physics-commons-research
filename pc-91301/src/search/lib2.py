import sys; sys.path.insert(0,sys.argv[1])
import lift, random
from lift import *
from multiprocessing import Pool
SEL=[(3,(4,8)),(5,(2,9)),(7,(2,8)),(9,(0,9)),(9,(2,7)),(11,(0,8)),(11,(2,6)),(13,(0,7)),(15,(0,6)),(15,(2,4)),(17,(0,5)),(19,(0,4)),(21,(0,3)),(23,(0,2)),(27,(0,0))]
GENS=[(L,i,j) for L in (1,2,3) for i in range(15) for j in range(i,15) if abs(SEL[i][0]-SEL[j][0])<=2*L<=SEL[i][0]+SEL[j][0]]
def setp(P): lift.p=P; lift.INV.clear()
def cub(f):
    q={a:tv(f,f,a,lift.p) for a in (0,2,4)}; return [tv(q[a],f,c,lift.p) for _,(a,c) in SEL]
def row(seed):
    P=lift.p; t=lambda F,G,r:tv(F,G,r,P)
    R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    A,B=cub(f),cub(g); r=[]
    T={L:t(f,g,9-L) for L in (1,2,3)};S={L:t(g,f,9-L) for L in (1,2,3)}
    for L,i,j in GENS:
        c=(SEL[i][0]+SEL[j][0]-2*L)//2
        r.append((t(T[L],t(A[i],B[j],c),2*L)[0]+t(S[L],t(B[i],A[j],c),2*L)[0])%P)
    q=lambda f:(lambda s:(t(s,t(f,f,2),11),t(s,t(f,f,4),9)))(t(f,f,0))
    a,b=q(f),q(g); h=lambda x,y:t(x,y,10)[0]
    return r+[h(a[0],b[0]),(h(a[0],b[1])+h(a[1],b[0]))%P,h(a[1],b[1]),pow(t(f,g,9)[0],4,P)]
def allrows(P,n=100):
    setp(P)
    with Pool(12) as pool: return pool.map(row,range(n))
