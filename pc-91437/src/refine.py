# refine one two-contact state to about 55 digits. python3 refine.py c s e q1,logw1,q2,logw2 outfile
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import solve as S, mpmath as mp
cs,ss,es,g,out=sys.argv[1:6]
v=[mp.mpf(0)]*4
S.setup(cs,ss,es,40); H=mp.mpf('0.12'); T=S.nodes(H,-24,50)
v=[mp.mpf(t) for t in g.split(',')]
v,mx,it=S.newton(v,T,H,mp.mpf(10)**-12,12)
print(es,'coarse',it,mp.nstr(mx,3),flush=True)
assert it>=0
J=mp.matrix(4,4); f0=S.F(v,T,H)
for j in range(4):
    y=v.copy(); h=mp.mpf(10)**-14*(1 if j%2 else mp.exp(v[j+1])); y[j]+=h; f1=S.F(y,T,H)
    for i in range(4): J[i,j]=(f1[i]-f0[i])/h
Ji=J**-1
S.setup(cs,ss,es,75); H=mp.mpf(1)/20; T=S.nodes(H,-40,125)
for it in range(9):
    dx=-(Ji*mp.matrix(S.F(v,T,H))); v+=dx
    mx=max(abs(dx[j])*(1 if j%2 else mp.exp(-v[j+1])) for j in range(4)); print(it,mp.nstr(mx,3),flush=True)
    if mx<mp.mpf(10)**-52: break
q,w,p0,p1,p2,im,D=S.coeffs(v)
json.dump(dict(e=es,q=[mp.nstr(t,60) for t in q],w=[mp.nstr(t,56) for t in w],D=mp.nstr(D,30),im=mp.nstr(im,3)),open(out,'w'))
print('D',mp.nstr(D,20),'w',mp.nstr(w[0],8),mp.nstr(w[1],8))
