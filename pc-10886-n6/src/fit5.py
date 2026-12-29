# Fit of a cell: as fit2.py, with the interior-point solver, denser grids and averaging of iterates. Used for the two intervals next to 1/2.
import sys,time,json; sys.path.insert(0,'work')
import numpy as np, core; import vf2 as vf
from vf2 import *
from lpce import CellLP
from scipy.optimize import linprog
DP=11
def quant(a,b=24): return np.round(np.asarray(a)*2.0**b)/2.0**b
class Fitter:
    def __init__(s,L,x0,x1,gap=None,Es=22,Ec=14,step=.12):
        s.x=(x0,x1); s.gap=gap
        s.W=Window(L,x0,x1,gap,Es=Es,Ec=Ec)
        Ms=[s.W.M.m[q] for q in range(3)]
        if Fr(x1)-Fr(x0)<Fr(1,2000): Ms=[Ms[0],Ms[2]]
        s.C=CellLP(L,[x0,x1],gapfree=gap is None,Es=Es,Ec=Ec,step=step,Ms=Ms)
    def wicks(s,r,ph):
        a,b=[core.wick(r,ph,float(Fr(x))) for x in s.x]; return [a,b] if len(s.C.Ms)==2 else [a,(a+b)/2,b]
    def rows_hi(s,extra_mid,extra_tail):
        C=[v.T for V in s.C.hi for v in V]+list(s.C.T)
        for l,D in extra_mid:
            _,_,V=s.C.pre(l,[D]); C+=[v.T for v in V]
        if extra_tail:
            S=np.array([a for a,_ in extra_tail]);w=np.array([b for _,b in extra_tail]); S=np.maximum(S,1e-6)
            E=s.C.Es/S; j=w*(E-s.C.jo); J=j*(j+1)
            C+=[np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]) for M in s.C.Ms]
        C=np.concatenate(C); return C/np.abs(C).max(1)[:,None]
    def rows_low(s,wts,r,ph,extra,cell):
        A=[];H=[]; nc=s.C.nc
        def one(l,D,B,V,Wt,r,ph,diag):
            h=s.C.bl.h(l,D,r,ph,B)
            for v in V:
                sc=1/np.maximum(np.abs(v).max(0)[:,None],np.abs(h))
                if diag:
                    ii=np.arange(len(D)); A.append(np.einsum('cd,dk,d->dkc',v,Wt,sc[ii,ii]).reshape(len(D),-1)); H.append(h[ii,ii]*sc[ii,ii])
                else: A.append(np.einsum('cd,zk,dz->dzkc',v,Wt,sc).reshape(-1,Wt.shape[1]*nc)); H.append((h*sc).ravel())
        for (l,D,B,V) in s.C.tab: one(l,D,B,V,wts[0],r,ph,False)
        by={}
        for l,D,p,q in extra: by.setdefault(l,[]).append((D,p,q))
        for l,L in by.items():
            D,p,q=np.array(L).T; D2,B,V=s.C.pre(l,D); s0,s1,f0,f1=cell
            one(l,D2,B,V,wts[1](p,q),core.RS*np.exp(s0+(s1-s0)*p),f0+(f1-f0)*q,True)
        return np.concatenate(A),np.concatenate(H)
    def cell(s,c4,t,Gh,ng=(4,4),maxit=12,mumin=2e-5,Ab=1e5,verbose=False,tslack=None):
        nc=s.C.nc; s0,s1,f0,f1=c4; eps=cut_error(s.W,s1,Gh); cell=mkcell(c4)
        W4=lambda P,Q: np.stack([(1-P)*(1-Q),P*(1-Q),(1-P)*Q,P*Q],1)
        ch=lambda n:(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
        P,Q=[a.ravel() for a in np.meshgrid(ch(ng[0]),ch(ng[1]))]
        el=[];em=[];et=[];full=[]
        g=np.linspace(0,1,17); Pf,Qf=[a.ravel() for a in np.meshgrid(g,g)]; Wf=W4(Pf,Qf)
        wmax=max(core.wick(core.RS*np.exp(s0+(s1-s0)*Pf),f0+(f1-f0)*Qf,float(Fr(x))).max() for x in s.x)
        slack=4e-5+((s1-s0)**2+(f1-f0)**2)*1.5e-3 if tslack is None else tslack
        hist=[]
        for it in range(maxit):
            A,h=s.rows_low((W4(P,Q),W4),core.RS*np.exp(s0+(s1-s0)*P),f0+(f1-f0)*Q,el,c4)
            Ch=s.rows_hi(em,et); Z=np.zeros((4*len(Ch),4*nc))
            for k in range(4): Z[k*len(Ch):(k+1)*len(Ch),k*nc:(k+1)*nc]=Ch
            Ar=[];br=[]
            for wk,M in zip(s.wicks(core.RS*np.exp(s0+(s1-s0)*Pf),f0+(f1-f0)*Qf),s.C.Ms):
                Ar.append(np.einsum('zk,c->zkc',Wf,M[:,0,0]).reshape(-1,4*nc)); br.append(1-eps-slack-t*wk)
            Ar=np.concatenate(Ar); br=np.concatenate(br)
            AA=np.vstack([np.hstack([A,np.ones((len(A),1))]),np.hstack([Z,np.ones((len(Z),1))]),np.hstack([Ar,np.zeros((len(Ar),1))])])
            bb=np.concatenate([h,np.zeros(len(Z)),br]); c=np.zeros(4*nc+1); c[-1]=-1
            res=linprog(c,A_ub=AA,b_ub=bb,bounds=[(-Ab,Ab)]*(4*nc)+[(None,1)],method='highs-ipm',options=dict(time_limit=240))
            if res.x is None: return dict(ok=False,why='lp '+str(res.status),it=it)
            mu=res.x[-1]
            if verbose: print(' it',it,'mu',mu,'cuts',len(el),len(em),len(et),flush=True)
            if mu<mumin: return dict(ok=False,why='mu %.2e'%mu,it=it)
            a=quant(res.x[:-1].reshape(4,nc))
            T=s.W.check_tail(a); D=s.W.check_mid(a); Lw=check_low(s.W,a,cell,dp=DP,dq=DP); F=check_final(s.W,a,c4,t,eps)
            if verbose: print('  ',T[:2],D[:2],Lw[:2],F,flush=True)
            hist.append(res.x[:-1].reshape(4,nc))
            if not (T[0] and D[0] and Lw[0]):
                for k in (2,3,5,8,99):
                    if len(hist)<min(k,99) and k!=99 or len(hist)<2: continue
                    a2=quant(np.mean(hist[-k:],0))
                    if not (check_final(s.W,a2,c4,t,eps)[0] and s.W.check_tail(a2)[0] and s.W.check_mid(a2)[0]): continue
                    if check_low(s.W,a2,cell,dp=DP,dq=DP)[0]:
                        if verbose: print("  mean of",k,"passes",flush=True)
                        return dict(ok=True,cell=c4,a=a2.tolist(),mu=mu,it=it,tcell=check_final(s.W,a2,c4,t,eps)[1],amax=float(abs(a2).max()))
            if T[0] and D[0] and Lw[0]:
                if verbose: print('  done',flush=True)
                if F[0]: return dict(ok=True,cell=c4,a=a.tolist(),mu=mu,it=it,tcell=F[1],amax=float(abs(a).max()))
                return dict(ok=False,why='final %.5f'%F[1],it=it)
            def thin(L,n=60):
                L=list(dict.fromkeys(tuple(np.round(np.ravel(np.array(x,float)),8)) for x in L)); 
                return L if len(L)<=n else [L[i] for i in np.random.default_rng(it).choice(len(L),n,replace=False)]
            el+=[(int(x[0]),x[1],x[2],x[3]) for x in thin([(b[0],b[1],b[2],b[3]) for b in Lw[2]],150)]
            ds={}
            for b in Lw[2]: ds.setdefault((int(b[0]),round(float(b[1])/.003)),(int(b[0]),float(b[1])))
            for (l,D0) in ds.values():
                if any(l==l2 and abs(D0-D2)<.0015 for l2,D2 in full): continue
                full.append((l,D0)); el+=[(l,D0,p,q) for p,q in zip(P,Q)]
            el+=[(int(b[0]),float(b[1]),float(b[2]),float(b[3])) for b in Lw[2]][:200]
            em+=[(int(x[0]),x[1]) for x in thin([(b[0],b[1]) for b in D[2]])]
            for x in thin([tuple(np.round(b[2],3)) for b in T[2]],25):
                et+=[(min(1.,max(0.,x[0]+u)),min(1.,max(0.,x[1]+v))) for u in (-.012,0,.012) for v in (-.012,0,.012)]
            et+=[tuple(b[2]) for b in T[2]][:60]
        return dict(ok=False,why='maxit',it=maxit)
    def point(s,where,sense,mu,maxit=25,verbose=True):
        "extremal bound at a point. where: 'half' or 'tet'"
        nc=s.C.nc; half=where=='half'; c=HALF if half else TET
        sg=0. if half else float(TET[0].m); ph=0. if half else np.pi/2; c4=(sg,sg,ph,ph)
        el=[];em=[];et=[]; one=lambda P,Q: np.ones((len(np.atleast_1d(P)),1))
        for it in range(maxit):
            A,h=s.rows_low((np.ones((1,1)),one),np.array([core.RS*np.exp(sg)]),np.array([ph]),el,c4)
            if half:
                # all states/blocks compare with h: rebuild the high part with h
                A2,h2=s.rows_half(em,et); A=np.vstack([A,A2]); h=np.concatenate([h,h2]); Ch=np.zeros((0,nc))
            else: Ch=s.rows_hi(em,et)
            AA=np.vstack([np.hstack([sense*A,np.zeros((len(A),1))]),np.hstack([sense*Ch,np.zeros((len(Ch),1))])]+[np.hstack([sense*M[:,0,0],[sense]])[None] for M in s.C.Ms])
            bb=np.concatenate([sense*h-mu,np.full(len(Ch),-mu),np.full(len(s.C.Ms),float(sense))]); cc=np.zeros(nc+1); cc[-1]=-sense
            res=linprog(cc,A_ub=AA,b_ub=bb,bounds=[(-1e5,1e5)]*nc+[(0,20)],method='highs')
            if res.x is None: return dict(ok=False,why='lp')
            a=quant(res.x[:-1],30)[None]
            T=s.W.check_tail(a,sense,half); 
            if half: D=(True,0,[]); Lw=check_low(s.W,a,c,sense,0,0,upto=s.W.Es,depth=22)
            else: D=s.W.check_mid(a,sense); Lw=check_low(s.W,a,c,sense,0,0,depth=22)
            if verbose: print(where,sense,mu,'it',it,res.x[-1],T[:2],D[:2],Lw[:2],'amax',abs(a).max(),flush=True)
            if verbose>1: print('   T',[tuple(np.round(b[2],4)) for b in T[2]][:6],'D',[(b[0],round(float(b[1]),4)) for b in D[2]][:6],'L',[(b[0],round(float(b[1]),5)) for b in Lw[2]][:12],flush=True)
            if T[0] and D[0] and Lw[0]: return dict(ok=True,where=where,sense=sense,a=a[0].tolist(),val=res.x[-1],mu=mu)
            el+=[(b[0],b[1],0.,0.) for b in Lw[2]][:200]; em+=[(b[0],b[1]) for b in D[2]][:100]; et+=[tuple(b[2]) for b in T[2]][:100]
        return dict(ok=False,why='maxit')
    def rows_half(s,em,et):
        A=[];h=[]
        # blocks above Ec
        for l in range(0,s.C.Es,2):
            from lpce import dgridc
            D=dgridc(l,s.C.Ec,s.C.Es,.12,s.C.gf)
            if not len(D): continue
            D2,B,V=s.C.pre(l,D); hh=s.C.bl.h(l,D2,np.array([core.RS]),np.array([0.]),B)[:,0]
            for v in V: sc=1/np.maximum(np.abs(v).max(0),hh); A.append((v*sc).T); h.append(hh*sc)
        for TT in s.C.T: sc=1/np.maximum(np.abs(TT).max(1),1); A.append(TT*sc[:,None]); h.append(sc)
        if et:
            S=np.maximum(np.array([a for a,_ in et]),1e-6);w=np.array([b for _,b in et]); E=s.C.Es/S; j=w*(E-s.C.jo); J=j*(j+1)
            for M in s.C.Ms:
                X=np.einsum('cik,iz,kz->zc',M,E[None]**np.arange(M.shape[1])[:,None],J[None]**np.arange(M.shape[2])[:,None]); sc=1/np.maximum(np.abs(X).max(1),1); A.append(X*sc[:,None]); h.append(sc)
        return np.concatenate(A),np.concatenate(h)
_r=blog(RT/RS); TET=(_r,0.,PI2,0.)
