# usage: python3 -I mklist.py LIST.out.xz list.txt : writes the 30 integers (h_1..h_5, a) of each row, the input format of the C++ programs
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
C, R = read_list(sys.argv[1]); np.savetxt(sys.argv[2], functionals(prim(R[:, None] - C @ table().T)), '%d')
