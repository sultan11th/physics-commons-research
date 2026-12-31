diagrams.py : exact enumeration of all diagrams with pressure projectors. python3 -I diagrams.py 1,2,3 1   (four loops: argument 4 12, about 9 minutes on 12 cores)
power.py    : power counting identity of Lemma 1. python3 power.py 3 6
flow.py     : direct integration of the closed equation with the sharp cutoff. python3 -I flow.py
finite_d.py : directional averages A_d of Lemma 1 at finite d, all two-loop diagrams and time orders. python3 -I finite_d.py 12   (about 15 seconds on 12 cores)
count.py    : number of diagrams per loop order from a generating function. python3 -I count.py
