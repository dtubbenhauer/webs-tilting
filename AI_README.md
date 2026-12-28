# Webs and tilting modules

Daniel Tubbenhauer · Version 1.0 · 28 December 2026

[PDF](Webs_tilting.pdf) · [LaTeX](paper/main.tex) · [Full Markdown](ai/paper.md) · [Individual lectures](ai/lectures/README.md) · [Programs](code/README.md)

## Finding a statement

Use the [result index](ai/theorem-index.md) to look up a number, for example Theorem 4H.3. The [JSON file](ai/theorem-index.json) contains the original TeX statement, its page, section, line range and label if present. It also gives the lines of a proof when one follows directly. An item without a title is listed under its section heading.

The Markdown edition is for searching and reading. Some displays, tables, macros and TikZ diagrams are given as TeX. Check the [PDF](Webs_tilting.pdf) for the pictures, and the [source](paper/main.tex) for coefficients, signs and the order of tensor factors. The [diagram guide](ai/diagrams.md) illustrates the main conventions.

## Which result do I need?

| Question | Starting point | Next step |
| --- | --- | --- |
| When does a web category give the tilting category? | [1D.5](paper/main.tex#L663-L670), additive Karoubi envelope | [5A.2](paper/main.tex#L1968-L1975), generation, and [6C.1](paper/main.tex#L2528-L2536), integral comparison |
| How many copies of a summand occur? | [4H.3](paper/main.tex#L1852-L1854), rank of a composition pairing | [13B.3](paper/main.tex#L7295-L7311), the matrix in coordinates |
| Which denominators matter? | [6E.2](paper/main.tex#L2628-L2636), denominator ideal | [9I–9J](ai/lectures/09.md), mixed projectors |
| Which crossings can be changed? | [10A](paper/main.tex#L5125), the Schur relation | [11F.3](paper/main.tex#L6305-L6313), independent choices in double ladders |
| Does a full exterior power work? | [Lecture 5](ai/lectures/05.md), minimal generators in type A | [15C.5](paper/main.tex#L9187-L9193), the symplectic flag theorem |
| Where do the special hypotheses enter? | [The comparison table](ai/lectures/back.md), PDF p. 203 | [Lectures 14–17](ai/lectures/14.md), in particular the two symplectic letters, the orthogonal forms and the two integral letters for type G₂ |

## Before using a formula

- The integral parameter is $v$. Its image in the field $k$ is $q$. At $q=1$ the notes use the split algebraic group. Over a finite field, restricting to its finite group of rational points changes the problem.
- $p$ is the additive order of 1 and $\ell$ is the first positive index whose quantum integer vanishes. Either can be infinite. For simple roots of different lengths check the corresponding local indices.
- For the digit rule in Lecture 9, the shifted label of $T(n)$ is $n+1$. The functions `support` and `carry` in [check_rank_one.py](code/verification/check_rank_one.py) use shifted labels. `tensor` takes ordinary highest weights.
- Check whether the question concerns a Weyl section, a simple composition factor or a direct summand. Their multiplicities answer different questions.

## Sources and scope

Use the sources on pp. 204–205 and the bibliography on pp. 206–208 for attribution. The author's disclaimer is on p. 2 and the AI declaration is on p. 4. The [21 computations](code/README.md) check specified examples and identities. No complete Lean formalization is supplied.
