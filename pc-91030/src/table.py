"""Writes the certified enclosures of R_0/Delta R for d = 4..48 and the certified lower bounds for d = 49..400.
Run: python3 -I src/table.py verify.py runs/enclosures.csv   (from inside out/). Uses the functions of verify.py."""
import sys
code=open(sys.argv[1]).read().split("if __name__=='__main__'")[0];ns={};exec(code,ns)
ns['QERR']=ns['claim2']()[1]
a=list(range(4,49));lo,hi,_=ns['certify'](a,True);b=list(range(46,91));c=list(range(91,401))
l2=ns['certify'](b,False)[0];l3=ns['certify'](c,False,umax=6.3)[0]
with open(sys.argv[2],'w') as f:
    f.write('d,ratio_lower,ratio_upper\n')
    # one unit in the last printed digit is added outward
    for d,x,y in zip(a,lo,hi): f.write('%d,%.9f,%.9f\n'%(d,x-1e-9,y+1e-9))
    for d,x in list(zip(b,l2))[3:]+list(zip(c,l3)): f.write('%d,%.9f,\n'%(d,x-1e-9))
