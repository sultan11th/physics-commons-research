"""Builds the tree certificate of Part II (search program). usage: gen_tree.py MODULE_DIR OUT.npz NPROC [MODULE] [i,j,...]"""
import sys,time; sys.path.insert(0,sys.argv[1])
import numpy as np, importlib
V=importlib.import_module(sys.argv[4] if len(sys.argv)>4 else 'verify')
from multiprocessing import Pool
AGE=3; MAXN=400000
def build(a):
    sl,idx=a; T=time.time(); B=V.Band(sl[0],sl[1],sl[2]/1.08,sl[3]); b,E=V.root_data(B,sl); IDX=V.IDX; K=32
    ed=lambda c:E[:,:,c]; D=np.concatenate([V.refresh(B,b[:,c],ed(c)) for c in V.chunks(b.shape[1],K)],1); age=np.zeros(b.shape[1],int); lev=[];tot=0
    while b.shape[1]:
        n=b.shape[1]; tot+=n; co=np.full(n,-1)
        if tot>MAXN: return idx,sl,None,tot,time.time()-T,b[:,:3].round(5).tolist()
        co[b[3]**2+b[5]**2<1-1e-14]=8
        for c in V.chunks(n,K):
            j=c[co[c]<0]
            if not len(j): continue
            bj,Dj=b[:,j],D[:,j]; ratio=np.full((4,len(j)),0.); S=np.zeros((4,3,len(j)))
            for q,w in enumerate(['x','y','xx','s']):
                k=np.arange(len(j)) if q<2 else np.where((ratio.max(0)<=1)&(Dj[13+q]>0))[0]
                if not len(k): continue
                f,con,own=V.leaf(B,bj[:,k],Dj[:,k],E[:,:,j[k]],w); ratio[q,k]=f/((con[0]+con[1]+con[2])*(1+2e-12)+3e-12); S[q][:,k]=np.stack(own or con)
            best=ratio.argmax(0); ok=ratio.max(0)>1; co[j[ok]]=4+best[ok]; k=np.where(~ok)[0]
            tr=V.in_tri(bj[:,k]); co[j[k[tr]]]=9; k=k[~tr]
            if len(k):
                old=(age[j[k]]>=AGE); co[j[k[old]]]=3; k=k[~old]; co[j[k]]=S[best[k],:,k].argmax(1)
        lev.append(co.astype(np.uint8)); i=np.where(co==3)[0]; Dn=[V.refresh(B,b[:,i[c]],ed(i[c])) for c in V.chunks(len(i),K)]
        j=np.where(co<3)[0]; l,r=V.split(b[:,j],co[j]); b=np.concatenate([b[:,i],l,r],1); D=np.concatenate(Dn+[D[:,j],D[:,j]],1); age=np.concatenate([0*i,age[j]+1,age[j]+1]); E=np.concatenate([E[:,:,i],E[:,:,j],E[:,:,j]],2)
    return idx,sl,lev,tot,time.time()-T,None
if __name__=='__main__':
    S=V.slabs(); jobs=[(s,i) for i,s in enumerate(S)]
    if len(sys.argv)>5: jobs=[jobs[int(i)] for i in sys.argv[5].split(',')]
    out={}; nt=0
    with Pool(int(sys.argv[3])) as p:
        for idx,sl,lev,tot,tm,left in p.imap_unordered(build,jobs):
            print(idx,sl,'nodes',tot,'levels',None if lev is None else len(lev),'%.1fs'%tm,'' if left is None else ('FAIL',left),flush=True); nt+=tot
            if lev is not None: out['c%d'%idx]=np.concatenate(lev); out['n%d'%idx]=np.array([len(z) for z in lev])
    np.savez_compressed(sys.argv[2],**out); print('slabs done',len(out)//2,'of',len(jobs),'nodes',nt)
