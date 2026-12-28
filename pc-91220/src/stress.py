# random maximal families without a full 4-partition triple, and hill climbing on weights. Seeded.
import random, sys
rng=random.Random(5)
def star(n,a,b):
    full=(1<<n)-1; F=set()
    for S in range(1,full):
        if ((S>>a)^(S>>b))&1 or bin(S).count('1') in (1,n-1): F.add(min(S,full^S))
    return frozenset(F)
def cross(S,U,full): return S&U and S&~U&full and U&~S&full and full&~(S|U)
def can(S,full): return min(S,full^S)
def greedy(n,seedfam,order):
    full=(1<<n)-1; F=[]; Fs=set(); bad=set()
    for S in seedfam+order:
        if S in Fs or S in bad: continue
        for U in F:
            if cross(S,U,full): bad.add(can(S^U,full))
        F.append(S);Fs.add(S)
    return Fs
def step(F,n):
    """checks of the induction step used in the proof"""
    full=(1<<n)-1; best=None
    for S in F:
        for U in (S,full^S):
            k=bin(U).count('1')
            if k>=2 and (best is None or k<best[0]): best=(k,U)
    k,U=best
    split=[S for S in F if S&U and U&~S]
    assert len(split)<=2**(n-2)-2**(n-k-1)+(k==2)
    assert len(F)-len(split)<=2**(n-k-1)+n-k-1
    return k
for n in range(4,9):
    full=(1<<n)-1; g=2**(n-2)+n-2; cuts=[S for S in range(1,1<<(n-1))]
    cuts=[can(S,full) for S in cuts]; stars={star(n,a,b) for a in range(n) for b in range(a)}
    mx=0;eq=0;ks={};non=0
    for t in range({4:300,5:1500,6:1500,7:800,8:200}[n]):
        o=cuts[:];rng.shuffle(o); seed=[]
        if t%3==1: seed=rng.sample(sorted(star(n,0,1)),rng.randint(1,g))
        if t%3==2: o.sort(key=lambda S:min(bin(S).count('1'),n-bin(S).count('1'))+rng.random()*rng.choice([0,2]),reverse=rng.random()<.6)
        F=greedy(n,seed,o); assert len(F)<=g; k=step(F,n); ks[k]=ks.get(k,0)+1
        if len(F)==g: eq+=1; assert frozenset(F) in stars
        else: non=max(non,len(F))
        mx=max(mx,len(F))
    print('n',n,'bound',g,'max',mx,'attained',eq,'largest other',non,'k histogram',ks,flush=True)
