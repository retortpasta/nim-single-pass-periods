# Prior results and the finite search that motivated these rows

The game has three heaps of nonnegative size. A move reduces one heap, or consumes the one shared pass while some stone remains. Normal play ends when all heaps are empty. Write $F_a(b)$ for the unique nonnegative size $c$ for which $(a,b,c)$ with the pass in hand is a losing position.

## What was known

| Source | Result relevant here |
|---|---|
| Morrison, Friedman and Landsberg (2011) | A recursion for the three-pile losing positions and numerical investigations of their geometry. Equations (5), (7), and (8) describe the relevant position layers. [Paper](https://doi.org/10.1063/1.3650234) · [Free full text](https://arxiv.org/pdf/1204.3222) |
| Low and Chan (2015) | Their atlas addresses David Gale's pass rule. Section 4 lists parametric losing triples for smallest heap sizes 2 through 9 and explains that the list can be verified by induction and case analysis. [*Integers* 15, #G2, Section 4](https://math.colgate.edu/~integers/pg2/pg2.pdf) |
| Hirsch (2020) | The Nimber Extension Rule gives an exact identification of $F_a(b)$ with the Sprague–Grundy value of the two heaps $(a,b)$ with their pass unused. In particular, the losing partner exists and is unique when zero is allowed. [Theorem 3.1 and its application on p. 8](https://arxiv.org/pdf/2010.10643) |
| Kolla (2021) | Kolla's computational project on the two-heap Grundy table includes a proof of additive periodicity along each fixed row. The eventual existence of a row period has a precedent independent of the numerical values computed here. [Wolfram Community](https://community.wolfram.com/t/wsc21-nim-with-a-pass-a-computational-analysis/18532) · [Project notebook](https://www.wolframcloud.com/obj/6982ba04-dc90-4ccd-a4a2-04b628cc2083) |
| Askgaard (2021), building on Dress, Flammenkamp and Pink | Theorem 3 gives additive periodicity for a mex sequence with additively periodic forbidden sets. This theorem applies row by row to the partner recursion. The forbidden sets consist of the earlier rows at the same $b$ and $a\mathbin{\mathrm{xor}}b$. The earlier rows have a common eventual period by induction, and an additive period of the XOR term is any power of two larger than $a$. A common multiple gives the required period for the exclusions. [*Integers* 21, #G3, Definitions 1–2 and Theorem 3](https://math.colgate.edu/~integers/vg3/vg3.pdf) · [Dress, Flammenkamp and Pink (1999)](https://doi.org/10.1006/aama.1998.0632) |
| Larsson, Manabe and Miyadera (2026) | The authors identify a formula describing the losing set for arbitrary three-pile Nim with a pass as an open question. Their own theorems concern a specified subtraction set. [Preprint, abstract](https://arxiv.org/abs/2605.14321) |

## The numerical gap

Figure 7 in the computational essay *Three heaps and a pass* reports observed period 160 for heaps 10 and 11, beginning at $b=18$ and $b=336$, respectively. For heaps 12, 13 and 14 it reports that its test detected no period at most 256 within its range, which extended to $b=1040$. The test required three repetitions. An onset at 669, for example, leaves fewer than three complete 160-entry blocks in that range. The essay's figure and accompanying explanation give the precise earlier computational benchmark. [Figures 6–7 and the description of the search](https://www.combinatorial-game-theory.com/essays/three-heaps-and-a-pass/#slices)

The offset in Figure 6 includes negative values. The corresponding sequence is $F_a(b)-b$, allowing either order of $b$ and its partner. If a single ordered representative of each triple is wanted, retain $a\le b\le F_a(b)$. For models requiring three positive heaps, one also omits zero partners. For instance, $(1,2)$ has partner zero under the nonnegative convention.

## Scope of the comparison

On 30 November 2026 (Japan time), we checked primary papers and the project notebook above, searched arXiv and the web for the game by name, row-period terminology, and the numerical combinations 160, 669, 703 and 867. We also searched for corresponding entries in OEIS, repositories in GitHub and Zenodo, and relevant public pull requests in the `open-math-agents` and `trureturing` collections. A search in the latest view of X since 30 October using the English and Japanese game names with the terms “period”, “周期”, “160”, or “669” returned no matching posts in the available results. The sources located give structural results, small-heap formulas or finite samples. We found no previous table or proof in those sources giving the least periods and exact onsets for the three rows explicitly missing from Figure 7. The results here determine fixed rows of the losing-position table. The uniform formula in which all three heaps are unrestricted remains open.
