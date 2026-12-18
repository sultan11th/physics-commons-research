# PC-90131: UBB for controlled gates in every local dimension (partial result)

**Result.** For every $d\ge2$, including every $d$ that is not a prime power (first case $d=6$), every gate that is locally equivalent to a controlled unitary has a maximally entangled input with a maximally entangled output. This holds with the control on either party, and also after a swap or an inverse. The proof is an intersection-number argument. The orthonormal frames form a Lagrangian copy of the flag manifold in $(\mathbb{CP}^{d-1})^d$, with Euler characteristic $d!\neq0$.

For almost every controlled gate the solutions form at least $d!$ row-phase orbits, a number with the parity of $d!$, and $d!$ is attained. Separately, a short corollary of the Idel–Wolf Sinkhorn form gives UBB for every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. That class contains the dressed diagonal gates, swap times diagonal gates and dressed Bell-diagonal gates. These are the families settled for non-prime-power $d$ in the literature we found.

The general question (all $U$, $d$ not a prime power) stays open.

## Claims

1. The set $F$ of orthonormal frames, as tuples of lines in $(\mathbb{CP}^{d-1})^d$, is a Lagrangian submanifold diffeomorphic to $U(d)/T^d$, with $\chi(F)=d!$. (Proof: `proof.md` Lemmas 4–6. Exact rational check of $\omega|_{TF}=0$ and of $\dim TF=d(d-1)$ for $d=2,\dots,6$, with a negative control. The value $\chi(F)=d!$ is proved in Lemma 6. The checker only prints the recursion, labelled as bookkeeping.)
2. **Theorem A.** For every $d\ge2$ and $V_0,\dots,V_{d-1}\in U(d)$ there is an orthonormal basis $(\alpha_i)$ such that $(V_i\alpha_i)$ is orthonormal. Hence every $U=g\,C\,h$ (with $C$ controlled on either party and $g,h$ products of local gates and swaps), and its inverse, has UBB. (Proof: `proof.md` Sec. 3. Check: exact Newton–Kantorovich certificates for exact rational controlled gates at $d=2,\dots,6$, and the problem's calibration gate checked exactly in $\mathbb Z[\omega]$.)
3. **Theorem B and Proposition D.** Outside a closed Haar-null set of $(V_i)$, the solutions form $N$ row-phase orbits with $N\ge d!$ and $N\equiv d!\pmod 2$. For $V_i=\exp(\mathrm i\varepsilon c_iH)$ with small $\varepsilon$, $N=d!$ exactly, so the bound is attained. (Proof: `proof.md` Sec. 4. Check: 8 pairwise distinct certified orbits at $d=3$ and 40 at $d=4$ for exact rational gates. These are lower bounds from a search, so they illustrate $N\ge d!$ but cannot test the parity. All $d!$ permutation frames are certified nondegenerate for exact diagonal gates at $d=3,4$. A numerical check confirms the identity used in the proof of Proposition D, and the uncorrected formula fails it as a negative control.)
4. **Theorem C.** If $U\,\mathrm{span}\{e_i\otimes f_i\}=\mathrm{span}\{e'_i\otimes f'_i\}$ for orthonormal bases, then $U$ has UBB, whatever $U$ does on the complement. (Proof: `proof.md` Sec. 5, from Idel–Wolf. Check: certified phase vectors for exact rational $W$ at $d=6$ and $d=10$, with a negative control.)
5. **Size.** At $d=6$ the undressed controlled family has dimension $216$ and the family $W\oplus U'$ has dimension $936$. The earlier settled families are smooth images of manifolds of dimension $5d^2=180$. Controlled gates have operator Schmidt rank at most $d$, while $W\oplus U'$ reaches full rank $36$. (Check: tangent rank 216 and the Schmidt ranks are computed numerically, with gaps shown. The dimensions 936 and 180 are formulas, printed by the checker as bookkeeping and not computed.)

## Reproduce

From inside the deliverable folder (named `out/` in the working copy and `submission/` in the release):

```
python3 -I verify.py      # about 3 s, prints CLAIM 1..5: PASS, exits 0
```

`verify.py` finds `certs/` relative to its own path, so `python3 -I path/to/verify.py` also works from any other folder. It uses only the standard library and numpy. It reads the certificate files in `certs/` and never reruns a search. Every inequality is checked in exact rational arithmetic, and floating point only proposes the approximate inverse $Y$. The output is saved in `check_output.txt`.

To regenerate the certificates (optional): `python3 -I src/search.py frames 1`, `... one 2`, `... phase 3`, `... many 11 3 400`, `... many 12 4 1500 120`. Then merge `runs/many_d3_seed11.json` and `runs/many_d4_seed12.json` into `certs/controlled_many.json` (a JSON list of the two). `src/sharp.py` is the numerical sanity test for Proposition D (not part of any proof).

## Closest earlier results and what is new

- Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates, which are controlled gates with commuting $V_i$, and for swap times diagonal gates. Cohen–Yu (arXiv:1211.5201) put all Schmidt-rank-2 gates into the diagonal class. SBZ (arXiv:2612.09574, Sec. 6.1) cover dressed Bell-diagonal gates. These are the families settled for non-prime-power $d$ in the literature we found.
- Theorem A allows arbitrary, non-commuting $V_i$. Theorem B and Proposition D add the orbit count. It holds for almost every controlled gate (outside a closed Haar-null set), and the value $d!$ is attained. For degenerate gates (for example all $V_i$ equal) the solution set can be a continuum, and no count is claimed.
- Theorem C contains all three earlier families and is much larger. It is a direct corollary of Idel–Wolf and is listed as such.
- Known ingredients: the Lagrangian flag embedding (Bykov, arXiv:1104.1419, Observation 2 and Appendix C.2, proof written out there for $N=3$), classical intersection theory, and Idel–Wolf.
- For prime-power $d$ all gates were already settled (SBZ Theorem 1.1), so the new content concerns non-prime-power $d$ (6, 10, 12, ...). We did not find the counts of Theorem B and Proposition D in the literature for any $d\ge3$.

## What stays open

- UBB for a general $U\in U(d^2)$ when $d$ is not a prime power. The argument of Theorem A cannot reach it, because $\mathcal M_d\cong PU(d)$ has Euler characteristic 0 and its Floer cohomology vanishes (Smith, arXiv:1905.04005, Thm 4.10).
- Products $C_AC_B$ of gates controlled by different parties are not covered.
- The Hamiltonian Conjecture 7.2 of SBZ is not addressed.
