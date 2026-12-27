# Single codegree Turán densities of 4-graphs, version 2.0

Checked 27 December 2026, Beijing time.

## Reproduction

Use XeLaTeX with Times New Roman and TeX Gyre Termes Math. The Python checks use only the standard library. Run from the directory containing these files, with assertions enabled.

```sh
xelatex -interaction=nonstopmode -halt-on-error paper.tex
xelatex -interaction=nonstopmode -halt-on-error paper.tex
python check.py
```

The clean build with TeX Live 2024 took only `paper.tex` as manuscript input. The 30-page PDF embeds the text and math fonts. The log had no undefined references, missing glyphs or box warnings. The extracted text matched the working build. Python 3.12.14 gave the output in `checks.txt`. The last step runs `check_appendix.py` in the same directory.

## Proof and checks

The proof in Sections 1–5 works for arbitrary parameters without computer enumeration. The scripts test the following finite instances independently of the TeX source. No formal verification in a proof assistant is claimed.

- All 12,231 reduced positive targets below 1 with denominator at most 200 descend and reconstruct exactly. The maximum number of inverse steps for the map in Proposition 2.2 is 199. The audit includes both list lengths and multiplicities. In the two-color case it scales the numerator and denominator of the auxiliary fraction together.
- The seven labels give 210 distinct triples out of 343. The check reconstructs allowed outputs from unordered edge patterns for the first construction. It examines 3,750 marked root profiles at P/Q = 1/4 for 3 to 12 colors, then 74,550 profiles with 3, 4, 5, 7 or 11 colors and all 0 ≤ P < Q ≤ 8.
- The matching test uses both orders of each pair of arrows. For three colors it checks the equal-mark output set of 002 against 011 and the additional constraint from 011 and 222 used to eliminate the exchange of 0 and 1. The general proof is Lemma 4.2.
- For two colors, 3 ≤ Q ≤ 9 and 0 ≤ P ≤ Q − 3, there are 18,088 roots in B and 16,232 permitted simultaneous transitions on edges of one color, after sorting the old indices. All four positions are tested separately. The checks include the mass from the random label, the strict loss of index on changing color and 3,304 tests of the two possible minimum indices, including absent colors.
- All 90,036 choices of a nonempty support and an interval length on cycles of orders 1 through 12 satisfy the predecessor bound.
- The appendix retains the earlier checks of local label rules, four finite-plane examples, 125,466 vectors in the cyclic comparison and a numerical test of the closure iteration.

In the proof of Proposition 2.2 the order of the base depends on the single input F. The neighborhood copies are added with a fixed order bound before the excess in codegree is chosen. For Theorem 1.3 the base and all extra levels of the witnesses likewise have orders bounded independently of that excess. This distinction permits a single finite product at the target value. The proof of Appendix A allows the product to depend on the error.

## Sources and scope

- [Gao, Pikhurko, Rong and Sun](https://arxiv.org/abs/2601.00758) give the finite-family result in Theorem 1.1 and ask for one forbidden hypergraph in Conjecture 1.2. The numbering here is that of the preprint. See also the [journal article](https://doi.org/10.1112/blms.70577).
- [Mubayi and Zhao](https://doi.org/10.1016/j.jcta.2006.11.006) ask about denseness in Section 5. [Xiao and Yang](https://arxiv.org/abs/2612.20082v1) give a product criterion, denseness in uniformities at least five, and intervals in uniformity four. See Lemma 2.1, Theorem 1.1 and Proposition A.1.
- [Ai, Ding, Liu and Yang](https://arxiv.org/abs/2607.06518) give the exact map used in Proposition 2.2 in their Theorem 1.1. [Li and Liu](https://github.com/xliu2022/singleton-transfer-lean/blob/c425fe4dbb47504170dacc565177cc22900f43bb/docs/forbidden_families-original.tex) give a transfer for finite input families with a threshold depending on the input in Theorem 1.2.
- [Version 1.0](https://github.com/GhoulRabbit/single-codegree-densities-four/tree/v1.0) proves the closure result. The [companion paper](https://github.com/GhoulRabbit/rational-single-codegree-turan/tree/v1.0) treats exact rational values in uniformities at least five. The witness and product arguments used here are included in Sections 2–3.

The search covered arXiv, journal records, web indexing, GitHub repository names, descriptions, READMEs and selected issues. Search terms included combinations of “codegree”, “rational”, “single”, “4-graphs”, “4-uniform”, “density” and “2601.00758”. No earlier exact realization of every rational value by a single forbidden 4-graph was located in the material checked.
