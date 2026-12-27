# Majority recall does not force escape (PC-91020)

The proposers state the question as open. Zhang and Cui write in Section 11 of their notes, about two lanes under a strict majority: "It is unknown to us whether their interaction always suffices to force escape." This submission answers the whole question as posed, by a counterexample.

**Answer: no.** For $`c=0.5001`$ and $`a=0.86`$, which is above the threshold $`(1+\sqrt{1-c})/2=0.85352`$ (rounded up), there is a deterministic mask array with $`|A_n|=\max(1,\lfloor cn\rfloor)`$ for every $`n`$ whose walk returns to zero infinitely often with positive probability. The full proof is in `proof.md`.

## The construction in short

Heavy time slots have density $`h=0.4984`$, the other slots are dust. Dust steps sample only the most recent dust steps, which is possible because $`1-h\gt c`$. Heavy steps sample all of one heavy lane and fill the mask with recent dust. A permanent heavy lane $`H`$ is negative. In alternating deterministic phases it is frozen, and a new heavy lane grows from the positive dust until it is larger than $`H`$. Heavy lanes grow like $`n^g`$ with $`g=ah/c`$, dust grows like $`n^\theta`$ with $`\theta\lt g`$. So the dust contaminates $`H`$ only by a summable amount, and the total sum changes sign at every phase end.

## Claims

1. The pair $`c=5001/10000`$, $`a=43/50`$ is admissible, and with $`h=623/1250`$ it satisfies the condition $`(q')^{ah/c}\gt (1-2h)/(1-h)`$, where $`q'=(1-h-c)/(1-h)`$. (Proved, exact check.)
2. For all $`1/2\lt c\lt 3/4`$ and $`(1+\sqrt{1-c})/2\lt a\lt A(c)`$, with $`A(c)=\sup_h\frac ch\log\frac{1-h}{1-2h}/\log\frac{1-h}{1-h-c}`$, some array returns to zero infinitely often with positive probability. In particular this holds for every $`a\in[(1+\sqrt{1/2})/2,1)`$ when $`0\lt c-1/2\le\frac12 4^{-1/(1-a)}`$. (Proved. The checker tests the parameter conditions, for the second statement also at the largest allowed $`c`$.)
3. All masks of the array are subsets of $`\{1,\dots,n\}`$ with exactly $`\max(1,\lfloor cn\rfloor)`$ elements. (Proved, checked for $`n=3000`$ to $`29999`$ at the pair of claim 1 with shortened phases.)
4. The dust lane divided by its deterministic normalizer stays close to its initial value with probability near one. The reason is an exact ratio identity whose kernel has column sums below 1. (Proved, identity checked exactly, rates and column sums computed on the integer recursion.)
5. The heavy lanes satisfy exact variation-of-constants formulas, and the dust contamination of $`H`$ over all phases is summable. (Proved, formulas checked exactly on a sample path.)
6. For the same array the walk also tends to $`+\infty`$ with positive probability. So the probability of infinitely many returns is strictly between 0 and 1. (Proved. The checker verifies the worst-case sign margins of both cases exactly, and simulates the first phase at the pair of claim 1.)

## Reproduce

`python3 -I verify.py` (needs mpmath, about 15 seconds). The output is in `check_output.txt`. `src/region.py` (numpy, scipy) prints the numerical region, with output in `runs/region.log`.

The program checks the parameter conditions rigorously. It does not replace the proof. Its last block, marked ILLUSTRATION, is a block model at $`c=0.2`$. It lies outside the range of the question and supports no claim. A direct simulation of the phases at $`c=0.5001`$ is impossible, because $`g-\theta`$ is about $`4.3\cdot10^{-4}`$ and the phases are astronomically long.

## How explicit the array is

The four constants $`\varepsilon,T,R_k,N`$ of the array can all be computed from $`c,a,h`$, in the order of choice given in Section 7 of the proof (see Remark 4 there). We prove that they exist and do not print numerical values.

The dust recursion has a long transient. With a short prefix the dust grows faster than $`n^g`$ up to about 200 times the prefix length, before its rate falls below $`g`$. Remark 5 of the proof explains this.

## Relation to earlier work

Zhang and Cui (issue 9140) prove escape for $`c\ge3/4`$ and construct returns for $`3/8\le c\lt 1/2`$ with two lanes that each sample only themselves. Switching at deterministic times and reading zeros off sign changes are their ideas. Their lanes cannot exist for $`c\gt 1/2`$. New here is a three-lane scheme with one autonomous dust lane that fills the masks of the others, and the proof that the contamination is summable. Qian (issue 10033, a partial result that was not yet reviewed when we read it) gives a proof of escape for $`0.51\le c\lt 3/4`$. Our pairs lie outside that range, and the four pairs certified by the checker violate the sufficient condition given there. Nothing here depends on that result.

## What stays open

The question as stated is settled. The exact set of pairs $`(c,a)`$ for which every array forces escape is not determined. Our region reaches $`c`$ about $`0.5003`$, and pairs between it and the known escape regions are undecided.
