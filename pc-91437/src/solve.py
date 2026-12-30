# high-precision Newton for the two-contact state. python3 -I solve.py c s e q1 lw1 q2 lw2 dps
import sys,mpmath as mp
c,s,e=[mp.mpf(0)]*3
def setup(cs,ss,es,dps):
    global c,s,e
    mp.mp.dps=dps; c,s,e=mp.mpf(cs),mp.mpf(ss),mp.mpf(es)
I=mp.mpc(0,1)
def coeffs(v):
    q=[v[0],v[2]];w=[mp.exp(v[1]),mp.exp(v[3])]
    a=(w[0]+w[1]-mp.pi)/2
    k=[0]+[sum(mp.expj(-n*(q[j]-w[j]))-mp.expj(-n*(q[j]+w[j])) for j in (0,1))/(2*n) for n in range(1,5)]
    S=[mp.mpf(1)]
    for n in range(1,5): S.append(sum(i*k[i]*S[n-i] for i in range(1,n+1))/n)
    S=[mp.expj(a)*t for t in S]
    m2=-2*I/e/S[0]; m1=(-I*mp.mpc(c,s)/(2*e)-m2*S[1])/S[0]; m0=(1-m1*S[1]-m2*S[2])/S[0]; p0=m0.real; p1=mp.conj(m1); p2=mp.conj(m2)
    W1=m2*S[3]+m1*S[2]+m0*S[1]+p1*S[0]; W2=m2*S[4]+m1*S[3]+m0*S[2]+p1*S[1]+p2*S[0]
    b1=mp.mpc(c,-s)/2; b2=mp.mpf(1)/2; D=(I*b1*mp.conj(W1+I/e*b1)+2*I*b2*mp.conj(W2+4*I/e*b2)).real
    return q,w,p0,p1,p2,m0.imag,D
def nodes(H,umin,umax):
    U=[H*i for i in range(int(umin/H),int(umax/H)+1)]
    return [1/(1+mp.exp(-2*u)) for u in U],[1/(1+mp.exp(2*u)) for u in U]
def F(v,T,H):
    q,w,p0,p1,p2,im,D=coeffs(v); R=[]
    for i in (0,1):
        n=1-i; d=q[i]+w[i]; r=q[n]-w[n]+(2*mp.pi if i==1 else 0); h=(r-d)/2; A=B=mp.mpf(0)
        for t1,t2 in zip(*T):
            y1,y2=2*h*t1,2*h*t2; z=mp.expj(d+y1); P=p0+2*(z*(p1+z*p2)).real
            f=mp.sin(y1/2)/mp.sin(y2/2)*mp.sin((y2+2*w[n])/2)/mp.sin((y1+2*w[i])/2)
            g=e*P*mp.sqrt(f)*4*h*t1*t2*H; A+=g; B+=g*(y1-y2)/2
        R+= [A,B]
    return R
def newton(v,T,H,tol,itmax=30):
    v=mp.matrix(v)
    for it in range(itmax):
        f0=F(v,T,H); J=mp.matrix(4,4); hh=mp.mpf(10)**(-mp.mp.dps//3)
        for j in range(4):
            y=v.copy(); h=hh*(1 if j%2 else mp.exp(v[j+1])); y[j]+=h; f1=F(y,T,H)
            for i in range(4): J[i,j]=(f1[i]-f0[i])/h
        dx=mp.lu_solve(J,-mp.matrix(f0)); mx=max(abs(dx[j])*(1 if j%2 else mp.exp(-v[j+1])) for j in range(4))
        v+=dx*min(1,mp.mpf('0.7')/mx)
        if mx<tol: return v,mx,it
    return v,mx,-1
