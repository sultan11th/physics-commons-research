# drag near the load transfer at small c<0, s=1/2. python3 small_c.py c delta m : e = (1-delta)*2|c|cos a/Gamma, m = starting guess of the mass share near x_+
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import solve as S, mpmath as mp
cs=sys.argv[1]; dl=mp.mpf(sys.argv[2]); m1=mp.mpf(sys.argv[3])
S.setup(cs,'0.5','1',45); x0=mp.asin(S.s/4); ga=2*mp.clsin(2,mp.pi-2*x0); es=2*abs(S.c)*mp.cos(x0)/ga
e=S.e=es*(1-dl); H=mp.mpf('0.1'); T=S.nodes(H,-34,60); v=[]
for a,k in ((x0,m1),(mp.pi-x0,1-m1)): v+=[a-(e/2)*k*mp.log(4/(k*e))+(e/2)*(1-k)*mp.log(2), mp.log(k*e/2)]
v,mx,it=S.newton(v,T,H,mp.mpf(10)**-10,60); q,w,p0,p1,p2,im,D=S.coeffs(v)
L=e*mp.log(1/e); a=2*w[0]/e; b=2*w[1]/e
print(cs,'e*/|c|',mp.nstr(es/abs(S.c),6),'e',mp.nstr(e,8),'it',it,'2w/e',mp.nstr(a,5),mp.nstr(b,5),'D/(e log 1/e)',mp.nstr(D/L,6),'2 sum (2w/e)^2',mp.nstr(2*(a*a+b*b),6),'D',mp.nstr(D,6))
