import sys; sys.path.insert(0,'scripts')
from net2 import *
from gdeg import ratrec
from multiprocessing import Pool
def D_t(u,t): return (2*u*t-t+1)*(u*t**3-3*u*t*t-u*t+u+t*t-t)*(2*u*u*t**3-8*u*u*t*t-2*u*u*t-u*t**3+5*u*t*t-3*u*t-u-t*t+t)*iv(t*t*(t-1)**3)%p
def spaper(L,nu,t,u): # s from a3 entry PPPN<PPPN = A+B s
    v=L['PPPN'].get('PPPN').v
    A=-(u*t*t-4*u*t+u+t-2)*iv(2); B=-t*(t-1)*iv(2*(2*u*t-t+1)); return (v-A)*iv(B)%p
def ev(d,X):
    b,c=bc(d); a1,a3=1-c,-b; r=sq(((a1*X+a3)**2+4*(X**3-b*X*X))%p)
    if not r: return None
    o=[]
    for e in (1,-1):
        Y=(-(a1*X+a3)+e*r)*iv(2)%p; h,W,A,B=net(d,(X,Y)); G.ctx=(A,B)
        nu,t,y,g,u,L=rest(*lax(h,W),G(W[2],0,4)*G(W[4],0,16)); s=spaper(L,nu.v,t.v,u.v)
        assert (s*s-D_t(u.v,t.v))%p==0; o.append((Y,u.v,s))
    (Y1,u1,s1),(Y2,u2,s2)=o; i=iv(Y1-Y2); ub=(u1-u2)*i%p; sb=(s1-s2)*i%p
    return nu.v,t.v,(u1-ub*Y1)%p,ub,(s1-sb*Y1)%p,sb
def rat(x):
    r0,r1,t0,t1=p,x%p,0,1
    while r1*r1*2>p: q=r0//r1; r0,r1,t0,t1=r1,r0-q*r1,t1,t0-q*t1
    if t1<0:r1,t1=-r1,-t1
    return (r1,t1)
def one(d):
    xs=[];V=[]; random.seed(d); r=None
    while len(xs)<30:
        X=random.randrange(p); r=ev(d,X)
        if r: xs.append(X); V.append(r)
    return d,V[0][0],V[0][1],[ratrec(xs,[v[k] for v in V]) for k in (2,3,4,5)]
if __name__=='__main__':
    ds=[random.randrange(p) for _ in range(90)]
    R=Pool(28).map(one,ds)
    f=lambda ys:tuple([ '%d/%d'%rat(c) if rat(c)[1]!=1 else str(rat(c)[0]) for c in q] for q in ratrec(ds,ys))
    print('nu',f([r[1] for r in R])); print('t',f([r[2] for r in R]))
    for k,n in enumerate(('ua','ub','sa','sb')):
        print(n,'Xdeg',len(R[0][3][k][0])-1,len(R[0][3][k][1])-1)
        for j in (0,1):
            for m in range(len(R[0][3][k][j])):
                q=f([r[3][k][j][m] for r in R]); print('  ','num den'.split()[j],'X^%d'%m,len(q[0])-1,len(q[1])-1,*(q if len(str(q))<300 else ('long',)))
