import sys; sys.path.insert(0,sys.argv[1])
import quot,lift,pickle,json,time,random,math
from quot import *
from star import Q
D=pickle.load(open(sys.argv[1]+'/dualx.pkl','rb')); PB=(1<<4423)-1; PS=(1<<61)-1
# X_b
Xs=[]
for bi,(k,cv) in enumerate(zip(D['keys'],D['cov'])):
    V=[[Q(*x) for x in v] for v in D['V'][bi]]; K=len(V); m=len(cv); Z=[[None]*K for _ in range(K)]
    for p,a,b in D['Z']:
        if p[0]==bi: Z[p[1]][p[2]]=Z[p[2]][p[1]]=Q(a,b)
    VZ=[[sum((Z[a][b]*V[b][j] for b in range(K)),Q(0)) for j in range(m)] for a in range(K)]
    Xs.append([[sum((V[a][i]*VZ[a][j] for a in range(K)),Q(0)) for j in range(m)] for i in range(m)])
def md(x): return x.numerator*pow(x.denominator,-1,quot.P)%quot.P
def trow(seed):
    P=quot.P; R=random.Random(seed); f=[R.randrange(-3,4) for _ in range(10)]; g=[R.randrange(-3,4) for _ in range(10)]
    A,B=cub(f),cub(g); N=t(f,g,9)[0]; T3=t(f,g,6); t4=pow(N,4,P); t3=-t(T3,T3,6)[0]*N*N%P
    b=b22(f,g); ra=(t3-MD['la']*t4)%P; rb=-MD['lb']*t4%P
    for bi,k in enumerate(D['keys']):
        L=B22[k]; ix=[L.index(tuple(c)) for c in D['cov'][bi]]; pr={}; q=0
        for i in range(len(L)):
            for j in range(i,len(L)): pr[i,j]=pr[j,i]=b[k][q]; q+=1
        for i,ii in enumerate(ix):
            for j,jj in enumerate(ix):
                xa,xb=MD[bi,i,j]; ra-=xa*pr[ii,jj]; rb-=xb*pr[ii,jj]
    return ideal(f,g,A,B)+[ra%P,rb%P]
def setP(P):
    global MD,t
    quot.P=P; lift.p=P; lift.INV.clear(); quot.t=t=lambda F,G,r:tv(F,G,r,P)
    MD={(bi,i,j):(md(x.a),md(x.b)) for bi,X in enumerate(Xs) for i,r in enumerate(X) for j,x in enumerate(r)}; MD['la']=md(D['lam'][0]); MD['lb']=md(D['lam'][1])
def job(o):
    nr=len(o); M=[[r[k] for k in o]+r[-2:] for r in rowsB[:nr]]; RR,pv=rref(M,nr)
    if len(pv)<nr: return None
    ua=[rat(r[-2]) for r in RR]; ub=[rat(r[-1]) for r in RR]
    for r in rowsB[nr:]:
        if (sum(md(u)*r[k] for u,k in zip(ua,o))-r[-2])%PB or (sum(md(u)*r[k] for u,k in zip(ub,o))-r[-1])%PB: return None
    return max(len(str(u)) for u in ua+ub),o,ua,ub
if __name__=='__main__':
    t0=time.time(); setP(PS)
    with Pool(12) as pool: rs=pool.map(trow,range(90),chunksize=4)
    ng=len(G2); w=lambda k:SEL[G2[k][1]][0]+SEL[G2[k][2]][0]; ords=[]
    for s in range(12):
        o=list(range(ng)); random.Random(s).shuffle(o); o.sort(key=[w,lambda k:(G2[k][0],w(k)),lambda k:(-G2[k][0],w(k)),lambda k:-w(k)][s%4])
        RR,pv=rref([[r[k] for k in o]+r[-2:] for r in rs]); 
        if s==0: print('rank',len(pv),'targets in ideal',ng not in pv and ng+1 not in pv,time.time()-t0,flush=True)
        ords.append(sorted(o[c] for c in pv))
    setP(PB)
    with Pool(12) as pool: rowsB=pool.map(trow,range(100,172),chunksize=2)
    print('big rows',time.time()-t0,flush=True)
    uo=[list(x) for x in {tuple(o) for o in ords}]
    with Pool(12) as pool: res=[r for r in pool.map(job,uo,chunksize=1) if r]
    res.sort(key=lambda r:r[0]); print('orders',len(uo),'len',[r[0] for r in res],time.time()-t0)
    _,o,ua,ub=res[0]; pickle.dump((ngs:=[G2[k] for k in o],ua,ub),open(sys.argv[1]+'/mult.pkl','wb')); print(len(o))
