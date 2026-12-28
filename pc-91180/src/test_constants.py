# Every stored decimal of the checker that stands for an exact number, against 50 digit values, with the direction that the proof needs.
# Usage: python3 -I test_constants.py ../verify.py . Each entry: code fragment that must occur in the program, value, direction, exact value.
import sys, mpmath as mp
mp.mp.dps=50; m=mp.mpf; src=open(sys.argv[1]).read(); bad=0; G=mp.gamma; B=mp.beta; T=m('0.3823895894')+m('1.12e-5'); q=mp.quad
env=lambda t:(1-m(t)**2)**(-m(1)/4); cP=2/mp.pi/mp.sqrt(1-T*T); c=mp.sqrt(1-T*T)
sup=lambda f,L:max(f(m(l)) for l in L); big=list(range(200001,200050))+[10**k for k in range(6,12)]; Ls=[10**k for k in range(4,12)]+list(range(6002,6100))
et=lambda l:(2*l+1)/(16*(l-m(1)/2)**2*(l+m(3)/2)**2); lam=lambda l:l*(l+1); c3=lambda l:G(m(2)/3)/G(m(4)/3)*G(l+m(4)/3)/G(l+m(2)/3); c5=lambda l:G(m(4)/5)/G(m(6)/5)*G(l+m(6)/5)/G(l+m(4)/5); l0=[0,1,2,3,5,10,100,3000,10**6]
E=[("11.56573)**.6",'11.56573','>',B(m(1)/6,m(1)/6)),("*7.41630)**(2/3)",'7.41630','>',B(m(1)/4,m(1)/4)),
("cP=.6367/np.sqrt(1-T*T)",'.6367','>',2/mp.pi),("eb[0]=.3466",'.3466','>',mp.log(2)/2),(".3536*r['d']",'.3536','>',1/mp.sqrt(8)),("Rsum=1.12838*",'1.12838','>',2/mp.sqrt(mp.pi)),("ph=1.12838*",'1.12838','>',2/mp.sqrt(mp.pi)),("dl=min(1.1284*",'1.1284','>',2/mp.sqrt(mp.pi)),
("ct=1.5165*",'1.5165','>',sup(lambda l:c3(l)/(l+m('.63'))**(m(2)/3),l0)),("C25=1.2684",'1.2684','>',sup(lambda l:c5(l)/(l+m('.63'))**(m(2)/5),l0)),
("z2=1.35*Zh",'1.35','>',mp.sqrt(m(9)/5)),(".562*g3",'.562','>',m(2)**(-m(5)/6)),("1.19*J['sw']",'1.19','>',m(2)**(m(1)/4)),("Bf*2.75*",'2.75','>',(B(m(1)/8,m(5)/8)/2)**(m(2)/3)),
("d_=1.05*Bf",'1.05','>',q(lambda f:(c*mp.sin(f))**-m('.5')*(1-(c*mp.sin(f))**2)**-m('.25'),[0,.1,1,mp.pi/2])/mp.pi),(".6*J['L4']",'.6','>',(mp.pi**(-m(4)/3)*c**(-m(1)/3)*B(m(1)/2,m(1)/3)/2)**(m(3)/4)),
("cP*.126/(3*LX**3)",'.126','>',sup(lambda l:et(l)*l**3,big)),("+cP*.25/LX)",'.25','>',sup(lambda l:l/(2*(2*l+1)),big)),("cP*.1251/LX)",'.1251','>',sup(lambda l:lam(l)*et(l)*l,big)),("cP*.25*1.27/.6",'1.27','>',m('1.2684')*(1+m('.63')/200000)**m('.4')),
("cP*.26/LX/k_",'.26','>',sup(lambda l:l/(2*(2*l+1)),big)),("cP*.13/LX/k_",'.13','>',sup(lambda l:lam(l)*et(l)*l,big)),("cP*.55*LX**-.6",'.55','>',m('1.27')/4/m('.6')),("cP*.28*LX**-.6",'.28','>',m('1.27')*m('.1251')/m('.6')),
("cP*.35/(2*N**2)",'.35','>',sup(lambda l:(2*l+1)/4*2/(mp.pi*(l-m(1)/2))/(l+1)**2*l*l,Ls)),(".83*.36*1.05/LX",str(.83*.36*1.05),'>',mp.sqrt(cP)*sup(lambda l:mp.sqrt(et(l))*l**m('1.5'),big)*m('1.0001')),
("**.25*(.25*sqrt(c['ce'])*.3057",'.3057','>',q(lambda x:x**-m('1.5')*((1-x*x)**-m('.25')-1),[0,.5,1])),("CL['cq']*.8473",'.8473','>',B(m(3)/4,m(3)/4)/2),("ce=eps2norm()",'.25','>',q(lambda x:(x*x-2*x)**2*mp.exp(-2*x),[0,5,60])*(1-m(10)**-20)),
("q*r['lapk']*.36",'.36','>',mp.sqrt((m(1)/4+m('1.3e-3')*mp.sqrt(m('.008')))**2+m('.0629'))),("CL['gpsi']+.7)",'.7','>',mp.log(1/(40*m('1e-4')))/8),("b=lambda l:.8*1.05*l**-.5",'.84','>',mp.sqrt(2/mp.pi)*env(T)),("+.71*np.log(KX/N0)",'.71','>',m('.84')**2),("2*.84*np.sqrt(KX)",'.84','>',m('.84')*(1-m(10)**-20)),
("np.maximum(1-b0[:,-1],.35)",'.35','<',m('.35')*(1+m(10)**-20)),("1.022*s.tail**2/rt_/Wl",'1.022','>',(1+mp.sqrt(2/mp.pi/m('6001.5'))*env(T))**2),("1.08*np.sqrt(2/np.pi/(l+.5))*1.04",str(1.08*1.04),'>',env('.4124')/(1-mp.sqrt(2/mp.pi/m('201.5'))*env('.4124'))),
("maximum(lo[m,5::2],.27)",'.27','<',2-m('2.55')**2/(2*m('1.885'))),("q*q/15.9/400000.**2",'%.17g'%(1/15.9),'>',m(1)/16*(1+m('.0015'))*m('1.0001')),("1.4*(s.r['G2']**2/np.sqrt(N)",'1.4','>',m('.8')*env('.4124')*(m('1.05')**2/(1-m('.4124')**2))),("bt=lambda k:.8*(1-T*T)**-.25",'.8','>',mp.sqrt(2/mp.pi)),
("+1.1*tl2",'1.1','>',(1+m('.0109'))**2/(1-m('.0109'))**2*m('1.022')),("+1.05*tl1",'1.05','>',(1+m('.0109'))**2/(1-m('.0109'))**2),("1600*1.001*TAU1",'1600','>',m(1600)*(1-m(10)**-20)),("1-1.6/(LN-.5)**2",'1.6','>',(m(3)/4)*2+m(3)/4*m(10)**-3),("CHOLD=30.",'30','>',m(6)),("lg=1.09*ph",'1.09','>',mp.sqrt(m('1.179'))*m('.99')**-m('.25'))]
for frag,val,d,ex in E:
    n=src.count(frag); v=m(val); ok=n>0 and (v>=ex if d=='>' else v<=ex); bad+=not ok; print('ok  ' if ok else 'BAD ','%-42s %s %s %s'%(frag[:42],mp.nstr(v,10),'>=' if d=='>' else '<=',mp.nstr(ex,12)),'' if n else 'FRAGMENT NOT FOUND')
print('entries',len(E),'failures',bad); sys.exit(bad>0)
