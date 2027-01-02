import sys; sys.path.insert(0,sys.argv[1])
from tc import *
from scipy.integrate import quad
from scipy.special import j1
from scipy.optimize import brentq
def C(N):
    I=quad(lambda a:np.cos(2*a-2*N*np.sin(a))*np.cos(a),-np.pi/2,np.pi/2)[0]; return I+(np.sin(2*N)/N if N>0 else 2.)
den=quad(lambda t:np.sin(t)**4,0,np.pi)[0]*C(0)
R1=lambda N:(quad(lambda t:np.sin(t)**4*C(N*np.sin(t)),0,np.pi)[0]/den)**2
print('quartic ordering R(N)',[(N,round(R1(N),5)) for N in (0,.01,.05,.1,.2,.5,1.)],'slope',(R1(1e-3)-1)/1e-3, 15*np.pi/64*1.0)
F=lambda N:(quad(lambda t:np.sin(t)**5*(2*j1(N*np.sin(t)**2)/(N*np.sin(t)**2)),0,np.pi)[0]/(16/15.))**2
print('cubic ordering F(N)',[(N,round(F(N),5)) for N in (.01,.05,.1,.2,.5,1.)],'coef',(1-F(.01))/1e-4)
k3,k4=1.70e5,1.35e9
A,B,S=2*k3,2*k4,.2*2**.5/3/np.pi**.5; E0=(S/B)**(1/3.); r34=B*E0/A/2; r3=(A*S)**(1/3.)/2; h=(r3/r34)**-1.5; print(r34,r3,h,'1.5xi^6',1.5*k4/k3**2)
def sl(v,f=1.,p=0):
    g=lambda v:np.log(T(2*v*r34*(v/.2)**p,h)*(v/.2)**(-4*p/1.)); return -4+(g(v*1.01)-g(v/1.01))/(2*np.log(1.01))
print('local slope r_v fixed',[(v,round(sl(v),3)) for v in (.05,.075,.1,.125,.15,.175,.2,.25,.3)],'v at -2.07:',brentq(lambda v:sl(v)+2.07,.08,.25))
# multipoles at v=.2 with leading near field |x| = 1/2+5/8P2-3/16P4+13/128 P6
from scipy.special import sph_harm_y
co={2:5/8.,4:-3/16.,6:13/128.}
def Pl(l,v,T1=False): return sum(2*m*m*(co[l]*4*np.pi/(2*l+1)*abs(sph_harm_y(l,m,np.pi/2,0)))**2*(1 if T1 else T(m*v*r34,h,l=l)) for m in range(2,l+1,2))
print('P4/P2,P6/P2 quartic-limit',Pl(4,1,True)/Pl(2,1,True),Pl(6,1,True)/Pl(2,1,True),' sim',Pl(4,.2)/Pl(2,.2),Pl(6,.2)/Pl(2,.2),'fit l^-9.41:',2**-9.41,3**-9.41)
print('avg l=2 phi_u^2/(E a Om)^2',Pl(2,1,True)/4,15*np.pi/64)
for hh in (1/3.,.2,.1,.05,.01): # sign of cumulative tau
    pass
