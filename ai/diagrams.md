# Reading the pictures

[PDF](../Webs_tilting.pdf) · [Editable drawings](../paper/main.tex) · [All lectures](lectures/README.md)

Read upwards. Tensor from left to right. If $g$ is stacked on $f$, the composite is $gf$. Page 203 compares the presentations and page 209 collects the conventions.

## On the cover

<img src="../figures/cover.png" width="270" alt="Seven hexagons, one in the middle and six around it, with twelve external edges. All three arrows at a vertex point the same way relative to the vertex."/>

This is an oriented $\mathrm{SL}_3$ web. Every edge carries the same representation, including the ones drawn in green and purple. At each trivalent vertex the three arrows point either all in or all out. See [Lecture 11I](../paper/main.tex#L6532-L6534).

## A cap followed by a cup · p. 2

<img src="../figures/two-strings.png" width="430" alt="Stacking two cap–cup diagrams creates a closed loop. Removing the loop multiplies the diagram by minus two."/>

In [the first example](lectures/front.md) the cap is $b=-\det$ and the cup is $c$. Thus $e_1=cb$ and $bc=-2$. For the quantum version the circle is $-(v+v^{-1})$. See [Lecture 7](lectures/07.md) for the matrices $B$ and $C$.

## Two copies of the same summand · p. 94

<img src="../figures/four-strings.png" width="455" alt="The cup joins positions two and three in I₂, and three and four in I₃. The purple box covers the first three strands."/>

Here $q=2$ in the field with seven elements. The lower box is $g=1-e_1$, the purple one is $f=g\otimes 1$, and the fourth strand passes to the right of $f$. Reflect the two pictures in a horizontal line to get $P_i=I_i^*$. Composing the down maps with the up maps gives a two by two matrix. Its inverse enters the [four-string projector](../paper/main.tex#L4791-L4853).

[Mixed recursion](../paper/main.tex#L4704-L4728) · [Python](../code/verification/check_rank_one.py) · [Outputs](../code/verification/expected/check_rank_one.txt)

## Exterior webs · pp. 98–100

<img src="../figures/forks.png" width="660" alt="A merge has inputs a and b and output a+b. A split has those boundaries reversed."/>

The two vertices are a merge $m_{a,b}$ and a split $s_{a,b}$. Read the [Schur relation](../paper/main.tex#L5150-L5175) before changing crossings. In $R^-$ the left strand passes under the right strand. The signed switch is $C^-_{a,b}=(-1)^{ab}R^-_{a,b}$. For the two thin strands in rank two, $s_{1,1}m_{1,1}=-e_1$.

[Schur calculation](../code/audit/schur.py) · [Signed switches](../code/audit/signed_switches.py) · [Light ladders](../paper/main.tex#L5995)

## One hexagon in type G₂ · p. 199

<img src="../figures/hexagon.png" width="460" alt="A green hexagon with six external legs labelled a through f, and its cut-open evaluation with the closing strand on the right."/>

The green letter here is the eight-dimensional module $H$. Start with the cup on the right and multiply into its first factor, starting with $f$. Close with $B$. The [order of contraction](../paper/main.tex#L11102-L11124) matters.

The [six-ended basis](../paper/main.tex#L11125-L11134) has 156 diagrams with external dots and 35 more without them. Of the last 35, 34 are forests. The remaining diagram is the hexagon.

[Six-ended calculation](../code/verification/check_G2.py) · [Outputs](../code/verification/expected/check_G2.txt) · [Additional check](../code/audit/exceptional.py)
