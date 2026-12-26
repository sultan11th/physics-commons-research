"""Monte Carlo test of the level-0 loss bound (floating point, not part of the proof). Shares no code with verify.py.
usage: python3 -I independent_loss_test.py pieces.csv loss_table.npy seed samples
For random real a in a base piece the returns of the critical orbit to V are followed until W is entered. The visit costs
Phi(r',g') from the table, with Pi = product of the true real diameters. The mean cost must be below the loss bound."""
import sys, random, math, csv
import numpy as np
rnd=random.Random(int(sys.argv[3])); rows=list(csv.DictReader(open(sys.argv[1]))); T=np.load(sys.argv[2]); N=int(sys.argv[4])
rows=[r for r in rows if float(r['length_lambda'])>1e-5]
def table(r,g):
    i=max(0,math.ceil(20*math.log(r))+280); j=max(0,math.ceil(20*math.log(g))+240)
    return 1. if i>=T.shape[0] or j>=T.shape[1] else T[i,j]*min(1,r/math.exp(-14))
def cost(r,th,Pi):
    if Pi>.3: return 1.
    i=math.atanh(Pi); e=4*i/math.pi; D=2*r/(1+r*r); G=D+th*Pi/(1-th)
    if G>=.45: return 1.
    Y=(math.atanh(G)+i)/(1-e)
    if Y>=.6: return 1.
    Y1=math.atanh(D*Pi)/(1-e); return table(math.sqrt(Y1/math.cos(2*Y1)),math.tanh(Y/math.cos(2*Y)))
for row in rnd.sample(rows,6):
    K=int(row['K']); w=[] if row['w']=='0' else [1 if c=='+' else -1 for c in row['w']]; r=float(row['r']); th=float(row['theta'])
    p,q=float(row['a_left']),float(row['a_right']); s=0; s2=0; vis=0
    for _ in range(N):
        a=rnd.uniform(p,q); al=(1-math.sqrt(1+4*a))/2; y=math.sqrt(a-math.sqrt(a-al)); x=0.
        for _ in range(K+2+2*len(w)): x=x*x-a
        def back(z,ws):
            for e in reversed(ws): z=e*math.sqrt(max(0.,a+z))
            return z
        W2=max(a+back(e*y,[-1]+[1]*K+sum(([c,-1] for c in w),[])) for e in(1,-1)); Pi=1.; c=0.
        for step in range(25):
            if x*x<W2: c=cost(r,th,Pi); vis+=1; break
            X=x; sg=[]
            while True:
                sg.append(1 if X>0 else -1); X=X*X-a
                if abs(X)<y or len(sg)>80: break
            if len(sg)>80: break
            u,v=(back(e*y,sg)/y for e in(1,-1)); Pi*=min(1.,abs(u-v)/(1-u*v)); x=X
            if Pi<1e-12: break
        s+=c; s2+=c*c
    m=s/N; print("K=%d w=%s  mean cost %.5f +- %.5f   loss bound %s   ratio %.3f  %s"%(K,row['w'],m,math.sqrt(max(0,s2/N-m*m)/N),row['loss_bound'],m/float(row['loss_bound']),"ok" if m<=float(row['loss_bound']) else "VIOLATION"))
