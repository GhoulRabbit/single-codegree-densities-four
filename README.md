# Single codegree Turán densities of 4-graphs

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 27 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

We settle the four-uniform case of the denseness question of Mubayi and Zhao. The codegree Turán densities of single forbidden 4-graphs are dense in the unit interval.

[Xiao and Yang](https://arxiv.org/pdf/2612.20082v1#page=25) proved denseness for every uniformity at least five and obtained several intervals for 4-graphs. We prove denseness for 4-graphs. The question of exact realization of each rational value by one forbidden hypergraph is separate.

## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

The [verification notes](VERIFICATION.md) give context and instructions for the [finite tests](check.py). The [recorded output](checks.txt) checks the completion rules, examples over finite fields and the interval transformations.

## Problem and version links

[Mubayi and Zhao, Section 5](https://math.gsu.edu/yzhao6/codegree.pdf#page=14) · [Paper page](https://ghoulrabbit.github.io/single-codegree-densities-four/) · [Version 1.0](https://github.com/GhoulRabbit/single-codegree-densities-four/tree/v1.0) · [Citation](CITATION.cff)

Are the codegree Turán densities of single forbidden 4-uniform hypergraphs dense in the unit interval? If x is in the closure of the single forbidden codegree spectrum in uniformity four and 0 ≤ x ≤ 1/r for an integer r ≥ 1, then so is 1/(r+1−rx). Iteration for r ≥ 2 gives all of [0,1/2] in the closure. We also give a direct proof for r = 1, the map of Xiao and Yang that fills the upper half. The key step controls categorical products of arbitrary finite length using two rules for completing triples.

每条边有四个顶点。只禁掉一个有限超图时，共度图兰密度可以任意逼近 0 到 1 之间的每个数。核心是证明对任意正整数 r，若 0≤x≤1/r 属于密度集合的闭包，则 1/(r+1−rx) 也属于该闭包。两条补边规则在任意多因子的直积中仍给出所需上界。

Zirun Nie. Single codegree Turán densities of 4-graphs. Preprint, version 1.0, 27 December 2026. https://github.com/GhoulRabbit/single-codegree-densities-four/tree/v1.0
