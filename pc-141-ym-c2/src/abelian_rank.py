"""Rank of the span of words for the abelian groups Z_n (charge = the generator). Run from out/: python3 -I src/abelian_rank.py n m depth y0 coupled start"""
import sys,re,time,numpy as np
s=open('verify.py').read(); i=s.index('PR = 1048573'); j=s.index('class Ladder'); src=s[i:j]
src=src.replace("ch = np.rint(np.trace(V, axis1=1, axis2=2)).astype(np.int64)","ch = CH")
src=src.replace("f = 7 + 2 * ch + ch ** 2;","f = F;").replace("rot = np.rint(V).astype(np.int64)","rot = ROT")
ns={'np':np}
n,m,depth,y0,coupled,start=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
exec(src,ns); PR=ns['PR']; assert (PR-1)%n==0
g=next(x for x in range(2,99) if pow(x,(PR-1)//n,PR)!=1); w=pow(g,(PR-1)//n,PR)
CH=np.array([(pow(w,k,PR)+pow(w,n-k,PR))%PR for k in range(n)]); ns['CH']=CH; F=np.ones(n,dtype=np.int64)
for _ in range(3): F=F*(3+CH)%PR
ns['F']=F; ns['ROT']=np.array([pow(w,k,PR) for k in range(n)]).reshape(n,1,1)
mul=np.array([[(a+b)%n for b in range(n)] for a in range(n)]); inv=np.array([(-a)%n for a in range(n)])
t=time.time(); print("Z%d m=%d depth=%d y0=%d coupled=%d %s:"%(n,m,depth,y0,coupled,start),ns['word_span']((np.ones((n,1,1)),mul,inv),m,depth,y0,bool(coupled),1,start),"%.1fs"%(time.time()-t))
