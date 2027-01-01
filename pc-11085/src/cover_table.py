import sys,json,time;  sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cover_bound import *; import cert
pg=5.5; phi,g=float(sys.argv[1]),float(sys.argv[2]); eta=math.log(phi/pg); t=time.time(); tab=[]
for Dr in np.exp(np.linspace(math.log(.03),math.log(3.),24)):
  f,D0,x1=opt(pg,Dr,Dr,g,eta); tab.append((Dr,D0,x1,f))
m=max(tab,key=lambda a:a[3]); print(phi,g,'table max H %.4f at %.3f'%(m[3],m[0]),'t%.0f'%(time.time()-t),flush=True)
if m[3]<0: print(phi,g,cert.no_state(pg,phi,g,tab,h=.001),'t%.0f'%(time.time()-t)); json.dump(dict(phi=phi,gamma=g,tab=[[float(v) for v in a[:3]] for a in tab]),open('../runs/tab_%g_%g.json'%(phi,g),'w'))
