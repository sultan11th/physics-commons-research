# The worst pair of binary periods for annual parallax: proof for every d>0

## 0. Statement

Notation: s(x)=sin(x)/x, s(0)=1, and

    G(x) = s(x)^2 + 3 s'(x)^2,        H(x) = 2 s(x)^2/(1+s(2x)),
    F(x,y) = [s(x)^2+s(y)^2-2 s(x-y)s(x)s(y)] / [1-s(x-y)^2]  (x != y),   F(x,x)=G(x),
    M1(d) = max_{t>=d} max{G(t),H(t)}.

The maximum in M1 exists for d>0, because G and H are continuous, positive somewhere on every half-line and tend to 0. M1 is continuous and nonincreasing on (0,inf), as a suffix maximum of a continuous function that tends to 0.
R_T(d) is the quantity of the question: the infimum of the mean squared residual over positions, proper motions and two projected Kepler orbits with 3/4<=omega<=5/4 and T|omega-1|>=d.

**Theorem 1.** Let x,y be real and nonzero with |x|<=|y|. Then F(x,y) <= M1(|x|), and the inequality is strict when |x|<|y|.
Hence for every d>0 the maximum of F over |x|,|y|>=d equals M1(d), and every maximizing pair has y=x or y=-x.

**Theorem 2.** There are numbers

    3.89721530144 < a < 3.89721530145,   4.60159163195 < xi < 4.60159163196,   4.732537699 < b < 4.732537700

such that xi is the only maximizer of H on [4.5,4.75], G(a)=H(xi), H(b)=max_{t>=b}G(t), and

    M1(d) = G(d) for 0<d<=a,   H(xi) for a<=d<=xi,   H(d) for xi<=d<=b,   max_{t>=d} G(t) for d>=b.

Moreover 0.0911216960 < H(xi) < 0.0911216961.

**Theorem 3 (the question).** For every d>0, lim_{T->inf} R_T(d) = 1 - max_{x>=d} max{G(x),H(x)}.
More precisely, let L=35 pi/6. For T>max(L,4d), with alpha=1-L/T,

    alpha [1 - M1(alpha d)] <= R_T(d) <= 1 - max_{d<=x<=T/4} max{G(x),H(x)}.

For fixed d this gives R_T(d) = 1 - M1(d) + O(1/T).

What is known and what is new. The reduction to F (Section 2) is due to the proposers' research note (Zhang and Cui, 29 December 2026, Sections 2 and 3). It is proved again here so that the text is complete. That note also has the formula for d small and for d large, without thresholds, and M=H(xi) for 3.9<=d<=xi. It states the general case as open. Theorem 1, Theorem 2 and the formula for every d>0 are new.

Which steps use a computer. Lemmas 4, 5, 7, 8 and 9 reduce finitely many strict inequalities to boxes, and `verify.py` proves these inequalities with interval arithmetic rounded outward. All other steps are written out. For Section 2 the program only tests the exact arithmetic facts used there (the window support, the sign condition, the zeros) and gives a floating point illustration. The proof of Section 2 is the text. A second program, `src/second.cpp`, repeats the box checks of Lemmas 5, 7 and 8 with different arithmetic (hardware directed rounding, automatic differentiation, adaptive bisection). It does not repeat Lemmas 4 and 9. The proof does not depend on it.

## 1. Elementary facts on F

**Lemma 1.** Work in L^2[-1,1] with the measure du/2 and e_x(u)=exp(ixu).
(i) For x != y, F(x,y) is the squared norm of the projection of 1 on span{e_x,e_y}. F is continuous on R^2 with F(x,x)=G(x), and F(x,-x)=H(x) for x != 0. F(x,y)=F(y,x)=F(-x,-y).
(ii) F(x,y) = s(x)^2 + (s(y)-s(x-y)s(x))^2/(1-s(x-y)^2) for x != y.
(iii) With a=s(x), b=s(y), r=s(x-y): F = (a+b)^2/(2(1+r)) + (a-b)^2/(2(1-r)).
(iv) (Shifted Gram identity.) For x != 0, x != y, y != 0: 1-F(x,y) = (1-s(x)^2)(1-F(y,y-x))/(1-s(x-y)^2).

Proof. <e_x,e_y>=s(x-y) and <1,e_x>=s(x). All are real. The Gram matrix [[1,r],[r,1]] is invertible because |s|<1 away from 0, and inverting it gives F. This is the first part of (i). Formula (ii) is the Gram-Schmidt form, starting with e_x. Formula (iii) uses the orthogonal vectors e_x+e_y and e_x-e_y, with squared norms 2(1+r) and 2(1-r). As y->x, (a-b)^2/(2(1-r)) tends to s'(x)^2/(2*(1/6)) = 3s'(x)^2, because 1-s(z)=z^2/6+O(z^4), and the convergence is locally uniform because (a-b)/(x-y) and (1-r)/(x-y)^2 extend to continuous functions, the second one positive. This gives continuity and F(x,x)=G(x). For y=-x, a=b and r=s(2x) give H(x). The symmetries hold because s is even.
For (iv), let D be the Gram determinant of 1,e_x,e_y. Projecting 1 on the other two gives D=(1-s(x-y)^2)(1-F(x,y)). Projecting e_y on span{1,e_x} gives D=(1-s(x)^2) dist^2(e_y,span{1,e_x}). Multiplication by e_{-y} is unitary, so this distance is dist^2(1,span{e_{-y},e_{x-y}}), whose square is 1-F(-y,x-y)=1-F(y,y-x). QED

By the symmetries it suffices to prove Theorem 1 for 0<x<=|y|, that is for the pairs (x,y) and (x,-y) with 0<x<=y. For y=x both values are G(x) and H(x), which are at most M1(x). So Theorem 1 follows from

    (*)   F(x,y) < M1(x)  and  F(x,-y) < M1(x)   for all 0<x<y.

Indeed if |x|,|y|>=d then F <= M1(min(|x|,|y|)) <= M1(d), and M1(d) is attained by F at a pair (t,t) or (t,-t) with t>=d.

## 2. Reduction of the survey problem to F

**Lemma 2 (window).** Let 3/4<=omega<=5/4, p=2 pi/omega, delta=1-omega. The function w_omega(v) proportional to sin(delta(p-|v|))/delta on [-p,p] (p-|v| for delta=0), zero elsewhere, with integral 1, is nonnegative, and its transform hat w(z)=int exp(izv)w(v)dv is

    hat w_omega(z) = s((z-delta)p/2) s((z+delta)p/2) / s(delta p/2)^2.

It vanishes at z=n omega-1 for every integer n != 1.

Proof. |delta|p = 2 pi|1-omega|/omega <= 2 pi/3 < pi, which gives the sign. The convolution of exp(i delta v) and exp(-i delta v), both restricted to [-p/2,p/2], is exp(-i delta v) int exp(2i delta u)du over an interval of centre v/2 and length p-|v|, that is sin(delta(p-|v|))/delta. Its transform is the product of the two transforms p s((z+delta)p/2) and p s((z-delta)p/2). The value at z=0 is p^2 s(delta p/2)^2>0. At z=n omega-1 we have (z+delta)p/2=(n-1)omega p/2=(n-1)pi, where s vanishes for n != 1. QED

**Lower bound of Theorem 3.** Let T>max(L,4d), and fix a, b, B_1, B_2 with frequencies omega_1, omega_2. Let r(t) be the residual. Let w be the convolution of w_{omega_1}, w_{omega_2} and the uniform density on [-pi/2,pi/2]. It is a probability density with support in [-L,L], because p<=8 pi/3 and 2(8 pi/3)+pi/2=35 pi/6. Its transform is the product of the three transforms.
- hat w vanishes at least doubly at z=-1 (n=0 in both windows).
- hat w vanishes at z=n omega_j-1 for n != 1 and j=1,2.
- hat w(2)=hat w(-2)=0, because the uniform density has the transform s(pi z/2).

By hat w(2)=0 the functions exp(iv), exp(-iv) are orthonormal in L^2(w dv). r is real, so its two coefficients are complex conjugates, component by component. Bessel's inequality gives for |t|<=T-L

    int |r(t+v)|^2 w(v)dv >= 2 |c(t)|^2,    c(t)=int r(t+v)exp(-iv)w(v)dv in C^2.

Now compute c(t). A constant contributes a hat w(-1)=0. The term bt contributes b(t hat w(-1) - i hat w'(-1))=0. An orbit B_j is a continuous function of period 2 pi/omega_j. Its contribution is continuous with the same period, and its n-th Fourier coefficient is the n-th coefficient of B_j times hat w(n omega_j-1). So only n=1 is left, and the contribution is a constant vector times exp(i omega_j t). The signal P(t)=(1,-i)exp(it)/2+(1,i)exp(-it)/2 contributes (1,-i)exp(it)/2, because hat w(-2)=0. Hence c(t)=(1,-i)exp(it)/2 - c_1 exp(i omega_1 t) + c_2 exp(i omega_2 t) with c_1,c_2 in C^2.
Integrate over |t|<=T'=T-L=alpha T. By Fubini and int w=1 the left side is at most int_{-T}^{T}|r|^2. On the right, |(1,-i)/2|^2=1/2. The component of c(t) along the unit vector (1,-i)/sqrt 2 is exp(it)/sqrt 2 minus an element of the span of the two exponentials. Divide by exp(it) and put t=T'u. The mean over |t|<=T' of 2|c(t)|^2 is at least 1-F(x',y') with x'=(omega_1-1)T', y'=(omega_2-1)T'. If omega_1=omega_2 the span is smaller than the limiting span at (x',x'), and the same bound holds with F=G. Therefore

    (1/2T) int_{-T}^{T}|r|^2 >= alpha [1-F(x',y')],   |x'|,|y'| >= alpha d,

and Theorem 1 gives the lower bound of Theorem 3.

**Upper bound of Theorem 3.** Identify R^2 with C. Then P(t)=exp(it), and circular orbits seen face on (e=0, A a rotation times a scale) give all functions c exp(i omega t) with c in C, omega>0. Let x != y with d<=|x|,|y|<=T/4. Then omega=1+x/T and 1+y/T are admissible. Choosing the best two coefficients gives R_T(d)<=1-F(x,y), after division by exp(it) and t=Tu. Taking y=-x gives H(x). Taking y->x inside [d,T/4], which is possible since T>4d, gives G(x) by continuity. This is the upper bound.

**Limit.** For fixed d, M1(alpha d)->M1(d) by continuity, and the maximum over [d,T/4] equals M1(d) for large T. So the limit is 1-M1(d). G and H are continuously differentiable on (0,inf), with derivatives bounded on [d/2,inf) by some C_d. So 0<=M1(alpha d)-M1(d)<=C_d L d/T once alpha>=1/2, which gives the O(1/T) statement. This proves Theorem 3, given Theorem 1. QED

## 3. Midpoint form

For 0<x<=y put m=(x+y)/2>0, h=(y-x)/2 with 0<=h<m, w=h^2, mu=1/m, and

    C(w)=cos h,  S(w)=sin(h)/h,  E(w)=(1-S(4w))/w=(1-s(2h))/h^2,
    u=(C sin m - mu w S cos m)/(1-mu^2 w),   v=(S cos m - mu C sin m)/(1-mu^2 w).

C, S, E are entire in w. E is positive on w>=0, E(0)=2/3.

**Lemma 3.** (i) m^2 F(x,y) = Psi_+ := 2u^2/(2-wE) + 2v^2/E.
(ii) m^2 F(x,-y) = Psi_- := 2u^2/(1+sigma) + 2w v^2/(1-sigma), with sigma=s(2m)=mu sin m cos m.
(iii) At fixed x, d/dy F(x,+-y) = m^{-2} [ (1/2) dPsi/dm - mu Psi + h dPsi/dw ], where dPsi/dm includes dmu/dm=-mu^2.
(iv) Psi_+ and Psi_- do not change when (sin m,cos m) is replaced by (-sin m,-cos m).

Proof. From s(m+-h)=sin(m+-h)/(m+-h),
s(m+h)+s(m-h) = [2m sin m cos h - 2h cos m sin h]/(m^2-h^2) = 2u/m, and
s(m+h)-s(m-h) = [2m cos m sin h - 2h sin m cos h]/(m^2-h^2) = 2h v/m.
Insert this in Lemma 1(iii). For (i) r=s(2h)=1-wE. For (ii) the separation is x+y=2m, so r=s(2m), and s is even. Formula (iii) is the chain rule for m=(x+y)/2, h=(y-x)/2 and F=Psi/m^2: dm/dy=1/2 and dw/dy=2h*(1/2)=h. (iv) is clear, since u and v change sign and sigma does not. QED

The derivatives used by the program follow by the quotient rule from C'=-S/2, dC/dm=0, d(sin m)/dm=cos m and so on. They are compared in the program with 50 digit numerical derivatives of F itself.

**Enclosure of C, S, S', E, E'.** For n>=0 let J_n(w)=c_n int_0^1 (1-t^2)^n cos(t sqrt w)dt, with c_n such that J_n(0)=1/(2n+1)!!. Then J_0=S, and J_n is the spherical Bessel function j_n(h)/h^n, so J_n'=-J_{n+1}/2. Since the weight is nonnegative, |J_n(w)|<=J_n(0) for w>=0. Also C'=-J_0/2 and E(w)=2 int_0^1 J_1(4wt)dt. So every derivative of C, S, E of order one or more is bounded for w>=0 by its absolute value at w=0. The program uses the power series at the centre of the interval, the first derivative there, and this bound for the second derivative. The second program uses monotonicity instead. The functions j_0,...,j_3 are positive on (0,pi), and 2h<=5/2<pi. So for 0<=h<=5/4 the functions C, S, E decrease in w and their first derivatives increase, and values at the two ends of an interval enclose them.

## 4. Small x

**Lemma 4.** For 0<x<=13/8, F(x,y) is strictly decreasing in y on [x,11/4], and F(x,-y) is strictly decreasing in y on [x,2]. Hence F(x,y)<G(x) for x<y<=11/4 and F(x,-y)<H(x) for x<y<=2.

Proof. Let N=1-s(x)^2-s(y)^2-s(x-y)^2+2s(x)s(y)s(x-y) be the Gram determinant of 1,e_x,e_y, so 1-F=N/(1-s(x-y)^2). N is entire and vanishes doubly on x=0, on y=0 and on x=y. (It is nonnegative on R^2 and zero on these lines, so its derivative across each line vanishes too.) So N=x^2y^2(x-y)^2 Q with Q entire. With q(z)=(1-s(z)^2)/z^2, which is entire and positive on R,

    1-F = x^2 y^2 K,   K=Q(x,y)/q(x-y).

The derivative of y^2K in y is y(2K+yK_y), and q(x-y)^2 (2K+yK_y) = 2Qq + y(Q_y q + Q q'(x-y)). The program shows that the last expression is at least 0.00027 on 0<=x<=13/8, -2<=y<=11/4. So 1-F is strictly increasing in |y| in both stated ranges.
The program computes the Taylor polynomial of Q of degree 40 in exact fractions. The divisions leave no remainder, and the constant term is 1/135. The rest is bounded by Cauchy's estimate on |x|=8, |y|=16. There |x-y|>=8 and |s(z)|<=sinh|z|/|z|<=e^{|z|}/(2|z|). So |N|<=B:=1+g(8)^2+g(16)^2+g(24)^2+2g(8)g(16)g(24) with g(r)=e^r/(2r), and |Q|<=B/(64*256*64)=:B_Q. The coefficient of x^i y^j is at most B_Q 8^{-i}16^{-j}. With t=max(|x|/8,|y|/16)<=13/64 the terms of total degree at least 42 add up to at most B_Q sum_{n>=42}(n+1)t^n in Q and B_Q/16 sum_{n>=42} n(n+1)t^{n-1} in Q_y. (Q has only even degrees.) These are below 2e-16 and 3e-15. QED

**Lemma 5.** For 0<x<=13/8: F(x,y)<G(x) if y>=11/4, and F(x,-y)<G(x) if y>=2.

Proof. First,

    (1)   1-G(x) = sum_{k>=2} (-1)^k c_k x^{2k},   c_k = 8*4^k(2k+3)(k-1)/(2k+4)!.

To see this use s(x)^2=sum (-1)^k 2*4^k x^{2k}/(2k+2)! and x^2 s'(x)^2=(cos x-s(x))^2=(1+cos 2x)/2-2s(2x)+s(x)^2. The coefficient of x^{2k} in the last sum is, for k>=1, (-1)^k 4^k (2k+1)(k-1)/(2k+2)!, and 0 for k=0. Adding s(x)^2 and three times the shifted series gives (1). We have c_2=1/45 and c_{k+1}/c_k=4k/((2k+3)(k-1)(2k+6))<=4/35. So the terms of (1) decrease in absolute value for 0<x<=2.4, and

    (2)   0 < 1-G(x) <= x^4/45   for 0<x<=2.4.

By Lemma 1(iv) with y replaced by e y, e=+1 or -1, and the symmetries, 1-F(x,ey)=(1-s(x)^2)(1-F(y,y-ex))/(1-s(y-ex)^2). The pair (y,y-ex) is a same-sign pair with midpoint m=y-ex/2 and h=x/2. For y<=34 the program encloses

    q(x)(1-Psi_+/m^2)/(1-s(y-ex)^2) - x^2/45

on boxes that cover the range, and it is at least 0.023. For y>=34 we have m>=33 and h<=13/16, so Lemma 8(a) gives F(y,y-ex)<=G(m)<=(1+3(1+1/m)^2)/m^2<(1+3(33/32)^2)/1024. Also q(x)>=1/3-2x^2/45 by the alternating series of s^2 (its terms decrease for x<=13/8). Then (1-F(x,ey))/x^2-x^2/45>=0.156 in exact fractions. In both cases 1-F(x,ey)>x^4/45>=1-G(x). QED

Lemmas 4 and 5 prove (*) for 0<x<=13/8.

## 5. Three tools

**Lemma 6.** Let 0<x<y, m=(x+y)/2, h=(y-x)/2, and let e=+1 or -1. Each of the following implies F(x,ey)<M1(x).
A. F(x,ey)<max{G(t),H(t)} for some t>=x.
B. d/dy' F(x,ey')<0 for all y' in [x,y].
C. dPsi_e/dw<0 at the midpoint m for all w' in [0,h^2].

Proof. A is the definition of M1. In case B, F(x,ey)<F(x,ex), which is G(x) or H(x). In case C, at fixed m, F(m-h,e(m+h))=Psi_e/m^2 is less than its value at h=0, which is G(m) or H(m), and m>=x. QED

## 6. The range 13/8<=x<=32

**Lemma 7.** (*) holds for 13/8<=x<=32.

Proof. The program uses the lower bound T_k<=M1(k/256), the largest lower enclosure of G and H at the points j/256 with k<=j<=256*42. For x in a cell with upper end k/256, M1(x)>=T_k.
(a) y-x<=5/2, that is h<=5/4. The cells are x in [i/64,(i+1)/64], h in [j/32,(j+1)/32]. Tool B is certified for the cell (i,j) if the enclosure of Lemma 3(iii) is negative on the cells (i,0),...,(i,j). This covers the whole path in y'. Tool C is certified on cells of m of width 1/64: the derivative dPsi_e/dw is negative for h in [0,(j+1)/32]. The midpoints of the cell (i,j) lie in [(i+2j)/64,(i+2j+3)/64], and tool C is used only if all three m-cells are certified to that h. Tool A is certified if the upper bound of Psi_e/m^2 is below T. Every cell, for both signs, is closed by A, B or C.
(b) 5/2<=y-x<=12. The program encloses Lemma 1(iii) on squares of side 1/64 in (x,y-x). Tool A closes every one, for both signs.
(c) y-x>=12. The separation z (y-x or x+y) is at least 12, so |s(z)|<=1/z<=1/12, and |s(y)|<=1/y<=1/(x+12). Lemma 1(ii) gives F<=s(x)^2+(1/(x+12)+|s(x)|/12)^2/(1-1/144). Tool A closes every x-cell. QED

## 7. The range x>=32

At t=k pi we have s(t)=0 and |s'(t)|=1/t, so G(k pi)=3/(k pi)^2. For x>=32 let t be the smallest multiple of pi with t>=x. Then t<=x+pi and

    (3)   x^2 M1(x) >= 3x^2/t^2 >= 3/(1+pi/32)^2 > 2.4875.

**Lemma 8.** (a) For m>=32 and 0<=h<=5/4, dPsi_+/dw<0. So F(m-h,m+h)<=G(m), with strict inequality for h>0.
(b) (*) holds for x>=32.

Proof. (a) Psi_+ depends on m only through (sin m,cos m), up to a common sign, and through mu in [0,1/32]. So m mod pi in [0,pi], mu in [0,1/32], h in [0,5/4] is a compact box that contains all cases, up to m=infinity. The program covers it with 10240 cells, and dPsi_+/dw<=-0.245 on each. The rest is tool C.
(b) Same sign, y-x<=5/2: here m>=x>=32 and (a) with tool C applies.
Same sign, 5/2<=y-x<=12: with z=y-x, x^2F(x,y) is Lemma 1(iii) with a and b replaced by sin x and sin(x+z)/(1+z/x). It is a function of x mod pi (a common sign cancels), 1/x in [0,1/32] and z. The program shows on every cell that it is less than 3/(1+tau/x)^2, where tau in [0,pi] is the distance from x to the next multiple of pi. By (3) this is tool A.
Same sign, y-x>=12, and opposite sign for all y>=x: let z_0=12 or z_0=64. The separation z is at least z_0, so |s(z)|<=1/z_0. Lemma 1(ii), |s(x)|<=1/x and |s(y)|<=1/y<=1/x give x^2F<=1+(1+1/z_0)^2/(1-1/z_0^2). This is at most 2.1819 for z_0=12 and at most 2.0318 for z_0=64. Both are below (3). QED

Lemmas 4, 5, 7 and 8 prove (*) for all 0<x<y. This proves Theorem 1, and with Section 2 it proves Theorem 3.

## 8. The regimes (Theorem 2)

**Lemma 9.** The following hold.
1. G is strictly decreasing on (0,3.90625], and H<G there.
2. On [4.5,4.75], H is strictly increasing up to a point xi and strictly decreasing after it. H(xi) is in (0.0911216960,0.0911216961).
3. G has a unique maximizer eta on [4.5625,inf), with 5.76345919689<eta<5.76345919690 and 0.0896433249<G(eta)<0.0896433250. G is strictly increasing on [4.5625,eta].
4. G<0.0911 on [3.90625,4.5625] and H<0.0911 on [3.90625,4.5].
5. For t>=4.75, H(t)<max_{r>=t}G(r).

Proof. 1. From s''=-s-2s'/x we get G'=-4s'(s+3s'/x). On (0,2.4] the derivative of the series (1) alternates, and the ratios of successive terms are at most 6x^2/35<1, so G'<0. On [2,3.90625] the program encloses G'<0. For H<G: G(1+s(2x))-2s^2 is even and entire, and its Taylor series starts at x^6. The program shows with an exact Taylor polynomial and a Cauchy tail on |x|=8 that its quotient by x^6 is positive on [0,13/8]. On [13/8,3.90625] it encloses G-H>0.
2. H'=2s g/(1+s(2x))^2 with g=2s'(x)(1+s(2x))-s(x) d/dx[s(2x)]. The program shows s<0 and g'>0 on [4.5,4.75], and g changes sign between 4.60159163195 and 4.60159163196. So H'>0 before the zero xi of g and H'<0 after it. H is enclosed on that interval.
3. Put k=s+3s'/x, so G'=-4s'k. The program shows s'>0 on [4.5625,7], k<0 on [4.5625,5.6875], k'>0 on [5.6875,5.875], k>0 on [5.875,7], and that k changes sign inside the stated bracket. So on [4.5625,7] G increases up to eta and decreases after it. On [7,32] G<0.0896 by enclosure. For t>=32, G(t)<=(1+3(33/32)^2)/t^2<5/1024.
4. By enclosure on cells.
5. On [4.75,32] the program compares the upper enclosure of H on each cell with lower bounds of G at later points. For t>=32, t^2H(t)<=2/(1-1/64)<2.0318, which is below (3), and (3) uses only values of G. QED

Proof of Theorem 2. *Definition of a and b.* G(3.89721530144)>H(xi)>G(3.89721530145) and item 1 give a unique a in (0,3.90625] with G(a)=H(xi). H(4.732537699)>G(eta)>H(4.732537700) and item 2 give a unique b in [xi,4.75] with H(b)=G(eta). Since b<eta, item 3 gives max_{t>=b}G=G(eta).
*Values from a on.* For t in (a,3.90625], H(t)<G(t)<G(a)=H(xi). By items 2, 3, 4 and 5, for t>=3.90625 both G(t) and H(t) are at most H(xi), with equality only for H at xi. (For t>=4.75, H(t)<max_{r>=t}G(r)<=G(eta)<H(xi).)
*0<d<=a.* For d<=t<=a, H(t)<G(t)<=G(d). For t>=a both are at most H(xi)=G(a)<=G(d). So M1(d)=G(d).
*a<=d<=xi.* The paragraph "Values from a on" gives M1(d)=H(xi).
*xi<=d<=b.* H decreases on [xi,4.75], so H(t)<=H(d) for d<=t<=4.75. For t>=4.75, H(t)<G(eta)=H(b)<=H(d). For t>=xi, G(t)<=G(eta)=H(b)<=H(d). So M1(d)=H(d).
*d>=b.* If b<=t<=4.75 then H(t)<=H(b)=G(eta)=max_{r>=t}G(r), since t<eta. If t>=4.75 use item 5. So H never exceeds the later maximum of G, and M1(d)=max_{t>=d}G(t). QED

## 9. Remarks

1. The best geometry changes three times. Up to a=3.897... the two periods should merge at the edge of the excluded band. Between a and b=4.7325... they should straddle the year symmetrically. Beyond b they should merge again.
2. The proof needs a circular observer orbit, a target at the ecliptic pole, continuous uniform coverage and a squared residual, as in the question. Nothing is claimed for other scanning laws, for noise, or for other ecliptic latitudes.
3. The infimum in R_T(d) need not be attained at coalescing periods. The theorem concerns its value.
