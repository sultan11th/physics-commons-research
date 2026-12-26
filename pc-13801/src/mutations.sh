# run from the folder that contains verify.py. Each line breaks one input and the checker must then fail.
mkdir -p mut_tmp
m(){ sed "$2" verify.py > mut_tmp/mut_$1.py; if cmp -s verify.py mut_tmp/mut_$1.py; then echo "$1 NOT APPLIED"; else python3 -I mut_tmp/mut_$1.py > mut_tmp/mut_$1.txt 2>&1; echo "$1 rc=$? $(grep -c BAD mut_tmp/mut_$1.txt) bad: $(grep -o 'CLAIM . *: FAIL' mut_tmp/mut_$1.txt | tr '\n' ' ')"; fi; }
m kernel 's/3\*sub(G\[-1\], s=t)/2*sub(G[-1], s=t)/' &
m limit "s/return integ(H, 'b', e - t + s, e)/return integ(H, 'b', e - t, e)/" &
m amp 's/F(2,24), (2,0): F(2,24)/F(1,24), (2,0): F(1,24)/' &
m ampnf 's/F(-3,48), (2,0): F(-3,48)/F(-2,48), (2,0): F(-2,48)/' &
m nfE 's/gb + E(Gb), gt + E(Gt), gm2 + E(Gm2)/gb, gt + E(Gt), gm2 + E(Gm2)/' &
m M8 's/mat(2, n\*F(-1,2), 1, 0)/mat(2, n*F(-1,2), 1, F(1,2))/' &
wait
