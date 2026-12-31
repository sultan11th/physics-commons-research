# numerical test of Lemma 1 at two loops and finite d, for every diagram and every time order.
# A_d(r1,r2) = directional average of the p^2 coefficient. usage: finite_d.py processes
import sys, numpy as np
from scipy.special import roots_gegenbauer, roots_jacobi
def trees(L):
    if L==1: return [None]
    return [(a,b) for i in range(1,L) for a in trees(i) for b in trees(L-i)]
def diagrams():
    out=[]
    for t in trees(5):
        nodes=[]; c=[0]
        def rec(t):
            if t is None: c[0]+=1; return ('l',c[0]-1)
            a=rec(t[0]); b=rec(t[1]); nodes.append((a,b)); return ('n',len(nodes)-1)
        rec(t)
        for ext in range(5):
            q=[l for l in range(5) if l!=ext]
            for prs in (((q[0],q[1]),(q[2],q[3])),((q[0],q[2]),(q[1],q[3])),((q[0],q[3]),(q[1],q[2]))):
                lm=[None]*5; lm[ext]=(1,0,0)
                for j,(a,b) in enumerate(prs):
                    u=[0,0,0]; u[j+1]=1; lm[a]=tuple(u); lm[b]=tuple(-z for z in u)
                mom=[]; ok=True
                for i,(a,b) in enumerate(nodes):
                    g=lambda r: mom[r[1]] if r[0]=='n' else lm[r[1]]
                    K=tuple(x+y for x,y in zip(g(a),g(b)))
                    if i<3 and not any(K[1:]): ok=False; break
                    mom.append(K)
                if ok: out.append((list(nodes),ext,prs,lm,mom))
    return out
def orders(nodes):
    ch=[{r[1] for r in ab if r[0]=='n'} for ab in nodes]
    def rec(s):
        if len(s)==4: yield s; return
        for v in range(4):
            if v not in s and ch[v]<=set(s): yield from rec(s+[v])
    return list(rec([]))
def values(r1,r2,d,p=1e-4,nc=48):
    """all A_d for all (diagram, time order), d=None means the orthogonal value"""
    if d is None: c=np.zeros(1); s=np.zeros(1); al=np.zeros(1); w=np.ones(1)
    else:
        x,wx=roots_gegenbauer(nc,(d-2)/2); z,wz=roots_jacobi(4,(d-4)/2,0)     # s=|p in plane|^2 has density (1-s)^((d-4)/2)
        A=2*np.pi*np.arange(8)/8+.1
        c,s,al=[q.ravel() for q in np.meshgrid(x,(1+z)/2,A,indexing='ij')]
        w=(wx[:,None,None]/wx.sum()*wz[None,:,None]/wz.sum()*np.ones(8)/8).ravel()
    B=len(c); O=np.zeros(B)
    k=[p*np.stack([np.sqrt(s)*np.cos(al),np.sqrt(s)*np.sin(al),np.sqrt(1-s),O],1),
       r1*np.stack([O+1,O,O,O],1), r2*np.stack([c,np.sqrt(1-c*c),O,O],1)]
    I4=np.eye(4); pr=lambda K: I4-K[:,:,None]*K[:,None,:]/(K*K).sum(1)[:,None,None]
    P=[pr(q) for q in k]                       # (B,4,4), column = projected basis vector
    # axes: B, pol1, pol2, e0, component
    lp1=np.broadcast_to(P[1][:,:,None,None,:],(B,4,4,4,4)); lp2=np.broadcast_to(P[2][:,None,:,None,:],(B,4,4,4,4)); lp0=np.broadcast_to(P[0][:,None,None,:,:],(B,4,4,4,4))
    form=lambda m: m[0]*k[0]+m[1]*k[1]+m[2]*k[2]
    res=[]
    for nodes,ext,prs,lm,mom in DG:
        lv=[None]*5; lv[ext]=lp0
        for j,(a,b) in enumerate(prs): lv[a]=lv[b]=(lp1,lp2)[j]
        V=[]; Ks=[form(m) for m in mom]
        for i,(a,b) in enumerate(nodes):
            va=V[a[1]] if a[0]=='n' else lv[a[1]]; vb=V[b[1]] if b[0]=='n' else lv[b[1]]
            f=np.einsum('bxyzc,bc->bxyz',va,Ks[i])         # divergence form
            U=f[...,None]*vb
            q=np.einsum('bxyzc,bc->bxyz',U,Ks[i])/(Ks[i]**2).sum(1)[:,None,None,None]
            V.append(U-q[...,None]*Ks[i][:,None,None,None,:])
        t=np.einsum('bxyzz->bz',V[-1])
        N=t[:,3] if d is None else ((d-3)*t[:,3]+t[:,:3].sum(1))/(d-1)
        par={r[1]:i for i,ab in enumerate(nodes) for r in ab if r[0]=='n'}; lpn={r[1]:i for i,ab in enumerate(nodes) for r in ab if r[0]=='l'}
        E=[(q*q).sum(1) for q in Ks]
        for o in orders(nodes):
            pos={v:q for q,v in enumerate(o)}; D=np.ones(B)
            for j in range(3):
                e=np.zeros(B)
                for v in range(3):
                    if pos[v]<=j<pos[par[v]]: e=e+E[v]
                for m,(a,b) in enumerate(prs):
                    x,y=sorted((pos[lpn[a]],pos[lpn[b]]))
                    if x<=j<y: e=e+(r1,r2)[m]**2
                D=D*e
            res.append((w*N/D).sum()/p**2)
    return np.array(res)
DG=diagrams()
def job(a): return a,values(*a)
if __name__=='__main__':
    from multiprocessing import Pool
    Rs=[(1.,1.),(1.,1.5),(1.,4.),(1.,20.),(1.,100.),(1.,1000.),(1.5,1.),(4.,1.),(20.,1.),(100.,1.),(1000.,1.)]
    ds=[10,14,20,50,200,2000,None]
    with Pool(int(sys.argv[1])) as pool: R=dict(pool.imap_unordered(job,[(a,b,d) for a,b in Rs for d in ds]))
    print('diagrams',len(DG),'time orders',len(R[(1.,1.,None)]))
    print('largest |A_d| r1^2 r2^2 over all (diagram, time order), rows r1,r2, columns d =',ds)
    for a,b in Rs: print(a,b,*['%.4f'%(abs(R[(a,b,d)]).max()*a*a*b*b) for d in ds])
    print('largest d*|A_d-A_inf| r1^2 r2^2')
    for a,b in Rs: print(a,b,*['%.3f'%(d*abs(R[(a,b,d)]-R[(a,b,None)]).max()*a*a*b*b) for d in ds[:-1]])
    g=[(a,b) for a,b in Rs]
    print('orthogonal sums',*['%.12f'%(R[(a,b,None)].sum()*a*a*b*b) for a,b in g[:3]])
