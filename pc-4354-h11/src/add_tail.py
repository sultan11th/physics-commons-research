# add_tail.py IN OUT dt1,dt2,... : appends plain Trotter layers with these steps to a state file.
# F1 = base + .04,.03,.02   F2 = base + .06,.05,.04,.03   F3 = base + .08,.07,.055,.045,.03   F4 = base + .1,.085,.07,.055,.04,.03
import sys
L=open(sys.argv[1]).read().split('\n'); h=L[0].split(); n=int(h[4])
P=[[float(x) for x in l.split()] for l in L[1:n+2]]; NB=112;N=64
for dt in map(float,sys.argv[3].split(',')):
    P[-1][:NB]=[x+dt/2 for x in P[-1][:NB]]; P.append([dt/2]*NB+[0.]*(2*N)+[8*dt]*N); n+=1
h[4]=str(n); open(sys.argv[2],'w').write(' '.join(h)+'\n'+'\n'.join(' '.join('%.9g'%x for x in p) for p in P)+'\n')
