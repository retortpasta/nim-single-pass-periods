# Exact losing-partner periods in three-heap Nim with one pass

**Yusuke Saito · 30 November 2026** · [日本語](README.ja.md) · [Research note (PDF)](paper/main.pdf) · [Proof](PROOF.md)

The position **(38, 1,000,000,000,000, 1,000,000,000,019)** loses for the player to move. Add one stone to the largest heap, and the winning move is to take that stone back. The result below decides equally large positions for every smallest heap from **0 through 38**.

The players alternate taking one or more stones from exactly one heap. Once per game, while at least one stone remains, either player may spend the shared pass instead. Taking the last stone wins. All results below assume that the pass is still available.

## Where the pattern begins

Fix a heap of size $a$. For each size $b$ there is exactly one size $G(a,b)$ for the third heap that makes the position lose. Suppose the difference $G(a,b)-b$ first becomes periodic at $b=t$ with least period $p$. Then $G(a,b+p)=G(a,b)+p$ for all $b\ge t$. This definition allows the third heap to be smaller than the second.

| Fixed heap $a$ | Earliest onset $t$ | Least period $p$ |
|---:|---:|---:|
| 12 | 669 | 160 |
| 13 | 703 | 160 |
| 14 | 867 | 160 |
| 35 | 51,320 | 46,080 |
| 36 | 52,519 | 46,080 |
| 37 | 261,199 | 230,400 |
| 38 | 261,359 | 230,400 |

At $a=12$, the offsets at $b=668$ and $828$ are $-6$ and $-7$, so the period fails one column before its stated onset. At $b=669$ and $829$ they both equal $-6$. The certificate proves the shift for **every** $b\ge669$. If each losing triple is written in sorted order $a\le b\le c$, the negative offsets are omitted and the first visible repetition can begin earlier. Both conventions are available for every row. [All 39 rows](data/rows.json) · [Using the lookup table](data/README.md)

![Least periods for fixed heaps of 10 through 38. The period rises from 160 to 230,400.](figures/periods.svg)

## Find a winning move

Python 3 and its standard library suffice for the lookup. Supply three heaps in any order. A result of P means the player to move loses under optimal play. N means a winning move is available.

```sh
python3 play.py 38 1000000000000 1000000000019
# P: the player to move loses under optimal play.

python3 play.py 38 1000000000000 1000000000020
# N: reduce 1000000000020 to 1000000000019. Leave (38, 1000000000000, 1000000000019) with the pass available.

python3 play.py 1 2 3
# N: pass. Leave (1, 2, 3) with the pass spent.

python3 verify.py --partner 12 669
# 663
```

## Proof and reproduction

The primary calculation compares the complete sets of previously used partner sizes at two cutoffs, **261,359 and 491,759**. In each of the 39 rows, the sets match after a shift of 230,400 and the inclusion of every integer below that shift. This preserves the smallest available partner at the next step, so the equality propagates by induction. Exact tests on the resulting cycles and prefixes give the **least** periods and the **earliest** onsets. A second algorithm constructs unordered pairs directly and checks them against legal moves on all 15,625 triples with heaps from 0 to 24. Lean formalizes the induction step that extends a finite certificate indefinitely. [Mathematical proof](PROOF.md) · [Independent implementation](crosscheck/README.md) · [Lean proof and its scope](lean/README.md)

```sh
python3 -B -O verify.py
python3 -B crosscheck/check.py    # also requires a C++17 compiler
```

The separate discovery program starts with empty heaps and finds a repeating state for a specified fixed heap. It needs no precomputed periods. The proof gives a finite termination bound for every fixed heap, although larger heaps can take much longer. For heap 12, run `python3 discover.py 12` to recover onset 669 and period 160. [Discovery algorithm](discover.py)

## Prior work and scope

Low and Chan tabulated small fixed heaps in 2015. Kolla's 2021 work on the equivalent two-heap Grundy table treats eventual additive periodicity. A later computational essay reported period 160 for heaps 10 and 11, and found no period for 12–14 in its search range. This note determines the least periods, starting indices and complete partner tables through heap 38. We found no earlier explicit resolution of those three missing rows in the sources surveyed. A uniform formula for unrestricted three-heap Nim with a pass remains open. [Earlier numerical search, Fig. 7](https://www.combinatorial-game-theory.com/essays/three-heaps-and-a-pass/) · [2026 statement of the open question](https://arxiv.org/abs/2605.14321) · [Source notes](SOURCES.md)

This is an unrefereed research note prepared with OpenAI Codex. Code is licensed under MIT and the original text, figures and data under CC BY 4.0. [Citation](CITATION.cff) · [Software license](LICENSE) · [Documentation license](LICENSE-docs)
