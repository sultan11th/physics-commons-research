import sys, numpy as np, importlib.util
sp=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
n=int(sys.argv[2]); rng=np.random.default_rng(8); vv=np.array([0.045,0.028]); w=np.abs(v.A4@vv); c2=np.array([float(x)**2 for x in v.C4]); kap=c2/w; H=2
th=v.find_packing(w,H,rng,0.003); b=np.sqrt(v.LOG2/2); KN=600; p=np.pi*(np.arange(KN)+.5)/KN; f=(2*p/np.pi)%1
D=[];lab=[];R=[]
for l in range(H):
  for i in range(4):
    for s in (1,-1): D.append(np.abs((f-s*(th[l]@v.A4[i])+.5)%1-.5)-w[i]/H/2);lab.append((l,i,s));R.append(((s*(th[l]@v.A4[i]))%1,w[i]/H/2,2*b*b*kap[i]))
D=np.array(D); d=v.build(n,b,vv,th); L=-np.log(v.transmission(d,np.arccos(np.exp(-b*n**-.5)*np.cos(p))))
out=D.min(0)>0.003
o=np.where(out)[0]; o=o[np.argsort(-L[o])]
print('n',n,'arcs',[tuple(np.round(r,4)) for r in sorted(R)])
print('off mean',L[out].mean(),'median',np.median(L[out]),'count',out.sum(),'>0.05:',(L[out]>.05).sum())
for j in o[:12]: print('p %.4f f %.4f L %.3f nearest arc %s dist %.4f'%(p[j],f[j],L[j],lab[D[:,j].argmin()],D[:,j].min()))
