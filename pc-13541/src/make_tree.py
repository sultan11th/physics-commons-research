"""Generate tree.txt. usage: make_tree.py OUTDIR TREEFILE NPROC"""
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np,time,multiprocessing as mp
import verify as v
MARG=2e-6
def fV(k): return v.upper_R(v.key_angle(k),1e-5)
def fR(xw): 
    r,_=v.remainder(xw[:,:4],xw[:,4:],np.full(len(xw),-1.),.01);return r
def pmap(pool,f,X,ch): return np.concatenate(pool.map(f,[X[i:i+ch] for i in range(0,len(X),ch)],chunksize=1))
if __name__=='__main__':
    t0=time.time();o=v.optimum();RS=o.R/v.ONE;pool=mp.Pool(int(sys.argv[3]))
    lev=np.zeros((1,4),np.int64);pos=np.zeros((1,4),np.int64);cache={};lines=[]
    while len(lev):
        lo,sz,X,W=v.geometry(lev,pos);n=len(lev);code=np.full(n,-1)
        ball=v.in_ball(X,W);sk=v.skippable(X,W);code[sk]=5;code[ball]=6;j=np.where(code<0)[0]
        if len(j):
            uq,inv=np.unique(v.vertex_keys(lev[j],pos[j]).reshape(-1,4),axis=0,return_inverse=True);tk=[tuple(t) for t in uq.tolist()]
            new=[i for i,t in enumerate(tk) if t not in cache]
            if new:
                for i,x in zip(new,pmap(pool,fV,uq[new],60)):cache[tk[i]]=x
            V=np.array([cache[t] for t in tk])[inv.ravel()].reshape(-1,16)
            rem=pmap(pool,fR,np.c_[X[j],W[j]],12);ok=V.max(1)+rem<RS-MARG;code[j[ok]]=4
            b=j[~ok];w=W[b]/2.**60;sc=np.stack([abs((V[~ok]*(2*v.SG[:,i]-1)).mean(1)) for i in range(4)],1)
            hi=(X[b]+W[b])/2.**60;eta=v.eta_choice(X[b]+W[b])/64.;s2c=np.sin(2*hi[:,2])
            sc[:,0]+=2.5*w[:,0]**2;sc[:,2]+=2.5*w[:,2]**2;sc[:,1]+=1.2*w[:,1]**2;sc[:,3]+=(.02+eta**2*s2c)*w[:,3]**2
            code[b]=sc.argmax(1)
        lines.append(''.join(map(str,code)));print(len(lines)-1,'boxes',n,'leaf',(code==4).sum(),'verts',len(cache),round(time.time()-t0),flush=True)
        k=code<4;l,p,d=lev[k].copy(),pos[k].copy(),code[k];m=np.arange(len(d));l[m,d]+=1;p[m,d]*=2;q=p.copy();q[m,d]+=1
        lev=np.stack([l,l],1).reshape(-1,4);pos=np.stack([p,q],1).reshape(-1,4)
    open(sys.argv[2],'w').write('\n'.join(lines)+'\n');print('done',time.time()-t0)
