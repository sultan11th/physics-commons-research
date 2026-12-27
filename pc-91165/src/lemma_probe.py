# independent numerical test of the lemmas on random band pairs
import mpmath as mp, random
mp.mp.dps=20
random.seed(5)
def q(s,t1,t2,al,be):
    # branch ~ s^2, cuts [t1,t2] and [al,be]
    def r(s,u,v):
        c=(u+v)/2; z=s-c; h=(v-u)/2
        return z*mp.sqrt(1-(h/z)**2) if z!=0 else mp.mpc(0,h)
    return r(s,t1,t2)*r(s,al,be)
def closed(x0,x1,b0,b1):
    P=4*mp.pi**2
    s2=(P+(b0*x0)**2)/(P+(b1*x0)**2)
    m=(P+(b1*x0)**2)*(P+(b0*x1)**2)/((P+(b1*x1)**2)*(P+(b0*x0)**2))
    return mp.ellipf(mp.asin(mp.sqrt(s2)),m)/mp.ellipk(m)
def quad(x0,x1,b0,b1):
    P=4*mp.pi**2; t1,t2,al,be=-P/b0**2,-P/b1**2,mp.mpf(x0)**2,mp.mpf(x1)**2
    # s = t2+(al-t2) sin^2 v
    f=lambda v: 2/mp.sqrt((t2+(al-t2)*mp.sin(v)**2-t1)*(be-t2-(al-t2)*mp.sin(v)**2))
    v0=mp.asin(mp.sqrt(-t2/(al-t2)))
    return mp.quad(f,[0,v0/2,v0])/mp.quad(f,[0,mp.pi/4,mp.pi/2])
print('problem a',mp.nstr(closed(1,6,mp.mpf(1)/8,mp.mpf(1)/5),20),mp.nstr(quad(1,6,mp.mpf(1)/8,mp.mpf(1)/5),20))
bad=0
for T in range(300):
    while 1:
        b0,b1=sorted(mp.mpf(random.uniform(.05,4)) for _ in 'ab'); x0,x1=sorted(mp.mpf(random.uniform(.05,20)) for _ in 'ab')
        if b1-b0>.01 and x1-x0>.01 and x0*b1<6.28 and x1*b0<6.28: break
    P=4*mp.pi**2; t=(-P/b0**2,-P/b1**2,x0**2,x1**2)
    if T<40: assert abs(closed(x0,x1,b0,b1)-quad(x0,x1,b0,b1))<1e-12
    sg=max(t[0]+t[3],t[1]+t[2])/2
    for _ in range(20):
        s=mp.mpc(sg+abs(sg)*mp.mpf(10)**random.uniform(-4,3),abs(sg)*mp.mpf(10)**random.uniform(-4,3))
        Q=q(s,*t); dq=Q*sum(1/(s-e) for e in t)/2
        if not(Q.imag>0 and dq.real>0): bad+=1
print('violations inside hypothesis',bad)
