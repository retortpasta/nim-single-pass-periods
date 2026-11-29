# An independent proof by matching heap sizes

Run `python3 -B -O crosscheck/check.py` from the repository root. It needs Python 3 and a C++17 compiler. The program reads only the five integers in each published row: fixed heap, full onset and period, sorted onset and period. It derives the losing partners itself, then checks every compressed table entry independently and verifies its index. It also evaluates both versions of the game by ordinary minimax on all 15,625 ordered triples with heap sizes at most 24.

## Build a row as unordered pairs

Fix the first heap $a$ and assume the losing positions for every smaller first heap are known. Call an unordered pair $\{b,c\}$ allowed if neither of the following moves wins immediately by handing the opponent a losing position.

* A reduction $a\to r<a$ leads to a losing triple with the pass available.
* A legal pass leads to an ordinary Nim losing triple, which is equivalent to $c=a\mathbin{\mathrm{xor}} b$. The terminal position has no pass.

These restrictions are symmetric in $b,c$. For fixed $b$ they forbid only finitely many partners. Visit each nonnegative $b$ in increasing order, leaving it alone if it already belongs to a pair. Otherwise pair it with the least unclaimed $c\ge b$ for which this pair is allowed. A self-pair is permitted. At each finite step only finitely many values have been claimed and finitely many are forbidden, so a choice exists.

The selected pairs give exactly the losing triples in row $a$. A selected pair is allowed, and reducing either of its two heaps destroys a matching pair because each integer has a unique partner. Conversely, consider an allowed, unselected pair with $b\le c$. If $b$ was previously paired, its partner $u<b$ can be reached by reducing $c$. Otherwise let $d$ be the partner selected when $b$ was visited. If $d<c$, reduce $c$ to $d$. If $d>c$, then $c$ was already claimed at that time since $c$ is allowed and smaller than $d$. Its partner was some $u<b$, so reduce $b$ to $u$. Forbidden pairs have the winning move in their definition. These arguments verify the usual losing/winning induction, including the terminal self-pair in row zero. They never invoke a mex recurrence for the third heap.

## Prove translation using pairs that cross a cut

Just before processing heap size $B$, the only earlier decisions relevant to the remaining computation are the pending pairs $u<B\le v$. They reserve $v$ and prescribe its future partner $u$. Record the two coordinates of each such pair relative to $B$. All other unprocessed values are available.

Use a step $T$ divisible by the proposed current period, every proved lower-row period, and a power of two strictly greater than $a$. Choose a cut $B$ after all lower-row onsets and beyond the terminal position. Increasing both $b,c$ by $T$ then preserves the pass restriction, since $(b+T)\mathbin{\mathrm{xor}}a=(b\mathbin{\mathrm{xor}}a)+T$. It preserves every lower-row restriction by their certified translation laws. If the normalized pending pairs at $B$ and $B+T$ are identical, the greedy algorithm makes matching translated decisions forever. In particular whether each next point is claimed, and the relative position of its chosen partner, remain the same at the two cuts. This finite equality is tested directly for every row. The cuts need not agree with those of the primary certificate.

The resulting difference sequence $g_a(b)-b$ has a certified $T$-periodic tail. Its least eventual period is the length of the shortest block that tiles one full $T$-block. The implementation computes this using the prefix function for a word (the Knuth–Morris–Pratt algorithm). For that period it compares entries backward from $B$ to the first mismatch, obtaining the earliest onset. For sorted triples use $b\ge a$ and replace every negative displacement with one absent symbol. Positive partners and the diagonal $c=b$ remain distinguishable.
