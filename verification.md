# Proof scope and checks for version 1.0

The paper gives mathematical proofs in ZFC. There is no claim of Lean formalization. The [Kjos-Hanssen project](https://github.com/bjoernkjoshanssen/martin/tree/1d5f4e90c817d68f1bb496a51b6c5e58f2acfbcd) concerns the countable-to-one case for ordinary Turing equivalence.

## The original question

[Adams and Kechris](https://doi.org/10.1090/S0894-0347-00-00341-6), §7(iii), p. 941, ask about representing every coanalytic or even every Σ¹₂ equivalence relation by Borel bireducibility of countable Borel equivalence relations. Theorem 1.2 works for directed Σ¹₂ quasi-orders. For a symmetric input, two indices are related exactly when the assigned countable Borel equivalence relations reduce to one another. The assignment is Borel in the codes of Adams and Kechris by their §5(iv), p. 931, applied to the joint graph after a fixed change of domain. Their Theorem 5.1 concerns completeness of the set of pairs of codes. The quantifiers differ because a single assignment here handles every comparison involving each index.

[Gao, Theorem 3 and p. 873](https://sites.math.unt.edu/~sgao/pub/paper11.pdf) treats analytic equivalence relations and mentions the coanalytic question. In the proof of Theorem 1.2 the comparison between any two fixed members may use a witness to that comparison. The paper makes no claim of a simultaneous Borel choice of such witnesses.

## Proof review

* Theorem 3.1 allows finite lists of image classes of unbounded length, including empty lists, and requires countable inverse sections. The exceptional null set may depend on the fixed real in the join. The proof matches child branches by degree even when the order of a list changes. The decoder uses finitely many parameters. Its use bounds cover incorrect guesses, and every required truth table is total.
* Theorem 4.1 concerns cones for Turing reducibility and the specified truth-table and weak truth-table reducibilities relative to countable Turing ideals. Equality of domination classes for ordinary tt and wtt gives a result on cones. A global reduction between those two relations is outside the theorem.
* Theorem 1.1 obtains in ZFC the antichain conclusion of [Thomas, Theorems 1.2 and 4.5](https://sites.math.rutgers.edu/~sthomas/MC6.pdf) for a different family. The proof leaves Martin's conjecture and the comparison of Thomas's particular products outside its scope.
* Lemma 6.2 uses compact projections. Lemma 6.3 adapts the countable boundary argument of [Frisch, Kechris, Shinko and Vidnyánszky, Theorem 6.1](https://arxiv.org/pdf/2109.12486v10#page=73). The common group action keeps both codes inside one Turing degree. A fixed element and its inverse prevent a limit from having one marker with infinite support and one with finite support. On the boundary with both supports finite the optional endpoint is still determined by the common coordinate.
* In §6.3 a failed witness excludes all data computing a single counterexample. The exclusion uses only a Borel predicate on path-data pairs. Appending a valid edge preserves the allowed data even on an invalid prefix. In the converse direction the endpoint label is constant on a smaller cone. Within that one summand the data map is countable-to-one on points, so the range argument preceding Corollary 4.4 applies.
* In §7 a loss takes priority over any gain. Every copy in the fixed second part omits its own endpoint. The residual middle case away from that endpoint misses a Turing cone. The joint graph assertion in Theorem 1.4 is Borel in general and $F_\sigma$ under either of its stated extra assumptions.
* The list of measures is fixed before the constructions. The common set of agreement may depend on that list. Agreement for all point masses on a single set would force agreement everywhere.

## Literature checked on 15 December 2026

[Steifer, Lemma 3.1](https://arxiv.org/abs/2612.13960v1) and the Fubini argument in the Kjos-Hanssen project are starting points for the decoder. [Marks, Theorem 1.6(5)](https://math.berkeley.edu/~marks/papers/uurt_v5.pdf) treats uniform universality. [Kjos-Hanssen, Section 6](https://arxiv.org/abs/2610.16059v1) considers automorphisms of degrees.

Searches of indexed papers and preprints included “Borel bireducibility”, “coanalytic equivalence relation”, “Σ¹₂ quasi-order”, “countable Borel equivalence relations”, “weakly universal”, “truth-table” and author names. GitHub repository names, descriptions and READMEs were searched for these topics with spelling variants. No earlier proof of the joint interval results was identified in these searches. Recent or unindexed work may be missing.

## Reproduction and limits of the checks

Run `python verify.py` with Python 3. The program uses the standard library. It verifies the exact factor 7/16 and recursion threshold, parses 32 finite words and checks 1,154 diagonal requirements through stage four with sample truth tables. It then checks 4,681 finite paths for witness failures and 20,736 monotonicity comparisons on a four-element test set. It verifies the SHA-256 digests of the paper, source and program. The infinite constructions and quantifiers over Borel maps require the arguments in the paper.

The current PDF has 27 A4 pages.

### [Original build](https://github.com/GhoulRabbit/projective-borel-reducibility/tree/7d2d8d0fa64dd768510546d7499e8e358eef6e0c)

The single source compiled in an otherwise empty directory with two runs of `xelatex -no-shell-escape -halt-on-error paper.tex` on TeX Live 2024. The final pass had no unresolved citations, references, missing glyphs or overfull boxes. Extracted layout text matched between the two PDF copies. All 27 A4 pages were rendered for inspection. The PDF embeds Times New Roman regular, italic and bold, with TeX Gyre Termes Math. Ordinary body size is 12 PDF points, baselines are 19 points apart and paragraph transitions add 6 points.
