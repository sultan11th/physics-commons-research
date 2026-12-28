import sys;sys.path.insert(0,sys.argv[1]);from face import *
Z=pickle.load(open(sys.argv[2],'rb'));D=Z['D'];R=D['R']
for s in sys.argv[3].split(';'):
    dr=set(map(int,s.split(',')));D2=dict(R=[r for i,r in enumerate(R) if i not in dr],b=D['b'],a=D['a'])
    import io,contextlib
    b=io.StringIO();t0=time.time()
    with contextlib.redirect_stdout(b): t,X=strict(D2,itmax=40)
    print('drop',s,'size',sum(r['k'] for r in D2['R']),'vars',sum(r['k']*(r['k']+1)//2 for r in D2['R']),'t %.2e'%t,[l[-28:] for l in b.getvalue().split('\n') if 'incons' in l],'%.0fs'%(time.time()-t0),flush=True)
    if len(sys.argv)>4 and t>1e-9: pickle.dump(dict(D=D2,X=X,t=t),open(sys.argv[4],'wb'),protocol=4)
