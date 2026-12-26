# The list of 49,358 facet orbits for four by five binary settings is complete

**Result.** The local polytope L(4,5,2,2) (Alice 4 settings, Bob 5 settings, outcomes 0 and 1) has exactly 49,358 orbits of facets under
permutations of the settings of each party and outcome flips. Staufenbiel's list, found by adjacency sampling, contains exactly one representative of each.
With all relabelled copies the polytope has 71,730,724,400 facets. The proof is computer-assisted and exact.

## Claims

1. All 49,358 rows of the list are facets, and they lie in 49,358 different orbits. (The facet property was certified before by Takimoto.
   That the rows are pairwise inequivalent is checked here. The earlier certificate does not state it.)
2. The 49,244 representatives with at most 60 vertices have 3,727,032 ridges in total. Across each of them lies a facet from a listed orbit.
3. The stored ridge data of the other 113 representatives apart from positivity (62 to 256 vertices, CHSH included) pass all tests of `verify.py`. All neighbouring orbits are listed, the ridge counts are reciprocal,
   each of the 498,254 stored ridge orbits of the two heaviest rows is a ridge to a listed orbit, and a full enumeration of 11 of the 113 facets gives the stored table.
4. (Proved in `proof.md`. `verify.py` tests only the finite step of Lemma 3 on sign matrices.) Positivity, with 384 vertices, does not need to be processed. Every vertex of the no-signalling polytope outside the local polytope
   violates a CHSH facet, and this forces every facet to be connected to CHSH by a path of facets that avoids positivity.
5. Therefore the list is complete. This follows by `proof.md` from claims 1, 2 and 4 and from the enumerations of the 113 heavy facets, which show that no ridge is absent from the data of claim 3.
   So the line for claim 5 in `verify.py` is conditional on these enumerations. They can be repeated with the commands in `runs/commands.txt`. Each of the 113 facets was enumerated by two programs that share no code, with equal results (`proof.md`, sections 5.5 to 5.7).

## Files

- `proof.md`: the full argument and the results of the computation.
- `verify.py`: checks the claims. Run `python3 -I verify.py` in this folder (numpy needed, about 8 minutes on one core, about 5 minutes with 2 cores). Output in `check_output.txt`.
- `list_4522.out.xz`: the list, unchanged, from github.com/christian512/panda (results/bell/4522_ncutoff100_finished.out.xz).
- `heavy_ridges.npz`: for the 113 heavy facets, the number of ridges to each neighbouring orbit, and some explicit neighbours.
- `rows_1_2.npz`: all ridge orbits of rows 1 and 2 (CHSH and the second heaviest), 276,383 and 221,871. `src/mkrid.py` decodes the file into the output files of the program and its start sets.
- `src/rec5.cpp`, `src/dd.h`: C++ program for 111 heavy facets (all of them were run with the version in this folder, 20 minutes with 16 threads). `src/rec12.cpp`: C++ program with the separation rule (proof.md, 5.6) for the two heaviest ones, rows 1 and 2. `src/rec10.cpp`: an older version, kept for the record. Its run on row 1 read saved subfaces that are not kept, so it is not counted as a check.
- `src/sets.cpp`: second program for rows 1 and 2 (proof.md, 5.7). It works on vertex sets, takes the finished ridge list and proves that nothing is absent. It has an option that switches the separation rule off. Row 2 was also closed in this mode, so row 2 needs only the vertex rule (Lemma 7).
- `src/heavy.py`, `src/heavy_sep.py`, `src/core.py`: second programs in Python. They share no code with the C++ programs. They finished the 111 heavy facets other than rows 1 and 2, with equal results. They were too slow for rows 1 and 2.
- `src/mklist.py`, `src/mkrows.py`, `src/mkcert.py`: write the input list, the file of rows 1 and 2, and the ridge table, from the output of the C++ programs.
- `runs/heavy_table.txt`: ridge counts of the 113 heavy facets. `runs/row_1.log`, `runs/row_2.log`: short logs of rows 1 and 2.
- `runs/commands.txt`: the exact command lines for all 113 heavy rows. `runs/sets_row_1.log`, `runs/sets_row_2.log`, `runs/sets_row_2_no_rule.log`, `runs/row_2_again.log`, `runs/sets_tests.log`: logs of the second program and of the repeated run.
- `runs/row_1_rec10.log`: log of the older version on row 1. For the other 111 heavy facets: `runs/rec5_rows.log` (C++), `runs/python_rows.txt` (Python) and `runs/heavy_plain.log` (`verify.py --heavy`).

## What `verify.py` checks and what it does not repeat

It repeats the check of the list and the closure of the 49,244 light representatives in full (99.8 percent of the orbits). For the 113 heavy facets it does not repeat the enumeration, which takes hours on many cores. It checks
the stored table of their ridges: all counts between two processed orbits must be reciprocal, neighbour steps are sampled, and the fastest heavy facets are enumerated again in full.
For rows 1 and 2 it tests every stored ridge orbit. These tests cannot exclude a ridge that is absent from the stored files. That none is absent rests on the two programs for each row.
For a new run of the enumerations use `runs/commands.txt`. For rows 1 and 2 `src/rec12.cpp` takes 35 and 47 minutes (12 and 14 threads), and `src/sets.cpp` takes 87 and 20 minutes (20 threads).

*Optional mode.* `python3 -I verify.py --heavy PROCESSES SECONDS` enumerates the 111 heavy facets other than rows 1 and 2 again by plain double description of the whole facet. It uses no symmetry, no recursion and no stopping rule. It takes the facets with few ridges first, stops after the given time
and reports how many are done. With 20 processes and 60 seconds it finishes 56 facets. A run of 246 minutes with 9 processes finished 92 of the 111, all equal to the stored table.

*Counters in the logs.* The C++ programs use several threads, so the counters at an intermediate stage and the number of unprocessed facets at the end change from run to run. Only the final results can be compared (ridge orbits, ridges, neighbouring orbits, nothing absent).

The negative controls are a list with one row removed, an altered ridge count, a tightened inequality and wrong relabelings of stored ridges. All four must be rejected.

## Closest earlier results

arXiv 2604.22859 (section 5.2) gives the list and leaves its completeness open. Takimoto certified that all rows are facets, and the README of that certificate says that there is no assertion of complete enumeration (github.com/tkmt-lab/bell-facet-certificates). The bypass of positivity and a Balinski stopping rule
were used for other scenarios in github.com/omar7550/bell-polytope-complete-facets, and the bypass also in github.com/OpenRSI-Foundation/physics-commons/issues/520. As far as the search for prior work showed, no proof of completeness for four by five settings was public before. The method is adjacency decomposition with known stopping rules (arXiv math/0702239) and the two further rules of section 5.6.

## What stays open

Nothing of the stated question. The result is for this scenario only.
