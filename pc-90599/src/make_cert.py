# builds certificate.json: float linear programs, then exact rational vertex solutions
import sys,json,os
sys.path.insert(0,sys.argv[1])
from core import *
from math import isqrt
from scipy.optimize import linprog
exec(open(sys.argv[1]+"/criterion.py").read())
b1=F(sys.argv[2]);MM=int(sys.argv[3]);kap,z2=F(1,2),F(1,3)
fn=f"{sys.argv[4]}/r_{b1.numerator}_{b1.denominator}_{MM}.json"
if not os.path.exists(fn): json.dump({m:[str(up(a)),str(up(b))] for m,(a,b) in rbounds(b1,kap,z2,MM).items()},open(fn,"w"))
r={int(m):(F(a),F(b)) for m,(a,b) in json.load(open(fn)).items()}
ex=expup(b1);c=up((ex-1)/(ex+3));eta=1-kap*b1;t=tails(b1,z2,r,MM)
ND=40
grid=[(sg,F(a,ND),F(p,ND)) for sg in (0,1) for a in list(range(0,ND+1))+[ND+4*k for k in range(1,60)] for p in range(-ND+6,13)]
C=np.array([[float(x) for x in atom_cols(*a)] for a in grid]).T
def solve(tg):
    # equality rows with two surplus columns for the amplitude rows
    sur=np.zeros((7,2));sur[1,0]=sur[2,1]=-1
    M=np.hstack([C,sur]);o=linprog(np.r_[np.ones(len(grid)),0,0],A_eq=M,b_eq=[float(x) for x in tg],method="highs-ds")
    if not o.success: return None,None
    order=[int(j) for j in np.argsort(-o.x) if o.x[j]>1e-11];cols=[]
    ec=lambda j: atom_cols(*grid[j]) if j<len(grid) else [F(-1) if i==j-len(grid)+1 else F(0) for i in range(7)]
    rest=[int(j) for j in np.argsort(1-(C.T@o.eqlin.marginals))] # complete a degenerate basis by reduced cost
    for j in order+[k for k in rest if k not in order]:
        if np.linalg.matrix_rank(np.array([[float(x) for x in ec(k)] for k in cols+[j]]),tol=1e-9)==len(cols)+1: cols.append(j)
        if len(cols)==7: break
    A=[[ec(j)[i] for j in cols]+[F(tg[i])] for i in range(7)]
    for i in range(7):
        p=next(k for k in range(i,7) if A[k][i]!=0);A[i],A[p]=A[p],A[i];A[i]=[x/A[i][i] for x in A[i]]
        for k in range(7):
            if k!=i and A[k][i]!=0: f=A[k][i];A[k]=[x-f*y for x,y in zip(A[k],A[i])]
    v=[A[i][7] for i in range(7)]
    if min(v)<0: return None,None
    at=[[grid[j][0],str(grid[j][1]),str(grid[j][2]),str(x)] for j,x in zip(cols,v) if j<len(grid) and x>0]
    return at,float(sum(F(a[3]) for a in at))
def step(src,dst,RI,RS,nus):
    best=None
    for nu in nus:
        ce=[solve(step_targets(c,e,z2,src,dst,F(nu),split(RI,RS)[1]))[0] for e in (eta,F(1))]
        if None in ce: continue
        ce=[[(a[0],F(a[1]),F(a[2]),F(a[3])) for a in at] for at in ce]
        sl=check_step(c,eta,z2,src,dst,F(nu),RI,RS,ce)
        om=float(sqrt_up(1+F(nu)**2*dst[0]**2)); val=1-float(split(RI,RS)[0])-om*float(split(RI,RS)[1])-max(float(sum(a[3] for a in at)) for at in ce)
        if best is None or val>best[0]: best=(val,nu,[[[a[0],str(a[1]),str(a[2]),str(a[3])] for a in at] for at in ce])
    return best or (-1,None,None)
best=None
q=F(sys.argv[5]);gr=F(sys.argv[6]);s2,g2,g=(F(x) for x in sys.argv[7:10])
print("start",start_ok(q,gr,eta))
for s in [F(x) for x in sys.argv[10:]]:
    L1=ledger(c,q,s2,s,1-q,t);L0=ledger(c,s,s,s,F(1),t)
    if not L0 or not L1: print(s,"no ledger");continue
    U=lambda x:F(int(x*10**4)+2,10**4);RI=U(max(L0['supI'],L1['supI']));RS=U(max(L0['supS'],L1['supS']));RI3=U(L1['sI'][3]);RS3=U(L1['sS'][3])
    a2=step((q,gr),(s2,g2),F(0),F(0),["0"]);a3=step((s2,g2),(s,g),RI3,RS3,["1/2","1","3/2","2"]);a=step((s,g),(s,g),RI,RS,["1","3/2","2","3","4"])
    ri=ring_check(c,z2,q,gr,L0,t); ri=-1 if ri is None else float(ri)
    print(s,"slacks: n=2 %.4f n=3 %.4f steady %.4f ring %.4f"%(a2[0],a3[0],a[0],ri),"nu",a[1],"RI,RS %.4f %.4f"%(RI,RS),flush=True)
    m=min(a2[0],a3[0],a[0],ri)
    if best is None or m>best[0]: best=(m,dict(beta1=str(b1),params=dict(q=str(q),gr=str(gr),s2=str(s2),g2=str(g2),s=str(s),g=str(g),nu3=str(a3[1]),nu=str(a[1]),RI=str(RI),RS=str(RS),RI3=str(RI3),RS3=str(RS3)),step2=a2[2],step3=a3[2],steady=a[2]))
if best is None: sys.exit()
print("best",best[0])
if best[0]>0: json.dump(best[1],open(f"{sys.argv[4]}/cert_{b1.numerator}_{b1.denominator}_{os.getpid()}.json","w"),indent=0); print("written",os.getpid())
