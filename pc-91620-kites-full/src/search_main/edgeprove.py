import sys;sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else "code")
import numpy as np,time,json
from edget import *
LA=(1.,.8,.62,.47,.35,.25,.17,.1,.05)
def rat(Nm,Dn):
    """entrywise small f>0 with f*Dn-Nm>0 on the whole box (inf if none found); Dn>0 is checked elsewhere"""
    lo=Dn.lower();ex=np.where(lo>0,Nm.upper()/np.where(lo>0,lo,1.),np.inf);r=np.maximum(Nm.c[0]/Dn.c[0],0.);ex=np.maximum(ex,r)*(1+1e-9)+1e-6;out=np.full(r.shape,np.inf)
    with np.errstate(all='ignore'):
        for la in LA:
            t=r+la*(ex-r);t=np.where(np.isfinite(t),t,1e9);ok=((Dn.ent(t,0*t)-Nm).lower()>0)&(t<1e8);out=np.where(ok,np.minimum(t,out),out)
    return out
def prove(xl,xh,ll,lh,pl,ph,y0,N,copy):
    """copy: index array 0/1 of the dominant copy (same for the whole batch)"""
    r=run(xl,xh,ll,lh,pl,ph,y0,N);D=[2*copy,2*copy+1];S=[2-2*copy,3-2*copy];X=r['X']
    g=lambda k,I,J:TM(X[k].c[...,I[0]:I[1]+1,J[0]:J[1]+1],X[k].R[...,I[0]:I[1]+1,J[0]:J[1]+1])
    dd=[g(k,D,D) for k in range(4)];pos=np.all([x.lower()>0 for x in dd],axis=(0,-1,-2))&r['okt']
    mx=lambda a:np.max(a,axis=(-1,-2))
    ph0=np.max([mx(rat(sg*1.*g(k,I,J)if sg>0 else -g(k,I,J),dd[k])) for k in range(4) for I,J in ((D,S),(S,D)) for sg in (1,-1)],0)
    ps=np.max([mx(rat(-g(k,S,S),dd[k])) for k in range(4)],0);Ga=np.max([mx(rat(g(k,S,S),dd[k])) for k in range(4)],0)
    flr=lambda T:TM(T.c[...,::-1,:],T.R[...,::-1,:]);flc=lambda T:TM(T.c[...,::-1],T.R[...,::-1])
    H=r['HT'];Hd=TM(H.c[...,D[0]:D[1]+1,D[0]:D[1]+1],H.R[...,D[0]:D[1]+1,D[0]:D[1]+1])
    ze=np.max([mx(rat(flr(dd[k]),dd[k])) for k in (2,3)]+[mx(rat(flc(dd[k]),dd[k])) for k in (1,3)]+[mx(rat(flr(Hd),Hd))],0);pos&=(Hd.lower()>0).all((-1,-2))
    Hs=TM(H.c[...,S[0]:S[1]+1,S[0]:S[1]+1],H.R[...,S[0]:S[1]+1,S[0]:S[1]+1]);pos&=(Hs.lower()>0).all((-1,-2))
    s=r['s'].hi;f,q,G,z=ph0.copy(),ps.copy(),Ga.copy(),ze.copy()
    with np.errstate(all='ignore'):
        def step(f,q,G,z):
            ka=4+8*s*f*z;yk=y0**(-ka)*(1+1e-12);I=ze*(yk-1)/ka*(1+1e-10);m=np.maximum(G,q);return ph0+2*s*I*(1+m+2*f*f),ps+4*s*f*I*(1+q),Ga+4*s*f*I*(1+G),ze*yk
        for _ in range(40):f,q,G,z=[np.minimum(v,1e3) for v in step(f,q,G,z)]
        f,q,G,z=f*1.01+.002,q*1.01+.002,G*1.01+.002,z*1.01;n=step(f,q,G,z);good=(n[0]<f)&(n[1]<q)&(n[2]<G)&(n[3]<z)
    return pos&good&(q<1),dict(pos=pos,ph0=ph0,ps=ps,G=Ga,ze=ze,q=q)
def Y0(p,near):
    if 1:return .971 if p<.36 else .968 if p<.42 else .952 if p<.57 else .937 if p<.75 else .922
    return .952 if p<.4 else .945 if p<.47 else .935 if p<.57 else .92 if p<.7 else .905
def NN(y):return int((17 if y>.96 else 14)/(1-y))+60
if __name__=="__main__":
    w=[float(v) for v in sys.argv[2:5]]
    for p in (.36,.5,.7,.95):
        for copy,xs in ((1,[.36,.45,.55]),(0,[.6,.7,.8])):
            x=np.repeat(xs,3).astype(float);l=np.tile([.055,.03,.004],3);o=np.ones(9);t0=time.time()
            ok,i=prove(x-w[0],x+w[0],np.maximum(l-w[1],0),l+w[1],p*o-w[2],p*o+w[2],Y0(p,0),NN(Y0(p,0)),copy)
            print(p,copy,"%.2fs"%(time.time()-t0),ok.astype(int),"q",np.round(i['q'],2),"ph",np.round(i['ph0'],2),"z",np.round(i['ze'],1))
