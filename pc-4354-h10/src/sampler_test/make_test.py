# builds a test program: run.cpp unchanged except that the class Eval is replaced by a cheap artificial amplitude and many measurements are made per chain
import sys
s=open(sys.argv[1]).read()
s=s.replace('#include "ev.hpp"','#include "ev.hpp"\n#include "fake.hpp"').replace('Eval<float>','Fake')
open(sys.argv[2],'w').write(s)
