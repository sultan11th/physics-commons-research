import sys;sys.path.insert(0,sys.argv[1]);import kern;from kern import *
def rowsred(kind,typ,cb):
    """returns the two rref matrices (natural order) as reduced constraint rows"""
    n=len(cb);V,W=strings();X=evp(typ,cb,V,W);S=sum((V[:,:,x][:,:,None]*W[:,:,x][:,None,:]) for x in range(4))%P;det=0
    for p,s in P3: det=det+s*S[:,0,p[0]]*S[:,1,p[1]]%P*S[:,2,p[2]]
    top=(det%P)==1;assert all((det%P==0)|top);rng=np.random.default_rng(5);res=[]
    for sg in (1,-1):
        L=(3+sg*r5p)*inv(2)%P;rows=[]
        for x in X:
            if kind=='F':
                Y=sum(S[:,:,k][:,:,None]*x[:,k][:,None,:] for k in range(3))-L*x;Y=np.where(top[:,None,None],Y,x)
            else: Y=sum(W[:,k,0][:,None,None]*x[:,k][:,None,:] for k in range(3))
            rows.append((Y%P).reshape(-1))
        C=np.array(rows,object).T;Rn=rng.integers(1,1<<30,size=(n+12,C.shape[0])).astype(object);res.append(rref((Rn@C)%P)[0])
    return res
def kern_order(res,order):
    n=len(order);(A,pa),(B,pb)=[rref([[r[j] for j in order] for r in M]) for M in res]
    if pa!=pb: return None
    fr=[j for j in range(n) if j not in pa];N=[[(Fr(0),Fr(0))]*len(fr) for _ in range(n)];h=0;tot=0
    for b,f in enumerate(fr):
        N[order[f]][b]=(Fr(1),Fr(0))
        for a,j in enumerate(pa):
            x,y=-A[a][f]%P,-B[a][f]%P
            if x or y:
                q=(ratrec((x+y)*inv(2)%P),ratrec((x-y)*inv(2*r5p)%P));N[order[j]][b]=q;hh=max(*[abs(t.numerator) for t in q],*[t.denominator for t in q]);h=max(h,hh);tot+=math.log(hh)+.3
    return h,tot,N
def job2(a):
    i,res,seed=a;n=len(res[0][0]);rng=np.random.default_rng(seed)
    w=np.arange(n)[::-1]*1.;w=w+rng.normal(size=n)*[0,5,20,60,200][seed%5];order=list(np.argsort(w));r=kern_order(res,order);return (i,)+(r if r else (1<<99,1e9,None))
if __name__=='__main__':
    t=time.time();cbs=[basis(i) for i in range(5)]
    with mp.get_context('fork').Pool(12) as p:
        RR=p.starmap(rowsred,[(BL[i][0],BL[i][1],cbs[i]) for i in range(5)]);best=[None]*5
        for i,h,tot,N in p.imap_unordered(job2,[(i,RR[i],s) for i in range(5) for s in range(300)],chunksize=5):
            if N is not None and (best[i] is None or (tot)<best[i][1]): best[i]=(h,tot,N)
    for i in range(5):
        h,tot,N=best[i];Nf=np.array([[float(a)+float(b)*5**.5 for a,b in x] for x in N]);print(BL[i][:3],'height',h,'score %.0f'%tot,'nnz',int((abs(Nf)>0).sum()),'shape',Nf.shape,'max %.1f'%abs(Nf).max(),'dens',sorted({q.denominator for x in N for y in x for q in y})[:20])
    pickle.dump(dict(cbs=cbs,N=[b[2] for b in best]),open('kern.pkl','wb'));print('%.0fs'%(time.time()-t))
