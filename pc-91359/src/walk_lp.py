import numpy as np,sys,itertools,scipy.sparse as sp,time
from scipy.optimize import linprog
np.set_printoptions(linewidth=220,precision=4,suppress=True)
SEQ={'Z':'U'*6,'A':'UUDDDD','B':'UUDDDD'}   # jump sequence; Z: t s t s t s ; A: t s s t s t ; B(A'): s t t s t s
PARTY={'Z':'tststs','A':'tsstst','B':'sttsts'}
def walkinfo(kind):
    # returns list of jumps in time order: (party, shift in units of 90, sign) location = time+90*shift
    X,Y=0,0.5
    if PARTY[kind][0]=='s': Y=-0.5   # going up by s first
    out=[]
    for d,p in zip(SEQ[kind],PARTY[kind]):
        s=1 if d=='U' else -1
        if p=='t':
            n=X if s==1 else X-1; out.append(('t',int(n),s)); X+=s
        else:
            m=Y+.5 if s==1 else Y-.5; out.append(('s',int(round(m))-1,s)); Y+=s
        assert abs(abs(X-Y)-.5)<1e-9,(kind,X,Y)
    return out
def pairinfo(kind):
    # for pair of jumps (index a of t, index b of s): returns shift & sign so that loc_s-loc_t in (-90,90) given order
    W=walkinfo(kind);res={}
    for a in range(6):
        for b in range(6):
            if W[a][0]=='t' and W[b][0]=='s':
                nt,ns=W[a][1],W[b][1];sg=W[a][2]*W[b][2]
                # s_b - t_a in (0,90) if b>a else (-90,0)
                base=0 if b>a else -1  # floor of (s-t)/90
                fl=base+ns-nt          # floor of (locs-loct)/90
                k=0
                while fl>0: fl-=2;k+=1
                while fl<-1: fl+=2;k+=1
                res[a,b]=(fl,sg*(-1)**k)   # fl=0: B' ; fl=-1: B
    return W,res
if __name__=='__main__':
    for k in 'ZAB':
        W,r=pairinfo(k);print(k,W)
        print("  B':",{q:v[1] for q,v in r.items() if v[0]==0},' B:',{q:v[1] for q,v in r.items() if v[0]==-1})
