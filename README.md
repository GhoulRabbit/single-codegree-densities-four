# Single codegree Turán densities of 4-graphs

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 27 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

We prove Conjecture 1.2 of Gao, Pikhurko, Rong and Sun in uniformity four. Every rational number in [0,1) is the codegree Turán density of a single finite 4-graph.

[Xiao and Yang](https://arxiv.org/pdf/2612.20082v1#page=25) proved denseness for every uniformity at least five and obtained several intervals for 4-graphs. The appendix preserves our proof of denseness. The new main theorem gives exact realization by a single forbidden hypergraph. See also the [companion paper for k ≥ 5](https://ghoulrabbit.github.io/rational-single-codegree-turan/).

## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

The [verification notes](VERIFICATION.md) give context and instructions for the [finite tests](check.py). The [recorded output](checks.txt) covers 12,231 reduced rational targets, the marked completion rules and the changes across columns. The [appendix checks](check_appendix.py) reproduce the finite examples and interval transformations of the first edition.

## Problem and version links

[Gao, Pikhurko, Rong and Sun, Conjecture 1.2](https://arxiv.org/pdf/2601.00758#page=2) · [Mubayi and Zhao, Section 5](https://math.gsu.edu/yzhao6/codegree.pdf#page=14) · [Paper page](https://ghoulrabbit.github.io/single-codegree-densities-four/) · [Version 2.0](https://github.com/GhoulRabbit/single-codegree-densities-four/tree/v2.0) · [First edition](https://github.com/GhoulRabbit/single-codegree-densities-four/tree/v1.0) · [Citation](CITATION.cff)

Can every rational in [0,1) be realized as the codegree Turán density of a single forbidden 4-uniform hypergraph? This strengthens the denseness conclusion of the first edition, which answered the question of Mubayi and Zhao. We realize the exact threshold using finite products and cyclically marked colors. In the two-color case we show that the three lowest marks on a one-color edge eventually stabilize, even if other rows keep changing. The companion paper treats every uniformity at least five.

第 1 版回答了 Mubayi 和 Zhao 的四元共度图兰密度稠密性问题。第 2 版证明 Gao、Pikhurko、Rong 和 Sun 猜想 1.2 的四元情形。对每个 0 到 1 之间的有理数（含 0），都有一个有限四元超图，只禁掉它，极限最小共度恰为指定比例。二色情形在任意有限直积中追踪循环标记，让同色边的三个最低标记固定下来。五元及以上的精确实现见配套论文。

Zirun Nie. Single codegree Turán densities of 4-graphs. Preprint, version 2.0, 27 December 2026. https://github.com/GhoulRabbit/single-codegree-densities-four/tree/v2.0
