import sys; sys.path.insert(0,'scripts')
from abf2 import *
s=pi/2
def K(A,d,p=3): return A.X(3,d+s,6)*A.X(2,d,6)*A.X(4,d,6)*A.X(3,d-s,6)
A=ABF(mp.mpf('.1'))
def L1(x): return A.X(2,x-s,6)*A.X(3,x,6)*A.X(2,s,6)
def L3(x): return A.X(4,x-s,6)*A.X(5,x,6)*A.X(4,s,6)
def K2(d): return A.X(4,d+s,6)*A.X(3,d,6)*A.X(5,d,6)*A.X(4,d-s,6)
x,y=mp.mpf('.13'),mp.mpf('.41'); d=x-y
E=K2(d)*L1(x)*L3(y)-L1(y)*L3(x)*K(A,d); print('GLL',mp.nstr(mp.norm(E),5),mp.nstr(mp.norm(L1(y)*L3(x)*K(A,d)),5))
for q in (0.1,0.03):
    A=ABF(mp.mpf(q)); z=gauge(A,s,mp.mpf('.07'),mp.mpf('.79'))[0]; print('q',q,'z',mp.nstr(z,15))
    for k in range(10):
        try:
            zz,y_,g,u,L,dd=gauge(A,s,k*pi/10+mp.mpf(10)**-14,z); P=[mp.norm(L-paper(u,z,sg*mp.sqrt(Dz(u,z)))) for sg in (1,-1)]
            print(k,'u',mp.nstr(u.real,12),'s',mp.nstr((mp.sqrt(Dz(u,z))*(1 if P[0]<P[1] else -1)).real,12),'y',mp.nstr(y_.real,8),'g',mp.nstr(g.real,8),mp.nstr(min(P),3))
        except ZeroDivisionError: print(k,'zde')
