# prototype of the independent exact checker
import sys,json,gzip,time,numpy as np
from math import comb,isqrt
from fractions import Fraction as Fr
def check(path,d,Den=10**40):
    t=time.time(); c=json.load(gzip.open(path)); assert c['d']==d; n=d-1; bits=c['bits']
    ops={'i':lambda e:e,'r':lambda e:e[...,::-1],'n':lambda e:-e,'rn':lambda e:-e[...,::-1]}
    W=np.array([16**i for i in range(d)],dtype=np.int64)
    acc={}
    allk=[];allv=[]
    for B in c['blocks']:
        R=np.array(B['reps'],dtype=np.int64); L=np.array(B['L'],dtype=np.int64).reshape(-1,len(R))
        assert (R.sum(1)==0).all() and abs(R).sum(1).max()<=4 and set(B['signs'])<={1,-1}
        assert L.size==0 or int(abs(L).max())**2*max(1,L.shape[0])<2**60
        G=L.T@L
        fl=[('i',),('n',)] if B['charge']==1 else [('i',)]
        for (f,) in fl:
            for h,s in zip(B['group'],B['signs']):
                for g,sg in zip(B['group'],B['signs']):
                    e=ops[f](ops[h](R))@W; q=ops[f](ops[g](R))@W
                    k=(q[None,:]-e[:,None]).ravel(); v=(s*sg*G).ravel()
                    # exact accumulation, split to avoid overflow
                    allk.append(k); allv.append(v)
    K=np.concatenate(allk); V=np.concatenate(allv); U,inv=np.unique(K,return_inverse=True)
    lo=V&((1<<30)-1); hi=V>>30
    SL=np.zeros(len(U),np.int64); SH=SL.copy(); np.add.at(SL,inv,lo); np.add.at(SH,inv,hi)
    sos={int(k):(int(h)<<30)+int(l) for k,h,l in zip(U,SH,SL)}
    # F: sum_r (P_r-1)^2 for x,y; P_r-1=sum_{a!=b} c_ra c_rb phase u_a conj u_b
    kr=[[sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(r+1)) for k in range(d)] for r in range(d)]
    Bn=[comb(n,k) for k in range(d)]; w=[16**i for i in range(d)]
    F={}
    lc=1
    from math import lcm
    for r in range(d): lc=lcm(lc,Bn[r])
    den=(lc*2**n)**2
    T={}
    for a in range(d):
     for b in range(d):
      if a==b: continue
      for m in range(d):
       for q in range(d):
        if m==q or (a-b+m-q)%4: continue   # x part + y part = 1 + i^(a-b+m-q), checked: 0 at 2 mod 4, odd cancel by reversal r->n-r
        s=sum(kr[r][a]*kr[r][b]*kr[r][m]*kr[r][q]*(lc//Bn[r])**2 for r in range(d))
        if s: 
            key=(w[a]-w[b]+w[m]-w[q], Bn[a]*Bn[b]*Bn[m]*Bn[q]); T[key]=T.get(key,0)+2*s
    for (k,P),s in T.items():
        root=isqrt(P*Den*Den)    # floor, error < 1/Den
        F[k]=F.get(k,Fr(0))+Fr(s*root,den*Den)
    slack=Fr(sum(abs(s) for s in T.values()),den*Den)
    S4=4**bits
    g=F.get(0,Fr(0))-Fr(sos.get(0,0),S4); l1=Fr(0)
    for k in set(F)|set(sos):
        if k: l1+=abs(F.get(k,Fr(0))-Fr(sos.get(k,0),S4))
    return float(g),float(l1),float(slack),g-l1-slack,time.time()-t
if __name__=="__main__":
    r=check(sys.argv[1],int(sys.argv[2])); print('gamma0 %.9f l1 %.3e slack %.1e LOWER BOUND %.9f time %.1f'%(r[0],r[1],r[2],float(r[3]),r[4]))
