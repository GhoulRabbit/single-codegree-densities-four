# Single codegree Turán densities of 4-graphs

Version 1.0, 27 December 2026

## Scope

Theorem 1.1 identifies the closure of the codegree densities of single forbidden 4-graphs with the entire unit interval. Theorem 1.2 gives the transfer on the closure. The case r = 1 of this transfer was already proved by Xiao and Yang. The proof here includes it to make the argument self-contained apart from standard results. Exact realization of all rational numbers by single forbidden graphs and the case of 3-graphs are separate questions.

## Reproduction

Use XeLaTeX with Times New Roman and TeX Gyre Termes Math, and Python 3.10 or later with the standard library. Run in the folder containing the source files.

```
xelatex -interaction=nonstopmode -halt-on-error paper.tex
xelatex -interaction=nonstopmode -halt-on-error paper.tex
python check.py
```

The build yielded 13 pages with embedded fonts, resolved references, no overfull boxes and no missing glyphs. The output of the Python run is in [checks.txt](checks.txt). No generated data is needed to prove the theorems.

* For one through five colors and three labels in each direction, the script checks every possible assignment on a crossing four-set, including every choice of the three-set to be completed. It verifies the weak rule and both forced colors.
* The script builds the dot-product examples of Section 2 directly from vector coordinates. It counts every edge and its four triples. For (q,r) = (3,2), (5,2), (5,3), (7,2), the orders are 24, 72, 96, 144 and the minimum codegrees are 2, 12, 12, 30.
* It checks the strict count inequality (5) for all 125,466 multiplicity vectors of positive total less than r with 2 ≤ r ≤ 10.
* Exact rational arithmetic checks the inverse iteration for 1,522 distinct positive targets up to 1/2 with denominator at most 100, and the first 100 intervals above the starting interval, counting the starting interval as the first.

The product exclusion and limit arguments are proved in the paper. These finite checks have no claim to formal proof of those steps. There is no Lean verification in this release.

## Points checked in the proof

1. The alphabet size is held fixed while the factor orders tend to infinity. A bound on the number of factors would leave a gap in the conversion to a single forbidden graph.
2. After sampling the distinguished factor, a column type is retained according to the cost of eliminating it by simultaneous coordinate deletions. This permits compatible choices even when the number of coordinates is unbounded.
3. The Ramsey selections use fixed completion columns for all row assignments. The class containing the large set of special rows has the same image under both permutations.
4. In Section 6 full columns define the coarse partition, whereas arbitrary surviving columns can separate the sets in a maximizing list. Transport under the first permutation preserves the extremal length. The two lists used in the final count avoid the same class.

## Literature comparison

Sources checked on 27 December 2026, Beijing time.

* [Mubayi and Zhao, Section 5, p. 1131](https://math.gsu.edu/yzhao6/codegree.pdf) ask the single-forbidden question after treating finite families.
* [Gao, Pikhurko, Rong and Sun, Theorem 1.1 and Conjecture 1.2](https://arxiv.org/abs/2601.00758) distinguish finite-family realization from exact realization by one forbidden hypergraph.
* [Xiao and Yang, Theorem 1.1, Lemma 2.1, Theorem 2.3 and Proposition A.1](https://arxiv.org/abs/2612.20082v1) prove the single-forbidden codegree result in uniformities at least five, provide the product argument and the first transfer, and exhibit partial intervals in uniformity four.
* [Li and Liu, Theorem 1.2, revision c425fe4](https://github.com/xliu2022/singleton-transfer-lean/blob/c425fe4dbb47504170dacc565177cc22900f43bb/docs/forbidden_families-original.tex) prove an exact rational transformation for a selector parameter above a threshold depending on the input family and uniformity. The transformation is the corresponding iterate of the r = 1 map.

The comparison included arXiv, journal pages, GitHub repository names, descriptions, READMEs and issues, and publicly indexed AI-assisted projects. Queries used the original authors, the preprint identifier 2612.20082, and combinations of single forbidden, codegree, co-degree, Turán, hypergraphs, spectrum, spectra and denseness. No earlier proof of the full single-forbidden four-uniform statement was identified in those searches.
