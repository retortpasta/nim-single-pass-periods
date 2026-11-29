# Losing partners and certificates for a periodic row

A move removes any positive number of counters from one heap. With the shared token available, a player may instead pass once, after which play is ordinary Nim. A player facing three empty heaps loses, even with the token available. Write $G(a,b)$ for the size of the third heap in a losing position $(a,b,c)$ with the token available. Heap sizes can be zero.

## Existence and uniqueness of the partner

For a finite set $S$ of nonnegative integers let $\operatorname{mex}(S)$ be its smallest excluded integer. Set $G(0,0)=0$. At every other pair, let

$$
G(a,b)=\operatorname{mex}\bigl(
 \{G(i,b):0\le i<a\}\ \cup\ \{G(a,j):0\le j<b\}\ \cup\ \{a\mathbin{\mathrm{xor}}b\}\bigr).
$$

This recurrence defines the table in increasing $a+b$. To prove its meaning, suppose the partner characterization is known for all smaller $a+b$. At any third-heap size in the displayed set, the current player can win by reducing one of the first two heaps to a losing position, or by passing into an ordinary Nim position of nim-sum zero. Thus every size below the mex gives a win. At the mex itself, every reduction in the third heap gives the opponent one of these wins. Reductions in either of the first two heaps and passing also give the opponent winning positions, by the definition of the excluded values. So the mex gives a loss. From every larger third heap, a player can reduce it to the mex. At $(a,b)=(0,0)$, the empty position loses and reducing a positive third heap to zero wins. This completes the induction.

Permuting heaps preserves the losing positions. In particular, if $G(a,b)=c$ then $G(a,c)=b$. Each row, viewed as a function of $b$, is therefore an involution and a permutation of the nonnegative integers. If heaps are required to appear in increasing order, a pair $a\le b$ contributes a sorted triple precisely when its partner $c$ satisfies $c\ge b$.

## Why a finite repeated state implies an infinite tail

Write $U_a(b)=\{G(a,j):0\le j<b\}$. Fix a maximum first heap $A$, a positive boundary $B$, and a positive shift $q$ divisible by a power of two strictly greater than $A$. Suppose that, for every $a\le A$, exact calculation yields the equality of finite sets

$$
U_a(B+q)=\{0,\ldots,q-1\}\ \cup\ \{q+t:t\in U_a(B)\}. \tag{1}
$$

Then $G(a,b+q)=G(a,b)+q$ for all $a\le A$ and $b\ge B$. Indeed, for every finite set $E$,

$$\operatorname{mex}\bigl(\{0,\ldots,q-1\}\cup(q+E)\bigr)=q+\operatorname{mex}(E).$$

Assume the histories satisfy (1) at $b$ and $b+q$. Compute the rows in increasing $a$. Every lower-row partner in the same column has shifted by $q$, by the inner induction. Since $a$ uses only bits below the aligned power of two, $a\ \mathrm{xor}\ (b+q)=(a\ \mathrm{xor}\ b)+q$. The entire mex exclusion set has the form in the identity above. Thus the current partner shifts by $q$. Inserting it into its row history preserves (1) for $b+1$. Induction gives the claim. The restriction $B>0$ keeps the special terminal seed to the left of this argument.

The row offsets $D_a(b)=G(a,b)-b$ are now periodic from $B$. A shift acts on the length-$q$ cyclic block of offsets by rotation. The least positive rotation preserving that block gives the least period of the infinite tail. This test also finds the least *eventual* period, because any eventually valid period must preserve every residue in the block. Scanning the prefix for the last mismatch between $D_a(b)$ and $D_a(b+p)$, for this least period $p$, gives the earliest onset: one plus the last mismatch, or zero if there is none. For a sorted triple, replace a negative offset by an absent entry, test the resulting cyclic word independently, and restrict the onset scan to $b\ge a$. The first valid column may differ between the two conventions. The least *eventual* periods agree. Every period of the complete offsets is a period after hiding negative entries. Conversely let $s$ be a period of the sorted row. For large $b$ with $c=G(a,b)<b$, the displacement bound below ensures $c$ is also in its periodic range. At $c$, the positive offset $b-c$ is visible. Periodicity gives $G(a,c+s)=b+s$, and the involution gives $G(a,b+s)=c+s$. The visible nonnegative entries already satisfy the same shift. Thus the whole row has eventual period $s$. More precisely, if $T$ and $S$ are the first valid columns of the complete and sorted rows respectively for their common least period, then $S\le\max(a,T)$ and $T\le S+a+1$. The second bound follows by taking $b\ge S+a+1$, which puts every possible partner at or past $S$.

## A finite search is guaranteed for each fixed maximum heap

The mex defining $G(a,b)$ excludes at most $a+b+1$ values. Hence $G(a,b)\le a+b+1$, also at the origin. Apply this inequality to $(a,G(a,b))$ and use the involution to obtain

$$|G(a,b)-b|\le a+1.$$

Put $d=a+1$ and let $b\ge d$. Every integer $v<b-d$ has preimage $G(a,v)\le v+d<b$, so it belongs to $U_a(b)$. No value at least $b+d$ belongs to $U_a(b)$: every output at an earlier $j$ is at most $j+d<b+d$. The row history consists of a full initial segment $[0,b-d)$ and exactly $d$ chosen integers in the following $2d$ positions $[b-d,b+d)$. Here and below intervals contain integers. A subset of size $d$ suffices to record this boundary relative to $b$.

Take $L$ to be the smallest power of two greater than $A$. At columns $b\ge A+1$ record $b\bmod L$ and one such subset for each $a\le A$. If two columns have the same record, their separation $q$ is a multiple of $L$ and their full histories satisfy (1). There are at most

$$K(A)=L\prod_{a=0}^A {2a+2\choose a+1}$$

different records. Thus among columns $A+1,\ldots,A+1+K(A)$ some record repeats. Testing until the first repeat is a terminating algorithm for every finite $A$. This bound is only for termination; the exact periods and onsets in this repository come from the smaller verified certificate. A program may keep a common radius $A+1$ for all masks. The displacement bound guarantees that doing so still captures the entire uncertain part of each history.

The standalone solver searches for such a repeat for any nonnegative fixed heap, without reading a stored table or assuming a period. It stores a constant number of joint states using Brent's cycle-finding algorithm. It then checks which prime factors can be removed from the joint period while preserving the final row's cycle and scans the finite prefix for that row's earliest onset. Each state uses $O((A+1)^2)$ bits for its histories; the runtime depends on the actual state cycle and can become very large. For a certified example, these commands return onset 9, period 4 for heap 2, and onset 669, period 160 and third heap 999999999994 for heap 12. [General discovery program](discover.py)

```sh
python3 -B discover.py 2
python3 -B discover.py 12 --partner 1000000000000
```

The existence of additive periods is consistent with the established general theorem of Dress, Flammenkamp and Pink on nim sequences. Askgaard's formulation includes a finite initial seed. In its notation the excluded sets for row $a$ are the lower-row partners and $a\ \mathrm{xor}\ b$, which become additively periodic under a common shift by induction on $a$. Kolla also considered additive periodicity of the two-heap pass Grundy table, which obeys this same recurrence. The argument here uses the specific involution to give a self-contained finite bound and a way to audit the actual periods. [Askgaard, Theorem 3](https://math.colgate.edu/~integers/vg3/vg3.pdf) · [Kolla's notebook](https://www.wolframcloud.com/obj/6982ba04-dc90-4ccd-a4a2-04b628cc2083)

## Parity of every fixed-heap tail

The same involution gives a constraint independent of the numerical certificate. Row zero is $0,2,1,4,3,6,5,\ldots$, by the mex rule. Row one begins $2,1,0$ and has $G(1,b)=b$ for $b\ge3$. Indeed the earlier outputs fill $[0,b)$ and neither remaining exclusion $G(0,b)$ nor $1\ \mathrm{xor}\ b$ equals $b$. Permuting the losing triple $(1,b,b)$ proves $G(b,b)=1$ for $b\ge3$. Consequently $G(a,b)\ne b$ whenever $a\ne1$ and $b\ge3$.

For any eventual period $p$ of the complete row offsets, the map $b\mapsto G(a,b)$ induces an involution on residue classes modulo $p$. Take $b$ sufficiently large that both it and its partner lie in the periodic regime. A fixed residue would give $G(a,b)=b+kp$ for some integer $k$. Both $b$ and $b+kp$ have the same offset $kp$, so applying $G(a,\cdot)$ twice would yield $b+2kp$. The involution forces $k=0$. Hence for $a\ne1$ the induced involution has no fixed residue, and **every eventual period is even**. It pairs each offset with its negative, so exactly half the residues have a positive offset, giving a sorted triple, and half have a negative offset. Row one is the exception and has constant offset zero from $b=3$.
