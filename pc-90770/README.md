# Friedel sum rule for the flat-band single-impurity Anderson model

**Result.** For all $`U\ge0`$, all real $`\varepsilon_d`$ and all $`\Delta\gt 0`$ the limits $`L\to\infty`$, then $`\beta\to\infty`$ (every sequence, all Matsubara sequences), then $`D\to\infty`$ exist, $`G(i\omega)\ne0`$, $`\Sigma(i0^+)`$ exists, $`\mathrm{Im}\,\Sigma(i0^+)=0`$, and

```math
n=\frac12-\frac1\pi\arctan\frac{\varepsilon_d+\mathrm{Re}\,\Sigma(i0^+)}{\Delta}.
```

The full proof is in `proof.md`. It is a proof on paper. It has not been formally verified or refereed, and a reading of Sections 4 and 5 by an outside expert is advised.

**What is new.** The rule for this model goes back to Langreth 1966 (Phys. Rev. 150, 516, only the abstract was read). The known argument, in the presentation of Georges (C. R. Physique 17, 430 (2016), Appendix B), uses a Luttinger-Ward functional. That text sets a possible anomaly aside and does not treat the existence of the limits. The proof here uses no functional, no Luttinger integral, no expansion in $`U`$ and no assumption on $`\Sigma`$ at low frequency. It has three new parts: absence of a local moment in the infinite bath, uniformly in the band cutoff, a proof that all limits exist, and an exact identity between $`G`$ and the occupation paths.

**What is not new.** The sign-free chain form of the model is due to Yoo and others (arXiv:cond-mat/0412771). The rank one property of Lorentzian phases, used in the identity, is due to Keeling, Klich and Levitov (arXiv:cond-mat/0604017). The step from order to uniqueness follows Lebowitz and Martin-Löf (1972). Section 10 of `proof.md` gives the details.

## Claims

1. **Order.** The paths of $`(n_\uparrow,-n_\downarrow)`$ and all heights of the bath chain are associated, also with spin flips inserted. Given one spin, the other lies between free laws with levels $`\varepsilon_d`$ and $`\varepsilon_d+U`$ (Proposition 2).
2. **Displaced charge.** The charge difference between these free laws tends to $`N(\varepsilon_d)-N(\varepsilon_d+U)\lt 1`$, uniformly in $`D`$, with $`N(e)=\frac12-\frac1\pi\arctan(e/\Delta)`$ (Lemmas 3 to 6).
3. **No local moment.** The impurity moment of ground states in a field $`b`$ tends to 0 as $`b\to0^+`$, uniformly in $`D\ge D_0`$ (Theorem 7, by a Goldstone argument).
4. **Phase identity.** For every $`D,R\gt 0`$, $`E_D[\exp(i\int n_\uparrow W_R)]=2R\int_0^\infty e^{-2R\omega}(1-2i\Delta G_D(i\omega))d\omega`$ up to an error of at most $`e^{4\Delta/D}-1`$, where $`W_R(t)=2R/(t^2+R^2)`$ (Proposition 17).
5. **Limits.** The limits $`\beta\to\infty`$ and $`D\to\infty`$ of all occupation correlations and of $`G`$ exist and do not depend on the sequence (Propositions 13 and 16).
6. **Friedel rule.** $`1-2i\Delta G(i0^+)=e^{2\pi in}`$ with $`0\lt n\lt 1`$. This gives the result above (Section 9).

All six are proved in `proof.md`.

## Checks

**`verify.py` is not a test of the theorem.** The theorem rests on the written proof. `python3 -I verify.py` (numpy, one core, under one minute) prints one line per claim, and each line says what was tested. PASS means that these floating point tests passed:

- claim 1 by exact diagonalization, with the control $`U\lt 0`$, which violates the order,
- claim 2 by diagonalizing chains, with the free spin as control, where the charge difference reaches 1,
- claim 3: only auxiliary operator bounds used in the proof. The absence of a moment is not tested,
- claim 4 for random paths of the other spin, with the conjugate phase as control,
- claim 5: only auxiliary trace bounds used in the proof. The existence of the limits is not tested,
- claim 6: only at $`U=0`$ and to second order in $`U`$, with a flipped sign as control.

### Monte Carlo test of the rule without an expansion in $`U`$

`src/hirsch_fye.py` is a separate Hirsch-Fye simulation at infinite bandwidth. It shares no code with `verify.py`. Let $`S=1-2i\Delta G`$. The rule predicts $`|S(i0^+)|=1`$ and phase$`/2\pi=n`$ at temperature 0. Each entry uses five independent seeds. Errors in brackets are one standard error (statistical only), in units of the last digits.

| $`\varepsilon_d,U,\Delta`$ | $`\beta`$ | $`n`$ | abs $`S(0)`$ | phase$`/2\pi-n`$, linear fit in $`dt^2`$ | same, quadratic fit |
|---|---|---|---|---|---|
| 0, 3, 1 | 20 | 0.3029(3) | 0.9947(26) | -0.0021(1) | -0.0013(2) |
| 0, 3, 1 | 40 | 0.3022(1) | 1.0017(9) | -0.0014(1) | -0.0005(1), five steps |
| 0, 3, 1 | 80 | 0.3020(1) | 0.9999(16) | -0.0012(1) | -0.0004(1) |
| -0.6, 2.5, 0.8 | 20 | 0.3994(2) | 0.9553(128) | -0.0022(1) | -0.0018(3) |
| -0.6, 2.5, 0.8 | 40 | 0.3985(2) | 0.9792(64) | -0.0011(1) | -0.0007(2) |
| -0.6, 2.5, 0.8 | 80 | 0.3982(3) | 1.0006(52) | -0.0006(1) | -0.0004(1) |

How to read it. For comparison, the Hartree values of $`n`$ are 0.2785 and 0.3739. At $`\beta=80`$, $`|S(0)|`$ agrees with 1 within one standard error at both points. The phase differences are larger than their statistical errors, so the agreement in the phase is not a purely statistical statement. They decrease when the temperature or the time step is lowered. For the first point at $`\beta=40`$ the values at $`dt=0.4,0.25,0.167,0.125,0.083`$ are -0.0153, -0.0071, -0.0037, -0.0024, -0.0012, and a linear fit to the two smallest steps gives -0.0003. The remaining difference in the phase, at most 0.0005 at $`\beta=80`$ after the quadratic fit, is comparable to the spread between the fits. No bound on this systematic error is claimed.

An earlier version of this table was wrong in its method. It extrapolated $`\log S`$ in frequency, which is singular near a zero of $`S`$, and gave no error bars. That method misses the exact answer by up to 30 percent at $`U=0`$. The runs above were first planned with it, and it gave $`|S(0)|=0.89\pm0.01`$ for the second point after an extrapolation in the temperature. The table now uses the extrapolation of $`1/G`$, which is exact at $`U=0`$. The change was made after the first runs were seen. The $`\beta=80`$ runs were done after this change or were started while it was being tested. `runs/hf_summary.txt` shows both methods and the control. `runs/hf_dt_summary.txt` shows the time step dependence.

To repeat: `sh src/hf_batch.sh SEED OUT`, `sh src/hf_batch80.sh SEED OUT EPS U DELTA`, then `src/hf_stats.py` and `src/hf_dt.py` on the output files. The files `runs/hf_fine_seed*.txt` are direct calls of `src/hirsch_fye.py` with 320 and 480 slices at $`\beta=40`$.

## What stays open

Nothing in the stated question. Not covered: $`U\lt 0`$, a magnetic field, other band shapes or fillings, several orbitals, rates of convergence, and the Fermi liquid expansion of $`\Sigma`$ beyond its value at $`i0^+`$.
