# Rook tours as polynomials in two board dimensions

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A187189](https://oeis.org/A187189) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　ルークで同じマスに二度着地しない経路を数える。既出の8多項式を証明し、長方形盤と任意の訪問数に拡張して上位2係数を決定。

R. H. Hardin's [OEIS A187189](https://oeis.org/A187189) lists empirical counts of tours with one through eight visited squares on a square board. A tour here is an ordered list of distinct squares. Consecutive squares share a row or column. The starting square counts as the first turn. Only landing squares are marked.

**Theorem.** Let $R_n(h,w)$ count such lists of length $n$ on a board of height $h$ and width $w$. For every $n\ge1$ it is a polynomial of total degree $n+1$ with nonnegative integer coefficients in the product falling-factorial basis. Its square specialization starts with

$$
R_n(k,k)=2^{n-1}k^{n+1}-\big((n-2)2^n+2\big)k^n+
\text{terms of degree at most }n-1.
$$

We prove all eight listed polynomials and give the next one.

## Keeping only equality patterns

Replace the row names in a tour by $0,1,\ldots$ in order of first appearance. Independently do the same for columns. Starting from $(0,0)$, every next pair changes exactly one coordinate. If $r$ row labels are in use, the new row may be any label from $0$ through $r$, with $r$ creating a new label. The same rule applies to columns. Skip any pair already visited. This procedure generates each possible pattern once, by its unique successive prefixes.

Let $C_n(r,s)$ count the resulting patterns with $r$ row labels and $s$ column labels. Each pattern admits exactly $(h)_r(w)_s$ choices of distinct actual row and column names, where $(a)_b=a(a-1)\cdots(a-b+1)$. Thus

$$
R_n(h,w)=\sum_{r,s} C_n(r,s)(h)_r(w)_s .
$$

This works even when a board is too small because the corresponding products vanish. Each step introduces at most one new label, so $r+s\le n+1$. Introducing a new label at every step contributes the degree-$n+1$ part $hw(h+w)^{n-1}$.

## The second leading coefficient

Fix one of the $2^{n-1}$ words recording the coordinate chosen at each move. Introduce a row and column variable for the first square and one fresh variable for the chosen coordinate at every step. Initially allow all $k^{n+1}$ assignments. Bad assignments are those in which some two positions coincide, including successive positions.

If both kinds of move occur between two positions, coincidence imposes two independent equalities and affects only degrees at most $n-1$. If the intervening moves are all of one kind, coincidence imposes one equality between two distinct variables. These single equalities are pairwise different. In the subsequence of variables for a particular axis, the pair is indexed by the number of changes of that axis up to each endpoint. The first and last changes in the intervening run therefore recover the two positions uniquely. Two distinct single equalities have joint codimension two. These statements can be used directly in inclusion-exclusion, since any conjunction of equalities has exactly $k^c$ assignments for $c$ equivalence classes.

For a separation of $d$ moves there are $n-d$ choices of endpoints and $2^{n-d}$ words with the intervening moves all of one kind. The coefficient subtracted from degree $n$ is therefore

$$
\sum_{d=1}^{n-1}(n-d)2^{n-d}=(n-2)2^n+2.
$$

Every accepted assignment determines its move word uniquely, since consecutive squares are different. This proves the coefficient formula.

## Polynomial certificate

Each row below lists coefficients of $R_n(k,k)/k^2$ in increasing degree. The middle column counts equality patterns before assigning board coordinates. The seventh row uses $k$ for the board size throughout, resolving the variable switch in the source formula.

| $n$ | Patterns | Coefficients |
|---:|---:|---|
| 1 | 1 | 1 |
| 2 | 2 | −2, 2 |
| 3 | 4 | 6, −10, 4 |
| 4 | 10 | −22, 48, −34, 8 |
| 5 | 30 | 92, −238, 228, −98, 16 |
| 6 | 104 | −428, 1234, −1426, 846, −258, 32 |
| 7 | 402 | 2224, −6788, 8770, −6346, 2718, −642, 64 |
| 8 | 1716 | −13252, 40894, −55218, 44586, −23556, 7956, −1538, 128 |
| 9 | 7994 | 93456, −283180, 376702, −311122, 183094, −77460, 21840, −3586, 256 |

Run `python3 -I -B verify.py` on Python 3.10 or later. It enumerates the patterns and expands the products symbolically by integer convolution. For a separate check it enumerates walks directly on boards with sides one through four.

## Sources and scope

The [table dated 6 March 2011](https://oeis.org/A187189) and rows such as [A187195](https://oeis.org/A187195) are the sources of the empirical square-board targets. Searches on 10 December 2026 for those identifiers, short rook tours and simple paths on rook graphs, including GitHub issues and Left to Solve pull requests, did not locate a proof of this set of formulas together with the general second coefficient. This is a limited check. No priority claim is made.
