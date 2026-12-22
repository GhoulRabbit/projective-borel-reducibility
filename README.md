# Borel reducibility between truth-table and Turing equivalence

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0 · 15 December 2026

[Read the paper](paper.pdf) · [XeLaTeX source](paper.tex) · [Proof scope and checks](verification.md) · [Citation](CITATION.cff)

## Representation by Borel bireducibility

Can Borel bireducibility represent every coanalytic or even every Σ¹₂ equivalence relation?

[Adams and Kechris, §7(iii), p. 941](https://doi.org/10.1090/S0894-0347-00-00341-6) asked this for countable Borel equivalence relations. Their Theorem 2 establishes Σ¹₂-completeness of the set of pairs of codes. The question asks for a single code per input that works against every other input. [Gao, Theorem 3 and p. 873](https://sites.math.unt.edu/~sgao/pub/paper11.pdf) treats analytic equivalence relations and records the coanalytic question.

**Theorem 1.2** gives a positive answer for all Σ¹₂ quasi-orders, including the symmetric case. For every such quasi-order on a Polish space there is a family of countable Borel equivalence relations $G_t$ with joint $F_\sigma$ graph such that

$$
t\preceq v \quad\Longleftrightarrow\quad G_t\leq_{\rm B}G_v .
$$

Each $G_t$ is weakly universal and lies between ordinary truth-table and Turing equivalence by inclusion. Distinct members intersect exactly in truth-table equivalence. Each lies strictly above truth-table equivalence by Borel reducibility and is Borel incomparable with Turing equivalence.

The main construction retains every proposed witness for an edge on a finite path. A datum tests that witness against just the reals it computes. One failed test removes a Turing cone from the allowed data, and the range theorem forces the image of the induced countable-to-one Borel homomorphism to meet that cone. Appending a valid edge to a path preserves all allowed data, including on paths with invalid prefixes.

## Inclusion and Borel reducibility

How independent are inclusion and Borel reducibility?

**Theorem 1.4** realizes any Σ¹₂ quasi-order under Borel reducibility while independently prescribing inclusion by any partial order given by inclusion of Borel sections. This covers every inclusion order of an injectively indexed Borel family. The joint graph is Borel, and is $F_\sigma$ when the prescribed partial order is $F_\sigma$ or presented by closed sections with closed joint graph. Corollary 7.1 realizes any coanalytic test for inclusion and any Σ¹₂ test for reducibility on the same pairs, with joint $F_\sigma$ graph.

**Theorem 1.1** constructs a continuum-sized antichain of weakly universal countable Borel equivalence relations in ZFC. The family is ordered by inclusion like the subsets of the natural numbers. [Thomas, Theorems 1.2 and 4.5](https://sites.math.rutgers.edu/~sthomas/MC6.pdf) obtained the antichain conclusion under Martin's conjecture for a different family.

Each construction can agree with ordinary truth-table equivalence on a common dense $G_\delta$ set of full measure for any countable list of Borel probability measures fixed in advance. For comparisons within each family, allowing a Borel homomorphism finite-to-one on classes gives exactly the same order.

**Theorems 3.1 and 4.1** give a decoder for finite lists of classes and a classification of reductions on cones in terms of eventual domination of use bounds. Corollary 1.3 gives Borel incomparability of Turing equivalence with both ordinary truth-table and weak truth-table equivalence.

## 问题与主要结论

Adams 和 Kechris 在 2000 年论文第 941 页 §7(iii) 问，所有余解析等价关系、甚至所有 Σ¹₂ 等价关系，能否 Borel 归约到可数 Borel 等价关系之间的双向 Borel 归约关系？

定理 1.2 给每个输入点指定一个关系，使任意两点之间的比较都由这两个关系之间的 Borel 归约刻画。它还处理有方向的 Σ¹₂ 拟序。所得关系都在真值表等价与图灵等价的包含区间内，彼此的交恰好是真值表等价。定理 1.4 允许同时独立指定包含序和归约序。定理 1.1 回答弱普适可数 Borel 等价关系能否在 ZFC 下有连续统大小反链的问题。

## Citation

[Paper page](https://ghoulrabbit.github.io/projective-borel-reducibility/) · [Version 1.0](https://github.com/GhoulRabbit/projective-borel-reducibility/tree/v1.0) · [Versioned PDF](https://github.com/GhoulRabbit/projective-borel-reducibility/blob/v1.0/paper.pdf)

```bibtex
@unpublished{Nie2026BorelReducibility,
  author = {Nie, Zirun},
  title = {{Borel} reducibility between truth-table and {Turing} equivalence},
  year = {2026},
  note = {Preprint, version 1.0, 15 December 2026},
  url = {https://github.com/GhoulRabbit/projective-borel-reducibility/tree/v1.0}
}
```

## Reproduction

Run XeLaTeX twice on [paper.tex](paper.tex) with Times New Roman, TeX Gyre Termes Math and a standard TeX Live installation. Run `python verify.py` in this directory with Python 3. The program checks finite examples and file digests. The paper contains the proofs and describes the contributions of Astra, an AI assistant from OpenAI.

PDF SHA-256 `3ecb8987861fdba442840fbae7c8df0fc6d5dce1ee76f7f5dd57537b8e2f0326`
