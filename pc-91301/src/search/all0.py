# exact data without ideal: 88-dim space of invariants; objective Tr rho3^2 N^2
import sys; sys.path.insert(0,sys.argv[1])
import quot,lift,pickle,time,random
from quot import *
P5=(1<<521)-1
def setP(P):
    global t; quot.P=P; lift.p=P; lift.INV.clear(); quot.t=t=lambda F,G,r:tv(F,G,r,P)
def row0(seed):
    P=quot.P; R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    N=t(f,g,9)[0]; tl=[(-1)**L*t(t(f,g,9-L),t(f,g,9-L),2*L)[0]%P for L in range(4)]
    R3=[[sum(comb(6,l)*f[a+l]*(-1)**(b+l)*g[9-b-l] for l in range(7)) for b in range(4)] for a in range(4)]  # conj x_i = (-1)^i g_{9-i}... sign
    tr=sum(comb(3,a)*comb(3,b)*R3[a][b]*R3[b][a] for a in range(4) for b in range(4))%P
    b=b22(f,g); return [N**4%P]+[tl[L]*N*N%P for L in range(1,4)]+[tr*N*N%P]+[v for k in b for v in b[k]]
if __name__=='__main__':
    t0=time.time(); setP(P5)
    with Pool(12) as pool: rs=pool.map(row0,range(98),chunksize=4)
    print(time.time()-t0,len(rs[0])); RR,pv=rref(rs); print('rank',len(pv),pv[:8],time.time()-t0)
    co=[[rat(r[c]) for r in RR] for c in range(len(rs[0]))]; print('Tr rho3^2 = N^2*',[str(x) for x in co[4][:5]],'zero else',not any(co[4][5:]))
    keys=[(k,q) for k in B22 for q in range(len(B22[k])*(len(B22[k])+1)//2)]
    pickle.dump(dict(co=co,pv=pv,keys=keys),open(sys.argv[1]+'/all0.pkl','wb')); print('digits',max(len(str(x)) for c in co for x in c))
