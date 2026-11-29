# Lean proof of mex period propagation

The main theorem uses zero as a local index for a column boundary $B$. For every local index $n$, the next value is the smallest natural number outside the union of its row history and its external exclusions. Moving one step appends this value to the row history. In the game, lower rows and the ordinary Nim partner supply the external exclusions.

For a proposed period $p$ the theorem assumes the following two facts.

1. At the boundary, the later history contains every number below $p$. For every $z$, it contains $z+p$ exactly when the earlier history contains $z$.
2. At all subsequent indices $n$, the later external exclusions contain $z+p$ exactly when the earlier external exclusions contain $z$.

The first fact saturates all candidates below $p$. The two facts together imply that the smallest available value increases by exactly $p$. Inserting the two translated values preserves the row-history relation. The theorem `PassMex.certified_period` proves by induction that the value at every subsequent pair of columns differs by $p$.

The package formalizes this induction for arbitrary histories and exclusions. The game-specific mex rule, finite seeds, periodicity of the external exclusions and minimal periods and onsets are justified in the mathematical proof and executable checks elsewhere in the repository. The only Lean dependency is its bundled standard library.

```sh
lake build
lake env lean Audit.lean
```
