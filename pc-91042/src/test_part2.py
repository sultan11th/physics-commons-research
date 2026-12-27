"""Float tests of the engine of Section 3 and of the monotonicity used in Section 1. usage: test_part2.py VERIFY_DIR SEED COUNT"""
import sys, numpy as np
sys.path.insert(0,sys.argv[1]); import verify as V
rng=np.random.default_rng(int(sys.argv[2])); S=V.slabs(); K=V.IDX; w=dict(fd=0.,sup=0.,quad=0.,mono=0.); a=lambda c:np.array([c])
def point(B,t,x,y,keys): r=V.integrals(B,(a(t),a(t)),(a(x),a(x)),(a(y),a(y)),K,keys); return np.array([(r[k][0][0]+r[k][1][0])/2 for k in keys])
for it in range(int(sys.argv[3])):
    s=S[rng.integers(len(S))]; B=V.Band(s[0],s[1],s[2]/1.08,s[3]); r=V.roots(s); c=rng.integers(r.shape[1]); b=r[:,[c]]; X0,X1,Y0,Y1,_,_=V.hull(b); T=(b[0],b[1]); X=(X0,X1); Y=(Y0,Y1)
    E=V.box_error(B,(T[0][0],T[1][0]),(X0[0],X1[0]),(Y0[0],Y1[0])); D=V.sup_derivs(B,T,X,Y)[:,0]+E[1]
    N0=V.NC; W,C=B.W,B.C; W4,C4=B.rule(44)
    for _ in range(6):
        t,x,y=[rng.uniform(p[0][0],p[1][0]) for p in (T,X,Y)]; B.W,B.C=W,C; v20=point(B,t,x,y,K); B.W,B.C=B.WD,B.CD; v16=point(B,t,x,y,K); B.W,B.C=W4,C4; v=point(B,t,x,y,K)      # 44 node rule as reference
        w['quad']=max(w['quad'],((abs(v20-v)-1e-10*(1+D))/E[0]).max(),((abs(v16-v)-1e-10*(1+D))/E[1]).max()); w['sup']=max(w['sup'],(abs(v)/D).max())
        F=lambda t,x,y:float(B.W@np.log(B.C@np.exp(-np.pi*t*((B.m+B.n*x)**2/y+B.n**2*y)))[:,0]); e=1e-3; d5=lambda f:(8*(f(e)-f(-e))-(f(2*e)-f(-2*e)))/(12*e)
        P=lambda k,t,x,y:point(B,t,x,y,[k])[0]; q=dict(zip(K,v))
        for k,g in (('x',lambda h:F(t,x+h,y)),('y',lambda h:F(t,x,y+h)),('t',lambda h:F(t+h,x,y)),('xx',lambda h:P('x',t,x+h,y)),('xy',lambda h:P('x',t,x,y+h)),('yy',lambda h:P('y',t,x,y+h)),('xt',lambda h:P('x',t+h,x,y)),('yt',lambda h:P('y',t+h,x,y)),('xxx',lambda h:P('xx',t,x+h,y)),('xxy',lambda h:P('xx',t,x,y+h)),('xyy',lambda h:P('yy',t,x+h,y)),('yyy',lambda h:P('yy',t,x,y+h)),('xxt',lambda h:P('xx',t+h,x,y)),('xyt',lambda h:P('xy',t+h,x,y)),('yyt',lambda h:P('yy',t+h,x,y))): w['fd']=max(w['fd'],abs(d5(g)-q[k])/(1+abs(q[k])))
    B.W,B.C=W,C
for tau in np.exp(rng.uniform(np.log(.08),np.log(1.6),30)):   # rho nonincreasing in h
    h=np.linspace(8,60,500); o=np.ones(500); Sa=[V.S_direct(k,a(tau))[0]*o for k in range(5)]; m=V.mu_low(a(tau),a(tau))[0]*o; r=V.part1_ratio(h,1+2*Sa[0],1+2*Sa[0],Sa,np.exp(-np.pi*tau)*o,m); f=np.isfinite(r); first=np.argmax(f); assert f[first:].all(); r=r[first:]; w['mono']=max(w['mono'],(r[1:]/r[:-1]).max())
print('largest finite difference error %.1e, |derivative|/bound %.3f, quadrature error/bound %.3f, rho(next h)/rho(h) %.6f'%(w['fd'],w['sup'],w['quad'],w['mono']))
