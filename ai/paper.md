# Webs and tilting modules

*Tilting modules over arbitrary fields and their diagrammatics*

Daniel Tubbenhauer · The University of Sydney · Version 1.0 · 28 December 2026

[PDF](../Webs_tilting.pdf) · [LaTeX](../paper/main.tex) · [Theorem index](theorem-index.md) · [Diagram guide](diagrams.md) · [Read by lecture](lectures/README.md)

The diagrams, tables and some formulas are given in their original TeX. See the PDF for the typeset version and the source for the macro definitions.

## Quick disclaimer

As far as I can tell, nothing in these lecture notes is new. At any rate, I make no claim to priority. Quite a bit of the material is scattered throughout the literature, and I thought it would be fun and worthwhile to have it all in one place; that's about it. See Sources on p. 204 for a decidedly biased list of the references I used. I have probably missed quite a few, so if you think there is a reference I should include, please drop me an email.

**Assumed background.** We assume a working knowledge of linear algebra and the basics of representation theory and homological algebra. Familiarity with the representation theory of semisimple Lie algebras over $\mathbb{C}$, in particular with roots, weights and highest weight modules, will be helpful. No prior knowledge of quantum groups, tilting modules or web categories is assumed.

## An idempotent with a denominator

Take $V$ to be the natural two-dimensional module for $\mathrm{SL}_2$ over some field $k$. Let us try to split off the trivial submodule of $V\otimes V$. The pictures are read from bottom to top.

~~~latex
\[
 \picqt[1.22]{\draw[usual](-.6,0)--(-.6,.33)arc(180:0:.6)--(.6,0);
 \node[below]at(-.6,0){$V$};\node[below]at(.6,0){$V$};}
 \quad \longleftrightarrow\quad
 b(w\otimes z)=-\det(w,z)
 \qquad
 \picqt[1.22]{\draw[usual](-.6,1.1)--(-.6,.8)arc(180:360:.6)--(.6,1.1);
 \node[above]at(-.6,1.1){$V$};\node[above]at(.6,1.1){$V$};}
 \quad \longleftrightarrow\quad
 c(1)=x\otimes y-y\otimes x .
\]
~~~

Take the determinant in the ordered basis $x,y$. The cap $b$ and cup $c$ give $bc=-2$ on $k$. Put $e_1=cb$. Then

~~~latex
\[
 \picqt[.95]{\draw[usual](-.54,0)--(-.54,.19)arc(180:0:.54)--(.54,0)
 (-.54,3.04)--(-.54,2.85)arc(180:360:.54)--(.54,3.04)(0,1.52)circle(.54);}
 \quad=\quad -2\
 \picqt[.95]{\draw[usual](-.54,0)--(-.54,.25)arc(180:0:.54)--(.54,0)
 (-.54,1.98)--(-.54,1.73)arc(180:360:.54)--(.54,1.98);}
 \qquad\text{or, if you prefer,}\qquad e_1^2=-2e_1 .
\]
~~~

In characteristic zero $-e_1/2$ is the projector onto the trivial summand.
In characteristic two $e_1$ is still nonzero and its image is still the
trivial submodule, but now $e_1^2=0$. In particular, the endomorphism
algebra is isomorphic to $k[t]/(t^2)$ via $t\mapsto e_1$ and has no nontrivial idempotents.
Thus $V\otimes V$ is indecomposable.

**The point of these lectures.** We can often find a diagrammatic
basis of the space of intertwiners which works in arbitrary characteristic.
Finding the idempotents which give the indecomposable summands is a
rather different matter. We shall use the former to compute the latter.

Notice that neither the character of $V\otimes V$ nor the dimension of
its endomorphism algebra has changed. Even the diagrams forming a basis
of the endomorphism algebra are the same. What has changed is their
multiplication table.

## Acknowledgments

Many thanks to the following people for helping me, in one way or another, understand the mathematics in these notes. Some of you ought to appear on this list several times, but for once I have ignored multiplicities.

~~~latex
\begin{tabular*}{\linewidth}{@{}p{.345\linewidth}@{\extracolsep{\fill}}p{.337\linewidth}p{.26\linewidth}@{}}
Moaaz Alqady & Nigel Higson & Weiwei Pan\\
Henning Haahr Andersen & Eivind Otto Hjelle & Leonardo Patimo\\
Jonas Antor & William Hobkirk & Bregje Pauwels\\
Andrea Appel & Keeley Hoek & Krzysztof Putyra\\
Joseph Baine & Matt Hogancamp & Tao Qin\\
Scott Baldridge & Lars Thorge Jensen & Hoel Queffelec\\
Anna Beliakova & Yura Kabkov & S\'{e}bastien Racani\`{e}re\\
Gwyn Bellamy & Aaron Kaestner & Arun Ram\\
Christian Blanchet & Joel Kamnitzer & Jake Rasmussen\\
Hans Boden & Louis Kauffman & Ryan Reynolds\\
Elijah Bodish & Tuomas Kelom\"{a}ki & Simon Riche\\
C\'{e}dric Bonnaf\'{e} & Mikhail Khovanov & Louis-Hadrien Robert\\
James Borger & Sasha Kleshchev & Liam Rogel\\
Chris Bowman & Hankyung Ko & David E. V. Rose\\
Jonathan Brundan & Steffen K\"{o}nig & Salim Rostam\\
Super Cao & Rostyslav Kozhan & Marie Roth\\
Nils Carqueville & Johannes K\"{u}bel & Rapha\"{e}l Rouquier\\
Sabin Cautis & Jonathan Kujawa & Steen Ryom-Hansen\\
Joe Chuang & Greg Kuperberg & Davide Saccardo\\
Daniel W. Collison & Henry Kvinge & Peter Samuelson\\
Jonathan Comes & Abel Lacabanne & Antonio Sartori\\
Ben Cooper & Alexis Langlois-R\'{e}millard & Radmila Sazdanovic\\
Kevin Coulembier & Martina Lanini & Thomas Schick\\
David Craven & Michael Larsen & Saul Schleimer\\
Rea Dalipi & Genta Latifi & Joel Schmitz\\
Zsuzsanna Dancso & Aaron Lauda & Travis Scrimshaw\\
Peter DeBello & Bernard Leclerc & Alexander Sherman\\
Anne Dranowski & Seong-Jin Lee & Kenichi Shimizu\\
Andrew Dudzik & Gus Lehrer & Maithreya Sitaraman\\
Nathan Dunfield & Lukas Lewark & Noah Snyder\\
James East & Shana Yunsheng Li & Robert Spencer\\
Michael Ehrig & Nicol\'{a}s Libedinsky & Liron Speyer\\
Ben Elias & Anthony Licata & Willow Stewart\\
Pavel Etingof & Huang Lin & Marko Sto\v{s}i\'{c}\\
Anton Evseev & Chuck Livingston & Mateusz Stroi\'{n}ski\\
Johannes Flake & Marco Mackaay & Catharina Stroppel\\
Matthias Fresacher & Vassily Manturov & Joshua Sussan\\
Stavros Garoufalidis & Paul Martin & Louise Sutton\\
Meinolf Geck & Alvaro Martinez Ruiz & Don Taylor\\
Harry Geranios & Gregor Masbaum & Anne-Laure Thiel\\
Joel Gibson & Andrew Mathas & Ulrich Thiel\\
Tom Goertzen & Volodymyr Mazorchuk & Pedro Vaz\\
Nicolle Gonz\'{a}lez & Eoghan McDowell & Roland van der Veen\\
Georg Gottwald & Jean-Baptiste Meilhan & Petar Veli\v{c}kovi\'{c}\\
Alexandra Grant & Joanna Meinel & Emmanuel Wagner\\
Jonathan Grant & Vanessa Miemietz & Nathalie Wahl\\
Joseph Grant & Melody Molander & Ben Webster\\
Jonathan Gruber & Alexander Moret\'{o} & Paul Wedrich\\
Sergei Gukov & Kim Morrison & Arik Wilbert\\
Zhen Guo & Dinushi Munasinghe & Geordie Williamson\\
Nick Gurski & Robert Muth & Oded Yacobi\\
Iva Halacheva & Vinoth Nandakumar & Victor L. Zhang\\
Nate Harman & Victor Ostrik & Xiaoting Zhang\\
Amit Hazi & Jensen O'Sullivan & Jieru Zhu\\
David He & & \\
\end{tabular*}
~~~

And, of course, the anonymous referees, and the many people I shamefully forgot (sorry for that). Listing them alphabetically is a bit tricky.

## Eprint and errata

These notes cover 17 lectures. The eprint is intended to evolve over
time as I add and revise material.
There are also probably plenty of mistakes. I keep track of errors in these
notes and my other papers on my GitHub
[https://github.com/dtubbenhauer/errata](https://github.com/dtubbenhauer/errata); see
also [https://github.com/dtubbenhauer/webs-tilting](https://github.com/dtubbenhauer/webs-tilting).
If you spot a mistake, please let me know.
(The Lean formalization is still in progress, and finishing
it is too expensive for now.)

## AI declaration

I had unfinished notes on this material dating back to around 2018, with occasional additions over the years, but I never found the time or energy to turn them into a full manuscript. As usual, the last 10% takes 90% of the work. It turns out ChatGPT-Astra 6.3 has both, time and energy.

I gave it my notes, worked through the draft it produced and revised it myself. The prose is a mixture of my own writing and AI polishing. Let me stress that this is how I write. I know it sounds like AI,
but I really do like excessive use of subheadings, bullet points,
boldface, colored boxes, rhetorical questions and considerable
amounts of waffle. I have liked them for considerably longer than ChatGPT has been around.

Much the same goes for the mathematics. I had essentially everything written out, including a fair number of silly mistakes, which the AI was happy to fix for me. I am sure we have both missed a few, with the majority missed and produced by me.

Much the same goes for the layout. I gave Astra access to my old tex files, and it turns out that Astra is really rather good at making things look fancy.

I think this is a good use of AI. It helped turn some dead math into something someone might actually use.

## The lectures

### I. Quantum groups and tilting modules

- Lecture 1. Tensor words and their summands — p. 7
- Lecture 2. The integral quantum group — p. 12
- Lecture 3. Weyl modules, their duals and the simples — p. 21
- Lecture 4. Filtrations and indecomposable tilting modules — p. 29
- Lecture 5. Which fundamental representations? — p. 39
- Lecture 6. Tilting modules and change of rings — p. 51

### II. The first equivalence

- Lecture 7. Temperley–Lieb diagrams and the evaluation functor — p. 60
- Lecture 8. The equivalence for $\mathrm{SL}_2$ — p. 69
- Lecture 9. Jones–Wenzl projectors in the mixed case — p. 79

### III. Exterior webs

- Lecture 10. The web category and its evaluation functor — p. 98
- Lecture 11. Light ladders and the equivalence for $\mathrm{SL}_N$ — p. 111
- Lecture 12. The determinant and $\mathrm{GL}_N$ — p. 125
- Lecture 13. Cellular bases, clasps and multiplicities — p. 133

### IV. Beyond type A

- Lecture 14. Four, five or six? *The symplectic group of rank two* — p. 148
- Lecture 15. A symplectic exterior algebra — p. 161
- Lecture 16. An orientation costs one vertex *(orthogonal webs)* — p. 174
- Lecture 17. Seven, eight, fourteen and twenty-two *(type $G_2$)* — p. 189

### For later use

- Which theorem applies? — [p. 203](../Webs_tilting.pdf#page=203)
- Sources — [p. 204](../Webs_tilting.pdf#page=204)
- References — [p. 206](../Webs_tilting.pdf#page=206)
- Notation and normalisations — [p. 209](../Webs_tilting.pdf#page=209)
- Detailed contents — [p. 210](../Webs_tilting.pdf#page=210)
- Subject index — [p. 214](../Webs_tilting.pdf#page=214)

**If you have a diagram in front of you.** For a Temperley–Lieb generator start on p. 60. For the type $A$ generators and the Schur relation see p. 98, for the choice of crossing p. 113. For a symplectic crossing try p. 153. For the rank of a composition pairing see p. 36. For the full list see p. 203.

## What counts as an answer?

Throughout, $k$ is a field, $q\in k^\times$ and $\mathbb{A}=\mathbb{Z}[v,v^{-1}]$. We are interested in all specialisations $v\mapsto q$, including $q=1$ over finite fields. At $q=1$ we mean the split algebraic group. Passing to its finite group of rational points over a finite field changes the problem, see p. 20.

**A word.** Choose representations $F_i$. Put them next to each other. The working definition of an indecomposable tilting module is an indecomposable summand of some such word. In Lecture 4 we prove what is needed about the usual definition by filtrations. In Lecture 5 we prove precisely when the definitions agree. In Lecture 6 we establish the comparison over rings.

**From webs to tilting modules.**
The objects of $\mathbf{Web}$ are words in the edge labels. Its morphisms are
linear combinations of diagrams built from the generating vertices,
modulo the defining relations. In $\mathbf{Fund}$ we keep the words as objects
and take all intertwiners between the corresponding tensor products.

Send each edge label to the corresponding letter and each generating
vertex to a module homomorphism with the indicated source and target.
Checking the defining relations gives a linear monoidal functor
$\Gamma\colon\mathbf{Web}\to\mathbf{Fund}$. To prove that $\Gamma$ is fully faithful,
find, for each pair of words $\mathbf a,\mathbf b$, a spanning family of web diagrams
whose images form a basis of
$\mathrm{Hom}_{\mathbf{Fund}}(\Gamma\mathbf a,\Gamma\mathbf b)$. Every module
homomorphism between the two tensor words then has a unique expansion
in the images of these diagrams.

~~~latex
\[
\begin{tikzcd}[row sep=2.5em,column sep=3.7em]
 \Web\arrow[r,"\Gamma"]\arrow[d,hook]&
 \Fund\arrow[d,hook]\\
 \Kar(\Web)\arrow[r,"\sim"']&
 \Kar(\Fund)\arrow[r,"\sim"']&
 \Tilt
\end{tikzcd}
\]
~~~

Here $\operatorname{Kar}^{\oplus}$ means adjoining finite direct sums and then splitting
idempotents. A morphism between formal sums is a matrix of morphisms.
After splitting idempotents $e$ and $f$ on the source and target
sums, respectively, we keep the matrices $a$ satisfying $a=fae$.
The isomorphisms on morphism spaces induced by $\Gamma$ therefore
extend to the bottom left equivalence. The bottom right equivalence
uses the generation theorem for the chosen letters. Every tilting module must be a direct summand
of a finite direct sum of tensor words.

**A calculation.** To compute a multiplicity one can often stop before finding a projector. For example, one of the answers for the first tensor word of the book depends on

$$
\operatorname{rank}_k
                    \begin{pmatrix}3&1\\1&3\end{pmatrix}=\begin{cases}
                        2&\text{if }2\neq 0\text{ in }k,\\
                        1&\text{otherwise}
                    \end{cases}.
$$

It is the rank of the matrix obtained by composing the two ways of adding a cup with the two ways of adding a cap. The entire calculation is on p. 37. A slightly less innocent four by four version is on p. 141.

**An experiment.** When a denominator appears, write it down before cancelling. In particular, keep track of whether it occurs in a definition of an object, in a change of basis, in a local relation, or in a projector. The four lists can be very different. The two exceptional letters of Lecture 17 grew out of precisely this exercise.

For the linear reader the lectures are in order. For the impatient one there is an index. These two people may of course be the same person.

## Lecture 1. Tensor words and their summands

*We start with a box. Most of the time it will be empty.*

The three pictures

~~~latex
\[
\bkword{}\qquad
\bkword{\node[ip,minimum width=1.9cm,minimum height=.62cm]at(.85,.85){$e$};}
\qquad
\bkword{\node[ip,minimum width=1.9cm,minimum height=.53cm]at(.85,.46){$e$};
\node[ip,minimum width=1.9cm,minimum height=.53cm]at(.85,1.24){$e$};}
\]
~~~

stand for a tensor product $W=F_1\otimes F_2\otimes F_1$, an endomorphism $e$ of $W$ and $e^2$, respectively. Suppose the last two pictures agree. We have just drawn a representation, namely $\operatorname{im} e$. Quite often we know which representation we have drawn and have no idea what to put in the box.

For example, take $F_1=k^3$, $F_2=\bigwedge^2 k^3$ for $\mathrm{SL}_3$ at $q=1$. Write $\omega_1,\omega_2$ for their respective highest weights. In characteristic zero there is a unique irreducible summand of highest weight $2\omega_1+\omega_2$, up to isomorphism, occurring once. The very same assertion holds in characteristic two if we ask for the indecomposable summand containing the highest weight line. The dimension of $W$ is $27$ in both cases. Does the dimension of the summand stay the same? We return to this box in Section 4I.

### 1A. Words

#### Convention 1A.1

$R$ is a commutative ring with $1$. All categories of diagrams are $R$-linear. The morphisms between two fixed objects form an $R$-module. Composition and tensor product of morphisms are $R$-bilinear. We suppress associators and unit isomorphisms. We write $gf$ for first $f$ and then $g$. Diagrams are read *from bottom to top*.

#### Definition 1A.2

Choose objects $F_i$, $i\in I$, in an $R$-linear monoidal category $\mathcal M$ with unit $\mathbf{1}$. We call $i$ a *letter* and also refer to $F_i$ as a letter. For a word $\mathbf a=(a_1,\ldots,a_s)$ write

$$
F_{\mathbf a}=F_{a_1}\otimes\cdots\otimes F_{a_s},\qquad F_\varnothing=\mathbf{1}.
$$

The category $\mathbf{Fund}(F)$ has words as objects and
$\mathrm{Hom}_{\mathbf{Fund}(F)}(\mathbf a,\mathbf b)=\mathrm{Hom}_{\mathcal M}(F_{\mathbf a},F_{\mathbf b})$.
Concatenation is the tensor product. If necessary, use a fixed bracketing and the canonical rebracketing maps.

Thus two words can represent the same object of $\mathcal M$. We often omit commas and parentheses. The letter $2$ and the word $11=(1,1)$ are distinct.

#### Example 1A.3

Consider the category of finite free $R$-modules. Let $F_a=\bigwedge^a R^n$. There are maps

~~~latex
\[
\begin{array}{rcl@{\qquad}l}
 F_1\otimes F_1&\longrightarrow&F_2&
 \picqt[.7]{\draw[usual](-.56,0)to[out=90,in=210](0,.6)(.56,0)to[out=90,in=-30](0,.6);\draw[ext](0,.6)--(0,1.25);\fill(0,.6)circle(2.1pt);}
 \ \ x\otimes y\longmapsto x\wedge y,\\
 F_2&\longrightarrow&F_1\otimes F_1&
 \picqt[.7]{\draw[ext](0,0)--(0,.65);\draw[usual](-.56,1.25)to[out=-90,in=150](0,.65)(.56,1.25)to[out=-90,in=30](0,.65);\fill(0,.65)circle(2.1pt);}
 \ \ x\wedge y\longmapsto x\otimes y-y\otimes x .
\end{array}
\]
~~~

Write $m$ for the merge and $s$ for the split. Both maps are natural in $R^n$, hence equivariant for $\mathrm{GL}_n$. To retain just the equivariant maps, take $\mathcal M$ to be the category of representations.

### 1B. Webs

A drawing convention is cheap. A presentation is expensive.

#### Definition 1B.1 (A web category)

Choose a set $I$ of colours. **Objects** are words in $I$, with concatenation as tensor product and the empty word $\varnothing=\mathbf{1}$ as unit. A **generator** is a box $g\colon\mathbf a\to\mathbf b$ with specified bottom and top words. From a list $G$ of these boxes form diagrams by stacking and juxtaposition, allowing identity strands. Impose only associativity, the unit axioms and the interchange law

~~~latex
\[
 \picqt{\foreach \x in {0,1.4}\draw[usual](\x,0)--(\x,2);
 \node[box]at(0,.53){$f$};\node[box]at(1.4,1.47){$g$};}
 \ =\
 \picqt{\foreach \x in {0,1.4}\draw[usual](\x,0)--(\x,2);
 \node[box]at(0,1.47){$f$};\node[box]at(1.4,.53){$g$};}
 \ =\
 \picqt{\foreach \x in {0,1.4}\draw[usual](\x,0)--(\x,2);
 \node[box]at(0,1){$f$};\node[box]at(1.4,1){$g$};}
 \quad =f\otimes g.
\]
~~~

Write $R\langle I,G\rangle$ for the resulting free $R$-linear monoidal category. A **relation** sets a linear combination of diagrams with the same source and target equal to zero. For a list $\mathcal R$ put

$$
\mathbf{Web}_R(I,G\mid\mathcal R)=R\langle I,G\rangle/(\mathcal R).
$$

Here $(\mathcal R)$ is spanned by $h(1_{\mathbf u}\otimes r\otimes1_{\mathbf w})f$ for $r\in\mathcal R$ and all words and diagrams for which the composite is defined. Thus a relation can be used anywhere in a picture.

A fork, such as $m$ or $s$, is a perfectly good box. Crossings, bends and rotations require separate justification.

#### Lemma 1B.2 (Evaluation)

Assign $F_i$ to colour $i$ and a morphism with the prescribed source and target to each generator. The assignment induces a strict $R$-linear monoidal functor
$\Gamma\colon\mathbf{Web}_R\longrightarrow\mathbf{Fund}(F)$
if and only if every defining relation evaluates to zero. Once the rebracketing maps are fixed, this functor is unique.

**Proof.**

The assignment extends uniquely to the free category by composition and tensor product. It kills the ideal precisely when it kills its generators.

∎

#### Calculation 1B.3

For the exterior algebra above, the two composites $ms$ and $sm$ evaluate as follows. The first picture is called a *digon*.

~~~latex
\[
\picqt{\draw[ext](0,0)--(0,.4)(0,1.6)--(0,2);
\draw[usual](0,.4)..controls(-.8,.85)and(-.8,1.15)..(0,1.6)
(0,.4)..controls(.8,.85)and(.8,1.15)..(0,1.6);\fill(0,.4)circle(2pt)(0,1.6)circle(2pt);}
\ =\ 2\ \picqt{\draw[ext](0,0)--(0,2);}
\qquad\quad
\picqt{\draw[ext](0,.6)--(0,1.4);\draw[usual](-.58,0)to[out=90,in=210](0,.6)(.58,0)to[out=90,in=-30](0,.6)(-.58,2)to[out=-90,in=150](0,1.4)(.58,2)to[out=-90,in=30](0,1.4);\fill(0,.6)circle(2pt)(0,1.4)circle(2pt);}
\ =\
\picqt{\draw[usual](-.58,0)--(-.58,2)(.58,0)--(.58,2);}
\ -\
\picqt{\draw[usual](-.58,0)--(.58,2)(.58,0)--(-.58,2);}\,.
\]
~~~

The crossing here is the flip of two ordinary tensor factors. Indeed $ms(x\wedge y)=x\wedge y-y\wedge x$ and $sm(x\otimes y)=x\otimes y-y\otimes x$. In particular $(sm)^2=2sm$. If $2$ is a unit, $\frac12 sm$ is an idempotent. If $2=0$ in a nonzero ring and $n\ge2$, $sm$ is a *nonzero nilpotent*. The letter $2$ still denotes the exterior square.

#### Remark 1B.4

Take colours $1,2$, generators $m\colon11\to2$, $s\colon2\to11$ and the single relation $ms=2\mathrm{id}_2$. In $\mathrm{End}(11)$ the vertices of any diagram alternate between $m$ and $s$, so $1,sm$ span. Their values on $x_1\otimes x_2$ for two distinct basis vectors in the example above are independent. Thus
$\mathrm{End}(11)=R[U]/(U^2-2U)$, with $U=sm$. For $n=2$ we get $U=-e_1$ since $b=-\det$.

### 1C. Bending strings

#### Definition 1C.1

A *left dual* $X^*$ of $X$ comes with maps $c\colon\mathbf{1}\to X\otimes X^*$ and $b\colon X^*\otimes X\to\mathbf{1}$ satisfying

~~~latex
\[
\picqt{ \draw[usual,dr=.3](1.5,0)--(1.5,1.2) arc(0:180:.375)--(.75,.8) arc(0:-180:.375)--(0,2);
\node[below]at(1.5,0){$X$};\node[above]at(0,2){$X$};}
\ =\
\picqt{ \draw[usual,dr=.54](0,0)--(0,2); \node[below]at(0,0){$X$};\node[above]at(0,2){$X$};}
\qquad\qquad
\picqt{ \draw[usual,rd=.3](0,0)--(0,1.2) arc(180:0:.375)--(.75,.8) arc(180:360:.375)--(1.5,2);
\node[below]at(0,0){$X^*$};\node[above]at(1.5,2){$X^*$};}
\ =\
\picqt{ \draw[usual,rd=.54](0,0)--(0,2); \node[below]at(0,0){$X^*$};\node[above]at(0,2){$X^*$};}.
\]
~~~

Upward strands denote $X$, downward strands $X^*$. The cup $c$ is coevaluation and the cap $b$ is evaluation. The two *snake identities* read $(1_X\otimes b)(c\otimes 1_X)=1_X$ and $(b\otimes 1_{X^*})(1_{X^*}\otimes c)=1_{X^*}$. For a right dual reverse the order of the factors in both maps.

#### Lemma 1C.2

If $X^*$ is a left dual of $X$, there is a natural isomorphism

$$
\mathrm{Hom}(A\otimes X,B)\simeq\mathrm{Hom}(A,B\otimes X^*),\qquad
 f\longmapsto(f\otimes1)(1\otimes c).
$$

**Proof.**

The inverse is $g\mapsto(1\otimes b)(g\otimes1)$. Both composites are identities by the snake relations.

∎

Iterating the lemma gives $\mathrm{Hom}(X,Y)\simeq\mathrm{Hom}(\mathbf{1},Y\otimes X^*)$. The dual of $X_1\otimes X_2$ is $X_2^*\otimes X_1^*$, as is clear from the nested cups

~~~latex
\[
 \picqt{\draw[usual,rd=.19](0,2)--(0,1.45)arc(180:360:1.35)--(2.7,2);
 \draw[ext,rd=.19](.9,2)--(.9,1.45)arc(180:360:.45)--(1.8,2);
 \foreach \x/\i in {0/{X_1},.9/{X_2},1.8/{X_2^*},2.7/{X_1^*}}\node[above]at(\x,2){$\i$};}.
\]
~~~

The stars on the right denote dual objects. Nothing here identifies $X$ with $X^{**}$ as a module. A coherent monoidal identification with the double dual is called a *pivotal structure*. We shall be rather fussy about this when a circle acquires a minus sign.

### 1D. The additive Karoubi envelope

#### Definition 1D.1

Let $\mathcal C$ be $R$-linear. First take finite formal direct sums, including $0$, with matrices as maps. Then take pairs $(X,e)$ for $e^2=e\in\mathrm{End}(X)$, with

**(1D.2)**

$$
\mathrm{Hom}((X,e),(Y,f))=f\mathrm{Hom}(X,Y)e.
$$

Composition is ordinary composition. The identity of $(X,e)$ is $e$. This is the *additive Karoubi envelope* $\operatorname{Kar}^{\oplus}(\mathcal C)$. The *idempotent truncation* $f\mathrm{Hom}(X,Y)e$ consists of the maps
$a\colon X\to Y$ satisfying $a=fae$.

If $\mathcal C$ is monoidal we distribute over sums and put $(X,e)\otimes(Y,f)=(X\otimes Y,e\otimes f)$. The order of the two operations matters. A matrix idempotent need not be diagonalisable by an invertible matrix over the ground ring.

#### Example 1D.3

Take one object with endomorphism ring $R$. The additive envelope gives finite free modules. Its Karoubi envelope gives precisely the finitely generated projective modules. This is why projective modules occur as multiplicity spaces in Lecture 6.

#### Lemma 1D.4

In a module category the space in (1D.2) is naturally isomorphic to $\mathrm{Hom}(\operatorname{im} e,\operatorname{im} f)$.

**Proof.**

Write $e=i_ep_e$, $p_ei_e=1$, and likewise for $f$. The maps

$$
h\longmapsto p_fhi_e,\qquad a\longmapsto i_fap_e
$$

are inverse. Here is the whole computation.

~~~latex
\[
\picqt{\draw[usual](0,0)--(0,3.15);
 \foreach \y/\a in {.45/e,1.57/h,2.69/f}\node[box,minimum width=1cm]at(0,\y){$\a$};}
 \ \mapsto\
\picqt{\draw[usual](0,0)--(0,3.15);
\draw[ext](0,0)--(0,.55)(0,2.6)--(0,3.15);
\foreach \y/\a in {.55/i_e,1.57/h,2.6/p_f}\node[box,minimum width=1cm]at(0,\y){$\a$};}
 \ \mapsto\
\picqt{\draw[usual](0,0)--(0,3.95);
\draw[ext](0,.39)--(0,1.18)(0,2.77)--(0,3.56);
\foreach \y/\a in {.39/p_e,1.18/i_e,1.975/h,2.77/p_f,3.56/i_f}\node[box,minimum width=1cm,inner sep=2pt]at(0,\y){$\a$};}
 \ =\ fhe.
\]
~~~

The green parts represent the actual images. In the web category there might be no green object yet.

∎

#### Theorem 1D.5 (Completion)

Let $\mathcal M$ be an additive monoidal category with bilinear tensor product. Assume that $\mathcal M$ is idempotent complete, i.e. every idempotent splits. Suppose evaluation induces isomorphisms

$$
\mathbf{Web}_R(\mathbf a,\mathbf b)\xrightarrow{\ \sim\ }
 \mathrm{Hom}_{\mathcal M}(F_{\mathbf a},F_{\mathbf b})
$$

for all words. Then evaluation induces a monoidal equivalence from $\operatorname{Kar}^{\oplus}(\mathbf{Web}_R)$ to the full subcategory of $\mathcal M$ on summands of finite sums of words.

**Proof.**

Use matrices for sums. The induced isomorphism of matrix spaces restricts to an isomorphism on each idempotent truncation (1D.2). Conversely any summand comes with an idempotent matrix in the target. Its unique preimage is idempotent by faithfulness. Splittings are unique up to the unique isomorphism commuting with the specified maps. This gives the monoidal constraints and their coherence, since the two composites in any coherence diagram commute with those maps.

∎

#### Remark 1D.6

Surjectivity on the endomorphisms of each word separately does not imply fullness. Take a linear category with two objects, only scalar endomorphisms and no nonzero maps between distinct objects, and send both to $k$. Every endomorphism of each image lifts. The isomorphism between the images does not. Computing $\mathrm{End}(X\oplus Y)$ also gives the maps between $X$ and $Y$ in its off-diagonal entries.

### 1E. Indecomposables

We now work with finite-dimensional modules over a field $k$. We make no assumption that $k$ is algebraically closed. A nonzero module is *indecomposable* if it has no nontrivial direct sum decomposition.

#### Proposition 1E.1 (Krull–Schmidt)

Every finite-dimensional module over a $k$-algebra is a finite direct sum of indecomposable modules, uniquely up to order and isomorphism. An indecomposable summand of a finite sum is isomorphic to a summand of one of the terms.

**Proof.**

Existence is induction on dimension. For an endomorphism $a$ of a module $M$, the images of $a^n$ stabilize. For $n$ large the restriction of $a$ to this stable image is bijective. Therefore

$$
M=\ker a^n\oplus \operatorname{im} a^n .
$$

If $M$ is indecomposable every nonunit is nilpotent. For a nonunit $a$, $ba$ is a nonunit for every $b$, so $1-ba$ is invertible by a finite geometric series. This puts $a$ in the Jacobson radical. Thus $\mathrm{End}(M)$ is local.

Suppose an indecomposable $M$ is a summand of $\bigoplus X_j$ with inclusion $(i_j)_j$ and projection $(p_j)_j$. Since $1_M=\sum_jp_ji_j$, one term is a unit. This splits $M$ off $X_j$. If the $X_j$ are indecomposable, the component $i_j$ is an isomorphism. In the whole sum we may replace $X_j$ by the given copy of $M$ while keeping the other terms. Divide out by $M$ and induct.

∎

#### Definition 1E.2

An idempotent is *primitive* if it is nonzero and cannot be written as the sum of two nonzero orthogonal idempotents. Orthogonal means that both products vanish.

An idempotent is primitive precisely when its image is indecomposable. The images of idempotents $e$ on $X$ and $f$ on $Y$ are isomorphic if and only if there are maps $a=fae$, $b=ebf$ with $ba=e$, $ab=f$. The idempotents need not even lie in the same algebra.

#### Example 1E.3

If $M$ is simple and $\mathrm{End}(M)=k$, then $M^{\oplus2}$ has the following primitive idempotents, among others,

$$
e_c=\begin{pmatrix}1&c\\0&0\end{pmatrix}\quad(c\in k),\qquad
 e_c e_d=e_d.
$$

They have exactly the same image. Specifying that image and announcing *the* projector leaves us with $|k|$ choices already in this rather modest example.

### 1F. The two theorems we need

Choose a group or quantum group and a list of representations.

**(a)** Prove that the indecomposable summands of tensor words are precisely the indecomposable tilting modules.

**(b)** Give a presentation of the full category of tensor words.

By Theorem 1D.5 the completed web category is then equivalent to the tilting category.

The first assertion is about objects. We settle it for all types in Lecture 5, subject to a test on the letters. The second is about maps. Here the diagrams depend on the type.

#### Exercise 1F.1

For the exterior maps of Calculation 1B.3, put $U=sm$. Suppose $R$ is a field and $n\ge2$. Compute the idempotents in the algebra spanned by $1,U$. Explain why this calculation by itself fails to decide whether $F_1\otimes F_1$ is indecomposable when $2=0$.

**Answer.**

The operators are independent by evaluating at $x_1\otimes x_2$. We have
$a^2=a$ and $2ab+2b^2=b$ for $a+bU$. If $2\ne0$ we get $0,1,U/2,1-U/2$. Otherwise only $0,1$ remain. We have not yet proved that this is the entire endomorphism algebra. In the category of vector spaces it certainly isn't.

∎

#### Exercise 1F.2

Let $B=\bigoplus_{i=1}^s F_i$. Over a field prove that the indecomposable summands of all words are exactly the indecomposable summands of all $B^{\otimes d}$, $d\ge0$. No braiding is allowed.

**Answer.**

Distribute and apply Proposition 1E.1. Keep all orders in the expansion. In particular, tensor powers of the *sum* and the union of the tensor powers of the individual letters are different prescriptions.

∎

## Lecture 2. The integral quantum group

*Division by zero is best done over a different ring.*

The coproduct $\Delta$ determines how the raising and lowering operators $E_i$ and $F_i$ act on tensor products. With $K_i$ the corresponding torus element, our convention is

**(2.1)**

$$
\Delta E_i=E_i\otimes1+K_i\otimes E_i,\qquad
 \Delta F_i=F_i\otimes K_i^{-1}+1\otimes F_i .
$$

At $q=1$ in characteristic two the operator $F_i^2$ is zero. The *divided power* $F_i^{(2)}$ can still have rank one on a four-dimensional tensor product. To see where it comes from we first define the algebra before specialisation.

### 2A. The root datum

#### Convention 2A.1

We fix a root datum of finite type. Thus $X,Y$ are free abelian groups in perfect duality $\langle-,-\rangle\colon Y\times X\to\mathbb{Z}$. We have simple roots $\alpha_i\in X$ and simple coroots $h_i=\alpha_i^\vee\in Y$ for $i\in I$ and a Cartan matrix

$$
a_{ij}=\langle h_i,\alpha_j\rangle,\qquad
 d_i a_{ij}=d_j a_{ji}.
$$

Here $I$ is finite, $a_{ii}=2$, off-diagonal entries are nonpositive, the vanishing entries come in symmetric pairs and $(d_i a_{ij})$ is positive definite. Take the positive integers $d_i$ relatively prime on each connected component. The row index refers to the *coroot*.

We call elements of $X$ weights and elements of $Y$ coweights. The simple roots are independent, as are the simple coroots. Pairing with the coroots of a semisimple simply connected datum identifies $X$ with $\mathbb{Z}^I$. The coordinate vectors $\omega_i$ are the fundamental weights. More generally we can have restrictions on the tuple of coordinates and a central direction invisible to all $h_i$.

#### Example 2A.2

Here are our small rank conventions. The numbers printed below the nodes are $d_i$. Arrows point to the short root.

~~~latex
\[
\begin{array}{c@{\qquad}c@{\qquad}c}
 A_2&
 \picqt{\draw[usual](0,0)--(2,0);
 \foreach \x in {0,2}{\filldraw[fill=cream,thick](\x,0)circle(.16);\node[below]at(\x,-.19){$1$};}}&
 \begin{pmatrix}2&-1\\-1&2\end{pmatrix}\\[4pt]
 C_2&
 \picqt{\draw[usual](0,.079)--(2,.079)(0,-.079)--(2,-.079);
 \draw[usual](1.18,.29)--(.89,0)--(1.18,-.29);
 \foreach \x/\i in {0/1,2/2}{\filldraw[fill=cream,thick](\x,0)circle(.16);\node[below]at(\x,-.19){$\i$};}}&
 \begin{pmatrix}2&-2\\-1&2\end{pmatrix}\\[4pt]
 G_2&
 \picqt{\draw[usual](0,.12)--(2,.12)(0,0)--(2,0)(0,-.12)--(2,-.12);
 \draw[usual](1.18,.32)--(.86,0)--(1.18,-.32);
 \foreach \x/\i in {0/1,2/3}{\filldraw[fill=cream,thick](\x,0)circle(.18);\node[below]at(\x,-.19){$\i$};}}&
 \begin{pmatrix}2&-3\\-1&2\end{pmatrix}
\end{array}
\]
~~~

For $C_n$ take $\alpha_i=\varepsilon_i-\varepsilon_{i+1}$ for $i<n$ and $\alpha_n=2\varepsilon_n$. The last coroot reads the last coordinate. The fundamental weights of $\mathrm{Sp}_{2n}$ are $\varepsilon_1+\cdots+\varepsilon_i$, $1\le i\le n$.

#### Notation 2A.3

Write $Q=\sum_i\mathbb{Z}\alpha_i$ for the root lattice and put $Q^+=\sum_i\mathbb{Z}_{\ge0}\alpha_i$. Set

$$
\mu\le\lambda\ \Longleftrightarrow\ \lambda-\mu\in Q^+,\qquad
 X^+=\{\lambda\in X\mid \lambda_i:=\langle h_i,\lambda\rangle\ge0\ \forall i\}.
$$

We call $\le$ the dominance order and the elements of $X^+$ the dominant weights. A set $\pi\subseteq X^+$ is *saturated* if it contains all dominant weights below each of its elements.

The Weyl group $W$ is generated by $s_i(\lambda)=\lambda-\lambda_i\alpha_i$. The roots $\Phi$ are the $W$-translates of the simple roots, $\Phi^+=\Phi\cap Q^+$, and $w_0$ is the longest element. Write $\rho$ and $\rho^\vee$ for the half sums of the positive roots and positive coroots. We use the elementary facts that each orbit meets $X^+$ once, $w_0\Phi^+=-\Phi^+$ and $\langle\rho^\vee,\alpha_i\rangle=\langle h_i,\rho\rangle=1$. Neither half sum is required to belong to the given lattice.

#### Lemma 2A.4

A finite subset of $X^+$ is contained in a finite saturated subset.

**Proof.**

For $X^+\ni\mu=\lambda-\sum n_i\alpha_i$ with $n_i\ge0$ we have
$\sum n_i\le\langle\rho^\vee,\lambda\rangle$. Only finitely many tuples satisfy this bound.

∎

#### Example 2A.5 (One Cartan matrix, three groups)

For $\mathrm{GL}_N$ take $X=\mathbb{Z}^N$ with $\alpha_i=\varepsilon_i-\varepsilon_{i+1}$. For $\lambda=(b_1,\ldots,b_N)$ the coroot pairing is $\lambda_i=b_i-b_{i+1}$. A dominant weight is a weakly decreasing sequence of integers. It can have negative entries. Passing to $\mathrm{SL}_N$ divides the lattice by $\mathbb{Z}(1,\ldots,1)$. For $\mathrm{PGL}_N$ we take the sublattice of $\mathbb{Z}^N$ of sum zero. Thus

~~~latex
\[
 \picqt[.95]{\foreach \x/\h in {0/3,1/2,2/2,3/1}
 {\foreach \y in {1,...,\h}\draw[fill=cream,thick](.49*\x,-.49*\y)rectangle +(.49,.49);}
 \foreach \x in {0,1,2}\draw[fill=orchid!22,thick](0,-.49*\x)rectangle+(.49,-.49);
 \node[below]at(.98,-1.6){$(4,3,1)$};}
 \quad\longmapsto\quad
 \picqt[.95]{\foreach \x/\h in {0/2,1/2,2/1}
 {\foreach \y in {1,...,\h}\draw[fill=cream,thick](.49*\x,-.49*\y)rectangle +(.49,.49);}
 \node[below]at(.735,-1.6){$(3,2,0)$};}
 \quad\longleftrightarrow\quad \omega_1+2\omega_2
\]
~~~

for restriction from $\mathrm{GL}_3$ to $\mathrm{SL}_3$. The purple column is a determinant. The result does not descend to $\mathrm{PGL}_3$, since $5$ is not divisible by $3$.

### 2B. The two characteristics

#### Notation 2B.1

Set $\mathbb{A}=\mathbb{Z}[v,v^{-1}]$ and $\mathbb K=\mathbb{Q}(v)$. The following are symmetric quantum integers, factorials and binomial coefficients.

~~~latex
\[
 [a]_v=\frac{v^a-v^{-a}}{v-v^{-1}},\qquad
 [b]_v!=\prod_{j=1}^b[j]_v,\qquad
 \bkbin{a}{b}_v=\prod_{j=1}^b\frac{[a-j+1]_v}{[j]_v}.
\]
~~~

Here $a\in\mathbb{Z}$, $b\ge0$. Empty products are one. A binomial coefficient with negative *lower* entry is zero. We omit the parameter when it is clear.

All these expressions belong to $\mathbb{A}$. For $a\ge0$ this follows by induction from

**(2B.2)**

~~~latex
\begin{equation}\label{bk:pascal}
 \bkbin{a}{b}_v=v^{-b}\bkbin{a-1}{b}_v+
               v^{a-b}\bkbin{a-1}{b-1}_v\qquad(a>0).
\end{equation}
~~~

For a negative upper entry use `$\bkbin{-a}{b}_v=(-1)^b\bkbin{a+b-1}{b}_v$`. The recursion follows by using $[a]=v^{-b}[a-b]+v^{a-b}[b]$ in the range $0\le b\le a$. In particular, specialisation always means evaluating a Laurent polynomial.

#### Example 2B.3

The six ways of choosing two out of four give

~~~latex
\[
 \bkbin42_v=v^{-4}+v^{-2}+2+v^2+v^4.
\]
~~~

Here is the bookkeeping. Count the number $c$ of black dots to the right of white dots, with multiplicity, and attach $v^{2c-4}$.

~~~latex
\[
 \picqt[.92]{\foreach \r/\i/\j/\w in {0/1/2/-4,1/1/3/-2,2/1/4/0,3/2/3/0,4/2/4/2,5/3/4/4}{
 \begin{scope}[xshift=2.12cm*\r]
 \foreach \x in {1,2,3,4}\draw[thick](.39*\x,0)circle(.105);
 \foreach \x in {\i,\j}\fill[black](.39*\x,0)circle(.105);
 \node at(.975,-.58){$v^{\w}$};
 \end{scope}}}
\]
~~~

At $q^2=-1$ the answer is $2$. Cancelling the $[2]$ in the fraction *after* specialisation would have been a bold move.

#### Definition 2B.4

Let $k$ be any field and $q\in k^\times$. Specialise $v\mapsto q$. We use

$$
p=\min\{r>0\mid r\cdot1_k=0\},\qquad
 \ell=\min\{r>0\mid[r]_q=0\},
$$

with $\min\varnothing=\infty$. Thus $p=\infty$ in characteristic zero. Put $v_i=v^{d_i}$, $q_i=q^{d_i}$ and let $\ell_i$ be the first vanishing index for $q_i$. We call $p$ and $\ell$ the ordinary and quantum characteristics. In the *mixed case* both can be finite.

#### Lemma 2B.5

If $q^2\ne1$, then $\ell$ is the order of $q^2$, possibly infinite. If $q^2=1$, then $\ell=p$. The same statements hold for $q_i$ and $\ell_i$.

**Proof.**

For $r>0$ write $[r]_q=q^{1-r}\sum_{a=0}^{r-1}q^{2a}$. Evaluate the geometric sum. In particular $[r]_{-1}=(-1)^{r-1}r$.

∎

~~~latex
\begin{center}
\begin{tabular}{@{}llccccl@{}}
\toprule
$k$&$q$&$p$&$\ell$&$\ell_{d=2}$&$\ell_{d=3}$&quick check\\
\midrule
$\Q(v)$&$v$&$\infty$&$\infty$&$\infty$&$\infty$&transcendental\\
$\C$&$\mathrm i$&$\infty$&$2$&$\infty$&$2$&$q^2=-1$\\
$\F_2$&$1$&$2$&$2$&$2$&$2$&$1=-1$\\
$\F_5$&$2$&$5$&$2$&$5$&$2$&$2^2=-1$\\
$\F_7$&$2$&$7$&$3$&$3$&$7$&$2^3=1$\\
$\F_7$&$-1$&$7$&$7$&$7$&$7$&$[2]_q=-2$\\
\bottomrule
\end{tabular}
\end{center}
~~~

For finite $\ell$ the formula $\ell_i=\ell/\gcd(\ell,d_i)$ has an exception when it would give $1$. Then $q_i^2=1$ and $\ell_i=p$. After all, $[1]$ never vanishes.

### 2C. Lucas with the signs left in

The power of $q$ in the quantum Lucas rule depends on the normalisation of the binomial coefficients.

#### Lemma 2C.1

Suppose $\ell<\infty$ and write $a=a_0+\ell A$, $b=b_0+\ell B$ with $0\le a_0,b_0<\ell$ and $A,B\ge0$. Then

~~~latex
\[
 \bkbin ab_q=
 q^{\,b_0(a_0-b_0)-b(a-b)}
 \bkbin{a_0}{b_0}_q \binom AB.
\]
~~~

This includes $q^2=1$ with $\ell=p<\infty$.

**Proof.**

Put $z=q^2$ and `$G(a,b)=q^{b(a-b)}\bkbin ab_q$`. By (2B.2),

$$
\prod_{j=0}^{a-1}(1+z^jt)=
 \sum_{b=0}^a z^{\binom b2} G(a,b)t^b.
$$

One full block of $\ell$ factors gives $1-(-t)^\ell$ by factorisation, or by the Frobenius identity if $z=1$. A term of degree $b$ has to use $B$ full blocks and degree $b_0$ from the tail. The sign $(-1)^{B(\ell-1)}$ is exactly $z^{\binom b2-\binom{b_0}2}$, since $z^{\ell(\ell-1)/2}=(-1)^{\ell-1}$. This proves the formula.

∎

#### Corollary 2C.2

For $a,b\ge0$, the coefficient `$\bkbin ab_q$` is nonzero if and only if each digit of $b$ is at most the corresponding digit of $a$ in the expansion with place values

$$
1,\ \ell,\ \ell p,\ \ell p^2,\ldots .
$$

Only finite place values occur. The units digit is less than $\ell$ and subsequent digits are less than $p$. The last digit of a finite list of places is unrestricted. For $\ell=\infty$ the test is simply $b\le a$.

**Proof.**

The small quantum factorials are units in $k$. Use the lemma and then iterate its ordinary version at $q=1$ on $\binom AB$.

∎

#### Example 2C.3

Over $\mathbb{F}_7$ with $q=2$ the number $25$ is $1+1\cdot3+1\cdot21$. The nonzero entries of row $25$ are at

~~~latex
\[
 \picqt[.49]{\draw[gray](0,0)--(25,0);
 \foreach \x in {0,...,25}\draw[gray,fill=white](\x,0)circle(.15);
 \foreach \x in {0,1,3,4,21,22,24,25}{\fill[darkorchid](\x,0)circle(.24);}
 \foreach \x in {0,3,21,24}\node[below]at(\x,-.21){$\scriptstyle\x$};
 \foreach \x in {1,4,22,25}\node[above]at(\x,.21){$\scriptstyle\x$};}.
\]
~~~

In Lecture 3 these eight dots will be the entire character of a simple module.

### 2D. Generators and relations

#### Definition 2D.1

The generic quantum enveloping algebra $U_{\mathbb K}$ is the $\mathbb K$-algebra on generators $E_i,F_i$ ($i\in I$) and $K_h$ ($h\in Y$). Put $K_i=K_{d_i h_i}$. The relations are

~~~latex
\begin{align*}
 K_0&=1,\qquad K_hK_{h'}=K_{h+h'},\\
 K_hE_iK_{-h}&=v^{\langle h,\alpha_i\rangle}E_i,\qquad
 K_hF_iK_{-h}=v^{-\langle h,\alpha_i\rangle}F_i,\\
 E_iF_j-F_jE_i&=\delta_{ij}\frac{K_i-K_i^{-1}}{v_i-v_i^{-1}}.
\end{align*}
~~~

For $i\ne j$ add the two Serre relations

$$
\sum_{r+s=1-a_{ij}}(-1)^r E_i^{(r)}E_jE_i^{(s)}=0,\qquad
 \sum_{r+s=1-a_{ij}}(-1)^r F_i^{(r)}F_jF_i^{(s)}=0
$$

where

$$
E_i^{(r)}=E_i^r/[r]_{v_i}!,\qquad F_i^{(r)}=F_i^r/[r]_{v_i}!.
$$

These are the *divided powers*. Their denominators are units in $\mathbb K$.

In rank one there are no Serre relations. For $a_{ij}=0$ we get commuting generators of like sign. For $a_{ij}=-1$ we get $E_i^{(2)}E_j-E_iE_jE_i+E_jE_i^{(2)}=0$. This is the version to remember when $[2]_{q_i}=0$.

#### Definition 2D.2

The divided power form $U_\mathbb{A}$ is the $\mathbb{A}$-subalgebra of $U_{\mathbb K}$ generated by the divided powers of all degrees and the $K_h$. For any $\mathbb{A}$-algebra $R$ set $U_R=R\otimes_\mathbb{A} U_\mathbb{A}$. The parameter $v$ always acts by its prescribed image in $R$.

For the full torus one also uses a form adjoining its quantum binomials. Our convention throughout is to specify the action of the entire torus by weight labels. We give the precise algebra for this convention next. The distinction matters already for a one-dimensional torus in characteristic $p$.

#### Definition 2D.3 (Weight idempotents)

For $\mu,\lambda\in X$ let $1_\mu U1_\lambda$ denote the quotient space

$$
U_{\mathbb K}\big/
 \left(\sum_{h\in Y}(K_h-v^{\langle h,\mu\rangle})U_{\mathbb K}
       +\sum_{h\in Y}U_{\mathbb K}(K_h-v^{\langle h,\lambda\rangle})\right).
$$

We write $1_\mu u1_\lambda$ for a class. The *modified generic algebra* $\dot{U}_{\mathbb K}$ is the direct sum of these spaces over all pairs $(\mu,\lambda)$. Homogeneous elements $u$ of degree $\beta$, with $\deg E_i=\alpha_i$, $\deg F_i=-\alpha_i$, $\deg K_h=0$, contribute only for $\mu=\lambda+\beta$. For $1_\mu u1_\lambda$ choose a representative homogeneous of degree $\mu-\lambda$. Multiply such representatives when the intermediate weights agree and set the product to zero otherwise.

The commutation rules with $K_h$ make this multiplication well defined. Equivalently, first move all $K_h$ to the right in a homogeneous representative, then evaluate them at the right boundary. We have $1_\lambda=1_\lambda1\,1_\lambda$ and $1_\mu1_\lambda=\delta_{\mu\lambda}1_\lambda$. The sum of all these idempotents is generally infinite. Every finite computation uses only finitely many of them.

~~~latex
\[
 \picqt[.94]{\foreach \x/\a in {0/{\lambda-\alpha_i},4/{\lambda},8/{\lambda+\alpha_i}}
 \node[ip,minimum width=1.9cm,minimum height=.79cm](x\x)at(\x,0){$\a$};
 \foreach \a/\b in {0/4,4/8}{
 \draw[->,usual,bend left=25](x\a)to node[above]{$E_i$}(x\b);
 \draw[->,ext,bend left=25](x\b)to node[below]{$F_i$}(x\a);}
 \draw[->,very thick,darkorchid](x0.north)..controls(1,2.15)and(7,2.15)..node[above]{$E_i^{(2)}$}(x8.north);}
\]
~~~

The two black arrows compose to $[2]_{v_i}$ times the purple arrow. Over $\mathbb{A}$ we need the purple arrow as a separate generator.

#### Definition 2D.4

The modified integral form $\dot{U}_\mathbb{A}$ is the $\mathbb{A}$-subalgebra of $\dot{U}_{\mathbb K}$ generated by $E_i^{(r)}1_\lambda,F_i^{(r)}1_\lambda$ for $r\ge0$. Put $\dot{U}_R=R\otimes_\mathbb{A}\dot{U}_\mathbb{A}$. A *weight module* is a module with

$$
M=\bigoplus_{\lambda\in X}M_\lambda,\qquad M_\lambda=1_\lambda M .
$$

The *support* of $M$ is the set of $\lambda$ with $M_\lambda\ne0$. We assume this set is finite and $M$ is finitely generated over the base ring. Over general rings our tensor categories use finitely generated projective weight spaces. We write $\mathbf{Rep}_{k,q}$ for the resulting category over a field. These are our type $1$ modules.

A module map, also called an *intertwiner*, preserves weights and commutes with all divided powers. We write $\mathrm{Hom}_{\dot{U}_R}(M,N)$ for the space of intertwiners. On these modules $K_h$ acts by $v^{\langle h,\lambda\rangle}$ on $M_\lambda$. It is convenient to write $E_i^{(r)}$ without the idempotent when the source weight is understood.

#### Warning 2D.5

It is unsafe to reconstruct a weight from the eigenvalues of $K_h$. At $q=1$ all eigenvalues are $1$. For $\mathrm{GL}_N$, forgetting the central weight would even allow a map from the trivial representation to the determinant. We return to this distinction in Lecture 12.

### 2E. Straightening divided powers

#### Lemma 2E.1

Fix $i$, put $n=\lambda_i$ and suppress the index $i$ on the generators and the parameter $v_i$. For $a,b\ge0$ the following identities hold in the modified integral form.

**(2E.2), (2E.3)**

~~~latex
\begin{align}
 F^{(a)}F^{(b)}1_\lambda&=\bkbin{a+b}{a}F^{(a+b)}1_\lambda,\label{bk:Fmul}\\
 E^{(a)}F^{(b)}1_\lambda&=
 \sum_{t=0}^{\min(a,b)}
 \bkbin{n+a-b}{t} F^{(b-t)}E^{(a-t)}1_\lambda .\label{bk:EF}
\end{align}
~~~

Both identities also hold with $E$ and $F$ interchanged and $n$ replaced by $-n$. For $i\ne j$ the divided powers of $E_i$ and $F_j$ commute.

**Proof.**

Work over $\mathbb K$. The first assertion is cancellation. Move one $E$ through a product of $b$ letters $F$. The commutators contribute
$\sum_{j=0}^{b-1}[n-2j]=[b][n-b+1]$. Thus

$$
EF^{(b)}1_\lambda=(F^{(b)}E+[n-b+1]F^{(b-1)})1_\lambda
$$

for $b>0$. Multiply (2E.3) on the left by $E$. To get the new coefficient of index $t$ use the old terms $t$ and $t-1$. With $c=n+a-b$ the required identity is

~~~latex
\[
 [a-t+1]\bkbin ct+[c+a-t+2]\bkbin c{t-1}
     =[a+1]\bkbin{c+1}t .
\]
~~~

Indeed, after clearing the binomial factors it is
$[a-t+1][c-t+1]+[c+a-t+2][t]=[a+1][c+1]$.
This last identity follows immediately by expansion. For arbitrary integral $c$ the same proof works as an identity in $v_i^c$ before substitution, avoiding cancellation of a zero binomial. The initial case $a=0$ is clear. All final coefficients are integral, giving the identity in the subalgebra, hence also after specialisation.

∎

#### Example 2E.4

At $q=1$ in characteristic two the formula on weight $2$ reads

$$
E^{(2)}F^{(2)}=F^{(2)}E^{(2)}+1.
$$

The middle term has coefficient $[2]=0$. In particular $F^{(2)}$ is injective on weight $2$ vectors killed by the positive divided powers. Compare $F^2=0$ on every vector.

#### Corollary 2E.5

The products $F_{i_1}^{(a_1)}\cdots F_{i_s}^{(a_s)}E_{j_1}^{(b_1)}\cdots E_{j_t}^{(b_t)}1_\lambda$ span $\dot{U}_R$. A weight vector killed by all positive divided powers generates a module spanned by negative divided power monomials on that vector.

**Proof.**

Move an adjacent $E$-block past an $F$-block. The number of inversions decreases in the term of the same total degree and the other terms have smaller total degree.

∎

The Serre relations show why this is a *spanning* assertion. For many computations this suffices.

### 2F. How many divided powers does one check?

#### Proposition 2F.1

Let $M,N$ be weight modules over a field. A weight-preserving linear map $M\to N$ is a module map if it commutes with $E_i^{(d)},F_i^{(d)}$ for every $i$ and every finite place value $d$ in $1,\ell_i,\ell_i p,\ldots$. It suffices to test operators whose source and target weights both lie in the union of the supports of $M$ and $N$.

**Proof.**

Write $r$ in the indicated digits and add one place value at a time, with repetition. No carries occur. Every multiplication coefficient in (2E.2) is nonzero by Corollary 2C.2. We have obtained $F_i^{(r)}$ up to a unit. The same proof works for $E_i^{(r)}$. The last assertion follows by writing the equations between individual weight spaces.

∎

#### Remark 2F.2

Over $\mathbb{A}$ use all positive degrees permitted by the support. A generically invertible coefficient need not be invertible in $\mathbb{A}$. On the other hand an *equality* of maps to a torsion-free $\mathbb{A}$-module can be checked over $\mathbb K$. Thus to check a proposed integral intertwiner between lattices we can often get away with degree one.

### 2G. Tensor products

#### Convention 2G.1

We use the Hopf structure (2.1) on $U_{\mathbb K}$ with

$$
\Delta K_h=K_h\otimes K_h,\quad
 \varepsilon(E_i)=\varepsilon(F_i)=0,\quad\varepsilon(K_h)=1,
$$

$$
S(E_i)=-K_i^{-1}E_i,\qquad S(F_i)=-F_iK_i,\qquad S(K_h)=K_{-h}.
$$

The Hopf axioms hold for these formulas, including compatibility with the Serre relations. The antipode is an algebra anti-automorphism. It is not usually an involution.

#### Proposition 2G.2

For weight modules $M,N$, the tensor product has weight spaces $(M\otimes N)_\lambda=\bigoplus_{\mu+\nu=\lambda}M_\mu\otimes N_\nu$. The following formulas define the action integrally and after any specialisation.

**(2G.3), (2G.4)**

~~~latex
\begin{align}
 \Delta E_i^{(r)}&=\sum_{a+b=r}v_i^{ab}E_i^{(a)} K_i^b\otimes E_i^{(b)},\label{bk:divE}\\
 \Delta F_i^{(r)}&=\sum_{a+b=r}v_i^{-ab}F_i^{(a)}\otimes K_i^{-a} F_i^{(b)}.\label{bk:divF}
\end{align}
~~~

The tensor unit $R$ has weight zero and positive degree divided powers act by zero.

**Proof.**

If $YX=z^2XY$ then the coefficient of $X^aY^b$ in $(X+Y)^r$ is `$z^{ab}\bkbin ra_z$` for $a+b=r$, by the recursion (2B.2). Use $X=E_i\otimes1$, $Y=K_i\otimes E_i$, $z=v_i$ for the first formula. For the second take $X=F_i\otimes K_i^{-1}$, $Y=1\otimes F_i$, $z=v_i^{-1}$. Divide by $[r]_{v_i}!$ over $\mathbb K$. The answers lie in the integral forms. For the modified algebra insert the appropriate weight idempotents on both sides. In each pair of input weights the formulas are finite, and identities descend from the generic algebra since the integral forms are free over $\mathbb{A}$ by the integral basis theorem. Specialise now.

∎

#### Calculation 2G.5 (Why the order matters)

For $\mathrm{SL}_2$ use weights $1,-1$ with basis $x,y$, $Fx=y$, $Ey=x$ and $Ex=Fy=0$. Omit tensor signs. The two copies of the same letter in $xx$ are about to be treated differently.

~~~latex
\[
\picqt[1.02]{
 \node[box](h)at(0,2){$xx$};\node[box](l)at(-1.8,0){$yx$};
 \node[box](r)at(1.8,0){$xy$};\node[box](b)at(0,-2){$yy$};
 \draw[usual,->](h)--node[above left]{$v^{-1}$}(l);
 \draw[usual,->](h)--node[above right]{$1$}(r);
 \draw[usual,->](l)--node[below left]{$1$}(b);
 \draw[usual,->](r)--node[below right]{$v$}(b);
 \draw[darkorchid,very thick,->](h)--node[right]{$1$}(b);
 \node[left]at(-2.8,0){$F,\ \textcolor{darkorchid}{F^{(2)}}$};
}
\qquad
\begin{aligned}
 E(yx)&=xx, & E(xy)&=vxx,\\
 E(yy)&=xy+v^{-1}yx,\\
 E^{(2)}(yy)&=xx.
\end{aligned}
\]
~~~

Thus the flip is generally not an intertwiner. The vector $xy-vyx$ is invariant. Whether the line it spans splits off is a different question.

#### Exercise 2G.6

On a word $w=w_1\cdots w_n$ in $x,y$ give a formula for $F^{(r)}$. Check the coefficient of the all-$y$ word in $F^{(r)}x^r$.

**Answer.**

For each subset $J$ of $r$ positions occupied by $x$ change those positions to $y$. The coefficient is

$$
v^{\binom r2-\sum_{j\in J}\sum_{t>j}\mathrm{wt}(w_t)}.
$$

In fact each selected position contributes $K^{-1}$ on its right, measured after the later changes, and every pair contributes $v^{-1}$ in (2G.4). The changed weights add $2\binom r2$ to the exponent. The requested coefficient is one.

∎

### 2H. Two duals and a choice of signs

#### Definition 2H.1

For $M$ finite projective over $R$, the left dual is $M^*=\mathrm{Hom}_R(M,R)$ with $(u\varphi)(m)=\varphi(S(u)m)$ and weight spaces $(M^*)_\mu=(M_{-\mu})^*$. Evaluation and coevaluation are the ordinary maps of a projective module and its dual. Use $S^{-1}$ for the right dual.

For example $S(E_i^{(r)})=(-1)^rv_i^{r(r-1)}K_i^{-r}E_i^{(r)}$ and $S(F_i^{(r)})=(-1)^rv_i^{-r(r-1)}F_i^{(r)}K_i^r$. Thus the dual preserves integral lattices. The intertwining equations for evaluation and coevaluation are the antipode identities $\sum S(u_{(1)})u_{(2)}=\varepsilon(u)1=\sum u_{(1)}S(u_{(2)})$, where $\Delta u=\sum u_{(1)}\otimes u_{(2)}$. In the second equation identify $M\otimes M^*$ with $\mathrm{End}_R(M)$ and the cup with $1_M$.

#### Lemma 2H.2

Put $\gamma=\sum_{\alpha>0}d_\alpha\alpha^\vee$ where $d_{w\alpha_i}=d_i$. The map

~~~latex
\[
 M\longrightarrow M^{**},\qquad m\longmapsto(\varphi\mapsto\varphi(K_{-\gamma}m))
\]
~~~

is a pivotal structure.

**Proof.**

Reflection in $i$ permutes the positive roots other than $\alpha_i$, so $\langle\gamma,\alpha_i\rangle=2d_i$. The square of the antipode acts on $E_i,F_i$ by $v_i^{-2},v_i^2$, respectively, hence by conjugation by $K_{-\gamma}$. This proves equivariance, including for the divided powers by restriction from the generic form. The element is group-like, which proves monoidality.

∎

The pivotal structure can be multiplied by a character of $X/Q$ with values in $R^\times$ on the corresponding weight spaces. This explains a sign found in pictures of the same module in different books. A fixed pair of cup and cap matrices is a rather safer convention than the phrase *the usual pivotal structure*.

#### Definition 2H.3

Let $\tau$ be the algebra anti-involution fixing $K_h,1_\lambda$ and interchanging $E_i$ and $F_i$. The *contravariant dual* is

$$
\mathsf{D} M=\mathrm{Hom}_R(M,R),\qquad
 (u\varphi)(m)=\varphi(\tau(u)m),\qquad (\mathsf{D} M)_\lambda=(M_\lambda)^* .
$$

The star on the right is ordinary linear duality. Write $\mathsf{D} f=f^{\mathsf t}$. The double dual identification here is ordinary evaluation.

For clarity, $\tau(E_i^{(r)}1_\lambda)=1_\lambda F_i^{(r)}$. Reversing products preserves the displayed relations over $\mathbb K$ and the integral generators. Hence $\tau$ exists over all our rings.

#### Lemma 2H.4

The contravariant duality defined by the anti-involution $\sigma$ with $\sigma(E_i)=K_iF_i$, $\sigma(F_i)=E_iK_i^{-1}$ and $\sigma(K_h)=K_h$ preserves the order of tensor factors. On modules supported in a fixed coset of $Q$ this duality is naturally isomorphic, as a contravariant functor, to $\mathsf{D}$.

**Proof.**

On each coset choose a weight $\nu$ and set $c_\nu=1$. Define the remaining units by
$c_{\mu+\alpha_i}=c_\mu v_i^{\mu_i}$. Consistency around each elementary square is exactly $d_i a_{ij}=d_j a_{ji}$. The $\alpha_i$ form a basis of $Q$, so these rules suffice. Acting on a dual vector of weight $\mu$, $\sigma(E_i)$ in the argument multiplies $F_i$ by $v_i^{\mu_i}$. Thus multiplication by $c_\mu$ identifies the $\tau$-dual with the $\sigma$-dual. This also constructs the anti-involution by rescaling on each space $1_\mu U1_\lambda$. Equivalently check the generic formulas and restriction to divided powers. Finally

$$
\Delta(K_iF_i)=K_iF_i\otimes1+K_i\otimes K_iF_i,\qquad
 \Delta(E_iK_i^{-1})=E_iK_i^{-1}\otimes K_i^{-1}+1\otimes E_iK_i^{-1}.
$$

Thus $\Delta\sigma=(\sigma\otimes\sigma)\Delta$. Use the usual identification of dual tensor products in the same order.

∎

#### Remark 2H.5

The choice of the $c_\nu$ was deliberate. Demanding a particular monoidal normalisation of a natural transformation on the entire weight lattice can require roots of $v$. The comparison of the two contravariant functors above required none.

### 2I. What happens at one?

At $q=1$ we use the split reductive group with the prescribed root datum. Its finite-dimensional rational representations identify with the weight modules for the specialised modified form. This is the standard distribution-algebra realisation, with the torus grading retained. More explicitly the root subgroups act by polynomials

$$
x_i(t)m=\sum_{r\ge0}t^r E_i^{(r)}m,\qquad
 y_i(t)m=\sum_{r\ge0}t^r F_i^{(r)}m .
$$

Weight support makes the sums finite. In the opposite direction the coefficients give the divided powers. With the Chevalley parametrisations fixed, the root subgroups and torus determine the action. If $k$ is finite, read these equations with $t$ an indeterminate.

#### Example 2I.1

Take the natural module $V$ for $\mathrm{SL}_2$ over $\mathbb{F}_2$. Then

$$
z=x^{\otimes3}+y^{\otimes3}+(x+y)^{\otimes3}
$$

is nonzero since the coefficient of $xxy$ is one. The six rational points permute the three nonzero vectors of $V$, so fix $z$. But $V^{\otimes3}$ has weights $3,1,-1,-3$ and thus no invariant vectors for the algebraic group. A putative web theorem about all maps commuting with the *finite group* would already have to draw an extra trivalent vertex.

At $q=-1$ we use the displayed quantum formulas, even when a change of conventions could simplify the answer. In particular $K_i$ acts by $(-1)^{d_i\lambda_i}$. The signs in the coproduct therefore matter.

**A practical prescription.** To compute a Hom space, group basis vectors by actual weights. Introduce a matrix on each weight space. Impose commutation with the divided powers of Proposition 2F.1 over a field, or all relevant powers over a ring. Solving for a projection additionally requires a quadratic equation. We shall find a way of postponing that equation.

## Lecture 3. Weyl modules, their duals and the simples

*Three modules with the same highest weight. Sometimes there is only one.*

Start with the natural representation of $\mathrm{SL}_2$ and $x^2=x\otimes x$. Apply the negative divided powers. The resulting lattice $\Delta(2)$ and its contravariant dual $\nabla(2)$ look as follows.

~~~latex
\[
\picqt[.99]{\foreach \x/\y/\a in {0/0/x^2,3/0/{xy+v^{-1}yx},6/0/y^2,0/-2/{(x^2)^*},3/-2/{(xy+v^{-1}yx)^*},6/-2/{(y^2)^*}}
 \node[ip,minimum height=.82cm]at(\x,\y){$\a$};
 \draw[usual,->](.55,0)--node[above]{$1$}(1.65,0);
 \draw[usual,->](4.32,0)--node[above]{$[2]$}(5.48,0);
 \draw[usual,->](.75,-2)--node[below]{$[2]$}(1.45,-2);
 \draw[usual,->](4.56,-2)--node[below]{$1$}(5.27,-2);
 \foreach \x/\a in {0/1,3/{[2]},6/1}\draw[ext,->](\x,-.49)--node[right]{$\a$}(\x,-1.51);
 \node[left]at(-1,0){$\Delta(2)$};\node[left]at(-1,-2){$\nabla(2)$};}
\]
~~~

The horizontal arrows give the action of $F$. Stars denote dual basis vectors. We have omitted the arrows for $E$, $F^{(2)}$ and $E^{(2)}$. After specialisation to a field, the image of the vertical map has dimension three or two according as $[2]\ne0$ or $[2]=0$. In both cases its image is simple.

### 3A. Highest weights before specialisation

#### Definition 3A.1

A *highest weight vector* of weight $\lambda$ is a nonzero vector in $M_\lambda$ killed by every $E_i^{(r)}$, $r>0$. A *highest weight module* is a module generated by such a vector. A module having a highest weight vector need not be a highest weight module.

For dominant $\lambda$ take the generic irreducible highest weight module $V_{\mathbb K}(\lambda)$ with a choice $x_\lambda$ of highest weight vector. Write $U_\mathbb{A}^-$ for the subalgebra generated by the $F_i^{(r)}$ and $U_\mathbb{A}^+$ for the one generated by the $E_i^{(r)}$. We write $U_R^\pm$ for their extensions of scalars to $R$. We use the following integral form of the highest weight theorem.

#### Theorem 3A.2 (Integral highest weight theorem)

The lattice $U^-_\mathbb{A} x_\lambda$ is stable under the integral form, is finite free with free weight spaces and has an $\mathbb{A}$-basis given by the nonzero images of the canonical basis of $U^-_\mathbb{A}$. As a $U^-_\mathbb{A}$-module it has the presentation

$$
U^-_\mathbb{A} x_\lambda\simeq
 U^-_\mathbb{A}\Big/\sum_{i\in I,\ r>\lambda_i} U^-_\mathbb{A} F_i^{(r)}.
$$

Its formal character is the Weyl character $\chi_\lambda$. Its highest weight space is $\mathbb{A} x_\lambda$.

**Reduction to the canonical basis theorem.**

We use the generic highest weight theorem and the canonical basis theorem for the negative half and the highest weight module, including compatibility with the rightmost $i$-strings. In detail, the kernel over $\mathbb K$ is spanned by the union, over $i$, of the canonical basis subsets of right string length at least $\lambda_i+1$. The integral span of the subset for a fixed $i$ is $\sum_{r\ge\lambda_i+1} U^-_\mathbb{A} F_i^{(r)}$ by the divided power string decomposition. Taking the union gives the displayed integral kernel. The surviving images give a basis. Stability follows directly from Corollary 2E.5. The generic character formula computes each weight rank.

∎

Keeping only $F_i^{(\lambda_i+1)}$ in the generator list can spoil the assertion integrally. For $\lambda=0$ even $F^{(2)}$ in rank one would cost us a division by $[2]$.

#### Definition 3A.3

The *Weyl module* and *dual Weyl module* are

$$
\Delta_R(\lambda)=R\otimes_\mathbb{A} U^-_\mathbb{A} x_\lambda,\qquad
 \nabla_R(\lambda)=\mathsf{D}\Delta_R(\lambda).
$$

We write $\Delta_q(\lambda),\nabla_q(\lambda)$ if the field is understood. These are also called *standard* and *costandard* modules, respectively. We omit subscripts when the base ring and parameter are clear.

#### Notation 3A.4

Write $\mathbb{Z}[X]$ for the group ring with basis $e^\nu$ and product $e^\nu e^\eta=e^{\nu+\eta}$. For a field, or for weight spaces of constant rank, the formal character is

$$
\operatorname{ch} M=\sum_{\nu\in X}(\mathrm{rank} M_\nu)e^\nu,\qquad
 \operatorname{ch}\Delta_R(\lambda)=\operatorname{ch}\nabla_R(\lambda)=
 \chi_\lambda=\frac{\sum_{w\in W}(-1)^{\ell(w)} e^{w(\lambda+\rho)-\rho}}
 {\prod_{\alpha>0}(1-e^{-\alpha})}.
$$

Here $\ell(w)$ is Coxeter length. The numerator exponents belong to $X$ even if $\rho$ does not. The quotient is a finite sum in $\mathbb{Z}[X]$. Its coefficient at $\lambda$ is one and its other exponents are strictly lower.

Tensor products multiply characters and short exact sequences add them. The dimension, obtained by summing coefficients, is

**(3A.5)**

$$
\dim\Delta_k(\lambda)=
 \prod_{\alpha>0}
 \frac{\langle\alpha^\vee,\lambda+\rho\rangle}{\langle\alpha^\vee,\rho\rangle}
$$

by the ordinary Weyl dimension formula. Compute this quotient in $\mathbb{Q}$, even in characteristic two. These characters take their values in a group ring over $\mathbb{Z}$. We are counting.

### 3B. Why a highest weight is dominant

There is a pleasantly short argument which includes roots of unity of even order.

#### Lemma 3B.1

Let $M$ have finite support and fix $i$. If $0\ne m\in M_\lambda$ is killed by all $E_i^{(a)}$, $a>0$, then $\lambda_i\ge0$ and $F_i^{(b)}m=0$ for $b>\lambda_i$.

**Proof.**

Let $b$ be largest with $F_i^{(b)}m\ne0$. Evaluate $E_i^{(t)}F_i^{(b+t)}m$ for $t>0$ using (2E.3). This gives

~~~latex
\[
 0=\bkbin{\lambda_i-b}t_{v_i} F_i^{(b)}m .
\]
~~~

If $\lambda_i-b>0$, take $t=\lambda_i-b$. If $\lambda_i-b=-s<0$, a little care is required. Over a field choose a finite place value $t$ larger than $s$ when there are arbitrarily large such places. Then
`$\bkbin{-s}t=(-1)^t\bkbin{s+t-1}t$` is a unit by the digit rule. If the list ends, choose a sufficiently large multiple of the last place so that adding $s-1$ causes no carry, or take any $t$ if $\ell_i=\infty$. This works in every residue field. Hence the ideal of the displayed coefficients, $t>0$, is in no maximal ideal and is the whole ring. Either way we have a contradiction unless $\lambda_i=b$.

∎

#### Remark 3B.2

This proof includes modules with torsion. In fact one can avoid the digit rule entirely by using the generating series for the negative binomials. The divided powers of higher degree matter because a negative integer cannot make *all* the required coefficients vanish.

#### Proposition 3B.3 (Universal property)

For $\lambda\in X^+$ and a module $M$ of finite support, evaluation on the highest weight vector gives an isomorphism

$$
\mathrm{Hom}(\Delta_R(\lambda),M)\xrightarrow{\ \sim\ }
 \{m\in M_\lambda\mid E_i^{(r)}m=0\ \text{for all }i,\ r>0\},
 \qquad f\longmapsto f(x_\lambda).
$$

If no weight of $M$ is strictly greater than $\lambda$, the target is $M_\lambda$.

**Proof.**

The preceding lemma and the presentation in Theorem 3A.2 give the unique map of $U^-_R$-modules. Weights agree. To see commutation with the positive divided powers, move each of them to the right using (2E.3). There it kills the highest weight vector and its prescribed image. The terms with no positive part act by the same negative monomials and weight scalars on both sides.

∎

#### Corollary 3B.4

In the category of finite modules supported on weights not strictly above $\lambda$, $\Delta(\lambda)$ is projective. Over a field $\nabla(\lambda)$ is injective there. In particular, for $M$ in this category

$$
\mathrm{Hom}(M,\nabla(\lambda))\cong (M_\lambda)^* .
$$

The Hom formula also holds over a ring for finite projective weight spaces.

**Proof.**

Taking a weight space is exact by the idempotent decomposition. Apply contravariant duality for the second calculation.

∎

### 3C. Simple heads and simple socles

#### Definition 3C.1

Over a field the *head* of a finite-dimensional module is its largest semisimple quotient. Its *socle* is its largest semisimple submodule. The *radical* is the kernel of the map to the head.

#### Theorem 3C.2

Let $k$ be a field and $\lambda\in X^+$. There is a unique map $c_\lambda\colon\Delta(\lambda)\to\nabla(\lambda)$ taking $x_\lambda$ to its dual basis vector. Its image $L(\lambda)$ is simple. Moreover,

$$
\operatorname{hd}\Delta(\lambda)=L(\lambda)=\operatorname{soc}\nabla(\lambda),
 \qquad \mathsf{D} L(\lambda)\simeq L(\lambda).
$$

As $\lambda$ ranges over $X^+$, the $L(\lambda)$ form a complete set of pairwise nonisomorphic simple modules. Each is absolutely simple, i.e. remains simple after every field extension.

**Proof.**

Any proper submodule of $\Delta(\lambda)$ misses its one-dimensional top weight space. Their sum still misses it, so there is a unique maximal submodule $J$. The universal property gives $c_\lambda$. Its kernel is proper. Conversely, the restriction of $c_\lambda$ to $J$ is zero by Corollary 3B.4, since $J_\lambda=0$. Thus the image is simple. Duality identifies its transpose with the same normalised map, giving the socle and self-duality.

In any simple module take a maximal weight. Its vectors are killed by all positive divided powers. By Lemma 3B.1 the weight is dominant, so the module is a quotient of the corresponding Weyl module. Its unique maximal weight determines the label. Finally the normalised map extends to the normalised map over any larger field, and extension of fields preserves its image.

∎

#### Corollary 3C.3

Over a field,

$$
\mathrm{Hom}(\Delta(\lambda),\nabla(\mu))=
 \begin{cases} k c_\lambda&\lambda=\mu,\\0&\lambda\ne\mu.\end{cases}
$$

Furthermore $\mathrm{End}(\Delta(\lambda))=\mathrm{End}(\nabla(\lambda))=\mathrm{End}(L(\lambda))=k$.

**Proof.**

A nonzero image must have weight $\lambda$ since the source is cyclic. It contains the simple socle of the target, so has weight $\mu$ too. Thus $\lambda\le\mu\le\lambda$. The endomorphism assertions follow from the highest weight line, or duality.

∎

#### Remark 3C.4

The character of every finite-dimensional module over $k$ is $W$-invariant. Indeed, fix $i$ and restrict to the sum of the weight spaces in one coset of $\mathbb{Z}\alpha_i$. The simple composition factors for the rank one action have characters symmetric under $s_i$ by Example 3D.2 below. In particular $W$ preserves the support. For a saturated set $\pi$ of dominant weights we will therefore allow all weights in $W\pi$.

### 3D. The contravariant form

The map $c_\lambda$ defines the *contravariant form* by $(m,n)_\lambda=c_\lambda(m)(n)$. It is symmetric by uniqueness of the normalisation, orthogonal on distinct weight spaces and satisfies

$$
(x_\lambda,x_\lambda)_\lambda=1,\qquad
 (um,n)_\lambda=(m,\tau(u)n)_\lambda .
$$

These formulas construct it over $\mathbb{A}$ by Proposition 3B.3. Reduction gives the normalised form over any field.

#### Algorithm 3D.1

Choose monomials $b_r$ in the negative divided powers such that the vectors $b_r x_\lambda$ span a fixed weight space of $\Delta(\lambda)$. The Gram entry in row $r$ and column $s$ is the coefficient of $x_\lambda$ in $\tau(b_r)b_s x_\lambda$. Use (2E.3) to compute it. Over a field the rank of this matrix is the multiplicity of that weight in $L(\lambda)$.

**Proof.**

The calculation is contravariance. A surjection from the free space on the list onto the given weight space precomposes the form with a surjection and postcomposes it with an injection on the dual side. Neither changes rank.

∎

We can use redundant spanning lists. This observation is useful when the relations among negative monomials are more unpleasant than the form we wish to compute.

#### Example 3D.2 (The whole of rank one)

Identify $X=\mathbb{Z}\omega$ with $\mathbb{Z}$ and put $\alpha=2$. For $n\ge0$ set $u_j=F^{(j)}x_n$, $0\le j\le n$. There is one basis vector of weight $n-2j$, and

~~~latex
\begin{align*}
 F^{(a)}u_j&=\bkbin{a+j}a u_{j+a},&
 E^{(a)}u_j&=\bkbin{n-j+a}a u_{j-a},&
 (u_i,u_j)_n&=\delta_{ij}\bkbin nj.
\end{align*}
~~~

Here $u_j=0$ outside the given interval. The first two assertions follow from Lemma 2E.1 and the presentation. For the last one apply $E^{(j)}$ to $F^{(j)}x_n$. Hence

~~~latex
\[
 \ch L(n)=\sum_{\substack{0\le j\le n\\ \bkbin nj_q\ne0}}e^{n-2j},
 \qquad
 \dim L(n)=\prod_s(n_s+1),
\]
~~~

where $n_s$ are the digits in Corollary 2C.2. This proves the symmetry used above. For $q=2$ in $\mathbb{F}_7$ and $n=25$ the weights are $\pm25,\pm23,\pm19,\pm17$. There are no others.

#### Corollary 3D.3

In rank one, $\Delta(n)$ is simple if and only if every digit below the leading digit of $n$ is maximal in the expansion of Corollary 2C.2. For $n=0$ this condition is vacuous.

**Proof.**

If a lower digit is too small, increase it by one and decrease a higher nonzero digit by one. The new integer $j$ is smaller, but its binomial vanishes. Conversely if all lower digits are maximal, every $0\le j\le n$ passes the digit test.

∎

#### Example 3D.4 (A zero weight space in type $A_2$)

For $\lambda=\omega_1+\omega_2$ the Weyl module has the following weight diagram. Two circles mean multiplicity two.

~~~latex
\[
\picqt[1.06]{\foreach \i in {0,...,5}{
\draw[gray]({60*\i}:1.65)--({60*\i+60}:1.65)({60*\i}:1.65)--(0,0);
\fill[darkspinach]({60*\i}:1.65)circle(.09);}
\filldraw[draw=darkorchid,fill=white,very thick](0,0)circle(.18);
\fill[darkorchid](0,0)circle(.09);
\node[right]at(1.76,0){$\lambda$};\node[left]at(-1.76,0){$-\lambda$};
\node[above]at(.83,1.52){$\alpha_1$};\node[below]at(.83,-1.52){$\alpha_2$};
\node[above]at(-.83,1.52){$-\alpha_2$};\node[below]at(-.83,-1.52){$-\alpha_1$};}
 \qquad
 \begin{gathered}
 b_1=F_1F_2 x_\lambda,\qquad b_2=F_2F_1 x_\lambda,\\
 G_0=\begin{pmatrix}[2]&1\\1&[2]\end{pmatrix},\qquad
 \det G_0=[3].
 \end{gathered}
\]
~~~

Indeed, $E_1F_1F_2x_\lambda=[2]F_2x_\lambda$ while $E_1F_2F_1x_\lambda=F_2x_\lambda$. These two monomials span integrally and are independent generically, giving a basis. Each of the other six weight spaces survives in the simple quotient by Weyl symmetry. Hence the simple module has dimension seven if $[3]_q=0$ and eight otherwise. At $q=1$ the Weyl module consists of the trace-zero matrices with the conjugation action and highest weight vector $e_{13}$. In characteristic three the scalar matrices form the line killed in the simple quotient. Applying the elementary lower root operators gives the two adjacent diagonal differences up to sign and all six matrix units off the diagonal, proving the identification also in characteristic three.

### 3E. Dualising in the other sense

Put $\lambda^*=-w_0\lambda$.

#### Proposition 3E.1

Over a field, the left duals satisfy $L(\lambda)^*\simeq L(\lambda^*)$,
$\Delta(\lambda)^*\simeq\nabla(\lambda^*)$ and
$\nabla(\lambda)^*\simeq\Delta(\lambda^*)$.

**Proof.**

The left dual of a simple module is simple, and the reflection argument gives its highest weight. Consider $\mathsf{D}(\Delta(\lambda)^*)$. Both functors are exact contravariant equivalences. The composite is a covariant equivalence, so it preserves simple heads and carries the head of $\Delta(\lambda)$ to $L(\lambda^*)$. A lift of a generator of this head from its top weight space generates the whole module. Indeed a proper submodule is contained in a maximal one. The character is $\chi_{\lambda^*}$ by the Weyl formula. Apply Proposition 3B.3 and compare dimensions to obtain $\Delta(\lambda^*)$. Apply $\mathsf{D}$, then use the pivotal structure for the last formula.

∎

#### Example 3E.2

For $\mathrm{SL}_N$ we have $\omega_i^*=\omega_{N-i}$. For $\mathrm{GL}_N$ one has instead

$$
(\bigwedge^i V)^*\simeq \bigwedge^{N-i} V\otimes{\det}^{-1}.
$$

We construct the quantum exterior powers in Lecture 10. In pictures a downward $i$-strand can be changed to an upward $(N-i)$-strand for $\mathrm{SL}_N$, with a choice of normalisation. For $\mathrm{GL}_N$ it leaves behind an inverse determinant.

~~~latex
\[
 \picqt{\draw[ext,rd=.54](0,0)--(0,1.8);\node[below]at(0,0){$i$};}
 \qquad\simeq\qquad
 \picqt{\draw[ext,dr=.54](0,0)--(0,1.8);\node[below]at(0,0){$N-i$};
 \draw[det,rd=.54](1.4,0)--(1.4,1.8);\node[below]at(1.4,0){$N$};}.
\]
~~~

### 3F. Minuscule weights

#### Definition 3F.1

A dominant weight $\lambda$ is minuscule if $\langle\alpha^\vee,\lambda\rangle\in\{0,1\}$ for every positive root. We allow the zero weight and central characters.

#### Theorem 3F.2

For a minuscule weight $\lambda$, the Weyl module admits a basis $(x_\mu)_{\mu\in W\lambda}$ of weight vectors with

$$
E_i x_\mu=\begin{cases}x_{\mu+\alpha_i}&\mu_i=-1,\\0&\text{otherwise},\end{cases}\qquad
 F_i x_\mu=\begin{cases}x_{\mu-\alpha_i}&\mu_i=1,\\0&\text{otherwise}.\end{cases}
$$

The divided powers of degree at least two act by zero. In this basis the contravariant form has identity matrix. In particular the Weyl module is simple over every field.

**Proof.**

All simple coroot pairings on the orbit are $0,\pm1$. Make the indicated matrices over $\mathbb K$. For equal indices the commutator follows on each two point string and on each singleton. For $i\ne j$, a nonzero $E_iF_j$ requires $\mu_j=1$ and $\mu_i-a_{ij}=-1$, which forces $a_{ij}=0$, $\mu_i=-1$. Exactly then $F_jE_i$ is nonzero as well, with the same value. Like signs commute on disconnected nodes. In a Serre sum with $1-a_{ij}\ge3$ every term has a square of the repeated generator. For $a_{ij}=-1$ the possible middle term $E_iE_jE_i$ is zero because the $i$-pairing after the first two moves is zero. Likewise for $F$.

The matrices therefore define a module. The orbit graph is connected and each edge is reversible with coefficient one. Any nonzero submodule contains a weight vector and hence everything. The lattice generated by the top contains every basis vector by the same observation, so it is exactly the Weyl lattice. Finally $E_i$ and $F_i$ are transposes.

∎

#### Example 3F.3

For $\mathrm{GL}_N$, $\lambda=(1^a,0^{N-a})$ has orbit the $a$-subsets of $\{1,\ldots,N\}$. The graph for $a=2$, $N=4$ is

~~~latex
\[
 \picqt[1.06]{\foreach \i/\x/\y in {12/0/0,13/1.8/0,14/3.6/.85,23/3.6/-.85,24/5.4/0,34/7.2/0}
 \node[box](v\i)at(\x,\y){$\i$};
 \foreach \i/\j/\a in {12/13/2,13/14/3,13/23/1,14/24/1,23/24/3,24/34/2}
 \draw[usual,->](v\i)--node[above,sloped]{$\scriptstyle F_{\a}$}(v\j);}
\]
~~~

Reversing an arrow gives $E_i$. Choosing a path from $12$ to $24$ amounts to commuting $F_1$ with $F_3$. The arrows already tell us everything about one strand of colour $2$. The normalisation of a fork requires the coproduct as well.

### 3G. Finite truncations

To work in a category with enough projectives, fix a finite saturated set $\pi\subseteq X^+$ and put

$$
\mathcal{S}_R(\pi)=
 \dot{U}_R/\langle1_\nu\mid \nu\notin W\pi\rangle .
$$

This is a generalized quantum Schur algebra. Its identity is the sum of the remaining weight idempotents. Modules for this algebra that are finitely generated over $R$ are precisely the weight modules supported in $W\pi$. Every finite list of finite-dimensional modules fits into such an algebra by Lemma 2A.4 and Weyl symmetry.

#### Theorem 3G.1 (Removing one weight)

Let $\lambda$ be maximal in $\pi$. Put $S=\mathcal{S}_R(\pi)$, $e=1_\lambda$ and $S'=\mathcal{S}_R(\pi\setminus\{\lambda\})$. Then

$$
Se\simeq\Delta_R(\lambda),\quad eSe=Re,\qquad
 0\longrightarrow Se\otimes_R eS\xrightarrow{\ \mathrm{mult}\ }S
       \longrightarrow S'\longrightarrow0 .
$$

The displayed sequence is exact and splits over $R$, and $S$ is free of rank $\sum_{\mu\in\pi}(\dim V_{\mathbb K}(\mu))^2$.

**Proof.**

Work first over $\mathbb{A}$. The algebra $S$ is finite over $\mathbb{A}$ by Corollary 2E.5. Indeed, in a nonzero straightened monomial both the raising and the lowering steps stay in the finite set $W\pi$, so their total degrees are bounded. Every weight of $\Delta(\lambda)$ is in $W\pi$ by Weyl symmetry. On the other hand, no weight in $W\pi$ is strictly above $\lambda$, since the dominant member of a Weyl orbit is above every member. Hence $Se$ and $\Delta(\lambda)$ both represent the functor $M\mapsto M_\lambda$ by Proposition 3B.3. This proves the first two assertions, and applying $\tau$ describes the right ideal $eS$.

We show that the idempotents for the whole orbit $W\lambda$ generate the same ideal. Consider a simple reflection on this orbit, starting at $\nu=w\lambda$ with $\nu_i=r\ge0$. If $r=0$, the reflection fixes $\nu$. If $r>0$, then $w^{-1}\alpha_i>0$. Hence $\nu+a\alpha_i$ lies outside $W\pi$ for $a>0$, since applying $w^{-1}$ would give a weight strictly above $\lambda$. Now (2E.3) and its reverse at the reflected weight give

$$
E_i^{(r)}F_i^{(r)}1_\nu=1_\nu,\qquad
 F_i^{(r)}E_i^{(r)}1_{s_i\nu}=1_{s_i\nu}.
$$

Thus the two idempotents generate the same ideal, and the simple reflections generate $W$. The quotient by $SeS$ is therefore $S'$.

Finally multiplication is injective. Its source is free, so check over $\mathbb K$. Acting on $V_{\mathbb K}(\lambda)$ the two factors are the column and row spaces of all maps from and to its highest weight line, also called its *top line*. For the row space this follows from the nondegenerate contravariant form of the generic simple. Their products are all matrix units and are independent for dual choices of bases. Thus the kernel is zero. By induction $S'$ is free, so the sequence splits over $\mathbb{A}$. This proves the rank formula and permits arbitrary base change, since the quotient by the weight relations commutes with base change.

∎

#### Remark 3G.2

The argument also proves finiteness without a dimension estimate for a presentation by generators. We shall use the exact sequence itself.

#### Example 3G.3

For $\mathrm{SL}_2$ and $\pi=\{0,2\}$ the dimensions in the sequence are $9,10,1$. In characteristic two at $q=1$ the ideal still has dimension nine. The multiplication in the ideal uses the degenerate matrix $\mathrm{diag}(1,0,1)$, since $eS\otimes_R Se\to eSe$ pairs a row with a column by the Weyl form. Dimension nine alone is a poor reason to write down a matrix algebra.

### 3H. A wall picture

Linkage gives a necessary condition for a composition factor to occur. We record the cases needed for the picture below. The web equivalences do not use linkage.

#### Theorem 3H.1 (Linkage principle, special cases)

Let the root datum be simply connected of type $A$. Assume either $q=1$ with $\ell=p<\infty$, or $k=\mathbb{C}$ with $q$ a primitive root of unity of odd order $\ell>1$. If $L(\mu)$ is a composition factor of $\Delta(\lambda)$, then

$$
\mu\in(W\ltimes\ell Q)\boldsymbol{\cdot}\lambda,\qquad \mu\le\lambda,\qquad
 w\boldsymbol{\cdot}\lambda=w(\lambda+\rho)-\rho .
$$

The affine group acts on $\lambda+\rho$ before subtracting $\rho$.

**Reduction to linkage.**

Use the linkage principle for algebraic groups or the quantum strong linkage principle. In the quantum case $q^2$ has order $\ell$ because the order of $q$ is odd. The dominance inequality follows from the weights of $\Delta(\lambda)$.

∎

For $A_2$ draw the coordinates $x=\lambda_1+1$, $y=\lambda_2+1$ obliquely. The lines are $x=m\ell$, $y=m\ell$, $x+y=m\ell$ for $m\in\mathbb{Z}$. At $\ell=3$ the reflection in $x+y=3$ interchanges $(1,1)$ and $(2,2)$ in shifted coordinates.

~~~latex
\[
 \picqt[.95]{\begin{scope}[x={(.87cm,0cm)},y={(.435cm,.75344cm)}]
 \fill[cream](0,0)--(3,0)--(0,3)--cycle;
 \fill[orchid!10](3,0)--(3,3)--(0,3)--cycle;
 \foreach \x in {0,3,6}{\draw[usual](\x,0)--(\x,6-\x) (0,\x)--(6-\x,\x) (\x,0)--(0,\x);}
 \foreach \x in {0,...,6}\foreach \y in {0,...,6}{\ifnum\numexpr\x+\y\relax<7
 \fill[black!65](\x,\y)circle(.049);\fi}
 \draw[<->,very thick,darkorchid](1,1)--(2,2);
 \fill[darkorchid](1,1)circle(.097)(2,2)circle(.097);
 \node[below]at(1,.93){$0$};\node[right]at(2.1,2){$\omega_1+\omega_2$};
 \node[right]at(6,0){$x$};\node[above]at(0,6){$y$};
 \node[below]at(3,0){$3$};\node[left]at(0,3){$3$};
 \end{scope}}
\]
~~~

So the trivial module is allowed in $\Delta(\omega_1+\omega_2)$. It occurs by the matrix in Example 3D.4. The picture gave us permission. The matrix did the work.

#### Exercise 3H.2

For $\mathrm{SL}_2$, $q=2$ in $\mathbb{F}_7$, determine all simple Weyl modules with $0\le n\le25$. Then determine the dimensions of the simple modules for the three weights $19,20,21$.

**Answer.**

The labels are $0,1,2,5,8,11,14,17,20$. The dimensions in question are $14,21,2$. In particular a larger highest weight need not mean more room in the module.

∎

## Lecture 4. Filtrations and indecomposable tilting modules

*Two flags, usually on opposite sides of the page.*

Take $V=kx\oplus ky$ for $\mathrm{SL}_2$, $q=1$ and $\operatorname{char} k=2$. The two filtrations of $V\otimes V$ in the following picture are the prototype for this lecture. The labels on the right of each level give the successive quotients.

~~~latex
\[
 \picqt[.92]{
 \foreach \x in {0,6.2}{
 \draw[thick,rounded corners,fill=cream!60](\x,0)rectangle+ (2.25,3.6);
 \node at(\x+1.125,4.13){$V\otimes V$};}
 \filldraw[draw=darkspinach,thick,fill=spinach!16,rounded corners](0,0)rectangle(2.25,2.7);
 \filldraw[draw=darkorchid,thick,fill=orchid!13,rounded corners](6.2,0)rectangle(8.45,.9);
 \node at(1.125,.55){$xy+yx$};
 \node at(1.125,1.35){$yy$};\node at(1.125,2.15){$xx$};
 \node at(7.325,.45){$xy+yx$};
 \node at(7.325,1.4){$yy$};\node at(7.325,2.1){$xx$};
 \foreach \x in {1.125,7.325}\node at(\x,3.15){$xy$};
 \foreach \x/\y/\h/\t in {2.4/0/2.7/{\Delta(2)},2.4/2.7/.9/{\Delta(0)},8.6/0/.9/{\nabla(0)},8.6/.9/2.7/{\nabla(2)}}{
 \draw[decorate,decoration={brace,amplitude=4pt}](\x,\y+\h)--(\x,\y)node[midway,right=.16cm]{$\t$};}}
\]
~~~

The green submodule is generated by $xx$ under the divided powers. The purple submodule is the invariant line. The quotient by the purple line is the ordinary symmetric square. The two filtrations need not agree. We have even less reason to expect them to split.

### 4A. Three full subcategories

#### Definition 4A.1

A *Weyl filtration* of a module $M$ is a filtration by submodules

$$
0=M_0\subset M_1\subset\cdots\subset M_s=M,\qquad
 M_j/M_{j-1}\cong\Delta(\lambda^{(j)}),\qquad \lambda^{(j)}\in X^+.
$$

Define a *dual Weyl filtration* similarly using $\nabla$ in place of $\Delta$. Call the corresponding full subcategories $\mathcal F(\Delta)$ and $\mathcal F(\nabla)$. The latter filtrations are also called good filtrations. A *tilting module* is an object of

$$
\mathbf{Tilt}_{k,q}=\mathcal F(\Delta)\cap\mathcal F(\nabla).
$$

We write $\mathbf{Tilt}_q$ when $k$ is clear. The filtrations are not part of the data.

Unless otherwise specified, we work over an arbitrary field until Lecture 6. We also call a filtration a *flag* and its successive quotients *sections*. Write $(M:\Delta(\lambda))$ for the number of sections isomorphic to $\Delta(\lambda)$ in a Weyl filtration of $M$, and similarly for $\nabla$.

#### Lemma 4A.2

The filtration multiplicities are independent of the chosen filtration. For each tilting module $T$,

$$
(T:\Delta(\lambda))=(T:\nabla(\lambda)).
$$

Both filtration categories are closed under extensions. The two dualities $(-)^*$ and $\mathsf{D}$ interchange the two categories.

**Proof.**

The coefficients of a character in the $\chi_\lambda$ are unique by triangularity. They give the indicated numbers. To filter an extension, first filter its submodule and then take inverse images of the filtration in the quotient. For duality, reverse the flags and use Proposition 3E.1 and Definition 2H.3.

∎

#### Warning 4A.3

An expression of the character as a nonnegative sum of Weyl characters does not supply either filtration. For instance $\Delta(2)$, $\nabla(2)$ and $L(2)\oplus L(0)$ have the same character in the opening example. A filtration with character $\chi_2$ would have to consist of one section. Only the first module has a Weyl filtration, and only the second has a dual Weyl filtration.

### 4B. Deleting maximal weights in Ext

We write $\mathrm{Ext}^j(M,N)$ with the convention that $\mathrm{Ext}^1(M,N)$ classifies extensions $0\to N\to X\to M\to0$.

#### Lemma 4B.1

Let $S,e,S'$ be as in Theorem 3G.1 and let $M,N$ be $S'$-modules. Restriction of scalars along $S\to S'$ induces natural isomorphisms

$$
\mathrm{Ext}^j_{S'}(M,N)\simeq\mathrm{Ext}^j_S(M,N)\qquad(j\ge0).
$$

This holds over an arbitrary commutative base.

**Proof.**

The sequence of Theorem 3G.1 is a projective resolution of $S'$ as a right $S$-module, since $Se$ is free over the base and $eS$ is projective on the right. Tensor with $M$. The left term becomes $Se\otimes_R eM=0$, so $\mathrm{Tor}_j^S(S',M)=0$ for $j>0$. Thus $S'\otimes_S P_\bullet$ is a projective resolution over $S'$ for any projective resolution $P_\bullet$ of $M$ over $S$. Use the adjunction
$\mathrm{Hom}_{S'}(S'\otimes_S P,N)=\mathrm{Hom}_S(P,N)$ term by term.

∎

Repeated deletion proves that we can compute Ext in any sufficiently large finite saturated set. For the full category over a field the same statement follows by the Yoneda description. Each extension and each finite chain witnessing equality of extensions involves finitely many finite-dimensional modules. They fit into a common larger truncation. Thus there is no ambiguity in the notation $\mathrm{Ext}^j$.

#### Proposition 4B.2 (Orthogonality)

For all dominant $\lambda,\mu$,

$$
\mathrm{Ext}^j(\Delta(\lambda),\nabla(\mu))=
 \begin{cases}
 k & j=0,\ \lambda=\mu,\\
 0 & \text{otherwise}.
 \end{cases}
$$

**Proof.**

For $j=0$ use Corollary 3C.3. Delete all labels except those at most $\lambda$ or at most $\mu$. Either $\lambda$ is maximal, so that the first argument is projective, or $\mu$ is maximal, so the second is injective. This works also for incomparable weights, when we get both.

∎

#### Theorem 4B.3 (The Hom formula)

If $M\in\mathcal F(\Delta)$ and $N\in\mathcal F(\nabla)$, then

$$
\mathrm{Ext}^j(M,N)=0\quad(j>0),\qquad
 \dim_k\mathrm{Hom}(M,N)=\sum_{\lambda\in X^+}
 (M:\Delta(\lambda))(N:\nabla(\lambda)).
$$

The two multiplicities in the sum are
$\dim\mathrm{Hom}(M,\nabla(\lambda))$ and $\dim\mathrm{Hom}(\Delta(\lambda),N)$, respectively.

**Proof.**

For one Weyl module in the first argument, induct on a dual Weyl filtration in the second. The long exact sequence gives both the vanishing and a short exact sequence on Hom. Repeat in the first argument.

∎

**For webs.** The characters of two tilting modules determine the dimension of the space of intertwiners, even when we do not know the dimensions of the indecomposable summands.

#### Example 4B.4

In rank one put $V=\Delta(1)$. Using closure under tensor products, proved in Theorem 4F.4 below, we obtain

$$
\begin{array}{c|rrrrr|r}
 n&\chi_0&\chi_1&\chi_2&\chi_3&\chi_4&\dim\mathrm{End}(V^{\otimes n})\\\hline
 0&1&&&&&1\\
 1&&1&&&&1\\
 2&1&&1&&&2\\
 3&&2&&1&&5\\
 4&2&&3&&1&14
 \end{array}
$$

The entries under $\chi_j$ are the coefficients in the character of $V^{\otimes n}$. The last column is the sum of their squares. For maps between different powers, take the scalar product of two rows. For instance $\dim\mathrm{Hom}(V^{\otimes2},V^{\otimes4})=2+3=5$. This gives us a good excuse to draw five diagrams.

### 4C. The Ext test

#### Theorem 4C.1

For a finite-dimensional module $M$ the following are equivalent.

**(a)** $M$ admits a Weyl filtration.

**(b)** $\mathrm{Ext}^j(M,\nabla(\mu))=0$ for every $\mu$ and all $j>0$.

**(c)** $\mathrm{Ext}^1(M,\nabla(\mu))=0$ for every $\mu$.

Dually $M$ admits a dual Weyl filtration if and only if $\mathrm{Ext}^1(\Delta(\mu),M)=0$ for all $\mu$. In either test it suffices to take $\mu$ in a finite saturated set containing the dominant weights of $M$.

**Proof.**

The forward implications follow from Theorem 4B.3. For the converse take a maximal $\lambda$ in a finite saturated set $\pi$ supporting $M$. In the algebra $S=\mathcal{S}_k(\pi)$ put $e=1_\lambda$. Write $K,I,Q$ for the kernel, image and cokernel of the evaluation map $P\to M$.

~~~latex
\[
 \begin{tikzcd}[column sep=large,row sep=1.4em]
 K\arrow[r,hook]&P=\Delta(\lambda)\otimes_k eM\arrow[r,two heads,"\ a\ "]&
 I\arrow[r,hook]& M\arrow[r,two heads]& Q\\
 && SeM\arrow[u,equal]&&
 \end{tikzcd}
\]
~~~

The map to $M$ is $se\otimes m\mapsto sm$. Applying $e$ gives the identity on $eM$. Thus $K$ and $Q$ belong to the smaller category with $\lambda$ deleted. We want $K=0$, and a Weyl filtration on $Q$.

Take $N=\nabla(\mu)$ with $\mu$ in the smaller set. Then $\mathrm{Hom}(I,N)=0$ since $I$ is generated by its $\lambda$-space. Therefore

$$
\mathrm{Ext}^1(Q,N)\hookrightarrow\mathrm{Ext}^1(M,N)=0 .
$$

By Lemma 4B.1 and induction $Q$ has a Weyl filtration. In particular $\mathrm{Ext}^2(Q,N)=0$. Now

$$
0=\mathrm{Ext}^1(M,N)\longrightarrow\mathrm{Ext}^1(I,N)
    \longrightarrow\mathrm{Ext}^2(Q,N)=0 .
$$

Apply $\mathrm{Hom}(-,N)$ to the left hand short exact sequence. Since $\mathrm{Hom}(P,N)=0$ too, it follows that $\mathrm{Hom}(K,N)=0$. A nonzero $K$ has a simple quotient, and this quotient embeds in a costandard module of the smaller category. Hence $K=0$. The module $M$ is now an extension of $Q$ by $P$ as required. Apply $\mathsf{D}$ for the dual assertion.

∎

#### Corollary 4C.2

The categories $\mathcal F(\Delta)$, $\mathcal F(\nabla)$ and $\mathbf{Tilt}_{k,q}$ are closed under finite sums and direct summands. If $M$ is Weyl filtered and $\lambda$ is a maximal dominant weight of $M$, the canonical evaluation

$$
\Delta(\lambda)\otimes_k M_\lambda\longrightarrow M
$$

is injective with Weyl filtered cokernel. Dually, if $N$ has a dual Weyl filtration and $\lambda$ is a maximal dominant weight of $N$, then $N$ surjects onto $\nabla(\lambda)\otimes_k N_\lambda$ with dual Weyl filtered kernel.

**Proof.**

Use additivity of $\mathrm{Ext}^1$ and the proof just given, taking the downward closure of the dominant support. The zero space can be used for an absent maximal label.

∎

#### Remark 4C.3

The evaluation submodule is independent of the chosen flag. Iterating this construction in an order taking maximal labels first gives a filtration with whole multiplicity spaces as sections. A basis in each multiplicity space refines it to an ordinary Weyl filtration. The order is worth remembering. Maximal standards go *at the bottom* of the filtration, maximal costandards at the top.

### 4D. Building a tilting module

There is a quick construction which proves existence without assuming that any particular tensor product is tilting.

#### Lemma 4D.1

If $\mathrm{Ext}^1(\Delta(\nu),\Delta(\mu))\ne0$, then $\nu<\mu$.

**Proof.**

Otherwise $\nu$ is maximal in the union of the two downward closures, so $\Delta(\nu)$ is projective there.

∎

#### Definition 4D.2 (Universal extension)

For a module $M$ choose a basis $\xi_1,\ldots,\xi_d$ of $\mathrm{Ext}^1(\Delta(\mu),M)$. Realise the class with these components as

**(4D.3)**

$$
0\longrightarrow M\longrightarrow M'\longrightarrow
           \Delta(\mu)^{\oplus d}\longrightarrow0 .
$$

Pulling back along the $j$th inclusion gives the extension $\xi_j$. For $d=0$ set $M'=M$.

#### Proposition 4D.4

For each dominant $\lambda$ there is a tilting module $H$ in an exact sequence

$$
0\longrightarrow\Delta(\lambda)\longrightarrow H\longrightarrow B\longrightarrow0
$$

where $B$ admits a Weyl filtration with all labels strictly smaller than $\lambda$.

**Proof.**

Start with $\Delta(\lambda)$ and process all strictly lower dominant weights, maximal remaining ones first. At $\mu$ use (4D.3). In the long exact sequence for $\mathrm{Hom}(\Delta(\mu),-)$ the connecting map

$$
\mathrm{Hom}(\Delta(\mu),\Delta(\mu)^{\oplus d})\longrightarrow
            \mathrm{Ext}^1(\Delta(\mu),M)
$$

is onto by choice, and $\mathrm{Ext}^1(\Delta(\mu),\Delta(\mu))=0$. Hence $\mathrm{Ext}^1(\Delta(\mu),M')=0$. For an earlier $\nu$ no new extension is introduced by Lemma 4D.1. The same reasoning includes the initial label $\lambda$. All modules built this way have Weyl filtrations. The final module has a dual Weyl filtration by Theorem 4C.1.

∎

#### Example 4D.5

For $\lambda=2$ in the opening example only the label $0$ is processed. The extension

$$
0\to\Delta(2)\to V\otimes V\to k\to0
$$

is nonsplit, since the invariant line lies in $\Delta(2)$. Its middle term has a dual Weyl filtration by the picture, so the connecting map from $\mathrm{End}(k)$ is onto. Thus it is exactly the universal extension.

### 4E. Uniqueness and absolute indecomposability

#### Theorem 4E.1 (Classification)

For every dominant weight $\lambda$ there is an indecomposable tilting module $T(\lambda)$, unique up to isomorphism, with all weights at most $\lambda$ and a one-dimensional $\lambda$-weight space. All indecomposable tilting modules arise in this way. There are maps

**(4E.2)**

$$
\Delta(\lambda)\xrightarrow{\ \iota_\lambda\ }T(\lambda)
      \xrightarrow{\ \pi_\lambda\ }\nabla(\lambda),\qquad
 \pi_\lambda\iota_\lambda=c_\lambda
$$

such that $\operatorname{coker}\iota_\lambda$ has a Weyl filtration and $\ker\pi_\lambda$ has a dual Weyl filtration. All labels in these filtrations are strictly smaller than $\lambda$. Moreover

$$
\mathsf{D} T(\lambda)\simeq T(\lambda),\qquad T(\lambda)^*\simeq T(\lambda^*).
$$

**Proof.**

Decompose the module $H$ above. There is exactly one summand with nonzero $\lambda$-weight space. Call it $T$. It is tilting by Corollary 4C.2. That corollary also gives both maps, which we normalise on the top line.

Let $U$ be any indecomposable tilting module. Take a maximal weight $\lambda$ of $U$ and use the module $T$ just constructed for that label. Choose $u\in U_\lambda$ and $f\in (U_\lambda)^*$ with $f(u)=1$. They give maps $\Delta(\lambda)\to U$ and $U\to\nabla(\lambda)$. Both dashed arrows exist in

~~~latex
\[
\begin{tikzcd}[column sep=large]
 \Delta(\lambda)\arrow[r,hook,"\iota_\lambda"]\arrow[d,"u"']&
 T\arrow[dl,dashed,"a"]&&
 T\arrow[r,two heads,"\pi_\lambda"]&\nabla(\lambda)\\
 U&&&U\arrow[u,dashed,"b"]\arrow[ur,"f"']&
\end{tikzcd}
\]
~~~

by Theorem 4B.3 applied to the cokernel and kernel in (4E.2). The endomorphism $ba$ acts as identity on the top line of $T$. It cannot be nilpotent and is therefore invertible by the proof of Proposition 1E.1. This splits $T$ off $U$, so $U\simeq T$. Notice that we did not assume that $U$ had a unique maximal weight or that its multiplicity was one. Both assertions have now been proved. Dualise and use uniqueness for the last formulas.

∎

#### Corollary 4E.3

The action on the highest weight line induces an isomorphism

$$
\mathrm{End}(T(\lambda))/\operatorname{rad}\mathrm{End}(T(\lambda))\simeq k .
$$

For every extension $K/k$ one has $K\otimes_k T_k(\lambda)\simeq T_K(\lambda)$.

**Proof.**

A nonunit is nilpotent and hence acts by zero on the highest weight line. Conversely an endomorphism killing that line cannot be a unit. This identifies the radical. Extension of fields commutes with Hom by flatness applied to the finite system of linear equations for a map. The extended radical is nilpotent, since the radical of a finite-dimensional algebra is nilpotent, and the quotient by it is $K$. Thus the extended endomorphism algebra is local. Both flags extend, and the top line is still a line.

∎

In particular, the indecomposable tilting modules remain indecomposable over any extension field. This is what *absolutely indecomposable* means.

#### Corollary 4E.4

For each dominant weight $\lambda$ the following are equivalent.

**(a)** $\Delta(\lambda)$ is tilting.

**(b)** $c_\lambda$ is an isomorphism.

**(c)** $\Delta(\lambda)$ is simple.

**(d)** $L(\lambda)$ is tilting.

In this case $\Delta(\lambda)\cong L(\lambda)\cong T(\lambda)\cong\nabla(\lambda)$.

**Proof.**

If $\Delta(\lambda)$ is tilting its dual Weyl filtration has just one section by its character. Its isomorphism to $\nabla(\lambda)$ is a nonzero multiple of $c_\lambda$. Theorem 3C.2 gives the equivalence of the next two assertions and simplicity implies the last. A simple with a Weyl filtration is a single Weyl module, necessarily of its own highest weight.

∎

### 4F. Tensor products of Weyl modules

We first prove the tensor product theorem when one factor is minuscule. In this case the proof also gives the labels of all sections.

#### Lemma 4F.1

Let $D=\Delta_R(\lambda)$ and suppose $M$ has a weight basis $m_1,\ldots,m_s$ ordered so that larger weights come first. Let $H_j$ be the submodule of $D\otimes M$ generated by $x_\lambda\otimes m_t$ for $1\le t\le j$. Then $H_s=D\otimes M$ and

$$
H_j/H_{j-1}\text{ is a quotient of }\Delta_R(\lambda+\mathrm{wt} m_j)
$$

if this weight is dominant, and zero otherwise.

**Proof.**

Modulo the earlier generators each proposed generator is a highest weight vector or zero by (2G.3). Use Lemma 3B.1 and Proposition 3B.3. To prove exhaustion, suppose $u\otimes M\subseteq H_s$ for $u$ a negative monomial applied to $x_\lambda$. Apply $\Delta F_i^{(r)}$. All terms except $a=r$ in (2G.4) lie in $H_s$ by induction on the total degree of the next monomial. The remaining term is $F_i^{(r)}u\otimes K_i^{-r}m$. The torus element is invertible. Start with degree zero.

∎

#### Theorem 4F.2 (Minuscule tensor rule)

Let $\lambda$ be dominant and $\eta$ minuscule. Over any commutative $\mathbb{A}$-algebra, the tensor product $\Delta(\lambda)\otimes\Delta(\eta)$ has a Weyl filtration. Its sections, each occurring once, have labels

$$
\lambda+\nu,\qquad \nu\in W\eta,\quad\lambda+\nu\in X^+.
$$

The same filtration multiplicities hold for $\Delta(\eta)\otimes\Delta(\lambda)$.

**Proof.**

Work over $\mathbb{A}$. Since $\sum_{\nu\in W\eta}e^\nu$ is invariant, multiply the Weyl numerator for $\lambda$ by this sum and change $\nu$ to $w\nu$ in the term indexed by $w$. One gets a sum of Weyl numerators with parameters $\lambda+\nu$. When $\lambda+\nu$ is not dominant, some coordinate is $-1$, by minusculeness. Thus $\lambda+\nu+\rho$ is fixed by a simple reflection, and its alternating sum cancels. We obtain

$$
\chi_\lambda\chi_\eta=\sum_{\substack{\nu\in W\eta\\\lambda+\nu\in X^+}}\chi_{\lambda+\nu}.
$$

Consequently every surjection of Lemma 4F.1 for a dominant label is an isomorphism over $\mathbb K$ by dimension. Its kernel over $\mathbb{A}$ lies in a free module, hence is zero. All sections are free, so the filtration survives arbitrary base change. For $\Delta(\eta)\otimes\Delta(\lambda)$ filter by $m_t\otimes x_\lambda$. This time the term with $b=r$ in (2G.4) proves exhaustion.

∎

#### Example 4F.3

For $\mathrm{GL}_N$ the rule adds one box in each of $a$ distinct rows of a partition. Here is multiplication by the second exterior power for $(2,1)$ in rank three.

~~~latex
\[
 \picqt[.74]{\foreach \j/\x in {1/0,2/3.6,3/7.2}{
 \begin{scope}[xshift=\x cm]
 \foreach \s/\t in {0/0,1/0,0/-1}\draw[thick,fill=cream](.64*\s,.64*\t)rectangle+(.64,.64);
 \foreach \i/\s/\t in {3/2/0,2/1/-1,1/0/-2}{
 \ifnum\i=\j\relax\else\draw[thick,fill=spinach!28](.64*\s,.64*\t)rectangle+(.64,.64);\fi}
 \end{scope}}
 \node at(2.57,-.26){$+$};\node at(6.17,-.26){$+$};}
\]
~~~

The plus signs are in the character ring. Drawing a direct sum sign between modules on the strength of this picture would be premature.

#### Theorem 4F.4 (Tensor filtration theorem)

For arbitrary dominant $\lambda,\eta$ the product $\Delta_\mathbb{A}(\lambda)\otimes_\mathbb{A}\Delta_\mathbb{A}(\eta)$ has a Weyl filtration with free sections. The statement specialises to every commutative $\mathbb{A}$-algebra. Over a field each of $\mathcal F(\Delta),\mathcal F(\nabla)$ and $\mathbf{Tilt}_{k,q}$ is closed under tensor products.

**Proof using the based module theorem.**

We need two facts about based modules. These are generic modules equipped with a basis compatible with the integral form, the bar involution and the crystal structure.

**(a)** The highest weight modules with their canonical bases are based modules. Their tensor product is again a based module, and its canonical basis spans the tensor product of their integral lattices.

**(b)** For a maximal constituent weight, the corresponding highest isotypic part of a finite based module is based, the quotient is based, and the integral layer is a sum of the canonical highest weight lattices.

Remove maximal constituents successively. This gives the desired filtration, and the freeness of the layers proves the specialisation assertion. Over a field, tensor the two flags and refine each quotient using the result for the sections. Apply Lemma 2H.4 for the costandard assertion. Taking the intersection proves the last claim.

∎

#### Remark 4F.5

In Lemma 4F.1 the character argument can fail badly without the minuscule hypothesis. For $\lambda=0$ and $\eta=2$ in rank one it proposes a possible standard quotient of weight zero after the first section has already used up the whole module. The weight $-2$ produces a negative term in the formal alternation which cancels the extra proposal.

### 4G. Maps through one indecomposable

#### Lemma 4G.1 (Lifting)

If $M$ has a Weyl filtration and $N$ a dual Weyl filtration, both maps

$$
\mathrm{Hom}(M,T(\lambda))\longrightarrow\mathrm{Hom}(M,\nabla(\lambda)),
 \qquad
 \mathrm{Hom}(T(\lambda),N)\longrightarrow\mathrm{Hom}(\Delta(\lambda),N)
$$

given by composition with $\pi_\lambda$ and $\iota_\lambda$, respectively, are surjective.

**Proof.**

The obstructions are $\mathrm{Ext}^1(M,\ker\pi_\lambda)$ and $\mathrm{Ext}^1(\operatorname{coker}\iota_\lambda,N)$. Both vanish by Theorem 4B.3.

∎

Fix bases $f_s^\lambda$ of $\mathrm{Hom}(M,\nabla(\lambda))$ and $g_t^\lambda$ of $\mathrm{Hom}(\Delta(\lambda),N)$. Choose lifts $\bar f_s^\lambda,\bar g_t^\lambda$ as in the lemma. Each composite passes through $T(\lambda)$. In Lecture 11 we will draw such composites as *double ladders*.

~~~latex
\[
 \picqt[.95]{\draw[usual](0,0)--(0,3.45);
 \node[below]at(0,0){$M$};\node[above]at(0,3.45){$N$};
 \node[box,minimum width=1.55cm]at(0,.75){$\bar f_s^\lambda$};
 \node[box,minimum width=1.55cm]at(0,2.7){$\bar g_t^\lambda$};
 \node[right]at(0,1.72){$T(\lambda)$};
 \draw[dashed,darkorchid](-2,1.35)--(2,1.35);
 \node[right,darkorchid]at(2.1,1.35){cut here};}
 \qquad
 C_{ts}^\lambda=\bar g_t^\lambda\bar f_s^\lambda .
\]
~~~

#### Theorem 4G.2 (A basis of maps)

For $M\in\mathcal F(\Delta)$ and $N\in\mathcal F(\nabla)$, the composites $C_{ts}^\lambda$ form a basis of $\mathrm{Hom}(M,N)$. Changing a lift alters $C_{ts}^\lambda$ by a linear combination of basis elements with labels strictly smaller than $\lambda$.

**Proof.**

Order the labels in a Weyl filtration of $M$ by taking maximal ones first. Use the filtration from Corollary 4C.2. At a maximal label $\eta$ the restriction map

$$
\mathrm{Hom}(M,N)\to\mathrm{Hom}(\Delta(\eta)\otimes M_\eta,N)
$$

is surjective by Theorem 4B.3 on the cokernel of the inclusion. Products for other labels restrict to zero, since no such $T(\lambda)$ has weight $\eta$. For $\eta$ the restriction is exactly the tensor product of the basis of $(M_\eta)^*$ with the chosen basis of $\mathrm{Hom}(\Delta(\eta),N)$. Indeed the top value fixes the entire map on a standard. These products therefore give a basis on restriction. All other first halves factor through the quotient by the evaluation submodule, and give precisely the same construction there. Induct.

If two choices of $\bar f$ differ, their difference factors through $\ker\pi_\lambda$, and if two choices of $\bar g$ differ, the difference factors through $\operatorname{coker}\iota_\lambda$. Both intermediate modules have all weights strictly below $\lambda$. To see what this implies for the expansion, remove first all labels of $M$ outside the strictly lower ideal. On each such section the map to the intermediate module vanishes, so the preceding restriction argument gives coefficient zero throughout.

∎

#### Corollary 4G.3

Modulo the span of products of strictly lower labels, postcomposition operates on the $g$ index by its matrix on $\mathrm{Hom}(\Delta(\lambda),N)$. Precomposition operates on the $f$ index by its matrix on $\mathrm{Hom}(M,\nabla(\lambda))$.

**Proof.**

Compose the indicated lift, expand its restriction or projection in the given basis, and use independence of lifts modulo lower labels.

∎

This describes composition modulo lower labels, one of the conditions for a cellular basis. Another condition is an anti-involution interchanging the two indices.

#### Warning 4G.4

Duality takes $\mathrm{End}(T)$ to $\mathrm{End}(\mathsf{D} T)$. To return one has to choose an isomorphism $T\to\mathsf{D} T$. For two copies of the trivial module such a choice is an invertible matrix $B$ and the resulting anti-automorphism is

$$
a\longmapsto B^{-1}a^{\mathsf t} B,\qquad
 a\longmapsto (B^{-1}B^{\mathsf t})a(B^{-1}B^{\mathsf t})^{-1}
 \quad\text{after applying it twice.}
$$

For $B=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ the second map is not the identity. A symmetric identification suffices, with $\pi_\lambda$ dual to $\iota_\lambda$ and the bases and lifts chosen in pairs. In an explicit web category one can instead verify reflection directly on a presentation and on the chosen basis.

### 4H. A rank is a multiplicity

#### Definition 4H.1

For a tilting module $T$ and dominant $\lambda$ form the pairing

**(4H.2)**

$$
\mathrm{Hom}(T,\nabla(\lambda))\times\mathrm{Hom}(\Delta(\lambda),T)
 \longrightarrow k,\qquad fg=\langle f,g\rangle_\lambda c_\lambda .
$$

This is the *local intersection form*, also called the *cell pairing*, at $\lambda$.

#### Theorem 4H.3

The multiplicity $[T:T(\lambda)]_\oplus$ of $T(\lambda)$ as a direct summand of $T$ is the rank of (4H.2). The matrix of this pairing is square of size $(T:\Delta(\lambda))$.

**Proof.**

The size follows from Theorem 4B.3. The pairing is an orthogonal sum for a direct sum of modules, pairing each projection side with its own inclusion side. On $T(\lambda)$ it has the one by one matrix $(1)$ by (4E.2). Suppose $fg\ne0$ on $T(\mu)$. Lift the two maps using Lemma 4G.1 to form

$$
T(\lambda)\xrightarrow{\bar g}T(\mu)
 \xrightarrow{\bar f}T(\lambda).
$$

The composite acts by a nonzero scalar on the highest weight line. It is invertible by Corollary 4E.3. Thus $T(\lambda)$ splits off $T(\mu)$, forcing $\mu=\lambda$. All other blocks vanish.

∎

#### Corollary 4H.4

For a tilting module $T$, the quotient of $\mathrm{End}(T)$ by its Jacobson radical is a product of full matrix algebras over $k$. Their sizes are the nonzero ranks of (4H.2) as $\lambda$ varies.

**Proof.**

Use a decomposition into indecomposables. On each isomorphism class retain the diagonal block and reduce its entries modulo the radical of the indecomposable endomorphism ring. By Corollary 4E.3 this gives matrices over $k$. Cross terms factoring through a nonisomorphic indecomposable cannot be units, so the resulting surjection is multiplicative. To see its kernel lies in the radical, take any matrix $a$ in the kernel. In $1-a$ every individual diagonal entry is invertible. Use one such entry as pivot and clear its row and column. The smaller matrix is again identity modulo the same kernel, by the cross term observation. Induction proves $1-a$ invertible. The criterion applies also to every multiple of $a$. The target is semisimple, giving equality.

∎

#### Remark 4H.5

One can use spanning lists on either side of the form and still take its rank. Redundancies add zero directions. This is a useful excuse for avoiding a basis theorem when all we need is a single multiplicity.

### 4I. Filling the box from Lecture 1

We promised an answer in characteristic two. While we are at it let us vary the rank. Take $q=1$, $V=k^N$, $N\ge3$ and

$$
W=V\otimes V^*\otimes V\quad \text{for }\mathrm{SL}_N.
$$

For $N=3$ identify the middle letter with $\bigwedge^2 V$ by a volume form. By the minuscule tensor rule, writing $\alpha=2\omega_1+\omega_{N-1}$ and $\beta=\omega_2+\omega_{N-1}$, we have

$$
\operatorname{ch} W=\chi_\alpha+\chi_\beta+2\chi_{\omega_1}.
$$

Indeed $V\otimes V^*$ has labels $0,\omega_1+\omega_{N-1}$ and adding one more box to the second label gives three possibilities. This is a useful test because it has both a repeated label and a lower label occurring once.

#### Calculation 4I.1 (The two copies of the natural module)

Inserting a cup to the left or right gives $i_L,i_R\colon V\to W$, and evaluating gives $p_L,p_R\colon W\to V$. Thus, for a basis $x_a$ and dual basis $x^a$,

$$
i_L(x)=\sum_a x_a\otimes x^a\otimes x,\qquad
 i_R(x)=\sum_a x\otimes x^a\otimes x_a.
$$

The two maps are independent by their values on $x_1$, as are the two projections. The Hom formula gives dimension two on both sides. Their matrix of composites is

~~~latex
\[
 \begin{pmatrix}
 \picqt[.61]{\draw[usual](0,0)circle(.52)(1.15,-.72)--(1.15,.72);}
 &
 \picqt[.61]{\draw[usual](0,-.72)--(0,.14)arc(180:0:.37)--(.74,-.14)arc(180:360:.37)--(1.48,.72);}
 \\[3pt]
 \picqt[.61]{\draw[usual](1.48,-.72)--(1.48,.14)arc(0:180:.37)--(.74,-.14)arc(0:-180:.37)--(0,.72);}
 &
 \picqt[.61]{\draw[usual](1.15,0)circle(.52)(0,-.72)--(0,.72);}
 \end{pmatrix}
 =
 \begin{pmatrix}N&1\\1&N\end{pmatrix}
 \quad\text{in units of }1_V.
\]
~~~

The rank is one if $N^2-1=0$ in $k$ and two otherwise.

#### Calculation 4I.2 (The other lower label)

The highest vector of weight $\beta$ killed by the positive divided powers is, up to scalar,

$$
u=x_1\otimes x^N\otimes x_2-x_2\otimes x^N\otimes x_1 .
$$

Indeed the antisymmetric pair is the image of the top of $\bigwedge^2 V$ under the split fork, and $x^N$ is highest. Thus $u$ defines the generator of $\mathrm{Hom}(\Delta(\beta),W)$, which is one-dimensional. Use the symmetric form on $W$ making the tensor basis orthonormal. It is contravariant since at $q=1$ the elementary raising and lowering matrices are transposes on $V$ and also on $V^*$. The transpose of the inclusion of the top vector, extended by duality from the map $\Delta(\beta)\to W$, gives the other generator. The pairing has entry $(u,u)=2$.

#### Proposition 4I.3

Put $r=\mathrm{rank}_k\left(\begin{smallmatrix}N&1\\1&N\end{smallmatrix}\right)$ and let $s$ be the rank of $(2)$. Then

$$
W\simeq T(\alpha)\oplus T(\beta)^{\oplus s}\oplus V^{\oplus r}.
$$

For $N=3$ the possibilities are

$$
\begin{array}{c|ccc|c}
 & [W:T(2,1)]_\oplus &[W:T(0,2)]_\oplus &[W:V]_\oplus
      &\dim T(2,1)\\\hline
 \operatorname{char} k\ne2 & 1&1&2&15\\
 \operatorname{char} k=2 &1&0&1&24
 \end{array}
$$

where the pairs are fundamental weight coordinates.

**Proof.**

The top occurs once. Apply Theorem 4H.3 to the other two labels. In the first row for $N=3$ the three kinds of summands already account for all standard sections, so their individual characters are the corresponding Weyl characters. In the second row subtract the single natural module from dimension $27$.

∎

For $N=3$ in characteristic two we can now fill the box in the first lecture. Since $p_Li_R=1$ we may take

~~~latex
\[
 e=1_W-i_Rp_L
 \quad=\quad
 \picqt[.81]{\draw[usual](0,0)--(0,1.75)(1.6,0)--(1.6,1.75);\draw[ext](.8,0)--(.8,1.75);}
 -
 \picqt[.81]{\draw[usual](0,0)--(0,.27)arc(180:90:.4)(1.6,0)--(1.6,.62);
 \draw[ext](.4,.67)arc(90:0:.4)--(.8,0);
 \draw[usual](1.6,.62)..controls(1.6,.95)and(0,.8)..(0,1.13)--(0,1.75);
 \draw[ext](.8,1.75)--(.8,1.48)arc(180:270:.4);
 \draw[usual](1.2,1.08)arc(270:360:.4)--(1.6,1.75);}.
\]
~~~

This is a primitive idempotent of rank $24$. There was no need to write down a $27$ by $27$ matrix. If one uses a different cup and cap the box changes and the answer stays the same.

#### Exercise 4I.4

In characteristic zero write a single formula for the projector onto the sum of the two copies of $V$ in $W$. Decide when that formula makes sense after specialisation.

**Answer.**

Take $(i_L\ i_R)\left(\begin{smallmatrix}N&1\\1&N\end{smallmatrix}\right)^{-1}(p_L\ p_R)^{\mathsf t}$, where the last symbol means a column of maps. The denominator is $N^2-1$. When this vanishes there is no summand $V\oplus V$ to project onto. The two independent maps into $W$ are still there.

∎

## Lecture 5. Which fundamental representations?

*A one-line proof and some rather interesting small print.*

Here is a definition of tilting modules one can give to somebody who knows what a tensor product and a direct summand are. Take the fundamental representations. Tensor them in all possible ways. Take the indecomposable summands. Allow finite direct sums of the answers.

There is a small catch. Which fundamental representations?

### 5A. The generation theorem

#### Definition 5A.1

In this subsection $F_i$ denotes the $i$th letter of Lecture 1. We call the family of these modules the *alphabet*. Write $\mathcal C(F)$ for the full subcategory consisting of all direct summands of finite direct sums of the words $F_{\mathbf a}$ of Lecture 1. The empty word is included.

#### Theorem 5A.2

Fix a simply connected semisimple root datum and any field $k$ with $q\in k^\times$. Suppose each $F_i$ has weights at most $\omega_i$ and $\dim(F_i)_{\omega_i}=1$. Then

$$
\boxed{\ \mathcal C(F)=\mathbf{Tilt}_{k,q}\quad\Longleftrightarrow\quad
            \text{each }F_i\text{ is tilting}.\ }
$$

If the $F_i$ are tilting and $\lambda=\sum a_i\omega_i$, then $T(\lambda)$ occurs with multiplicity one as a summand of every word containing exactly $a_i$ copies of $F_i$ for each $i$.

**Proof.**

The words of length one prove necessity. Conversely tensor products, sums and summands of tiltings are tilting. In the specified word the weight $\lambda$ occurs once and all other weights are strictly smaller. Decompose and apply Theorem 4E.1.

∎

#### Corollary 5A.3

Under the hypotheses of Theorem 5A.2, each row gives a necessary and sufficient condition for $\mathcal C(F)=\mathbf{Tilt}_{k,q}$.

~~~latex
\begin{center}
\begin{tabular}{@{}ll@{}}
\toprule
Letter & Condition for equality\\\midrule
$\Delta(\omega_i)$ for all $i$&all fundamental Weyl modules are simple\\
$L(\omega_i)$ for all $i$&all fundamental Weyl modules are simple\\
$T(\omega_i)$ for all $i$&none\\
\bottomrule
\end{tabular}
\end{center}
~~~

**Proof.**

Use Corollary 4E.4.

∎

#### Remark 5A.4

Taking $F_i=T(\omega_i)$ is a splendid solution if somebody has already computed $T(\omega_i)$. For a web presentation we also want matrices for the generating maps, preferably the same matrices at every parameter. This is where adding summands of smaller highest weight to a letter helps.

#### Corollary 5A.5

For any family of tilting modules as in Theorem 5A.2, the indecomposable tilting modules are precisely the indecomposable summands of individual words. In type $A$ this holds for the fundamental Weyl modules over every field and at every parameter.

**Proof.**

Use Proposition 1E.1, Theorem 5A.2 and Theorem 3F.2.

∎

This last assertion includes $q=1$ in characteristic two and arbitrary roots of unity over arbitrary fields. One does not have to invert $N!$ to define an exterior power.

#### Example 5A.6 (One letter too few)

Can we dispense with $\bigwedge^2 V$ in characteristic two? Take $\mathrm{SL}_3$ and $q=1$. The natural module $V$ is tilting. By Theorem 4B.3 the flip and the identity span $\mathrm{End}(V\otimes V)$, since they are independent and the two Weyl sections occur once. By Exercise 1F.1 there is no splitting. This shows that the expected projector on *two* letters is missing. It does not, by itself, exclude a summand much farther along in the list of tensor powers.

#### Proposition 5A.7

For $\mathrm{GL}_3$ at $q=1$ in characteristic two, $\bigwedge^2 V$ cannot be obtained as a summand of any positive tensor power of $V$. For $\mathrm{SL}_N$ at $q=1$ in characteristic dividing $N$, every summand of a positive power of $V$ has dimension divisible by the characteristic.

**Proof.**

For $\mathrm{GL}_3$ the central weight forces degree two. For the second assertion take an equivariant endomorphism of $V\otimes X$ and close the $X$-strings using ordinary duality. The resulting endomorphism of $V$ is scalar, since $V$ is absolutely simple. Its trace is zero in $k$. This is the trace of the original map. Apply the assertion to the idempotent of the proposed summand. Its trace is the dimension of the image in $k$.

∎

~~~latex
\[
 \picqt{\draw[usual](0,0)--(0,2.6)(1.2,.48)--(1.2,2.12);
 \draw[ext](1.2,2.12)arc(180:0:.5)--(2.2,.48)arc(0:-180:.5);
 \node[ip,minimum width=1.8cm,minimum height=.7cm]at(.6,1.3){$e$};
 \node[below]at(0,0){$V$};\node[right]at(2.24,1.3){$X^*$};}
 \quad=\quad c\
 \picqt{\draw[usual](0,0)--(0,2.6);\node[below]at(0,0){$V$};}
 \qquad\Longrightarrow\qquad \tr(e)=cN.
\]
~~~

For instance for $\mathrm{SL}_4$ in characteristic two this dimension test is inconclusive for the six-dimensional exterior square. We can do better by the next argument.

#### Proposition 5A.8 (A missing colour)

Let $V$ be the natural module for $\mathrm{SL}_N$ at $q=1$ in characteristic $p$. If $p\le a<N$, then $\bigwedge^a V$ is not a summand of $V^{\otimes d}$ for any $d$.

**Proof.**

The central grading forces $d=a+tN$ with $t\ge0$. Any splitting gives one as a $\mathrm{GL}_N$-module after twisting the desired image by $\det^t$. Indeed the $\mathrm{SL}_N$ weights of a fixed total degree determine the $\mathrm{GL}_N$ weights uniquely, and the divided powers are the same. Use the weight space of weight $(t+1,\ldots,t+1,t,\ldots,t)$ with $a$ copies of $t+1$. On the proposed summand this is a line. On $V^{\otimes d}$ it has the basis of all strings with the displayed content. Let a cyclic subgroup of order $p$ permute the first $p$ basis vectors. Every one of the $p$ letters occurs. Thus this action on strings is free. A summand of the resulting free $kC_p$-module is projective, hence free since $kC_p\simeq k[z]/(z^p)$ is local. A line cannot be free.

∎

#### Corollary 5A.9

For $N\ge2$ and $q=1$, the natural module generates the tilting category of $\mathrm{SL}_N$ under finite sums, tensor products and direct summands if and only if $p>N-1$, including $p=\infty$.

**Proof.**

For $a<p$ antisymmetrise and divide by $a!$. For the converse take $a=p$ in the proposition.

∎

In particular, for $\mathrm{SL}_3$ in characteristic two the answer to the original question is no, even if we are willing to use a million strings. The two-strand argument needed a little help.

### 5B. A smaller alphabet in type A

For $\mathrm{GL}_N$ we call a dominant weight *polynomial* if its last coordinate is nonnegative. The polynomial tilting category consists of finite direct sums of the $T(\lambda)$ for these weights. We can find a minimal set of exterior powers generating this category by using the same quantum binomial twice.

Write $V_a$ for the minuscule representation on $a$-subsets of $\{1,\ldots,N\}$, $V_0=k$, and let

$$
\mathcal P_N=\{1,\ell,\ell p,\ell p^2,\dots\}\cap[1,N],
$$

discarding infinite entries. For $\mathrm{GL}_N$, $V_N$ denotes the determinant. We call $a$ the degree of $V_a$ and the sum of the degrees the *total degree* of a word.

#### Lemma 5B.1

If $a+b\le N$ and `$\bkbin{a+b}a_q\ne0$`, then $V_{a+b}$ is a summand of $V_a\otimes V_b$.

**Proof.**

We first give the two maps over $\mathbb{A}$. Write $x_A$ for the vector attached to a subset and $\operatorname{inv}(A,B)$ for the number of pairs $(i,j)\in A\times B$ with $i>j$. The merge $m_{a,b}$ sends $x_A\otimes x_B$ to $(-v)^{\operatorname{inv}(A,B)}x_{A\cup B}$ for disjoint sets and to zero otherwise. The split $s_{a,b}$ sends $x_C$ to

$$
v^{-ab}\sum_{\substack{A\sqcup B=C\\|A|=a}}
                 (-v)^{\operatorname{inv}(A,B)}x_A\otimes x_B.
$$

To check the merge commutes with $E_i$, a replacement of $i+1$ by $i$ in disjoint sets preserves the inversion count unless $i$ belongs to the other set. In the latter case both results are zero. For an overlap the only new nonzero terms require just the common entry $i+1$ and no $i$. The two replacements give inversion counts differing by one and the second term carries $v^{-1}$ from $K_i$, so they cancel. For $F_i$ use the common entry $i$ and the factor $v^{-1}$ on the first term. The split is $v^{-ab}m_{a,b}^{\mathsf t}$. We check the same replacements. If the input contains exactly one of the two adjacent entries, the replacement is unique in each term and has coefficient one. If both are present and assigned to different parts the resulting terms cancel.

$$
\begin{array}{c|cc}
   \text{input of the split has }i,i+1 & i\in A,\ i+1\in B & i+1\in A,\ i\in B\\ \hline
 \text{relative split coefficient}&1&-v\\
 \text{coefficient for }E_i&v&1\\
 \text{coefficient for }F_i&v&1
 \end{array}
$$

The row for $F_i$ uses $K_i^{-1}$ on the right before the replacement. This proves the split equations directly. Degree one suffices over $\mathbb K$ and both maps are integral. Their composite on $V_{a+b}$ is the scalar `$v^{-ab}\sum v^{2\operatorname{inv}(A,B)}=\bkbin{a+b}a_v$` by (2B.2). Divide by the specialised scalar.

∎

#### Lemma 5B.2 (Quantum dimensions)

For $\mathrm{SL}_d$, the quantum dimension of $V_j$, obtained by closing its identity with the pivotal structure of Lemma 2H.2, is `$\bkbin dj_q$`. If $d>1$ is a place value, this dimension is zero for $0<j<d$. A tensor product of such $V_j$ and trivial modules, with at least one factor $V_j$ for $0<j<d$, has no direct summand isomorphic to the unit.

**Proof.**

On the vector representation the eigenvalues of the pivotal element are $q^{2i-d-1}$, $1\le i\le d$. Sum their products over the $j$-subsets and use (2B.2). The inverse pivotal element gives the same sum by reversing the indices. For a place value the result is zero by Corollary 2C.2. Drop the trivial tensor factors. Close the strings of any endomorphism from the right until only the first nontrivial letter remains. Equivariance makes this endomorphism scalar, so its remaining trace is zero. A projection onto the unit would have trace one by cyclicity, a contradiction.

∎

#### Theorem 5B.3 (Minimal generators for polynomial tilting modules)

Among subsets of the exterior letters $V_1,\ldots,V_N$, the unique smallest one generating the polynomial tilting category of $\mathrm{GL}_N$ under tensor products, finite sums and summands is

$$
\{V_d\mid d\in\mathcal P_N\}.
$$

For $\mathrm{SL}_N$ the same list restricted to $d<N$ generates the tilting category. The natural representation alone generates the polynomial tilting category of $\mathrm{GL}_N$ if and only if $\ell>N$, and the tilting category of $\mathrm{SL}_N$ if and only if $\ell>N-1$.

**Proof.**

For sufficiency, write $a$ in the indicated place values and add them one at a time, with repetition. There are no carries, so at each step Lemma 5B.1 and the digit test give the exterior power indexed by the partial sum as a summand. Every polynomial weight is a sum of the highest weights of exterior powers, one for each column of its partition. Thus the highest weight argument of Theorem 5A.2 applies. Conversely, all weights of a polynomial Weyl module are nonnegative entrywise by Weyl symmetry and dominance. This property is preserved by tensor products, sums and summands.

For necessity let $V_d$ be a missing place value. By Proposition 1E.1 it suffices to exclude summands of a single word. A polynomial word which contains it as a summand must have total degree $d$. For $d=1$ this settles the matter. Otherwise every nontrivial letter of the word has size strictly between zero and $d$. Retain just the weight spaces supported on the first $d$ coordinates. This is a functor to the Levi subgroup on those coordinates, since its generators preserve the omitted coordinates. A splitting remains a splitting. By nonnegativity the retained part of the word is the tensor product of the corresponding exterior powers in dimension $d$, and the retained part of $V_d$ restricts to the unit for $\mathrm{SL}_d$. This contradicts Lemma 5B.2.

For $\mathrm{SL}_N$ assume $\ell\le N-1$ and put $d=\ell$. A summand $V_d$ of a power of $V$ would give, by total degree as in Proposition 5A.8, a $\mathrm{GL}_N$ summand $V_d\otimes\det^t$ of $V^{\otimes(d+tN)}$, $t\ge0$. Fix each of the last $N-d$ coordinates to be $t$. The retained part of the desired summand is the determinant to power $t+1$ on the first $d$ coordinates. The retained part of the word, on restriction to $\mathrm{SL}_d$, is a direct sum of copies of the tensor power of its natural module of degree $d(t+1)$. Indeed specify the positions and values of the omitted letters, which the first $d-1$ root operators ignore. Every summand on the right has the trace obstruction of the lemma. For a finite direct sum take the sum of the traces on the diagonal blocks. This proves necessity.

∎

#### Example 5B.4

Take $N=25$, $k=\mathbb{F}_7$, $q=2$. The polynomial alphabet reduces to $1,3,21$. One may build $25$ as follows.

~~~latex
\[
 \picqt[.9]{\foreach \x/\a/\sty in {0/21/ext,1.6/3/ext,3.2/1/usual}{
 \draw[\sty](\x,0)--(\x,.48);\node[below]at(\x,0){$\a$};}
 \draw[ext](0,.48)--(.8,1.1)--(1.6,.48);
 \draw[ext](.8,1.1)--(.8,1.88)node[left,midway]{$24$}--(2,2.6);
 \draw[usual](3.2,.48)--(3.2,1.88)--(2,2.6);
 \draw[det](2,2.6)--(2,3.3)node[above]{$25$};\fill[black](.8,1.1)circle(2pt)(2,2.6)circle(2pt);}
 \qquad
 \bkbin{24}{3}_2\bkbin{25}{1}_2\ne0
 \quad\text{in }\F_7 .
\]
~~~

Trying to build the first $3$ from three thin strands would fail. The obstruction proves considerably more than failure of this particular drawing.

#### Remark 5B.5

For $\mathrm{SL}_N$ the sufficiency statement is deliberately weaker than minimality. Once determinants can be inserted freely the grading argument changes. For example, for $\mathrm{SL}_3$ at $q=1$ in characteristic two the alphabet $\{1,2\}$ is necessary if duals are not among the closure operations. Allow duals for free and either letter suffices. What one calls a generator matters.

#### Proposition 5B.6 (A test with omitted coordinates)

Suppose $1<d<N$ is a place value and $V_d$ is a summand of an $\mathrm{SL}_N$ word with letters of sizes $a_j$, $1\le a_j<N$, and total degree $d+tN$. There is a set of $t+1$ positions such that $a_j\ge d$ at each of these positions and $a_j\le N-d$ at all other positions.

**Proof.**

Fix the last coordinates to be $t$ as above. Decompose the retained space by the precise subset of omitted indices chosen in each letter. The remaining degrees on the first $d$ coordinates satisfy
$\max(0,a_j-N+d)\le b_j\le\min(d,a_j)$ and sum to $d(t+1)$. Upon restriction to $\mathrm{SL}_d$ at least one of these products must admit a unit summand. By Lemma 5B.2 every degree in that product is $0$ or $d$. The positions with degree $d$ give the required set.

∎

In particular, when $N-1>1$ is a place value, a generating list of exterior letters for $\mathrm{SL}_N$ must include $V_{N-1}$ and, by applying the same test to the dual list, $V_1$.

### 5C. Other lattices and central characters

#### Proposition 5C.1

Let $\mathcal G\subseteq X^+$ generate $X^+$ as an additive monoid. Choose a tilting module $F_\gamma$ with all weights at most $\gamma$ and top weight multiplicity one for every $\gamma\in\mathcal G$. Then every tilting module is a direct summand of a finite direct sum of words in the $F_\gamma$. The set $\mathcal G$ can always be chosen finite.

**Proof.**

The proof of Theorem 5A.2 uses only addition of highest weights. For finiteness take a lattice basis for the kernel of $X\to\mathbb{Z}^I$, $\lambda\mapsto(\lambda_i)_i$, and include both signs. The image contains the full rank sublattice spanned by the columns of the Cartan matrix. For some $D>0$ it thus contains $D\mathbb{Z}^I$. Include lifts of the vectors $D e_i$, where $e_i$ are the coordinate vectors, and of all image vectors in the box $[0,D-1]^I$. Subtract coordinate multiples of $D$ from any dominant tuple and then handle the kernel.

∎

#### Example 5C.2

For $\mathrm{GL}_N$ take exterior powers $1,\ldots,N$ and $\det^{-1}$. A weakly decreasing tuple $b_1,\ldots,b_N$ has the expression

$$
\sum_{i=1}^{N-1}(b_i-b_{i+1})(1^i,0^{N-i})+b_N(1,\ldots,1).
$$

For polynomial weights $b_N\ge0$ the inverse determinant can be dropped. For $\mathrm{SL}_N$ we can set the last coordinate equal to zero in every coset.

#### Example 5C.3 (The adjoint group of type $A_2$)

In fundamental weight coordinates the permitted pairs $(a,b)$ satisfy $a+2b\equiv0\bmod3$. The minimal monoid generators are $(3,0),(1,1),(0,3)$. Subtract $(1,1)$ until a coordinate is zero and the claim follows.

~~~latex
\[
\picqt[.67]{\foreach \a in {0,...,6}\foreach \b in {0,...,5}{
 \pgfmathtruncatemacro{\res}{mod(\a+2*\b,3)}
 \ifnum\res=0\relax\fill[darkspinach](\a,\b)circle(.12);\else\fill[gray!45](\a,\b)circle(.066);\fi}
 \foreach \x/\y in {3/0,0/3,1/1}{\draw[darkorchid,very thick,->](0,0)--(\x,\y);\draw[darkorchid,thick](\x,\y)circle(.24);}
 \node[right]at(6.35,0){$a$};\node[above]at(0,5.34){$b$};}
 \qquad
 \begin{array}{c|l}
 (3,0)&V^{\otimes3}\\
 (1,1)&V\otimes V^*\\
 (0,3)&(V^*)^{\otimes3}
 \end{array}
\]
~~~

The modules in this table descend. The individual thin letters do not. These three words work even where some Weyl modules at the indicated labels fail. One can draw thin edges inside a box without making them objects of the final category.

#### Lemma 5C.4 (Restriction of the alphabet)

Suppose $Q\subseteq X'\subseteq X$ with the same roots and restricted coroots. The category for $X'$ identifies with the full subcategory for $X$ consisting of modules supported on $X'$. Tilting modules correspond under this identification.

**Proof.**

All generators move by roots. The modified forms agree on all spaces $1_\mu U1_\lambda$ with $\mu,\lambda\in X'$. Indeed, the triangular decomposition describes $U_{\mathbb K}1_\lambda$ in terms of products of the negative and positive halves acting on $1_\lambda$, with the same integral divided power generators and straightening constants. No word of operators leaves a coset of $Q$. The standard and costandard lattices with top in $X'$ are the very same modules in both categories by Theorem 3A.2. Every section of a filtration is supported in the support of the filtered module.

∎

This observation is about the full weight lattice. Testing only the points of a central subgroup over a particular finite field can give the wrong answer.

### 5D. Which coefficients have to be inverted?

#### Definition 5D.1

Choose bases of the weight spaces of $\Delta_\mathbb{A}(\lambda)$ and write $G_{\lambda,\nu}(v)$ for the contravariant Gram matrices. Set

~~~latex
\[
 D_\lambda(v)=\prod_\nu\det G_{\lambda,\nu}(v),\qquad
 D_{\mathcal G}(v)=\prod_{\gamma\in\mathcal G}D_\gamma(v)
\]
~~~

for a finite generating set $\mathcal G$ of $X^+$. Empty products are one. Basis changes multiply the determinants by units. Only their principal ideals will matter.

#### Theorem 5D.2

Let $\mathcal G$ be a finite generating set of the dominant weight monoid, for instance the fundamental weights of a simply connected semisimple root datum. The determinants $D_\gamma(v)$ and their product $D_{\mathcal G}(v)$ are nonzero Laurent polynomials. After specialisation to a field, the Weyl modules with highest weights in $\mathcal G$ generate precisely the tilting category under tensor products, finite sums and summands if and only if $D_{\mathcal G}(q)\ne0$. At $v=1$ the same generation statement holds over $\mathbb{Z}[1/D_{\mathcal G}(1)]$.

**Proof.**

A specialisation of the form is nondegenerate if and only if its Weyl module is simple, by Theorem 3C.2. Use Proposition 5C.1 and the length one condition. The generic modules are simple. At $v=1$ the ordinary characteristic zero Weyl modules are simple as well, so the specialised integer is nonzero. The assertion on integral generation after localisation is made precise and proved in Lecture 6.

∎

#### Remark 5D.3

The test can be shortened to dominant weights $\nu$ in the support. The dimensions of both $L(\lambda)$ and $\Delta(\lambda)$ on each Weyl orbit are constant. To compute the open set from redundant spanning lists, use *all* minors of the required rank. One arbitrarily selected minor might exclude a perfectly good prime.

#### Example 5D.4

For $A_2$ the two fundamental determinants are units. For the generator $(1,1)$ of the adjoint datum in the preceding example the test is $[3]_q\ne0$ by Example 3D.4. Already for this small example there is no list of ordinary primes which does the job at all quantum parameters. Take a primitive third root of unity in characteristic zero.

### 5E. A calculation in every type

Assume the root system is irreducible and let $\theta$ be its highest short root. In a simply laced system all roots count as short. Write $J$ for the short nodes and let $B$ be the adjacency matrix of the subdiagram on $J$. Put

$$
x=v+v^{-1},\qquad D=xI+B.
$$

The highest short root is often called quasi-minuscule. It is a fundamental weight except in type $A$ with the usual conventions. We will need the integral basis, the exceptional parameters and the nullity.

#### Theorem 5E.1 (Short root matrix)

The nonzero weights of $\Delta_\mathbb{A}(\theta)$ are the short roots, each with multiplicity one. There are bases in which the contravariant Gram matrices are $(1)$ at each nonzero weight and $D$ at zero. In particular

$$
\Delta_k(\theta)\ \text{is simple}\quad\Longleftrightarrow\quad
                    \det D(q)\ne0 .
$$

After any specialisation to a field, the radical of $\Delta_k(\theta)$ is a direct sum of $\dim\ker D(q)$ trivial modules.

**Proof.**

Normalise the invariant inner product so short roots have square length two. A dominant weight $\mu$ occurring here is at most $\theta$, hence
$(\theta-\mu,\theta+\mu)\ge0$. All weights lie in the root lattice. A nonzero root lattice vector of square length at most two is a short root. To see this, write it as a sum of as few roots as possible. Distinct summands in the list have nonnegative pairwise inner products, since a pair with negative product cancels or has a root as sum by the root string rule. Hence there can be only one summand. Weyl symmetry and the highest weight line now give the assertion about nonzero weights.

Starting at the top, move round the orbit by simple reflections. At each end of an $i$-string with positive pairing $a$ the operators $F_i^{(a)}$ and $E_i^{(a)}$ identify the two extremal lines as in the proof of Theorem 3G.1. They preserve the norm, by contravariance and (2E.3). We get vectors $u_\beta$ of norm one at every short root, and these are bases since their norms are units.

By negative-half generation the weight zero space is spanned by

$$
t_i=F_i u_{\alpha_i}\quad(i\in J).
$$

Indeed the last divided power reaching zero must start at a positive multiple of a simple root, so the multiple is one and the root short. For the diagonal entries use $E_iF_i u_{\alpha_i}=[2]u_{\alpha_i}$. For $i\ne j$,

$$
(t_i,t_j)=(u_{\alpha_i},F_j E_i u_{\alpha_j})
              =(E_j u_{\alpha_i},E_i u_{\alpha_j}).
$$

These are zero on nonedges. On an edge the two vectors on the right have norm one in the same line of weight $\alpha_i+\alpha_j$, hence differ by a sign over $\mathbb{A}$. The graph is a forest. Change signs of the $u_{\alpha_i}$ successively to make the off-diagonal entries $+1$ on edges. The determinant is monic in $x$, so the spanning vectors $t_i$ are independent as well. Finally at a specialisation only the zero block can acquire a radical. A submodule supported at zero is a sum of trivial modules over a field.

∎

#### Example 5E.2

For $E_8$ the following is a picture of the matrix. Put $x$ at each dot and $1$ along each edge, in both directions.

~~~latex
\[
 \picqt[.94]{\draw[usual](0,0)--(8.4,0)(2.8,0)--(2.8,1.4);
 \foreach \i in {0,...,6}\node[circle,draw=darkorchid,thick,fill=cream,inner sep=3pt]at(1.4*\i,0){$x$};
 \node[circle,draw=darkorchid,thick,fill=cream,inner sep=3pt]at(2.8,1.4){$x$};
 \node[below]at(.7,-.51){$2$};\node[below]at(5.6,-.51){$4$};
 \node[right]at(3.3,1.4){$1$};}
\]
~~~

The three numbers are the lengths of the arms measured from the branch point. It would be a pity to calculate a $248$ by $248$ determinant for this.

#### Proposition 5E.3

Write $P_0=1$, $P_1=x$, $P_m=xP_{m-1}-P_{m-2}$ for $m\ge2$, so $P_m(v+v^{-1})=[m+1]_v$. For the highest short root the complete determinant test is given by the following table.

~~~latex
\begin{center}
\begin{tabular}{@{}lllrr@{}}
\toprule
Type&Short subdiagram&$\det D$&$v=1$&$r$\\\midrule
$A_n$&$A_n$&$[n+1]$&$n+1$&1\\
$B_n$&$A_1$&$[2]$&2&1\\
$C_n$&$A_{n-1}$&$[n]$&$n$&1\\
$D_n$&$D_n$&$x(v^{n-1}+v^{1-n})$&4&$1$ or $2$\\
$E_6$&$E_6$&$[2][6]-[3]^2$&3&1\\
$E_7$&$E_7$&$[2][7]-[3][4]$&2&1\\
$E_8$&$E_8$&$[2][8]-[3][5]$&1&1\\
$F_4$&$A_2$&$[3]$&3&1\\
$G_2$&$A_1$&$[2]$&2&1\\
\bottomrule
\end{tabular}
\end{center}
~~~

Here $r$ is the maximum nullity over all field specialisations. It is two for $D_n$ with even $n$ and one otherwise.

**Proof.**

Expand along a leaf. One obtains $x$ times the determinant with the leaf removed minus the determinant with both the leaf and its neighbour removed. This is the indicated recursion on paths. For $D_n$ remove a short arm of length one, giving $xP_{n-1}-xP_{n-3}$. For $E_n$ remove the arm of length one, giving $xP_{n-1}-P_2P_{n-4}$. Evaluation at $x=2$ gives the fourth column.

To check the last column work over $\mathbb{Z}[x]$ with the module presented by the vertices $z_i$ and relations

**(5E.4)**

$$
xz_i+\sum_{j\text{ adjacent to }i}z_j=0.
$$

On a path one endpoint generates by the recursion. For a tree with one branch point kill the generator at the end of an arm. All vertices up to and including the branch point then vanish. Suppose the two remaining arms have lengths $a,b$. The first vertices on the two arms sum to zero. Each generates its arm by recurrence and is killed by $P_a$ or $P_b$, respectively. Thus if $(P_a,P_b)=(1)$ the original endpoint generates everything.

~~~latex
\[
 \picqt{ \draw[usual](-1.6,0)--(3.2,0)(0,0)--(0,1);
 \foreach \x in {-1.6,-.8,0,.8,1.6,2.4,3.2}\fill[black](\x,0)circle(.1);
 \fill[black](0,1)circle(.1);
 \foreach \x in {0,.8,1.6,2.4,3.2}{
 \draw[tomato,very thick](\x-.17,-.17)--(\x+.17,.17)(\x-.17,.17)--(\x+.17,-.17);}
 \node[above]at(-.8,.13){$z$};\node[right]at(.17,1){$-z$};
 \node[below]at(3.2,-.36){start};}
\]
~~~

For $E_n$ kill the endpoint of the longest arm, leaving lengths $1,2$, and use $(x,x^2-1)=(1)$. For $D_n$ kill a leaf on a length one arm, leaving $1,n-3$. If $n$ is odd then $P_{n-3}(0)=\pm1$ and one generator suffices. If $n$ is even take both short-arm leaves as generators. Killing both forces every vertex to vanish. At $x=0$ in the latter case there are two independent solutions of the adjacency equations. The branch value is zero. Along each of the three odd arms the values are $a,0,-a,0,\ldots$, starting at the neighbour of the branch. The three starting values have sum zero. Take $q=\mathrm i$ over $\mathbb{C}$ to realise this. In the other cases the determinant has a complex root in $x$, and every such $x$ is $q+q^{-1}$ for some nonzero complex $q$.

∎

#### Calculation 5E.5 (The sixtieth root)

For $E_8$ multiplication gives

~~~latex
\begin{align*}
 v^8\det D
 &=v^{16}+v^{14}-v^{10}-v^8-v^6+v^2+1\\
 &=\Phi_{60}(v).
\end{align*}
~~~

Here $\Phi_m$ denotes the $m$th cyclotomic polynomial. To check the second equality without a table, multiply the first line by $(v^6+1)(v^{10}+1)$. One gets $(v^{30}+1)(v^2+1)$. Factor each $v^a+1$ as $(v^{2a}-1)/(v^a-1)$ and cancel. In particular $q=\exp(\pi\mathrm i/30)$ gives a one-dimensional radical in $\Delta(\theta)$. The simple quotient has dimension $247$. At $q=1$ the determinant is $1$, even in characteristics $2,3,5$.

#### Remark 5E.6 (Two orders)

The order of $q$ is $60$. The quantum characteristic in Definition 2B.4 is $30$, since it is the order of $q^2$. In particular $[30]_q=0$ and $[15]_q\ne0$. At a primitive thirtieth root the determinant is nonzero. Losing the factor two here costs us a whole composition factor.

#### Corollary 5E.7

For split simple root data the Weyl modules which are simple at every field specialisation and every parameter are exactly the minuscule ones, including the trivial one.

**Proof.**

It is necessary to be simple at $q=1$ over every field. The classical classification leaves just the minuscule weights and the highest root of $E_8$. The calculation excludes the latter. Apply Theorem 3F.2 for sufficiency.

∎

### 5F. Repairing a letter by adding zero weights

If $\det D(q)=0$, then $\Delta_k(\theta)$ fails to be tilting by Corollary 4E.4. We can enlarge the integral lattice by adding vectors of weight zero. The matrices are small even in the exceptional types.

Let $m=|J|$. Choose an $m$ by $s$ matrix $C$ over $\mathbb{A}$. Over $\mathbb K$ take

$$
\Delta_{\mathbb K}(\theta)\oplus\mathbb K^{\oplus s},
$$

where the last $s$ copies are trivial with basis $w_1,\ldots,w_s$. Replace those vectors by

**(5F.1)**

$$
z_a=w_a+\sum_{i\in J}(D^{-1}C)_{ia} t_i .
$$

Retain all vectors of the old Weyl lattice. Call the resulting free $\mathbb{A}$-module $H(C)$. Only the formula explaining the construction contains denominators.

#### Lemma 5F.2

The lattice $H(C)$ is stable under the integral form. Its zero weight space is free with basis $(t_i,z_a)$. In this basis the coefficient matrix of the maps $E_i$, $i\in J$, into the lines $\mathbb{A} u_{\alpha_i}$ is

$$
(D\mid C).
$$

The $F_i$ have the same coefficient matrix with respect to the vectors $F_i^{(2)}u_{\alpha_i}$, $i\in J$. The operators $E_i,F_i$ for long simple roots and all divided powers of degree at least two annihilate the zero weight space.

**Proof.**

The $i$th row of the original array for $E_i$ is $(t_i,t_j)_j$ by contravariance. In the indicated normalisation $E_i F_i^{(2)}u_{\alpha_i}=t_i=F_i u_{\alpha_i}$. On weight zero $E_iF_i=F_iE_i$, so the same row computes $F_i$. All other assertions about action from zero follow from the weight diagram. Apply the arrays to (5F.1). The only denominators disappear since $D D^{-1}C=C$. Actions on the old lattice are unchanged.

∎

#### Theorem 5F.3 (An optimal enlarged letter)

The following are equivalent.

**(a)** $H(C)$ is tilting after every field specialisation.

**(b)** The columns of $C$ generate $\operatorname{coker} D$ over $\mathbb{A}$.

The $r$ columns of the identity matrix indexed by the endpoints in the proof of Proposition 5E.3 suffice. This $s=r$ is the smallest possible number of extra dimensions among free weight lattices with all weights at most $\theta$, highest weight multiplicity one and tilting specialisations over every field. For a field specialisation, put $d=\dim_k\ker D(q)$. The formulas

$$
H(C)_k\cong T(\theta)\oplus\mathbf{1}^{\oplus(s-d)},\qquad
                 \operatorname{ch} T(\theta)=\chi_\theta+d\chi_0
$$

hold whenever $(D\mid C)$ is surjective over that field.

**Proof.**

Work over a field first. The exact sequence

$$
0\to\Delta(\theta)\to H(C)\xrightarrow{p} k^s\to0
$$

gives a Weyl filtration. The only dominant labels at most $\theta$ are $\theta,0$, by the length argument of Theorem 5E.1. If $H(C)$ is tilting then $\dim\mathrm{Hom}(k,H(C))=s$. The invariant space is precisely the kernel of $(D\mid C)$ by Lemma 5F.2, so the array must be onto.

Conversely take the map $H(C)\to\nabla(\theta)$ normalised at the top. It is obtained by dualising the map $\Delta(\theta)\to\mathsf{D} H(C)$ specified by the top functional in Proposition 3B.3. At every nonzero weight it is an isomorphism by restriction to the Weyl submodule. At zero its coordinates are obtained by evaluating against $F_i u_{\alpha_i}$, hence are precisely $(D\mid C)$. If the array is onto, the kernel is supported at zero. This gives a dual Weyl filtration. The rank of $p$ restricted to the invariants is

$$
\dim\ker(D\mid C)-\dim\ker D=s-d.
$$

Thus the multiplicity of the unit follows from Theorem 4H.3. The other assertion follows by subtracting characters.

A finitely generated cokernel vanishes if it vanishes in every residue field, so the field criterion gives the asserted integral condition. The vertex argument in Proposition 5E.3 supplies the columns over $\mathbb{Z}[x]$ and hence over $\mathbb{A}$. Finally any tilting fibre with that top has $T(\theta)$ as a summand. Take a fibre of maximum nullity to obtain the lower bound on dimension.

∎

#### Example 5F.4

In type $C_2$ this gives

~~~latex
\[
 D=([2]),\qquad C=(1),\qquad
 \picqt[.9]{\node[box](l)at(0,0){$t$};
 \node[box](r)at(2.7,0){$z$};\node[box](h)at(1.35,1.65){$u_{\alpha_1}$};
 \draw[->,usual](l)--node[left]{$[2]$}(h);
 \draw[->,ext](r)--node[right]{$1$}(h);}
 \qquad
 \ker(D\mid C)=\A(t-[2]z).
\]
~~~

The quotient map $p$ takes the invariant generator to $-[2]$. We have traded a five-dimensional letter which sometimes fails for a six-dimensional one which always works. Compare the explicit exterior square of Lecture 14. For $E_8$ the same construction has dimensions $248$ and $249$.

### 5G. A small category of diagrams

Even before taking tensor powers one gets a presentation. Assume $(D\mid C)$ is onto. Write $H=H(C)$, $L=\ker(D\mid C)$ and let $J_0\colon L\to\mathbb{A}^s$ project onto the last $s$ coordinates. It is convenient to allow maps labelled linearly by elements of a projective module. One can equivalently use generators and relations for that module. Write

$$
i_u\colon\mathbf{1}\to H\quad(u\in L),\qquad
 p_f\colon H\to\mathbf{1}\quad(f\in(\mathbb{A}^s)^*).
$$

The map $i_u$ sends $1$ to the corresponding invariant, and $p_f=fp$.

#### Proposition 5G.1

The full linear subcategory on $\mathbf{1},H$ is presented by the maps $i_u,p_f$, subject to linearity in $u,f$ and the relations

~~~latex
\[
 p_f i_u=f(J_0u)\,1_\one,\qquad
 \picqt{\draw[ext](0,.33)--(0,1.67);
 \foreach \y/\a in {.33/u,1.67/f}{\fill[darkorchid](0,\y)circle(.1);\node[right]at(.13,\y){$\a$};}}
 \ =\ f(J_0u).
\]
~~~

In particular

$$
\mathrm{End}(H)=\mathbb{A}\,1_H\ \oplus\ \{ i_u p_f\}_{\mathbb{A}\text{-span}}
       \ \simeq\ \mathbb{A}\oplus L\otimes_\mathbb{A}(\mathbb{A}^s)^*
$$

as an $\mathbb{A}$-module. Multiplication of elements of the second summand is given by the displayed contraction. The presentation holds after arbitrary base change.

**Proof.**

The split surjection $(D\mid C)$ has kernel commuting with arbitrary base change. The computation of invariant vectors therefore works over the new ring. Every map from $H$ to the unit kills the cyclic Weyl submodule, so factors uniquely through $p$. An endomorphism of $H$ acts by a scalar on its top line. Subtract that multiple of the identity. The remaining map kills $\Delta(\theta)$ and factors through the trivial quotient, with image in the invariants. This proves both spanning and independence of the proposed module of normal forms. In the presented category every alternating word reduces to one of these forms by removing adjacent $p_fi_u$.

∎

#### Corollary 5G.2

If $s=1$ and the chosen column generates $\operatorname{coker} D$, the two generating maps $i,p$ can be chosen to satisfy $pi=(\det D)\,1_\mathbf{1}$. The endomorphism algebra of the enlarged strand is

$$
\mathbb{A}[b]/(b^2-(\det D)b),\qquad b=ip.
$$

**Proof.**

The column of signed maximal minors of $(D\mid C)$ lies in its kernel by Laplace expansion, with last coordinate $\det D$ up to sign. It generates the kernel locally wherever any maximal minor is a unit, hence globally. Use Proposition 5G.1.

∎

#### Remark 5G.3

This is a presentation on *two objects*. It does not purport to present all maps between arbitrary tensor powers. Closing the list of objects under tensor product is automatic. Closing the list of relations is a rather different research project.

#### Exercise 5G.4

Take $D_4$, and use two short-arm leaves for the extra columns. Compute $J_0$ in coordinates.

**Answer.**

Write $u_1,u_2,u_3$ for the leaf values, $z$ for the branch. The unmodified leaf gives $z=-xu_3$ and the branch equation gives $u_2=(x^2-1)u_3-u_1$. With free coordinates $u_1,u_3$ the last two coordinates are

$$
J_0=\begin{pmatrix}-x&x\\x&2x-x^3\end{pmatrix}.
$$

Its determinant is $x^4-3x^2$, and at $x=0$ the whole matrix vanishes. One extra dimension would have been one too few.

∎

## Lecture 6. Tilting modules and change of rings

*The maps specialise. The direct sum signs need some attention.*

Consider the algebra

~~~latex
\[
 R[e_1]/(e_1^2-\delta e_1)
 \qquad\text{with basis}\qquad
 \picqt{\draw[usual](-.4,0)--(-.4,1.6)(.4,0)--(.4,1.6);}
 \quad,\quad
 \picqt{\draw[usual](-.4,0)--(-.4,.27)arc(180:0:.4)--(.4,0)
 (-.4,1.6)--(-.4,1.33)arc(180:360:.4)--(.4,1.6);}.
\]
~~~

Stacking two copies of the second diagram produces a closed circle. The second diagram is $e_1$ and the circle has value $\delta$. Take $R=\mathbb{A}$ and $\delta=-[2]_v$ as in Lecture 7. Over $\mathbb K$ the two primitive idempotents are $e_1/\delta$ and $1-e_1/\delta$. At $\delta=0$ over a field we obtain the algebra of dual numbers, with only the trivial idempotents.

The algebra, the basis and the multiplication table all specialise. The two primitive idempotents have a denominator. We shall see exactly when it matters.

### 6A. Integral flags

#### Convention 6A.1

Here $R$ is a commutative $\mathbb{A}$-algebra and all weight modules have finite support with finitely generated projective weight spaces. We take kernels and cokernels in the ambient category of all modules and check projectivity of their weight spaces when required. Write $M_B=B\otimes_R M$ for an $R$-algebra $B$, and $M(\mathfrak p)$ for the *fibre* $M_{\kappa(\mathfrak p)}$ over the residue field $\kappa(\mathfrak p)$ at a prime ideal $\mathfrak p$.

#### Definition 6A.2

An integral Weyl filtration is a finite filtration with sections
$\Delta_R(\lambda)\otimes_R P$ where $P$ is finitely generated projective over $R$. Define integral dual Weyl filtrations likewise. A module with both is an *integral tilting module*. Denote the category by $\mathbf{Tilt}_R$. Here *integral* refers to the filtration, with no domain assumption on $R$.

All these filtrations split as filtrations of $R$-modules on each weight space. Indeed the quotient at each step is projective. Consequently they survive *arbitrary* base change. For a field one recovers the earlier convention by choosing bases of the multiplicity spaces.

#### Example 6A.3

Over $R=k\times k$ the module $P=k\times0$ is projective. It is the image of the idempotent $(1,0)$ on $R$. With the trivial action it ought to be a tilting module. It does not have a filtration by copies of $R$ with the trivial action. This is the reason for the $P$ in the definition.

#### Lemma 6A.4 (A matrix test)

Let $f\colon P\to Q$ be a map of finitely generated projective $R$-modules. If $f$ is injective after reduction modulo every maximal ideal, then it is a split injection over $R$ with projective cokernel. Dually, fibrewise surjectivity implies split surjectivity.

**Proof.**

Localise at a maximal ideal. Both modules are free there. In the injective case a maximal column minor is a unit, and row operations put the matrix in the form $\binom I0$. The cokernel is finitely presented and locally free, so projective. Exactness can be checked after localisation, and projectivity splits the sequence. The other assertion follows either in the same way or by Nakayama and projectivity of the target.

∎

#### Warning 6A.5

If we only know the *rank* in every residue field we must be more careful. Multiplication by $\epsilon$ on $R=k[\epsilon]/(\epsilon^2)$ has rank zero at every point. Its kernel $(\epsilon)$ is not projective and its map to the kernel after reduction is zero. For a reduced ring with constant rank at all prime ideals, one can work locally with a unit minor of that rank and use the vanishing of all larger minors. The latter vanish because the nilradical is zero. Below we avoid this restriction on $R$.

#### Theorem 6A.6 (Testing a flag on fibres)

A module $M$ as in Convention 6A.1 has an integral Weyl filtration if and only if $M(\mathfrak m)$ has a Weyl filtration for every maximal ideal $\mathfrak m$ of $R$. The same criterion holds for dual Weyl filtrations and for tilting modules.

**Proof.**

Only sufficiency remains. Take the union of the supports, or simply the support over $R$. It is Weyl invariant, since every nonzero finite projective weight space is detected by a maximal residue field and field supports are invariant. Choose a maximal weight $\lambda$. It is dominant. Indeed a negative coordinate would give a larger weight by reflection.

There is a canonical evaluation

**(6A.7)**

$$
\Delta_R(\lambda)\otimes_R M_\lambda\xrightarrow{a} M,\qquad
 u x_\lambda\otimes m\longmapsto um .
$$

It exists by Proposition 3B.3. This formula specialises to the same evaluation without a Hom base change theorem. At each maximal ideal either the source vanishes or the field version Corollary 4C.2 applies. Hence $a$ is injective in each of these fibres with Weyl filtered cokernel there. Apply Lemma 6A.4 on each weight space. The global cokernel again satisfies Convention 6A.1. It has strictly smaller support because the whole $\lambda$-space was taken. Induct and take inverse images of the resulting filtration. Apply $\mathsf{D}$ for the dual statement, using projectivity of the weight spaces.

∎

#### Corollary 6A.8

Over every commutative $\mathbb{A}$-algebra, the categories of integral Weyl filtered, dual Weyl filtered and tilting modules are closed under finite sums, direct summands, extensions and tensor products. The tilting category is rigid, i.e. it admits left and right duals.

**Proof.**

All operations preserve the projectivity convention, including extensions since the underlying sequences split over the base. Apply the field results on fibres and then Theorem 6A.6.

∎

### 6B. Integral orthogonality

We compute Ext over $S=\mathcal{S}_R(\pi)$, where $\pi$ is any sufficiently large finite saturated set. The deletion proof Lemma 4B.1 works over $R$.

#### Lemma 6B.1

For finitely generated projective $R$-modules $P,Q$ and $\lambda,\mu\in\pi$,

$$
\mathrm{Ext}^j_S\big(\Delta_R(\lambda)\otimes_R P,\nabla_R(\mu)\otimes_R Q\big)
 \simeq
 \begin{cases}
 \mathrm{Hom}_R(P,Q) & j=0,\ \lambda=\mu,\\
 0 & \text{otherwise}.
 \end{cases}
$$

For $j=0$ and $\lambda=\mu$, the inverse isomorphism sends $h$ to $c_\lambda\otimes h$.

**Proof.**

It suffices to take $P=Q=R$ by sums and summands. Delete down to the union of the two downward closures. If $\lambda$ is maximal, then $\Delta_R(\lambda)=S1_\lambda$ is projective, and we read off the asserted result on the $\lambda$-space of the target. Otherwise $\mu$ is maximal. Here $\nabla_R(\mu)=\mathrm{Hom}_R(1_\mu S,R)$ with the left action induced by right multiplication, using $\tau$. Hence

$$
\mathrm{Hom}_S(X,\nabla_R(\mu))=\mathrm{Hom}_R(1_\mu X,R).
$$

A projective resolution of $\Delta_R(\lambda)$ is split exact over $R$ when augmented, since $S$ and $\Delta_R(\lambda)$ are projective over $R$. Taking a weight and then applying $\mathrm{Hom}_R(-,R)$ thus gives no positive cohomology. The $\mu$-space of $\Delta_R(\lambda)$ is zero. This proves all cases.

∎

#### Theorem 6B.2 (Change of rings on Hom)

Let $M$ have an integral Weyl filtration and $N$ an integral dual Weyl filtration. Then $\mathrm{Hom}_{\dot{U}_R}(M,N)$ is finitely generated projective over $R$, all positive Ext groups vanish, and for every commutative $R$-algebra $B$ the natural map

**(6B.3)**

$$
B\otimes_R\mathrm{Hom}_{\dot{U}_R}(M,N)\longrightarrow
    \mathrm{Hom}_{\dot{U}_B}(M_B,N_B)
$$

is an isomorphism. Let $P_\lambda,Q_\lambda$ be the multiplicity modules of the two filtrations, taking direct sums for repeated labels. There is a noncanonical isomorphism

$$
\mathrm{Hom}_{\dot{U}_R}(M,N)\cong
            \bigoplus_\lambda (P_\lambda)^*\otimes_R Q_\lambda .
$$

**Proof.**

Apply Lemma 6B.1 and induct on the filtrations, first in the target, then in the source. Each step gives a short exact Hom sequence with projective outer terms. It splits over $R$, proving the last formula. For the assertion about the natural map, tensor such a sequence with $B$ and compare with the short exact sequence over $B$.

~~~latex
\[
\begin{tikzcd}[column sep=1.4em]
 0\arrow[r]&B\otimes H'\arrow[r]\arrow[d,"\sim"']&
 B\otimes H\arrow[r]\arrow[d]&B\otimes H''\arrow[r]\arrow[d,"\sim"]&0\\
 0\arrow[r]&H'_B\arrow[r]&H_B\arrow[r]&H''_B\arrow[r]&0
\end{tikzcd}
\]
~~~

Here the bottom row denotes Hom spaces computed after base change. The outer vertical maps are isomorphisms by induction. For a single pair of sections this is exactly the normalisation in the lemma and base change on finite projective modules. The middle map is consequently an isomorphism. No flatness is needed.

∎

#### Remark 6B.4

The isomorphism in (6B.3) is compatible with composition when the three Hom spaces satisfy the hypotheses. The last direct sum formula in the theorem involves choices of splittings. There is no assertion that ordinary matrix multiplication in this direct sum describes composition. The two-string algebra at the start of the lecture is already a counterexample.

#### Example 6B.5 (A Hom space which jumps)

Take $\Delta_\mathbb{A}(2)$ for $\mathrm{SL}_2$. A map from $\mathbf{1}$ is an invariant vector. Its only possible value on $1$ is $a u_1$. We have $Eu_1=[2]u_0$ and $Fu_1=[2]u_2$, whence $a=0$ over $\mathbb{A}$. After specialising to $[2]=0$ every $a$ works. Thus

$$
k\otimes_\mathbb{A}\mathrm{Hom}(\mathbf{1},\Delta_\mathbb{A}(2))=0,\qquad
               \mathrm{Hom}(\mathbf{1},\Delta_k(2))\cong k.
$$

The target is missing the required dual Weyl filtration. Switching the two flags in the theorem would be a rather serious typo.

### 6C. From fibres to tensor words

#### Theorem 6C.1 (Integral comparison)

Let $\mathcal G$ be a finite set of generators of the monoid $X^+$. For each $\gamma\in\mathcal G$, let $F_\gamma$ be an integral tilting module with all weights at most $\gamma$ and with a one-dimensional $\gamma$-weight space in every fibre. For a module $M$ satisfying Convention 6A.1, the following are equivalent.

**(a)** $M$ is a summand of a finite sum of words in the $F_\gamma$.

**(b)** Every specialisation of $M$ to a field is tilting.

**(c)** $M(\mathfrak m)$ is tilting for every maximal ideal $\mathfrak m$ of $R$.

**(d)** $M$ has both integral filtrations.

**Proof.**

The first condition implies the second by the field theorem, and the second implies the third. The last two conditions are equivalent by Theorem 6A.6. Suppose they hold.

There is one finite sum $W$ of words such that every $M(\mathfrak m)$ splits off $W(\mathfrak m)$. To construct it, for every dominant $\lambda$ in the finite support of $M$ take a word whose top is $\lambda$. Repeat this word as many times as the number of generators in some finite generating set for $M_\lambda$ over $R$. This suffices by Proposition 5C.1, since the multiplicity of $T(\lambda)$ in a fibre cannot exceed its $\lambda$-weight dimension.

Over the local ring $R_{\mathfrak m}$ lift the two splitting maps from the residue field using Theorem 6B.2. Their composite on $M_{\mathfrak m}$ reduces to the identity, hence is invertible by the determinant test. Compose the retraction with its inverse. This puts $1_{M_{\mathfrak m}}$ in the image of the local composition map. Now consider the global map

$$
\mathrm{Hom}(W,M)\otimes_R\mathrm{Hom}(M,W)\longrightarrow\mathrm{End}(M),\qquad
       p\otimes i\longmapsto pi.
$$

The class of $1_M$ in its cokernel vanishes at all maximal ideals, hence is zero. Write $1_M=\sum_{a=1}^s p_a i_a$. The column of $i_a$ and row of $p_a$ split $M$ off $W^{\oplus s}$.

∎

#### Remark 6C.2

There is a small point in this last proof. Surjectivity onto a subspace containing the identity *in the residue field* does not immediately imply membership of the identity in the image over the local ring. We used the invertible composite first, and only then the global cokernel. The price of patching local splittings was a possible increase from $W$ to several copies of $W$.

#### Corollary 6C.3

Let the generators $F_\gamma$ satisfy the hypotheses of Theorem 6C.1. Suppose that evaluation of $\mathbf{Web}_R$ on these generators induces an isomorphism on each Hom space between words. Then

$$
\operatorname{Kar}^{\oplus}(B\otimes_R\mathbf{Web}_R)\ \simeq\ \mathbf{Tilt}_B
$$

for every commutative $R$-algebra $B$, where we extend scalars on the Hom spaces.

**Proof.**

Use Theorem 6B.2 on both words, Theorem 6C.1 over $B$, and Theorem 1D.5. Extending scalars in a linear presentation gives precisely the presentation with specialised coefficients by right exactness.

∎

#### Warning 6C.4

The order here is to specialise the category of words and *then* split idempotents. A category obtained by keeping only the original summands after specialisation might miss some of the new ones.

### 6D. A supply of integral letters in every type

It remains to construct the $F_\gamma$. The construction below is unlikely to give a small web presentation for a large exceptional group. Its virtue is that it terminates.

#### Lemma 6D.1

For every $\lambda\in\pi$, the module $\Delta_R(\lambda)$ admits a finite resolution over $S=\mathcal{S}_R(\pi)$ by finitely generated projectives, which remains a projective resolution after every base change. The surjection in degree zero may be chosen as

$$
S1_\lambda\longrightarrow\Delta_R(\lambda)
$$

with kernel filtered by standard modules of strictly larger highest weight, with projective multiplicity modules.

**Proof.**

Delete all labels strictly above $\lambda$, maximal ones first, stopping when $\lambda$ is maximal. At the deletion of $\nu$ the kernel on the column indexed by $\lambda$ is

$$
\Delta_R(\nu)\otimes_R 1_\nu S_{\rm current}1_\lambda .
$$

This is Theorem 3G.1 multiplied on the right by $1_\lambda$. The second factor is a weight space of the right standard and hence free over $R$. The column in the last quotient is $\Delta_R(\lambda)$. This proves the assertion about the kernel. By descending induction all its sections have finite projective resolutions. Splice them using the horseshoe lemma and append the column. For an extension, use the two surjections from projective modules in degree zero, lifting the one onto the quotient to a map into the middle term. Take the sum of the two maps and repeat on the kernels. Every augmented resolution just constructed splits over $R$ degree by degree starting at its projective target. Hence it specialises as claimed.

∎

#### Lemma 6D.2

If $\mathrm{Ext}^1_S(\Delta_R(\lambda),M)=0$ for all $\lambda\in\pi$, with $M$ as in Convention 6A.1 and supported in $W\pi$, then $M$ has an integral dual Weyl filtration.

**Proof.**

All higher Ext groups in the same direction vanish by dimension shifting. Indeed use the kernel in Lemma 6D.1 and descend on the label, starting with projective maximal standards. Apply $\mathrm{Hom}_S(-,M)$ to the finite resolution there. It gives a bounded complex of finite projective $R$-modules, since each term is a summand of a direct sum of copies of $M$. With positive cohomology zero, it is split exact in positive degrees. Start at the rightmost term and split off the surjection to it, then repeat. Base change preserves this property and commutes with Hom from the projective terms. Thus $\mathrm{Ext}^1$ vanishes in every field fibre, where Theorem 4C.1 applies. Finish with Theorem 6A.6.

∎

#### Theorem 6D.3 (Uniform tilting letters)

For every dominant weight $\lambda$ there is a finite free weight lattice $H_\mathbb{A}(\lambda)$ of highest weight $\lambda$ and highest weight multiplicity one which is tilting after every base change. It can be obtained by successive extensions of Weyl lattices. A finite family of these lattices generates the integral tilting category under tensor products, finite sums and direct summands after any base change.

**Proof.**

Work over $\mathbb{A}$ and put $\pi=\{\mu\in X^+\mid\mu\le\lambda\}$. Follow Proposition 4D.4, with a finite list of generators of $\mathrm{Ext}^1_S(\Delta_\mathbb{A}(\mu),M)$ in place of a basis. Such a list exists since $\mathbb{A}$ is Noetherian and the resolution in Lemma 6D.1 is finite with finite terms. The vanishing used for earlier labels follows just as over a field, by maximality in a smaller truncation and Lemma 4B.1. Each connecting map is onto. All successive extensions are free on weight spaces because the quotient weight spaces are free.

At the end we have a Weyl filtration by construction and a dual Weyl filtration by Lemma 6D.2. Both survive base change. For the last statement perform the construction on a finite set of monoid generators from Proposition 5C.1 and apply Theorem 6C.1.

∎

There is no bad-prime restriction on the existence of a finite integral tilting alphabet. A restriction can enter when we insist on a particular choice of letters, for example the Weyl lattices of fundamental weights. Restrictions on a particular list of web relations are a third issue.

#### Remark 6D.4

It would be wrong to take a collection of extension classes over $\mathbb{A}$ and assume without proof that it spans the corresponding Ext group in every fibre. The argument first kills the groups integrally for *all* labels. The finite split complexes in Lemma 6D.2 then do the specialisation. This order of operations avoids an unnecessary flatness assumption.

### 6E. One projector, exactly as many denominators as needed

Let $R$ be a localisation of $\mathbb{A}$ with fraction field $\mathbb K$. Let $W$ be an integral tilting module with weights at most $\lambda$ and $W_\lambda$ free of rank one. Choose a generator of $W_\lambda$. The integral analogues of (4E.2) are

$$
\Delta_R(\lambda)\xrightarrow{i}W\xrightarrow{p}\nabla_R(\lambda),
                  \qquad pi=c_\lambda .
$$

Here $i$ and $p$ are specified by the chosen top vector and its dual. They are a split injection and split surjection over $R$ as maps of underlying modules, by (6A.7) and duality. Write $c$ for $c_\lambda$. Over $\mathbb K$ it is invertible, and

**(6E.1)**

$$
P=i c^{-1} p
$$

is the projector onto the unique top simple summand. It acts by the identity on the highest weight line.

~~~latex
\[
 \picqt[.94]{\draw[usual](-.75,0)--(-.75,.62)(0,0)--(0,.62)(.75,0)--(.75,.62);
 \draw[usual](-.75,3.8)--(-.75,4.42)(0,3.8)--(0,4.42)(.75,3.8)--(.75,4.42);
 \draw[ext](0,.62)--(0,3.8);
 \foreach \y/\a in {.62/p,2.21/c^{-1},3.8/i}\node[ip,minimum width=2.2cm,minimum height=.65cm]at(0,\y){$\a$};
 \node[right]at(.13,1.4){$\nabla(\lambda)$};
 \node[right]at(.13,3.02){$\Delta(\lambda)$};
 \node[darkorchid,right]at(1.45,2.21){possible denominator};}
\]
~~~

#### Theorem 6E.2 (Denominator ideal)

The denominator ideal of $P$ is

$$
\{a\in R\mid aP\in\mathrm{End}_{\dot{U}_R}(W)\}
     =\operatorname{Ann}_R(\operatorname{coker} c)
     =\bigcap_\nu\operatorname{Ann}_R(\operatorname{coker} G_{\lambda,\nu}).
$$

In particular it depends only on the highest weight. At a prime $\mathfrak p$ the projector belongs to the localised endomorphism ring if and only if $\Delta_{\kappa(\mathfrak p)}(\lambda)$ is simple.

**Proof.**

Take a left inverse $l$ to $i$ and a right inverse $r$ to $p$ over $R$. These do not have to be intertwiners. Then $l(aP)r=ac^{-1}$. Conversely $aP=i(ac^{-1})p$. Hence the two rational maps are integral simultaneously. If integral, an equivariant rational map is equivariant on the lattice by torsion freeness. Now $ac^{-1}$ takes $\nabla_R(\lambda)$ into $\Delta_R(\lambda)$ exactly when $a\nabla_R(\lambda)\subseteq c\Delta_R(\lambda)$. Splitting into weights gives the last equality. The local assertion follows by reducing the square matrix $c$ and using Theorem 3C.2.

∎

#### Corollary 6E.3

For a discrete valuation ring obtained at a height one prime, the order of the denominator is the largest valuation of an elementary divisor of the Weyl form. The maximum is taken over all weight spaces. Over $\mathbb{A}$, up to a unit, a common denominator of least divisibility for the top projector in $V^{\otimes n}$ for $\mathrm{SL}_2$ is

~~~latex
\[
                  \operatorname{lcm}_{0\le j\le n}\bkbin nj_v .
\]
~~~

**Proof.**

Diagonalise over the discrete valuation ring. In the second assertion Example 3D.2 is already diagonal over $\mathbb{A}$. An intersection of finitely many principal ideals of a unique factorisation domain is generated by the least common multiple.

∎

#### Example 6E.4

In rank one for $n=3$ the full Gram determinant is $[3]^2$ and the denominator is $[3]$. For $n=4$ the middle entry is $[3]\bigl(v^2+v^{-2}\bigr)$ and the adjacent entry is $[4]=[2]\bigl(v^2+v^{-2}\bigr)$. The denominator is $[3][4]$, since $[2]$ and $[3]$ are coprime. In particular several identical zeros in a determinant need not give a pole of that order.

#### Proposition 6E.5

Let $G$ be a nonsingular square matrix over $\mathbb K$ with entries in $\mathbb{A}$. The contribution of this block to the denominator ideal is generated by

~~~latex
\[
  \det G \big/ \gcd\{\text{all minors of size } \rk(G)-1\}.
\]
~~~

For a one by one block the gcd is one. For the short-root matrix in type $D_n$ with even $n$, the generator is $v^{n-1}+v^{1-n}$ up to a unit.

**Proof.**

Write $G^{-1}$ using the adjugate and compare valuations at all irreducibles of the unique factorisation domain. The gcd divides the determinant by expansion. In even type $D$ all cofactors vanish at $x=0$ by the nullity computation in Proposition 5E.3, so each is divisible by $x$ in $\mathbb{Z}[x]$. The opposite-end cofactor along the path from the long leaf to a short leaf is $\pm x$. Indeed in the minor expansion the unique path between the deleted row and column is forced, and the other short leaf remains. Thus the gcd is $x$ also after substitution, giving the assertion.

∎

#### Remark 6E.6

Over positive characteristic the phrase least denominator requires specifying the order of operations. The assertions above concern the rational function and a fixed integral lattice. Computing a new rational function over $\mathbb{F}_p(v)$ and then reducing its fractions may introduce additional cancellations. The local simplicity test at a point avoids the ambiguity.

### 6F. Lifting and specialisation of other idempotents

#### Proposition 6F.1

Let $(R,\mathfrak m,k)$ be a complete Noetherian local $\mathbb{A}$-algebra, $W$ an integral tilting module and $A=\mathrm{End}_{\dot{U}_R}(W)$. Every finite orthogonal decomposition of $1$ into idempotents of $\mathrm{End}(W_k)$ lifts to one of $A$. Two lifts of the same ordered system are conjugate by a unit congruent to $1$ modulo $\mathfrak m A$. An idempotent in such a system is primitive precisely when its reduction is.

**Proof.**

By Theorem 6B.2 the reduction of $A$ is the specified endomorphism algebra. The ring $A$ is finite over $R$, hence complete and separated. Lift one idempotent to an arbitrary element $a$. Put $d=a^2-a$ and replace $a$ by $a'=3a^2-2a^3$. These polynomials in the one element commute. We have

$$
a'-a=-(2a-1)d,\qquad
 (a')^2-a'=d^2(4d-3).
$$

Thus each correction squares the error ideal. The sequence converges to an idempotent $e$. Continue in $(1-e)A(1-e)$ and take the last idempotent to be the complement. For two lifts $e_j,f_j$, the element $u=\sum f_je_j$ is congruent to $1$ and satisfies $ue_j=f_ju$. The geometric series makes $u$ invertible. Finally no nonzero idempotent lies in $\mathfrak m A$ since such an idempotent lies in every power. For an idempotent $e$, a splitting of its reduction lifts in $eAe$ by the same argument. This proves both implications concerning primitivity.

∎

#### Example 6F.2

If $W_k$ is indecomposable and $W$ has a decomposable generic fibre over a complete local domain, then the primitive identity on the special fibre lifts to a primitive identity over the local ring. It can cease to be primitive over the fraction field. Take $e_1^2=\delta e_1$ with nonzero $\delta$ in the maximal ideal of a complete discrete valuation ring. The generic primitive idempotents are $e_1/\delta$ and $1-e_1/\delta$. Neither belongs to the original order.

#### Proposition 6F.3 (A triangular comparison)

Let $R$ be a complete discrete valuation ring as above with fraction field $K$. Let $\widetilde T(\lambda)$ be a lift of $T_k(\lambda)$ obtained by splitting a finite sum of words in integral tilting modules. Then

$$
\widetilde T(\lambda)_K
 \cong T_K(\lambda)\oplus
          \bigoplus_{\mu<\lambda}T_K(\mu)^{\oplus d_{\mu\lambda}}.
$$

The numbers $d_{\mu\lambda}$ are independent of this lifting construction. For a finite sum $W$ of integral words, if $m_k$ and $m_K$ are the columns of multiplicities of indecomposable tiltings in its two fibres, then $m_K=Dm_k$, where $D$ has diagonal one and entries $d_{\mu\lambda}$ below the corresponding highest weights.

**Proof.**

The weight spaces of the lifted summand are finite projective over the local base, hence free, so its two characters are equal. Both fibres are tilting. The top line gives the displayed triangularity. The characters of indecomposable tiltings in each field are independent by their distinct leading weights. This proves uniqueness of the coefficients and the comparison by summing over a lifted decomposition.

∎

#### Remark 6F.4

Here a sum of words exists using Theorem 6D.3. Over $\mathbb{Z}_p$ with $v=1$ one can compare characteristic $p$ and characteristic zero, or over $k[[t]]$ with $v=q+t$ one can vary the quantum parameter without changing the ordinary characteristic. The two comparisons need not have the same matrix.

### 6G. How to certify an integral web basis

Let $W,W'$ be words in integral tiltings. Suppose their weight spaces are free over $\mathbb{A}$. Assume evaluation respects the defining relations and takes values in intertwiners. For diagrams $D_1,\ldots,D_s$ of this boundary we have maps

$$
\mathbb{A}^s\xrightarrow{u}\mathbf{Web}_\mathbb{A}(W,W')
                   \xrightarrow{\Gamma}\mathrm{Hom}(W,W').
$$

The criterion below uses surjectivity of $u$ and a left inverse to $\Gamma u$.

#### Proposition 6G.1

Assume the $D_i$ span the presented web space. Suppose there are $s$ $\mathbb{A}$-linear functionals on the matrices of the evaluations such that the matrix of their values on the $\Gamma(D_i)$ has unit determinant. If the generic Hom dimension is $s$, then the $D_i$ are a basis, evaluation is an isomorphism, and both assertions survive arbitrary change of scalars.

**Proof.**

The tests give a left inverse to $\Gamma u$. Its cokernel is a projective module of rank zero by Theorem 6B.2, hence zero. Now use surjectivity of $u$. The specialisation assertion follows from the presentation and the same Hom theorem.

∎

#### Remark 6G.2

Spanning the image, spanning the formal web category, and spanning the full intertwiner space are three separate statements. The first need not imply either of the other two. Even if a generic basis has the right cardinality, its determinant might be $2$.

#### Example 6G.3

Over $\mathbb{Z}$, the vectors $(1,1),(1,-1)$ span $\mathbb{Q}^2$ after extension and remain independent over $\mathbb{Z}$. Their reductions modulo two coincide. The determinant is $-2$, which is not a unit. The advantage of a triangular evaluation with Laurent monomials on the diagonal should now be clear.

### 6H. A presentation one can always find

Suppose the letters are integral tiltings with free weight spaces and explicit divided power matrices. On a pair of words let $F$ be the free module of all weight-preserving matrices. Form the finite system

$$
C\colon F\longrightarrow G,\qquad
       M\longmapsto(A_{W'} M-M A_W)_A ,
$$

using the operators of Proposition 2F.1 with *all* degrees between weights in the support, and recording the relevant rectangular blocks in a free module $G$. Thus $\ker C$ is the space of intertwiners.

#### Lemma 6H.1

There is an integral matrix $B\colon G\to F$ with $CBC=C$.

**Proof.**

The rank of $C$ is the same in every residue field of $\mathbb{A}$ by the Hom formula and the fixed characters. Every minor larger than that rank vanishes generically and hence over $\mathbb{A}$. Around every prime one minor of the rank is a unit. Reduce locally to an identity block with a zero complementary block by row and column operations. The image and cokernel are therefore finitely presented locally free modules. Split both defining short exact sequences and use the inverse on the image, extended by zero on a complement.

∎

#### Definition 6H.2 (A presentation by boxes)

Take the given letters as colours. For each pair of words $W,W'$ solve $CBC=C$ over $\mathbb{A}$ and put $P=1-BC$. One may enumerate Laurent polynomial matrices by increasing bounds on exponents and coefficients. The lemma guarantees termination.

**Generators.** For every matrix unit $e_a\in F$ take one formal box $b_a\colon W\to W'$. Write $b(m)=\sum m_a b_a$ for $m=\sum m_a e_a$.

**Relations.** Impose the four rules below on all matching boundaries, including the empty word. Each $P$ is taken at the boundary of its argument.

~~~latex
\begin{align*}
 b_a&=b(Pe_a),& 1_W&=b(1_W),\\
 b_a b_c&=b\big((Pe_a)(Pe_c)\big),&
 b_a\otimes b_c&=b\big((Pe_a)\otimes(Pe_c)\big).
\end{align*}
~~~

In the last two rules multiply or tensor ordinary matrices before applying $b$.

#### Theorem 6H.3

Evaluation $b_a\mapsto Pe_a$ induces a monoidal equivalence from the presented category to the full category of words over $\mathbb{A}$. This equivalence persists after any change of scalars.

**Proof.**

Since $CP=0$ and $P$ is identity on $\ker C$, we have $P^2=P$ and $PF=\ker C$. The first relation identifies the module of individual boxes with $PF$. All relations are true on matrices. Conversely every diagram reduces to a linear combination of single boxes, and the inverse to evaluation on a matrix $m\in PF$ is $b(m)$. Thus there are no further relations. Use Theorem 6B.2 to specialise.

∎

Each calculation uses finitely many boxes. There is no bound on their number of legs.

**How much redundancy?**
Take the natural module $V$ for $\mathrm{SL}_2$. On $V\to V$ a weight-preserving matrix has just two diagonal entries $(a,b)$. Commuting with $E$ says $a=b$. We can take $P(a,b)=(a,a)$. The first two rules now give

$$
b_1=b_1+b_2,\qquad b_2=0,\qquad 1_V=b_1+b_2.
$$

We have just invented two boxes to draw a straight line.

## Lecture 7. Temperley–Lieb diagrams and the evaluation functor

*The cup and cap have two-by-two coefficient matrices. Their product depends on how we join the ends.*

### 7A. Generators and relations

#### Definition 7A.1 (Rumer–Teller–Weyl,Temperley–Lieb)

Let $R$ be a commutative ring and $\delta\in R$. The strict $R$-linear monoidal category $\mathbf{TL}_R(\delta)$ is generated by one object, drawn as a string. Write $n$ for its $n$th tensor power. Thus $0$ denotes the empty word $\mathbf{1}$.

**Generating morphisms.** The cup and cap are

~~~latex
\[
    c=\picqt[.92]{\ROcup}\ \colon 0\longrightarrow 2
    \qquad\qquad
    b=\picqt[.92]{\ROcap}\ \colon 2\longrightarrow 0 .
\]
~~~

**Relations.** The two snake identities and the circle relation are as follows, with $1$ denoting a straight string.

~~~latex
\[
 \picqt[.8]{\draw[usual](0,0)--(0,.98)arc(180:0:.5)--(1,.57)arc(180:360:.5)--(2,2.05);}
 \ =\ \picqt[.8]{\draw[usual](0,0)--(0,2.05);}
 \ =\ \picqt[.8]{\draw[usual](2,0)--(2,.98)arc(0:180:.5)--(1,.57)arc(0:-180:.5)--(0,2.05);}
 \qquad\qquad
 \picqt[.8]{\draw[usual](0,0)circle(.62);}\ =\ \delta\,\id_0
\]
~~~

$$
(b\otimes1)(1\otimes c)=1=(1\otimes b)(c\otimes1),
 \qquad bc=\delta\,\mathrm{id}_0 .
$$

Write $\mathbf{TL}_R(m,n)=\mathrm{Hom}_{\mathbf{TL}_R(\delta)}(m,n)$ and $\mathbf{TL}_n(R)=\mathbf{TL}_R(n,n)$ when $\delta$ is understood. We omit $R$ when it is clear.

#### Proposition 7A.2 (The matching basis)

The $R$-module $\mathbf{TL}_R(m,n)$ has a basis indexed by crossingless perfect matchings of $m$ bottom and $n$ top points in a rectangle, up to planar isotopy fixing the boundary. Composition is stacking, with a factor of $\delta$ for each closed component.

A *through string* joins the bottom to the top. These matchings have two, zero and two through strings, respectively.

~~~latex
\[
\underbrace{\picqt[.74]{
 \draw[usual](0,0)--(0,2.1)(1,0)--(1,.36)arc(180:0:.5)--(2,0)
 (3,0)..controls(3,1.48)and(5,.62)..(5,2.1)
 (1,2.1)--(1,1.75)arc(180:360:.5)--(2,2.1)
 (3,2.1)--(3,1.75)arc(180:360:.5)--(4,2.1);
 \foreach \x in {0,...,5}\fill[spinach](\x,2.1)circle(.077);
 \foreach \x in {0,...,3}\fill[darkorchid](\x,0)circle(.077);}}_{4\longrightarrow6}
\qquad
\underbrace{\picqt[.74]{
 \draw[usual](0,2.1)--(0,1.71)arc(180:360:1.5)--(3,2.1)
 (1,2.1)--(1,1.71)arc(180:360:.5)--(2,2.1);
 \foreach \x in {0,...,3}\fill[spinach](\x,2.1)circle(.077);}}_{0\longrightarrow4}
\qquad
\underbrace{\picqt[.74]{
 \draw[usual](0,0)--(0,2.1)(1,0)--(1,2.1);
 \foreach \x in {0,1}\fill[spinach](\x,2.1)circle(.077);
 \foreach \x in {0,1}\fill[darkorchid](\x,0)circle(.077);}}_{2\longrightarrow2}
\]
~~~

**Proof.**

First make a category with the indicated basis and stacking rule. Erasing two seams in either order gives the same pairing and the same number of circles. This proves associativity. Juxtaposition gives the tensor product. Both snakes straighten and the circle has value $\delta$, so we have a functor from the presented category. Cutting a matching at successive extrema proves fullness.

For faithfulness straighten a composite of elementary layers. Count how many outputs of a cup immediately below a cap go into that cap.

~~~latex
\[
\begin{array}{ccc}
\picqt[.8]{
 \draw[usual](0,0)--(0,.85)arc(180:0:.5)--(1,0)
 (2,1.7)--(2,.82)arc(180:360:.5)--(3,1.7);
 \draw[dashed,gray](-.2,.84)--(3.2,.84);}
&
\picqt[.8]{
 \draw[usual](0,0)--(0,.85)arc(180:0:.5)--(1,.82)arc(180:360:.5)--(2,1.7);
 \draw[dashed,gray](-.2,.84)--(2.2,.84);}
&
\picqt[.8]{
 \draw[usual](0,.85)circle(.63);
 \draw[dashed,gray](-.88,.85)--(.88,.85);}
\\[3pt]
 0\text{. Interchange.}&\qquad1\text{. Straighten.}\qquad&2\text{. Multiply by }\delta.
\end{array}
\]
~~~

In the first case the pieces are disjoint, so interchange moves the cap below the cup. The other two moves remove two extrema. Induct lexicographically on the number of extrema and the number of cup-before-cap pairs, reading upwards. We end with all caps at the bottom, all cups at the top and the remaining strings in order.

For a fixed pairing we must draw the inner arcs before the outer ones, working in from each boundary. Any two such orders differ by swaps of disjoint arcs. To see this, move the desired first arc past its predecessors and repeat. Interchange permits exactly these swaps. Thus each matching gives a single normal form. Its image is the corresponding basis vector.

∎

#### Example 7A.3

The dashed line marks the intermediate boundary in a product $4\to4\to2$.

~~~latex
\[
 \picqt[.83]{
 \draw[usual](0,0)--(0,1.85)(1,0)--(1,1.85)
 (2,0)--(2,.24)arc(180:0:.5)--(3,0)
 (2,1.85)--(2,1.6)arc(180:360:.5)--(3,1.85);
 \draw[usual](0,1.85)--(0,3)(1,1.85)--(1,3)
 (2,1.85)--(2,2.1)arc(180:0:.5)--(3,1.85);
 \draw[densely dashed,darkorchid](-.3,1.85)--(3.3,1.85);}
 \quad=\quad
 \picqt[.83]{
 \draw[usual](0,0)--(0,3)(1,0)--(1,3)
 (2,0)--(2,.24)arc(180:0:.5)--(3,0);
 \draw[usual,tomato](2.5,1.86)circle(.58);}
 \quad=\quad\delta\
 \picqt[.83]{\draw[usual](0,0)--(0,1.84)(1,0)--(1,1.84)
 (2,0)--(2,.24)arc(180:0:.5)--(3,0);}
\]
~~~

At $\delta=0$ the product vanishes. The last matching remains a basis vector.

### 7B. Evaluation on the natural module

We work over $\mathbb{A}=\mathbb{Z}[v,v^{-1}]$ with $\delta=-[2]_v$ and specialise afterwards. One string represents $V=\mathbb{A} x\oplus\mathbb{A} y$, with action

~~~latex
\[
\begin{array}{c|rrr|r}
 &E&F&K&\wt\\\midrule
 x&0&y&vx&1\\
 y&x&0&v^{-1}y&-1
\end{array}
\qquad
\picqt[.96]{
 \node[box] (y) at (0,0) {$y$};
 \node[box] (x) at (3,0) {$x$};
 \draw[->,thick,spinach] (y) to[bend left=32] node[above]{$E$}(x);
 \draw[->,thick,darkorchid] (x) to[bend left=32] node[below]{$F$}(y);}
\]
~~~

The higher divided powers are zero. On the tensor square we use

$$
\Delta(E)=E\otimes1+K\otimes E,\qquad
 \Delta(F)=F\otimes K^{-1}+1\otimes F .
$$

Write $yx=y\otimes x$ and similarly for the other basis vectors. The divided powers of degree two already matter.

**(7B.1)**

$$
\begin{array}{c|rrrr}
 & E&F&E^{(2)}&F^{(2)}\\\midrule
 xx&0&xy+v^{-1}yx&0&yy\\
 xy&vxx&vyy&0&0\\
 yx&xx&yy&0&0\\
 yy&xy+v^{-1}yx&0&xx&0
\end{array}
$$

For instance, $F^2xx=(v+v^{-1})yy$. Calculate $F^{(2)}xx$ in $\mathbb{Q}(v)$ and take the result back to $\mathbb{A}$. It now specialises to $yy$ even if $F^2xx$ specialises to zero.

The cup is determined by its value on $1$ and the cap by its values on the four words.

~~~latex
\[
 \picqt[.9]{\ROcup}
 \qquad\longmapsto\qquad
 xy-vyx
 \qquad\qquad
 \picqt[.9]{\ROcap}
 \qquad\longmapsto\qquad
 \begin{array}{r@{\ \mapsto\ }l}
 xy&-v^{-1}\\[-2pt]yx&1\\[-2pt]xx,yy&0
 \end{array}
\]
~~~

The coefficient of $yx$ in the cup is $-v$. If you replace it by $-v^{-1}$, about half of the books on your desk will agree with you. The coproduct in this book will object.

#### Definition 7B.2

Write $C\colon\mathbb{A}\to V\otimes V$ and $B\colon V\otimes V\to\mathbb{A}$ for the images of $c$ and $b$, respectively. With rows and columns in the order $x,y$, their coefficient matrices are

$$
(C^{ij})_{i,j}=\begin{pmatrix}0&1\\-v&0\end{pmatrix},
 \qquad (B_{ij})_{i,j}=\begin{pmatrix}0&-v^{-1}\\1&0\end{pmatrix}.
$$

In the first matrix the row is the first output. In the second matrix the row is the first input.

#### Lemma 7B.3

The maps $B$ and $C$ are intertwiners and satisfy

**(7B.4)**

~~~latex
\begin{align}
 (B\otimes1)(1\otimes C)&=\id_V=(1\otimes B)(C\otimes1),
   & BC&=\delta\id_{\A},\qquad \delta=-v-v^{-1}.\label{ro:snakes}
\end{align}
~~~

**Proof.**

The weight requirement is built in. Subtract $v$ times the third row in (7B.1) from the second. This checks $C$. The vector $xy+v^{-1}yx$ lies in the kernel of $B$ and $B$ vanishes off weight zero. This checks $B$. There are no further divided powers to check by weights.

The two snakes say that the coefficient matrices are inverse. The loop uses the same indices in both factors. Indeed

$$
\sum_k B_{ik}C^{kj}=\delta_i^j=\sum_k C^{jk}B_{ki},
 \qquad \sum_{i,k} B_{ik}C^{ik}=-v^{-1}-v.
$$

Done.

∎

**Normalisation.**
Weight zero gives $C(1)=\alpha\,xy+\beta\,yx$ and $E$ gives $\beta=-v\alpha$. The snakes force $\alpha$ to be a unit and determine $B$. Rescaling $C$ and $B$ by inverse units leaves $\delta$ unchanged.

#### Warning 7B.5

Over $\mathbb{C}$ at $q=-1$ we have $C(1)=xy+yx$ and $\delta=2$. For the ordinary algebraic group $\mathrm{SL}_2$ in characteristic zero the invariant line is alternating and the snakes force $\delta=-2$. At $-1$ we therefore specialise the divided power form. In characteristic two, $-1=1$.

#### Theorem 7B.6 (Evaluation)

For $\delta=-[2]_v$ the following assignment defines an $\mathbb{A}$-linear monoidal functor

~~~latex
\[
 \ROev\colon \TL_\A(\delta)\longrightarrow\Fund_\A(\SL_2),\qquad
 n\mapsto \ROve n,\quad
 \picqt[.58]{\ROcup}\mapsto C,\quad
 \picqt[.58]{\ROcap}\mapsto B .
\]
~~~

The same matrices define the functor after arbitrary base change from $\mathbb{A}$.

**Proof.**

By Lemma 7B.3 the two matrices satisfy precisely the three required relations. Apply Lemma 1B.2.

∎

In Lecture 8 we show that every intertwiner has a unique expansion in matchings.

### 7C. Three strings

Put $e=cb$ and $e_i=1^{\otimes(i-1)}\otimes e\otimes1^{\otimes(n-i-1)}$. Thus $\Gamma(e)=CB$, giving $e_1$ of the opening example at $q=1$. We often suppress $\Gamma$. On the word basis $xx,xy,yx,yy$,

~~~latex
\[
 \ROev\left(\picqt[.8]{\ROh}\right)=
 \begin{pmatrix}
 0&0&0&0\\
 0&-v^{-1}&1&0\\
 0&1&-v&0\\
 0&0&0&0
 \end{pmatrix}.
\]
~~~

This matrix is symmetric. Stacking gives

**(7C.1)**

$$
e_i^2=\delta e_i,\qquad e_i e_{i\pm1}e_i=e_i,\qquad
 e_i e_j=e_j e_i\quad(|i-j|>1).
$$

Here $1\le i,j<n$, with $i\pm1$ in the same range whenever it occurs.

#### Example 7C.2

These are the five diagrams in $\mathbf{TL}_3(\mathbb{A})$. The order of the last two matters.

~~~latex
\[
\begin{array}{ccccc}
 \picqt[.76]{\draw[usual](0,0)--(0,1.8)(1,0)--(1,1.8)(2,0)--(2,1.8);}
 &\picqt[.76]{\ROa}
 &\picqt[.76]{\ROb}
 &\picqt[.76]{
 \draw[usual](0,0)..controls(0,1.52)and(2,.28)..(2,1.8);
 \begin{scope}[xshift=1cm]\ROcap\end{scope}
 \begin{scope}[yshift=1.03cm]\ROcup\end{scope}}
 &\picqt[.76]{
 \draw[usual](2,0)..controls(2,1.52)and(0,.28)..(0,1.8);
 \ROcap\begin{scope}[xshift=1cm,yshift=1.03cm]\ROcup\end{scope}}\\[3pt]
 1&e_1&e_2&e_1e_2&e_2e_1
\end{array}
\]
~~~

Three through strings force the identity. One through string leaves two choices for the cap and two for the cup. For example

$$
e_1e_2(xyx)=xyx-vyxx,\qquad
 e_2e_1(xyx)=-v^{-1}xxy+xyx .
$$

Write $c_1=c\otimes1$, $c_2=1\otimes c$ and $b_1,b_2$ for the corresponding caps. The four nonidentity diagrams are $c_i b_j$. The two cases for $b_j c_r$ are

~~~latex
\[
 b_1c_1=\picqt[.68]{
  \draw[usual](0,1.1)circle(.52)(1.6,0)--(1.6,2.2);
  \draw[densely dashed,darkorchid](-.74,1.1)--(1.82,1.1);}
 =\delta\,\picqt[.68]{\draw[usual](0,0)--(0,2.2);}
 \qquad\qquad
 b_1c_2=\picqt[.68]{
  \draw[usual](0,0)--(0,1.1)arc(180:0:.5)--(1,1.1)arc(180:360:.5)--(2,2.2);
  \draw[densely dashed,darkorchid](-.23,1.1)--(2.23,1.1);}
 =\picqt[.68]{\draw[usual](0,0)--(0,2.2);}
 \ .
\]
~~~

Reflection gives the other two entries. Hence

**(7C.3)**

$$
(c_i b_j)(c_r b_s)=G_{jr} c_i b_s,\qquad
 G=\begin{pmatrix}\delta&1\\1&\delta\end{pmatrix}.
$$

The Gram matrix $G$ has determinant $\delta^2-1=[3]_v$. At $\delta=0$ both diagonal entries vanish and $G$ is invertible.

#### Remark 7C.4

The category presentation also gives the maps $1\to3$ used in (7C.3). We can use such rectangular diagrams to prove that the $e_i$ generate $\mathbf{TL}_n(R)$.

Let $c_i^{(n)}\colon n-2\to n$ insert a cup at $i,i+1$, and $b_i^{(n)}$ be its upside down version. We omit $(n)$ when clear, as for $n=3$ above. The snakes give

$$
c_i^{(n)}= e_i e_{i+1}\cdots e_{n-2}c_{n-1}^{(n)},\qquad
 b_j^{(n)}= b_{n-1}^{(n)}e_{n-2}\cdots e_j.
$$

Here and below a product can be empty. For $n=5$ the first formula starts as follows.

~~~latex
\[
 \picqt[.7]{
 \foreach \x in {0,1,2}\draw[usual](\x,0)--(\x,1.2);
 \begin{scope}[xshift=3cm,yshift=.43cm]\ROcup\end{scope}}
 \ \xrightarrow{\ e_3\ }\ 
 \picqt[.7]{
 \foreach \x in {0,1}\draw[usual](\x,0)--(\x,1.2);
 \draw[usual](2,0)..controls(2,.53)and(4,.05)..(4,1.2);
 \begin{scope}[xshift=2cm,yshift=.43cm]\ROcup\end{scope}}
 \ \xrightarrow{\ e_2\ }\ 
 \picqt[.7]{
 \draw[usual](0,0)--(0,1.2)(1,0)..controls(1,.53)and(3,.05)..(3,1.2)
 (2,0)..controls(2,.53)and(4,.05)..(4,1.2);
 \begin{scope}[xshift=1cm,yshift=.43cm]\ROcup\end{scope}}
\]
~~~

A nonidentity basis diagram factors as $c_i^{(n)} D b_j^{(n)}$ by taking any adjacent cup at the top and adjacent cap at the bottom. Move both to the right as above. In the middle we are left with

$$
c_{n-1}^{(n)} D b_{n-1}^{(n)}=(D\otimes1_2)e_{n-1}.
$$

Induction on $n$ finishes the proof without dividing by $\delta$.

### 7D. Matrix entries of a matching

One can multiply the matrices of the elementary layers or colour the strings. In a straightened matching put the same colour at the ends of a through string and opposite colours at each cup or cap. Multiply the following local entries, reading the two ends from left to right.

~~~latex
\[
\begin{array}{cccc}
\picqt[.98]{\ROcup\node[above,spinach] at (0,.77){$x$};\node[above,darkorchid] at (1,.77){$y$};}
&
\picqt[.98]{\ROcup\node[above,darkorchid] at (0,.77){$y$};\node[above,spinach] at (1,.77){$x$};}
&
\picqt[.98]{\ROcap\node[below,spinach] at (0,0){$x$};\node[below,darkorchid] at (1,0){$y$};}
&
\picqt[.98]{\ROcap\node[below,darkorchid] at (0,0){$y$};\node[below,spinach] at (1,0){$x$};}
\\[3pt]
 1&-v&-v^{-1}&1
\end{array}
\]
~~~

The boundary colours determine the entry. It is zero for an inconsistent colouring and the indicated product otherwise. Before straightening, sum over internal colours at each cut. This is matrix multiplication.

#### Example 7D.1

Only the output colours on the last two strings change.

~~~latex
\[
\picqt[.96]{
 \draw[usual](0,0)--(0,1.86)
 (1,0)--(1,.2)arc(180:0:.5)--(2,0)
 (1,1.86)--(1,1.66)arc(180:360:.5)--(2,1.86);
 \foreach \i/\j in {0/x,1/y,2/x}\node[below,darkorchid]at(\i,0){$\j$};
 \foreach \i/\j in {0/x,1/x,2/y}\node[above,spinach]at(\i,1.86){$\j$};}
 \ \leadsto\ 1
 \qquad\qquad
\picqt[.96]{
 \draw[usual](0,0)--(0,1.86)
 (1,0)--(1,.2)arc(180:0:.5)--(2,0)
 (1,1.86)--(1,1.66)arc(180:360:.5)--(2,1.86);
 \foreach \i/\j in {0/x,1/y,2/x}\node[below,darkorchid]at(\i,0){$\j$};
 \foreach \i/\j in {0/x,1/y,2/x}\node[above,spinach]at(\i,1.86){$\j$};}
 \ \leadsto\ -v .
\]
~~~

Thus $e_2(xyx)=xxy-vxyx$.

For an independent check of a matrix, let $w=w_1\cdots w_n$ and put

$$
\mathrm{wt}_{<i}(w)=\sum_{j<i}\mathrm{wt} w_j,\qquad
 \mathrm{wt}_{>i}(w)=\sum_{j>i}\mathrm{wt} w_j .
$$

Write $w^S$ for the word with the letters at positions in $S$ switched.

#### Proposition 7D.2 (Divided powers on words)

With $X$ and $Y$ the sets of positions of $x$ and $y$ in $w$, respectively,

~~~latex
\begin{align*}
 E^{(r)}w&=\sum_{\substack{S\subseteq Y\\|S|=r}}
    v^{\binom r2+\sum_{i\in S} \wt_{<i}(w)} w^S,\\
 F^{(r)}w&=\sum_{\substack{S\subseteq X\\|S|=r}}
    v^{\binom r2-\sum_{i\in S} \wt_{>i}(w)} w^S.
\end{align*}
~~~

All the weights in the exponents are taken *before* the switches.

**Proof.**

For $F$ we pick an $x$ and count weights to its right. The exponent is the negative of that count. Iterate $r$ times for a fixed set $S$. Changing an $x$ on the right before an $x$ on the left contributes an extra $2$ to the exponent. Thus the sum over orders of the switches gives the factor

$$
\sum_{\sigma\in\mathfrak S_r}v^{2\operatorname{inv}(\sigma)}
   =\prod_{j=1}^r(1+v^2+\cdots+v^{2j-2})
   =v^{\binom r2}[r]_v!.
$$

The middle equality inserts the largest letter in all possible positions. For $E$ the extra $2$ occurs for the opposite order, with the same sum. Cancel in the Laurent polynomial ring.

∎

#### Calculation 7D.3

In $xyxx$ switch the first and third letters. The exponents for $F$ separately are $-1$ and $-1$. Switch the third letter first and the exponent for the first becomes $1$.

~~~latex
\[
\begin{tikzpicture}[anchorbase]
 \node[box](a)at(0,0){$xyxx$};
 \node[box](b)at(3,1){$yyxx$};
 \node[box](c)at(3,-1){$xyyx$};
 \node[box](d)at(6,0){$yyyx$};
 \draw[->,thick,darkspinach](a)--node[above]{$v^{-1}$}(b);
 \draw[->,thick,darkspinach](b)--node[above]{$v^{-1}$}(d);
 \draw[->,thick,darkorchid](a)--node[below]{$v^{-1}$}(c);
 \draw[->,thick,darkorchid](c)--node[below]{$v$}(d);
\end{tikzpicture}
\qquad
 \frac{v^{-2}+1}{[2]_v}=v^{-1}.
\]
~~~

The exponent in Proposition 7D.2 is $1-1-1=-1$, so the formula needs no division.

#### Warning 7D.4 (Checking $E$ and $F$)

Over $\mathbb{C}$ take $q=\sqrt{-1}$ and consider $z_i=F^{(i)}x^6$. By Proposition 7D.2 these seven vectors are nonzero. On $z_3$ we have weight zero and

~~~latex
\[
 Ez_3=[4]_q z_2=0,\qquad Fz_3=[4]_q z_4=0,\qquad
 E^{(2)}z_3=\RObin52_q z_1=-2z_1.
\]
~~~

Indeed `$\RObin52_v=[5]_v(v^2+v^{-2})$`. Testing only $E$ and $F$ would incorrectly count $z_3$ as an invariant.

**A finite test.**
A matrix `$\ROve m\to\ROve n$` is an intertwiner if it preserves integer weights and commutes with the operators of Proposition 7D.2 for $1\le r\le\max(m,n)$. Together with the weight projections these suffice, since higher divided powers act by zero. The test works over rings with nilpotents.

### 7E. Crossings and braidings

Write $R^\pm=R^\pm_{1,1}$ for the crossings of two strings. In $R^+$ the left string passes over the right one. Put

**(7E.1)**

~~~latex
\begin{equation}\label{ro:cross}
 R^+=\picqt[.84]{\ROpos}
 =v\ \picqt[.64]{\ROtwo}+\picqt[.64]{\ROh},
 \qquad
 R^-=\picqt[.84]{\ROneg}
 =v^{-1}\ \picqt[.64]{\ROtwo}+\picqt[.64]{\ROh}.
\end{equation}
~~~

Crossings abbreviate linear combinations of crossingless diagrams. In the word basis these act by

$$
\begin{array}{c|cc}
 w& R^+(w)&R^-(w)\\\midrule
 xx&vxx&v^{-1}xx\\
 xy&yx+(v-v^{-1})xy&yx\\
 yx&xy&xy-(v-v^{-1})yx\\
 yy&vyy&v^{-1}yy
\end{array}
$$

At $q=1$, both crossings give the ordinary flip. In Lecture 10 these crossings reappear as $R^{\pm}_{1,1}$ in (10C.1).

#### Lemma 7E.2

On $n$ strings the crossings $R_i^+=v1+e_i$ at positions $i,i+1$ satisfy the braid relations and

$$
(R_i^+-v1)(R_i^++v^{-1}1)=0.
$$

Their inverses are $R_i^-=v^{-1}1+e_i$ by (7E.1).

**Proof.**

The quadratic and the inverse formulas follow from $e_i^2=-(v+v^{-1})e_i$. Far commutation is clear. For adjacent strings put $r_i=a1+d e_i$. Expansion gives

$$
r_i r_{i+1}r_i-r_{i+1}r_i r_{i+1}
   =d(a^2+\delta ad+d^2)(e_i-e_{i+1}).
$$

Take $a=v$, $d=1$.

∎

~~~latex
\[
 \picqt[.87]{
 \draw[usual](2,0)--(2,.32)--(0,2.32);
 \draw[usual,crossline](1,0)--(0,1)--(0,1.32);
 \draw[usual,crossline](0,1.32)--(1,2.32);
 \draw[usual,crossline](0,0)--(2,2)--(2,2.32);}
 \qquad=\qquad
 \picqt[.87]{
 \draw[usual](2,0)--(0,2)--(0,2.32);
 \draw[usual,crossline](1,0)--(2,1)--(2,1.32);
 \draw[usual,crossline](2,1.32)--(1,2.32);
 \draw[usual,crossline](0,0)--(0,.32)--(2,2.32);}
\]
~~~

A braiding also has to be natural for cups. Sliding a cup through these crossings gives an extra scalar.

**(7E.3)**

~~~latex
\begin{equation}\label{ro:slide}
\picqt[.82]{
 \begin{scope}[xshift=1cm]\ROcup\end{scope}
 \draw[usual](1,.77)--(0,1.77)--(0,2.77)
 (2,.77)--(2,1.77)--(1,2.77);
 \draw[usual,crossline](0,0)--(0,.77)--(2,2.77);}
 \quad=\quad v\
 \picqt[.82]{
 \begin{scope}[yshift=2cm]\ROcup\end{scope}
 \draw[usual](0,0)..controls(0,1.5)and(2,.5)..(2,2.77);}
\end{equation}
~~~

More generally $r_2r_1 c_2=(a^2+\delta ad+d^2)c_2+ad\,c_1$ for $r_i=a1+d e_i$, with $c_i$ as in (7C.3). This determines the possible normalisations.

#### Proposition 7E.4

Let $k$ be a field and $q\in k^\times$. The category $\mathbf{TL}_k(-[2]_q)$ admits a $k$-linear braiding if and only if $q$ has a square root in $k$. For $s^2=q$, the crossing $s^{-1}R^+$ defines such a braiding. This construction also gives a braiding over any commutative ring with $s$ a unit and $s^2=q$.

**Proof.**

The value of a braiding on two generating strings must be $r=a1+d e$. The hexagon prescribes the value on a string against two strings. Naturality for the cup and linear independence of $c_1,c_2$ therefore give

$$
a^2+\delta ad+d^2=0,\qquad ad=1.
$$

Thus $(a^2-q)(a^2-q^{-1})=0$. Over a field either possibility gives a square root of $q$.

Conversely take $a=s$, $d=s^{-1}$. The braid relations hold, and both slides of a cup hold by the computation above and its left-right version. Reflecting horizontally gives both cap slides with the factors in reversed order. Cross blocks by moving every string of the first block over every string of the second, preserving the order within each block. The two hexagons just subdivide these blocks. Sliding the generating cups and caps one string at a time gives naturality for all morphisms by Definition 7A.1.

∎

#### Example 7E.5

In $\mathbb{F}_7$ the nonzero squares are $1,2,4$. At $q=2$ we may use $3$ for $s$. At $q=3$ the $R_i^+$ still define a braid group action on each tensor power. They cannot be normalised to a braiding of the whole category over $\mathbb{F}_7$.

### 7F. Closing a picture

The *diagrammatic trace* $\mathrm{tr}_{\mathbf{TL}}$ joins corresponding outputs and inputs on the right, starting with the last pair. The *right partial trace* $\partial$ joins only that pair.

~~~latex
\[
\picqt[.88]{
 \foreach \i in {0,1,2}{
  \draw[usual](\i,.6)--(\i,.15)
    arc(180:360:{2.55-\i} and {1.5-.5*\i})--({5.1-\i},1.8)
    arc(0:180:{2.55-\i} and {1.5-.5*\i})--(\i,1.35);}
 \draw[ip](-.31,.56)rectangle(2.31,1.4);
 \node at(1,.98){$D$};}
 \qquad\qquad
 \picqt[.88]{
 \draw[usual](0,0)--(0,2.5)(1,0)--(1,2.5)
 (2,.6)--(2,.15)arc(180:360:.55)--(3.1,1.8)arc(0:180:.55)--(2,1.4);
 \draw[ip](-.31,.56)rectangle(2.31,1.4);
 \node at(1,.98){$D$};}
 \quad=\quad\partial D .
\]
~~~

In formulas,

$$
\partial D=(1_{n-1}\otimes b)(D\otimes1)(1_{n-1}\otimes c).
$$

The closure of a basis diagram has as many circles as it has connected components after identifying corresponding ends, so it is immaterial on which side we close *all* the strings. The same count gives cyclicity, including $\mathrm{tr}_{\mathbf{TL}}(ab)=\mathrm{tr}_{\mathbf{TL}}(ba)$ for rectangular $a,b$ for which both products make sense.

#### Proposition 7F.1

For any endomorphism $D$ on $n$ strings,

~~~latex
\[
 \tr_{\TL}(D)=(-1)^n\sum_{\mu\in\Z}v^{-\mu}
        \tr\big(\ROev(D)|_{(\ROve n)_\mu}\big).
\]
~~~

If $D$ specialises to an idempotent with image $M$ over a field, this reads
$\mathrm{tr}_{\mathbf{TL}}(D)=(-1)^n(\operatorname{ch} M)(q^{-1})$, where the exponent in the character records the weight.

**Proof.**

Closing on the right kills off-diagonal entries in the last letter. A last $x$ contributes $-v^{-1}$ and a last $y$ contributes $-v$. Multiply these entries along a word of weight $\mu$ to get $(-1)^nv^{-\mu}$. Finally the ordinary trace of an idempotent is its rank interpreted in the field.

∎

For example $\mathrm{tr}_{\mathbf{TL}}(1_1)=-[2]_v$ whereas the quantum dimension in Lemma 5B.2 is $[2]_v$. Our bends twist the pivotal structure of Lemma 2H.2 by $(-1)^n$ on `$\ROve n$`.

#### Calculation 7F.2

The two local rules for right closure are

$$
\partial(D\otimes1)=\delta D,\qquad
 \partial\big((D\otimes1)e_n(D'\otimes1)\big)=DD',
 \qquad D,D'\in\mathbf{TL}_n(\mathbb{A}).
$$

In the second rule the last two strings straighten as follows.

~~~latex
\[
 \picqt[.97]{
 \ROh\draw[usual](0,0)--(0,-.63)(0,1.8)--(0,2.43)
 (1,0)arc(180:360:.5)--(2,1.8)arc(0:180:.5);}
 \quad=\quad
 \picqt[.97]{\draw[usual](0,0)--(0,3.06);}
\]
~~~

No inverse of $\delta$ occurs. We will use this observation when computing projectors.

### 7G. Exercises and a few answers

#### Exercise 7G.1

Let $U$ be free of rank $d$. Pick an invertible $d$ by $d$ matrix $M$, use it for a cap and put its inverse on a cup. What circle do you get? Can two such functors have different circles if they differ by a change of basis on $U$?

#### Exercise 7G.2

Work on three strings, using (7C.3). Find a central idempotent for the ideal of diagrams with one through string whenever $[3]$ is invertible. Do this even if $[2]$ vanishes.

#### Exercise 7G.3

Compute the two curls

~~~latex
\[
 (b\otimes1)(1\otimes R^+)(c\otimes1)=
 \picqt[.65]{\ROcup
  \draw[usual](2,0)--(2,.77)--(1,1.97)
    (0,.77)--(0,1.97)arc(180:0:.5);
  \draw[usual,crossline](1,.77)--(2,1.97)--(2,2.74);}
 \qquad
 (b\otimes1)(1\otimes R^-)(c\otimes1)=
 \picqt[.65]{\ROcup
  \draw[usual](1,.77)--(2,1.97)--(2,2.74)
    (0,.77)--(0,1.97)arc(180:0:.5);
  \draw[usual,crossline](2,0)--(2,.77)--(1,1.97);}
 \ .
\]
~~~

What scalar does straightening each curl introduce?

#### Exercise 7G.4

At $q=1$ over $\mathbb{F}_2$ find a tensor of weight zero killed by both $E$ and $F$ which fails the divided power test. Can one do this on four strings?

**Answers.**
The circle is $\mathrm{tr}(M^{\mathsf t}M^{-1})$, unchanged by congruence. For Exercise 7G.2 take

$$
\sum_{i,j=1}^2 c_i(G^{-1})_{ij}b_j
  =\frac{\delta(e_1+e_2)-e_1e_2-e_2e_1}{\delta^2-1}.
$$

It acts as the identity on both sides of the ideal. Any two-sided ideal with its own identity has a central identity, since $az=zaz=za$ for that identity $z$ and any $a$ in the algebra. The curls are $v\delta+1=-v^2$ and $v^{-1}\delta+1=-v^{-2}$.

For the last exercise one can use $F^{(5)}x^{10}$, since $\binom72$ is odd. Four strings do not suffice. Regard a weight zero vector as a labelling of the six edges of a tetrahedron, with the edge $\{i,j\}$ indexing the word with $y$ in positions $i,j$. The equations $E=0$ and $F=0$ say that the labels at each vertex and on each face sum to zero, respectively. Add a vertex equation and the opposite face equation. The total sum is zero. This is precisely the remaining condition from $E^{(2)}$ and $F^{(2)}$.

~~~latex
\[
 \picqt[1]{
 \coordinate(a)at(0,0);\coordinate(b)at(-1.7,-.99);
 \coordinate(c)at(1.7,-.99);\coordinate(d)at(0,1.56);
 \draw[thick,spinach,fill=spinach!10](b)--(c)--(d)--cycle;
 \draw[very thick,darkorchid](a)--(b)(a)--(c)(a)--(d);
 \foreach \i/\j in {a/1,b/2,c/3,d/4}
 \node[draw,circle,fill=white,inner sep=2pt]at(\i){$\j$};}
 \qquad
 \begin{aligned}
   a_{12}+a_{13}+a_{14}&=0,\\
   a_{23}+a_{24}+a_{34}&=0,\\[-2pt]
   \sum_{i<j}a_{ij}&=0 .
 \end{aligned}
\]
~~~

The vertex equations have rank three by connectedness in characteristic two. A triangle with all three edges labelled $1$ and the rest $0$ satisfies the vertex equations and fails the corresponding face equation. Thus one face equation adds one condition. The dimension is $6-3-1=2$, with basis

~~~latex
\[
 \picqt[.87]{\ROcup\begin{scope}[xshift=2cm]\ROcup\end{scope}}
 \qquad\qquad
 \picqt[.87]{\draw[usual](0,1.7)--(0,1.5)arc(180:360:1.5)--(3,1.7)
 (1,1.7)--(1,1.5)arc(180:360:.5)--(2,1.7);}
\]
~~~

For more strings we can dispense with the tetrahedra.

## Lecture 8. The equivalence for $\mathrm{SL}_2$

*The entries indexed by Dyck words determine every intertwiner.*

As in Lecture 7, $R$ is a commutative $\mathbb{A}$-algebra and $\delta=-[2]_v$. An intertwiner `$\ROve{17}\to\ROve{19}$` has $2^{36}$ matrix entries. How many do we need to recover its diagram?

### 8A. Bending the inputs

The two snakes give bijections

**(8A.1)**

~~~latex
\begin{equation}\label{ro:bending}
 \Hom(\ROve m,\ROve n)\ \cong\ \Hom(\one,\ROve{m+n}),
 \qquad
 \TL(m,n)\ \cong\ \TL(0,m+n).
\end{equation}
~~~

In the first isomorphism $\mathrm{Hom}$ denotes equivariant maps and $\mathbf{1}$ is the trivial module. Bend the rightmost input first. Each new output lies to the right of the preceding ones, reversing the input order.

~~~latex
\[
 \picqt[.86]{
 \draw[usual](0,0)--(0,2.65)(1,0)--(1,2.65)(2,1.45)--(2,2.65);
 \draw[ip](-.38,.92) rectangle (2.38,1.72);\node at(1,1.32){$f$};
 \node[below,spinach]at(0,0){$a$};\node[below,spinach]at(1,0){$b$};
 \foreach \i/\j in {0/i,1/j,2/k}\node[above]at(\i,2.65){$\j$};}
 \qquad\longleftrightarrow\qquad
 \picqt[.86]{
 \draw[usual](0,2.65)--(0,.45)arc(180:360:2 and 1.35)--(4,2.65)
 (1,2.65)--(1,.45)arc(180:360:1 and .65)--(3,2.65)(2,1.45)--(2,2.65);
 \draw[ip](-.38,.92) rectangle (2.38,1.72);\node at(1,1.32){$f$};
 \node[left,spinach]at(0,.58){$a$};\node[left,spinach]at(1,.58){$b$};
 \foreach \i/\j in {0/i,1/j,2/k}\node[above]at(\i,2.65){$\j$};
 \node[above,darkorchid]at(3,2.65){$\bar b$};\node[above,darkorchid]at(4,2.65){$\bar a$};}
\]
~~~

Here $\bar x=y$ and $\bar y=x$. The inverse bends with caps. Both maps are defined over $\mathbb{A}$ and commute with evaluation. For words $u=u_1\ldots u_m$ and $w=w_1\ldots w_n$, the entry $f_{w,u}$ contributes to exactly one coefficient of the bent vector $\widehat f$,

**(8A.2)**

$$
[w\,\bar u_m\cdots\bar u_1]\,\widehat f
     =(-v)^{\#\{i:u_i=y\}} f_{w,u}.
$$

Square brackets denote coefficient extraction. Thus each specified coordinate of the invariant vector selects one matrix entry of $f$.

#### Example 8A.3

For $f=\mathrm{id}_V$ the diagonal entries at $x$ and $y$ contribute $xy$ and $-vyx$, respectively. Their sum is the cup.

### 8B. Dyck words and triangularity

A *Dyck word* is a word in $x,y$ with total weight zero and every prefix of nonnegative weight. A word of total weight $r$ satisfying the same prefix condition will be called a path to $r$. Draw $x$ as one step up, $y$ as one step down. Write $h_i(w)$ for the height after $i$ steps, with $h_0=0$.

~~~latex
\[
\picqt[.81]{
 \draw[gray,densely dotted](0,0)grid(8,3);
 \draw[gray,->](-.17,0)--(8.37,0);
 \draw[very thick,darkorchid](0,0)--(1,1)--(2,2)--(3,1)--(4,2)--(5,3)--(6,2)--(7,1)--(8,0);
 \foreach \i/\j/\a in {1/1/x,2/2/x,3/1/y,4/2/x,5/3/x,6/2/y,7/1/y,8/0/y}{
  \node[below]at(\i-.5,-.13){$\a$};\fill[darkorchid](\i,\j)circle(.06);}
 \draw[very thick,spinach](5,0)--(5,3)node[midway,right] {$h_5=3$};}
 \qquad\longleftrightarrow\qquad
\picqt[.77]{
 \ROarch{0}{7}\ROarch{1}{2}\ROarch{3}{6}\ROarch{4}{5}
 \foreach \i/\j in {0/x,1/x,2/y,3/x,4/x,5/y,6/y,7/y}\node[above]at(\i,0){$\j$};
 \draw[dashed,spinach,thick](4.5,.2)--(4.5,-2.07);}
\]
~~~

Mark the left and right ends of each cup by $x$ and $y$. The height at a cut counts the arcs through it. Conversely, each $y$ closes the most recent unmatched $x$, since any earlier choice forces a crossing. Write $D_P$ for the crossingless cup diagram of the Dyck word $P$.

#### Lemma 8B.1

Every word $w$ occurring in $\Gamma(D_P)(1)$ satisfies

$$
h_i(w)\le h_i(P)\qquad\text{for all }i.
$$

Equality holds at every cut precisely for $w=P$, whose coefficient is $1$.

**Proof.**

A colouring starts with the word $P$ and reverses some of its pairs. Reversing the pair $j<k$ subtracts $2$ from the heights at cuts $j,\ldots,k-1$ and changes nothing else. The coefficient for the initial colouring is $1$.

~~~latex
\[
\picqt[.84]{
 \ROarchc{0}{5}{darkorchid}\ROarch{1}{2}\ROarch{3}{4}
 \foreach \i/\j in {0/y,1/x,2/y,3/x,4/y,5/x}\node[above]at(\i,0){$\j$};}
 \qquad
\picqt[.74]{
 \draw[gray,->](-.2,0)--(6.28,0);
 \draw[very thick,spinach](0,0)--(1,1)--(2,2)--(3,1)--(4,2)--(5,1)--(6,0);
 \draw[very thick,darkorchid](0,0)--(1,-1)--(2,0)--(3,-1)--(4,0)--(5,-1)--(6,0);
 \draw[<->,thick](3,-.94)--node[right]{$2$}(3,.94);}
\]
~~~

As this example shows, the resulting word need not be Dyck.

∎

Order Dyck words lexicographically with $x$ first, or use any order placing higher paths first. The matrix $([Q]\Gamma(D_P)(1))_{Q,P}$ is lower unitriangular.

#### Calculation 8B.2 (Six ends)

We use the order $A=xxxyyy$, $B=xxyxyy$, $C=xxyyxy$, $D=xyxxyy$, $E=xyxyxy$.

~~~latex
\[
\begin{array}{ccccc}
 \picqt[.5]{\ROA}&\picqt[.5]{\ROB}&\picqt[.5]{\ROC}
 &\picqt[.5]{\ROD}&\picqt[.5]{\ROE}\\
 A&B&C&D&E
\end{array}
\]
~~~

The square submatrix with rows and columns in this order is

$$
\begin{pmatrix}
 1&0&0&0&0\\
 -v&1&0&0&0\\
 0&-v&1&0&0\\
 0&-v&0&1&0\\
 -v&v^2&-v&-v&1
 \end{pmatrix}
$$

There are $20$ weight zero words. We kept five rows. For instance the entry in row $E$, column $B$ comes from reversing both small cups. Row $E$, column $A$ reverses only the cup with ends $2,5$.

### 8C. Counting with filtrations

Write $\chi_r(z)=z^r+z^{r-2}+\cdots+z^{-r}=[r+1]_z$ for a Weyl character. Here $z$ records weights and $v$ is the diagram parameter. Define $\chi_{-1}=0$. The identity

**(8C.1)**

$$
(z+z^{-1})\chi_r(z)=\chi_{r+1}(z)+\chi_{r-1}(z)\qquad(r\ge0)
$$

gives one up step and, for $r>0$, one down step.

#### Lemma 8C.2

For every field $k$ and $q\in k^\times$, `$\ROve n$` admits Weyl and dual Weyl filtrations. For $r\ge0$ the multiplicity of $\Delta(r)$ in a Weyl filtration and that of $\nabla(r)$ in a dual Weyl filtration are both equal to

$$
d_{n,r}=\#\{\text{paths of length }n\text{ to }r\}
   =\binom n{(n-r)/2}-\binom n{(n-r)/2-1}.
$$

A binomial with bottom entry outside $\{0,\ldots,n\}$, including a noninteger, is zero.

**Proof.**

The natural module is tilting and tensor products preserve that property. Expand the character by (8C.1). For the closed formula one can count paths by reflecting at the first visit to $-1$. More quickly, subtract the weight $r+2$ multiplicity from the weight $r$ multiplicity. This keeps precisely the copies of $\chi_r$.

∎

~~~latex
\[
\begin{array}{c|rrrrrrrrr}
 n\backslash r&0&1&2&3&4&5&6&7&8\\\midrule
 0&1\\
 1&&1\\
 2&1&&1\\
 3&&2&&1\\
 4&2&&3&&1\\
 5&&5&&4&&1\\
 6&5&&9&&5&&1\\
 7&&14&&14&&6&&1\\
 8&14&&28&&20&&7&&1
\end{array}
\qquad
\picqt[.68]{
 \foreach \i in {0,...,5}{
  \foreach \j in {0,...,\i}{
   \pgfmathtruncatemacro{\roh}{\i-2*\j}
   \ifnum\roh>-1
    \draw[gray](\i,\roh)--(\i+1,\roh+1);
    \ifnum\roh>0 \draw[gray](\i,\roh)--(\i+1,\roh-1);\fi
   \fi}}
 \draw[thick,spinach](0,0)--(1,1)--(2,2)--(3,1)--(4,0)--(5,1)--(6,2);
 \draw[very thick,darkorchid](0,0)--(1,1)--(2,2)--(3,3)--(4,2)--(5,3)--(6,2);
 \node[box,right]at(6.1,2){$9$};}
\]
~~~

The entry $9$ counts Weyl sections of highest weight $2$ in `$\ROve6$`. Two of the nine paths are shown. We still have to count the direct summands.

The Hom formula of Theorem 4B.3 now gives, over a field,

**(8C.3), (8C.4)**

~~~latex
\begin{align}
 \dim\Hom(\one,\ROve N)&=d_{N,0},\label{ro:homa}\\
 \dim\Hom(\ROve m,\ROve n)&=\sum_{r\ge0}d_{m,r}d_{n,r}=d_{m+n,0}.
 \label{ro:homb}
\end{align}
~~~

Cutting a Dyck path at time $m$ gives two paths ending at the same height $r$. Read the second piece backwards, interchanging up and down. For example, with $m=4$ and $n=6$,

~~~latex
\[
 \picqt[.71]{
  \draw[gray!55,dotted](0,0)grid(10,3);
  \draw[darktomato,densely dashed,thick](4,-.25)--(4,3.22);
  \draw[darkorchid,very thick](0,0)--(1,1)--(2,2)--(3,1)--(4,2);
  \draw[spinach,very thick](4,2)--(5,3)--(6,2)--(7,1)--(8,2)--(9,1)--(10,0);
  \fill[darktomato](4,2)circle(2.3pt);
  \node[above left,darktomato]at(4,2){$r=2$};
  \draw[->,darkorchid,thick](0,-.52)--node[below]{$xxyx$}(3.85,-.52);
  \draw[->,darkspinach,thick](10,-.52)--node[below]{$xxyxxy$}(4.15,-.52);}
 \qquad d_{4,2}\,d_{6,2}=3\cdot9 .
\]
~~~

This gives the last equality in (8C.4). For $N=2a$ the first dimension is the Catalan number $\frac{1}{a+1}\binom{2a}a$, computed in $\mathbb{Z}$ in any characteristic.

#### Theorem 8C.5 (The rank-one equivalence)

For every commutative $\mathbb{A}$-algebra $R$, evaluation gives isomorphisms

$$
R\otimes_{\mathbb{A}}\mathbf{TL}_\mathbb{A}(m,n)
    \xrightarrow{\ \sim\ }
 \mathrm{Hom}_{\dot{U}_R}(V_R^{\otimes m},V_R^{\otimes n}),
$$

where $V_R=R\otimes_\mathbb{A} V$. In particular for every field $k$ and $q\in k^\times$,

$$
\operatorname{Kar}^{\oplus}\!\left(k\otimes_\mathbb{A}\mathbf{TL}_\mathbb{A}\right)\ \simeq\ \mathbf{Tilt}_{k,q}(\mathrm{SL}_2)
$$

as $k$-linear monoidal categories.

**Proof.**

Over a field, bend the inputs upwards. The vectors of Lemma 8B.1 are independent and their number is the dimension in (8C.3). We prove the base change assertion directly over $\mathbb{A}$.

Work on weight zero tensors in `$\ROve N$` over $\mathbb{A}$, with $N=m+n$. The restriction $\pi$ to the Dyck coordinates splits off the span of the diagram vectors by the unitriangular matrix. Its kernel $H$ is a free coordinate summand. Form the single matrix

~~~latex
\[
  H\ \xrightarrow{\ \Phi\ }\ 
  \bigoplus_{r=1}^N\big((\ROve N)_{2r}\oplus(\ROve N)_{-2r}\big),
  \qquad u\longmapsto (E^{(r)}u,F^{(r)}u)_r .
\]
~~~

Over every residue field this is injective, since an invariant with all Dyck coordinates zero is zero. Thus the ideal of its maximal column minors is contained in no maximal ideal. It is the unit ideal. Each such minor times the identity factors through $\Phi$ by the adjugate formula. Take a linear combination to get a left inverse over $\mathbb{A}$. The case $H=0$ needs no argument.

This left inverse survives any change of rings. Given an invariant, subtract the unique diagram combination with the same Dyck coordinates. The difference is in $H_R$ and killed by $\Phi_R$, hence zero. Unbend. This proves the first assertion, including nonflat changes of rings.

Finally $V_k=\Delta(1)=T(1)$ for every $k,q$. Apply Theorem 5A.2 and Theorem 1D.5. The empty word takes care of $T(0)$.

∎

#### Warning 8C.6

The equivalence uses all divided powers and the additive idempotent completion. A morphism $f$ is *negligible* if $\mathrm{tr}_{\mathbf{TL}}(gf)=0$ for every map $g$ in the reverse direction. We retain these maps. For instance, if $[2]_q=0$, even $\mathrm{id}_V$ is negligible since $\mathrm{End}(V)=k$ and $\mathrm{tr}_{\mathbf{TL}}(1_1)=0$.

**The $17$ inputs and $19$ outputs.**
Use (8A.2) for the $d_{36,0}=477638700$ Dyck words of length $36$. Multiply each selected entry by the indicated power of $-v$ and subtract diagrams in lexicographic order. Unitriangularity gives a unique intertwiner for any values of these entries, even over $\mathbb{A}$. I would still prefer the drawing.

#### Example 8C.7

For $N=6$ suppose the five coordinates of an invariant are $(0,1,0,0,0)^{\mathsf t}$. We obtain, using Calculation 8B.2,

~~~latex
\[
 \picqt[.59]{\ROB}
 \quad+\ v\ \picqt[.59]{\ROC}
 \quad+\ v\ \picqt[.59]{\ROD}
 \quad+\ v^2\ \picqt[.59]{\ROE}.
\]
~~~

The final coefficient is $-v^2+v^2+v^2=v^2$. If this came from an arbitrary vector in the weight zero space, the other fifteen coordinates would still have to be checked.

### 8D. Matchings with crossings

We can choose one matching for each Dyck word, even with crossings. To specify a morphism we also choose how to draw those crossings.

Read from the left. After $i$ steps the first $i$ outputs are fixed. The $h_i$ strings to their right remain available.

- At $x$, insert a cup just before the available strings. Its left end is the next output.

- At $y$, take the first available string as the next output.

Between steps apply any braid in the $R_j^\pm$ to the available strings.

~~~latex
\[
\begin{tikzpicture}[anchorbase,scale=.82]
 \draw[very thick,spinach](0,0)--(0,2.8)(.8,0)--(.8,2.8);
 \draw[usual](1.6,2.8)--(1.6,1.6)arc(180:360:.4)--(2.4,2.8)
 (3.2,0)--(3.2,2.8)(4,0)--(4,2.8);
 \draw[gray,dashed](1.2,-.18)--(1.2,.95)--(2,1.99)--(2,2.92);
 \node[below,spinach]at(.4,0){\small fixed};
 \node[below]at(3.6,0){\small available};
 \node[above,darkorchid]at(1.6,2.8){$x$};
 \begin{scope}[xshift=7cm]
 \draw[very thick,spinach](0,0)--(0,2.8)(.8,0)--(.8,2.8);
 \draw[usual](1.6,0)--(2.4,1.4)--(2.4,2.8)(2.4,0)--(3.2,1.4)--(3.2,2.8);
 \draw[usual,crossline](3.2,0)--(1.6,1.4)--(1.6,2.8);
 \draw[gray,dashed](1.2,-.18)--(1.2,1.56)--(2,2.23)--(2,2.92);
 \node[below,spinach]at(.4,0){\small fixed};
 \node[below]at(2.4,0){\small available};
 \node[above,darkorchid]at(1.6,2.8){$y$};
 \end{scope}
\end{tikzpicture}
\]
~~~

The labels $x,y$ specify steps. Only in the leading term do they prescribe the colours.

Mark the earlier endpoint of each pair by $x$ and the later one by $y$. The resulting word is Dyck. To realise the matching, bring the desired end to the front before each $y$. Either crossing sign is allowed, as are extra pure braids. Omitting all braids recovers $D_P$.

#### Example 8D.1

For $xxyy$, cross the two available strings after the second step. A positive crossing gives

~~~latex
\[
 \picqt[.87]{
  \draw[usual](0,1.45)--(0,0)arc(180:360:1.5 and 1.23)--(3,.45)--(2,1.45)
  (1,1.45)--(1,0)arc(180:360:.5 and .45)--(2,.45);
  \draw[usual,crossline](2,.45)--(3,1.45);}
 \ =\ v\
 \picqt[.87]{\ROarch{0}{3}\ROarch{1}{2}}
 \ +\
 \picqt[.87]{\ROarch{0}{1}\ROarch{2}{3}}.
\]
~~~

For the negative choice replace $v$ in front of the first drawing by $v^{-1}$. In particular the coefficient of $xyxy$ in the negative choice is zero.

Write $\operatorname{top}_h(D)$ for the coefficient of $1_h$ in $D\in\mathbf{TL}_h(R)$. This defines an algebra homomorphism to $R$, since composing diagrams cannot increase the number of through strings. It gives the scalar by which $D$ acts on either extreme weight line of `$\ROve h$`.

#### Proposition 8D.2 (Endomorphisms at the cuts)

For each Dyck path $P$ of length $N$ choose an endomorphism $D_{P,i}\in\mathbf{TL}_{h_i(P)}(R)$ at each cut, acting on the available strings. Let $A_P$ be the morphism obtained by inserting these endomorphisms in place of the braids. Relative to the crossingless basis the determinant of the columns $A_P$ is

$$
\prod_{P}\prod_i \operatorname{top}_{h_i(P)}(D_{P,i}).
$$

In particular the columns give a basis if and only if every displayed factor is a unit. For braid words the determinant is $v^{\sum_{P,i}w_{P,i}}$ where $w_{P,i}$ is the sum of the crossing exponents.

**Proof.**

At the cut after step $i$, if the first $i$ letters of an output word $u$ are fixed, the remaining $h_i(P)$ strings must have total weight $-h_i(u)$. Their minimum possible weight is $-h_i(P)$. Thus $h_i(u)\le h_i(P)$. This is the triangularity argument again, with no need to resolve any crossings.

For the coefficient of $P$ itself, every one of these inequalities is an equality. The available strings at every cut have to be $y\cdots y$. The two elementary steps have coefficient $1$ on these states. The box at cut $i$ acts on this line by $\operatorname{top}_{h_i(P)}(D_{P,i})$. Multiply. Finally, passing from Dyck coordinates back to the crossingless basis has determinant $1$ by Lemma 8B.1. For a crossing the two possible coefficients are $v,v^{-1}$.

∎

#### Remark 8D.3

The endomorphisms may be chosen independently, even for paths with a common prefix. Dividing each braid column by its leading power of $v$ makes the matrix unitriangular. No cup slide or square root of $v$ is needed.

**Two drawings of the same matching.**
The two crossed pairings in Example 8D.1 differ by $(v-v^{-1})$ times the nested pairing. At $q=1$ they coincide. Both have path $xxyy$.

#### Corollary 8D.4

If step $i$ in Proposition 8D.2 is replaced by an intertwiner

~~~latex
\[
      \alpha_i\colon\ROve{h_{i-1}}\longrightarrow V\otimes\ROve{h_i},
\]
~~~

the corresponding factor in the determinant is

$$
[u_i\, y^{h_i}]\,\alpha_i(y^{h_{i-1}}),\qquad
 u_i=\begin{cases}x&h_i=h_{i-1}+1,\\y&h_i=h_{i-1}-1.\end{cases}
$$

**Proof.**

Repeat the proof with the cut on either side of $\alpha_i$. At equality there is one possible input and one possible output for the step.

∎

For instance, over a field one may insert a projector onto $T(h)$ at a cut of height $h$. Its identity coefficient is $1$, so the resulting vectors form a basis. We construct the projectors in Lecture 9.

### 8E. Half diagrams and direct summands

The paths count Weyl sections. To count direct summands we pair the diagrams.

#### Definition 8E.1

A half diagram from $r$ to $n$ is a basis diagram with all $r$ bottom ends propagating to the top. Denote the set of these diagrams by $\mathcal H_{n,r}$. Write $D^*$ for reflection in a horizontal line, extended linearly without any change of scalars.

~~~latex
\[
 \picqt[.83]{
 \draw[usual](0,0)--(0,1.65)(1,0)..controls(1,.8)and(3,.05)..(3,1.65)
 (2,0)..controls(2,.8)and(4,.05)..(4,1.65);
 \begin{scope}[xshift=1cm,yshift=.88cm]\ROcup\end{scope}
 \foreach \i/\j in {0/x,1/x,2/y,3/x,4/x}\node[above]at(\i,1.65){$\j$};}
 \qquad\longleftrightarrow\qquad
 \picqt[.73]{
 \draw[gray,dotted](0,0)grid(5,3);
 \draw[thick,darkorchid](0,0)--(1,1)--(2,2)--(3,1)--(4,2)--(5,3);}
\]
~~~

Half diagrams correspond to paths of length $n$ ending at $r$. Match each down step as before. The $r$ unmatched up steps give through strings, so $|\mathcal H_{n,r}|=d_{n,r}$. Cutting along the through strings gives a basis

**(8E.2)**

$$
\big\{D E^* \mid D\in\mathcal H_{n,r},\ E\in\mathcal H_{m,r},\ r\ge0\big\}
   \quad\text{of }\mathbf{TL}(m,n).
$$

There is exactly one such factorisation of each basis diagram, with $r$ its number of through strings.

#### Definition 8E.3

Define $G_{n,r}$ with rows and columns indexed by $\mathcal H_{n,r}$ by

~~~latex
\[
 (G_{n,r})_{D,E}=\ROtop_r(D^* E)
 =\begin{cases}
    \delta^{\,c}&\text{if all $r$ strings propagate and $c$ circles occur},\\
    0&\text{if fewer than $r$ propagate}.
  \end{cases}
\]
~~~

This is the cell form of the Temperley–Lieb algebra in these conventions.

For example on four strings and $r=2$ we can put a single cup at positions $1,2$ or $2,3$ or $3,4$.

~~~latex
\[
 \picqt[.79]{
 \begin{scope}[yshift=.75cm]\ROcup\end{scope}
 \draw[usual](2,0)--(2,1.52)(3,0)--(3,1.52);}
 \qquad
 \picqt[.79]{
 \begin{scope}[yshift=.75cm,xshift=1cm]\ROcup\end{scope}
 \draw[usual](0,0)--(0,1.52)(3,0)--(3,1.52);}
 \qquad
 \picqt[.79]{
 \begin{scope}[yshift=.75cm,xshift=2cm]\ROcup\end{scope}
 \draw[usual](0,0)--(0,1.52)(1,0)--(1,1.52);}
 \qquad
 G_{4,2}=
 \begin{pmatrix}
 \delta&1&0\\1&\delta&1\\0&1&\delta
 \end{pmatrix}.
\]
~~~

For the first row, stack the cap at positions $1,2$ above each of the three cups and take the coefficient of $1_2$.

~~~latex
\[
 \underbrace{\picqt[.62]{
  \draw[usual](.5,1.2)circle(.5)(2,0)--(2,2.4)(3,0)--(3,2.4);
  \draw[dashed,darkorchid](-.21,1.2)--(3.21,1.2);}}_{\delta\,1_2}
 \qquad
 \underbrace{\picqt[.62]{
  \draw[usual](0,0)--(0,1.2)arc(180:0:.5)--(1,1.2)arc(180:360:.5)--(2,2.4)(3,0)--(3,2.4);
  \draw[dashed,darkorchid](-.21,1.2)--(3.21,1.2);}}_{1_2}
 \qquad
 \underbrace{\picqt[.62]{
  \draw[usual](0,0)--(0,1.2)arc(180:0:.5)--(1,0)
   (2,2.4)--(2,1.2)arc(180:360:.5)--(3,2.4);
  \draw[dashed,darkorchid](-.21,1.2)--(3.21,1.2);}}_{e_1}
 \qquad\longmapsto\quad (\delta,1,0).
\]
~~~

The last diagram has no through strings.

#### Theorem 8E.4

Over a field $k$, the direct summand multiplicity of $T(r)$ in `$\ROve n$` is $\operatorname{rank}_k G_{n,r}$.

**Proof.**

Put `$W=\ROve r$`, `$M=\ROve n$`. Pair $\mathrm{Hom}(M,W)$ with $\mathrm{Hom}(W,M)$ by composition and action on $x^r$. By Theorem 8C.5 this is the top coefficient of a product of diagrams. Any diagram with fewer than $r$ through strings gives a zero row or column. What remains is exactly $G_{n,r}$.

Decompose $W=T(r)\oplus W'$ where $W'$ has no weight $r$. Only the component into and out of $T(r)$ matters. An endomorphism of $T(r)$ is invertible precisely when its action on the top line is nonzero. Indeed Fitting's lemma makes every nonunit nilpotent, and an invertible map preserves the line. A composite through a different indecomposable has to be a nonunit, or it would split off $T(r)$ there. Each copy of $T(r)$ in $M$ contributes exactly the one-dimensional scalar pairing coming from the top line. The rank therefore counts those copies.

∎

#### Calculation 8E.5

For $n=4$ the three forms are as follows.

$$
\begin{array}{c|c|c|ccc}
 &&&\multicolumn{3}{c}{\text{rank}}\\
 r&G_{4,r}&\det G_{4,r}&\delta=0&\delta=1&\delta=5\\\midrule
 4&(1)&1&1&1&1\\[2pt]
 2&\begin{pmatrix}\delta&1&0\\1&\delta&1\\0&1&\delta\end{pmatrix}
      &\delta(\delta^2-2)&2&3&3\\[6pt]
 0&\begin{pmatrix}\delta^2&\delta\\\delta&\delta^2\end{pmatrix}
      &\delta^2(\delta^2-1)&0&1&2
\end{array}
$$

Take $\delta=0$ over a field with $[2]_q=0$ and the last two columns over $\mathbb{F}_7$, at $q=2,1$ respectively. At $q=2$ this says

~~~latex
\[
 \ROve4\cong T(4)\oplus T(2)^{\oplus3}\oplus T(0).
\]
~~~

There are two linearly independent invariants. Only one copy of the trivial module splits off. We locate the other invariant in Example 9F.5.

**Changing the half diagrams.**
For a path to $r$, stop with $r$ strings available and bend those outputs down on the right. Equivalently append $r$ letters $y$ in Proposition 8D.2 and bend the last $r$ outputs down. Terms with fewer than $r$ through strings may occur.

#### Lemma 8E.6

If every factor in the determinant of Proposition 8D.2 is a unit, the resulting maps form a basis modulo diagrams with fewer than $r$ through strings. Substitution in (8E.2) gives a basis of $\mathbf{TL}(m,n)$. The choices on the two sides may be made independently.

**Proof.**

Bend all inputs up. A crossingless diagram with fewer than $r$ through strings has a Dyck path of height less than $r$ at time $n$. Its coefficient in any row of height $r$ there is zero by Lemma 8B.1. The diagrams with $r$ through strings have a unitriangular submatrix in those rows. The same rows for the new maps are triangular with units on the diagonal, by the proof of Proposition 8D.2. This proves the first assertion. Taking the two changes of basis on the two halves gives the change on the quotient with exactly $r$ through strings. Descend through the possible numbers of through strings.

∎

Thus $G$ changes to $L_1 G L_2$ with $L_1,L_2$ invertible. Cauchy–Binet in both directions shows that the ideal generated by the minors of each fixed size is unchanged. In particular all ranks over residue fields are preserved.

### 8F. The Gram determinant

All $d_{n,r}$ copies of $T(r)$ split off precisely when the Gram determinant is nonzero in the field.

#### Theorem 8F.1

Over $\mathbb{A}$ the Gram determinant is

$$
\det G_{n,r}=
 \prod_{\substack{P\text{ of length }n\\\text{ending at }r}}
 \ \prod_{\substack{i\text{ a down}\\\text{step of }P}}
 \left(-\frac{[h_{i-1}(P)+1]_v}{[h_{i-1}(P)]_v}\right).
$$

The product is taken in $\mathbb{Q}(v)$ and belongs to $\mathbb{A}$. Specialisation is applied to the product after cancellation.

**Proof.**

Split the paths according to their last step. For a last up step take $D\otimes1$ with $D\in\mathcal H_{n-1,r-1}$. For a last down step take $(E\otimes1)c_{r+1}^{(r+2)}$ with $E\in\mathcal H_{n-1,r+1}$. The cup at the bottom joins the final string of $E$ to the extra string. The two operations produce exactly the required half diagrams.

~~~latex
\[
\picqt[.82]{
 \foreach \i in {0,...,5}\draw[usual](\i,2.6)--(\i,3.2);
 \foreach \i in {2,3}\draw[usual](\i,0)--(\i,2.05);
 \draw[usual,spinach](6,0)--(6,3.2);
 \draw[ip](-.3,1.93)rectangle(5.3,2.69);
 \node at(2.5,2.31){$D$};}
 \qquad\qquad
\picqt[.82]{
 \foreach \i in {0,...,5}\draw[usual](\i,2.6)--(\i,3.2);
 \foreach \i in {1,2,3}\draw[usual](\i,0)--(\i,2.05);
 \draw[usual,spinach](4,2.05)--(4,1.28)arc(180:360:1)--(6,3.2);
 \draw[ip](-.3,1.93)rectangle(5.3,2.69);
 \node at(2.5,2.31){$E$};}
\]
~~~

The up steps already have Gram matrix $G_{n-1,r-1}$. Replace the cup for each down step by the linear combination

**(8F.2)**

~~~latex
\begin{equation}\label{ro:gramgamma}
 \gamma=\sum_{j=1}^{r+1}\frac{[j]}{[r+1]} c_j^{(r+2)}.
\end{equation}
~~~

The last coefficient is $1$. Every earlier term sends the last bottom input straight to the last top output, so modulo diagrams with fewer through strings this change adds only up columns. It has determinant $1$.

Write $b_j=(c_j^{(r+2)})^*$. For $j\le r$ we have

~~~latex
\[
 \ROtop_r(b_j\gamma)
   =\frac{[j-1]+\delta[j]+[j+1]}{[r+1]}=0.
\]
~~~

The tridiagonal matrix from the one-cup example has appeared again. For $j=r+1$ the result is

$$
\delta+\frac{[r]}{[r+1]}=-\frac{[r+2]}{[r+1]} .
$$

Any map $r+1\to r-1$ has an adjacent cap on the inputs in every basis term. Hence all cross pairings vanish after the change. Indeed that cap gives $b_j$ with $j\le r$ when tensored with the extra string. Once a through string is lost it stays lost.

Likewise only the identity coefficient of $E^*E'$ contributes to the pairing of two changed down columns. What remains is $\operatorname{top}_r(\gamma^*\gamma)=-[r+2]/[r+1]$ times the old pairing of $E,E'$. We have proved a congruence over the fraction field,

$$
G_{n,r}\ \sim\
 G_{n-1,r-1}\ \oplus\
 \left(-\frac{[r+2]}{[r+1]}G_{n-1,r+1}\right),
$$

with change of basis of determinant $1$. Omit impossible blocks. Taking determinants and iterating gives the formula. Its left hand side belongs to $\mathbb{A}$.

∎

#### Example 8F.3

Let $D_{n,r}=\det G_{n,r}$. Using the four-string table we get

$$
D_{5,1}= D_{4,0}D_{4,2}
       \left(-\frac{[3]}{[2]}\right)^3
       =[3]^4\frac{[4]}{[2]}=[3]^4(v^2+v^{-2}).
$$

At $\delta=0$ the three apparent poles cancel and the determinant is $-2$. All five copies of $T(1)$ split off in characteristic different from two. In characteristic two at least one is missing, as we will see in Section 9G.

**Specialising the decomposition.**
If $[r+1]_q$ is a unit, the entire change of basis (8F.2) is available. Thus even when the two blocks are singular, their ranks add after scaling the second block. If $[r+1]_q=0$, we can still specialise the determinant after cancellation. The block decomposition itself can fail. At $r=1$, $\delta=0$ we have already seen the obstruction. In (7C.3) the first basis vector has self-pairing zero and pairs to $1$ with the second. One cannot fix this by adding multiples of the first vector to the second.

### 8G. How sparse can we make the answer?

In Example 8D.1 the negative crossing removed the only unwanted Dyck coordinate. In larger examples even the first column obstructs diagonalisation by braids.

#### Proposition 8G.1

For $n\ge1$, every braid construction of Section 8D for $x^n y^n$ gives a column with at least

$$
2^{\lfloor(n-1)/2\rfloor}
$$

nonzero Dyck coordinates over $\mathbb{A}$ and at $q=1$ over any field.

**Proof.**

Specialise to $q=1$. A crossing now switches the two letters. Each of the first $n$ slots is paired with one of the last $n$, in some order. Reversing the colours on any subset of the pairs gives a different word with coefficient $1$ or $-1$. It remains to find many reversals which preserve the Dyck condition.

On the left, number the slots from the left. On the right, number them from the right. Discard the pairs meeting either slot numbered $1$, so at least $n-2$ pairs remain. On each side group the slots as $(2,3),(4,5),\ldots$, allowing a final singleton. Regard a surviving pair as an edge between its two groups.

~~~latex
\[
 \picqt[.78]{
 \foreach \i in {1,...,7}{
  \node[above] at(\i,2.18){$\i$};\node[below] at(\i,-.18){$\i$};}
 \foreach \i in {2,4,6}{
  \draw[fill=cream,draw=darkorchid,rounded corners=2pt](\i-.28,1.8)rectangle(\i+1.28,2.15);
  \draw[fill=cream,draw=darkorchid,rounded corners=2pt](\i-.28,-.15)rectangle(\i+1.28,.2);}
 \draw[gray,dashed](1,1.8)--(5,.2)(4,1.8)--(1,.2);
 \draw[thick,spinach](2,1.8)--(3,.2)(5,1.8)--(6,.2)(7,1.8)--(4,.2);
 \draw[thick,darkorchid](3,1.8)--(7,.2)(6,1.8)--(2,.2);
 \node[left]at(.5,2){left};\node[left]at(.5,0){right};}
\]
~~~

This bipartite multigraph has degree at most two. Colour its edges alternately along paths and even cycles. The larger colour class is a matching of size at least $\lceil(n-2)/2\rceil$. Reverse any subset of these pairs. In the first $j\le n$ positions at most $\lfloor j/2\rfloor$ letters have been reversed, because at most that many groups have been met. The same holds from the right. Thus every resulting word is Dyck. A coefficient surviving specialisation was nonzero over $\mathbb{A}$.

∎

For $n=3$ the bound gives two. Pair $1,2,3$ with $4,5,6$ in that order. At $q=1$ the surviving Dyck words are precisely $xxxyyy$ and $xyxyxy$. For a single nonzero Dyck coordinate one needs more freedom, for instance the linear combinations obtained by triangular inversion.

### 8H. Exercises and a few answers

#### Exercise 8H.1

Determine $G_{n,n-2}$ for arbitrary $n\ge2$. Over a field, give its rank at every parameter and an explicit radical vector when the form is singular.

#### Exercise 8H.2

Let $P$ be a Dyck word. How many ordinary matchings have this word of earlier and later endpoints? How many positive crossings does it cost to get the oldest possible pair at each closing step, if all other pairs retain their relative order?

#### Exercise 8H.3

For $P=xxxyyy$ insert the box $e_1$ after the third step. Which of the five paths in Calculation 8B.2 is now the leading path? Compute the answer without expanding the tensor into $64$ coordinates.

**Answers.**
The first form is tridiagonal of size $n-1$, with $\delta$ on the diagonal and $1$ on the two neighbouring diagonals. Expanding the determinant along the first row gives $D_j=\delta D_{j-1}-D_{j-2}$ with $D_0=1$, $D_1=\delta$. Hence $D_j=(-1)^j[j+1]$. A minor of size $n-2$ is $1$, by deleting the last row and first column. Thus the rank is $n-1$ for $[n]\ne0$ and $n-2$ for $[n]=0$ over a field. In the latter case the radical is spanned by

$$
([1],[2],\ldots,[n-1])^{\mathsf t}.
$$

For the second exercise take the product of $h_{i-1}$ over all closing steps. For the crossing count sum $h_{i-1}-1$ instead. For the last exercise the first two available strings are attached to outputs $3,2$ in that order. The cap of $e_1$ joins those ends. Its cup joins outputs $4,5$. Outputs $1,6$ are still paired. This gives exactly the diagram $B$ and explains the lost diagonal entry.

## Lecture 9. Jones–Wenzl projectors in the mixed case

*The ordinary projector may fail to exist. The highest tilting summand is still there.*

On $n$ strings the highest weight is $n$. We label $T(n)$ by this weight and use $m=n+1$ in the digit calculations below.

### 9A. Two specialisations on three strings

Suppose $\delta=-[2]_q$ is invertible. Splitting off the trivial summand on the first two strings removes a copy of $V$ from `$\ROve3$`. The complementary projector is $f=\mathsf{J}_2\otimes 1$, where $\mathsf{J}_2$ is the ordinary Jones–Wenzl projector on two strings. Put

~~~latex
\[
 f=1-\delta^{-1} e_1,\qquad
 u=f e_2 f=
 \picqt[.86]{
 \draw[usual](0,0)--(0,3.6)
 (1,0)--(1,1.16)arc(180:0:.5)--(2,0)
 (1,3.6)--(1,2.44)arc(180:360:.5)--(2,3.6);
 \foreach \y in {.25,2.57}{
 \draw[ROordinary](-.32,\y)rectangle(1.32,{\y+.78});
 \node at(.5,{\y+.39}){$\ROJ_2$};}} .
\]
~~~

Multiply the five basis diagrams of Example 7C.2 on both sides by $f$. The two surviving diagrams give $f$ and $u$, independent by their coefficients at $1$ and $e_2$. Thus $\mathrm{End}(\operatorname{im} f)$ has basis $f,u$, with

**(9A.1)**

$$
u^2=fe_2(1-\delta^{-1}e_1)e_2f=(\delta-\delta^{-1})u.
$$

Over the same field we obtain two different decompositions.

~~~latex
\[
\begin{array}{ccrrl}
 k&q&\delta&\delta-\delta^{-1}&\ROve3\\\midrule
 \F_7&1&5&2&T(3)\oplus T(1)^{\oplus2}\\
 \F_7&2&1&0&T(3)\oplus T(1)
\end{array}
\]
~~~

In the first row $u/2$ projects onto another copy of $V$. In the second, $f\mathbf{TL}_3(k)f\cong k[u]/(u^2)$ with identity $f$. Thus $f$ is primitive, and its image contains the weight $3$ line, so it is $T(3)$.

#### Definition 9A.2

An *ordinary Jones–Wenzl projector* $\mathsf{J}_n$ is an element of $\mathbf{TL}_n$ with identity coefficient $1$ satisfying the *turnback relations* $e_i\mathsf{J}_n=0=\mathsf{J}_n e_i$ for $1\le i<n$.
A *mixed Jones–Wenzl projector* $\mathsf{P}_n$ over a field $k$ is a primitive idempotent of $\mathbf{TL}_n(k)$ with identity coefficient $1$.

We draw ordinary projectors in white and mixed projectors in purple, using white when the two coincide. The cap and cup can join any adjacent pair.

~~~latex
\[
 \picqt[.69]{
  \foreach \j in {0,...,3}\draw[usual](\j,0)--(\j,1.36);
  \draw[usual](0,1.36)--(0,2.42)(1,1.36)arc(180:0:.5)--(2,1.36)(3,1.36)--(3,2.42);
  \draw[ROordinary](-.3,.34)rectangle(3.3,1.05);\node at(1.5,.695){$\ROJ_n$};}
 =0=
 \picqt[.69]{
  \foreach \j in {0,...,3}\draw[usual](\j,1.06)--(\j,2.42);
  \draw[usual](0,0)--(0,1.06)(1,1.06)arc(180:360:.5)(3,0)--(3,1.06);
  \draw[ROordinary](-.3,1.37)rectangle(3.3,2.08);\node at(1.5,1.725){$\ROJ_n$};}
 \qquad\qquad
 \picqt[.69]{
  \foreach \j in {0,1,2}\draw[usual](\j,0)--(\j,2.42);
  \ROboxn{.30}{\ROP_3}\ROboxn{1.34}{\ROP_3}}
 =
 \picqt[.69]{
  \foreach \j in {0,1,2}\draw[usual](\j,0)--(\j,2.42);
  \ROboxn{.82}{\ROP_3}} .
\]
~~~

Appending a cup to the outputs is injective on the matching basis, as is appending a cap to the inputs. By Theorem 8C.5, projecting onto a summand $T(n)$ of `$\ROve n$` gives a mixed projector. This summand occurs with multiplicity one and contains $x^n$. Its inclusion and projection need not be unique. In the second row above both $1-e_1$ and $1-e_2$ work, and neither satisfies all turnback relations. In the first row $\mathsf{J}_3=f-u/2$.

### 9B. Ordinary Jones–Wenzl projectors

Every nonidentity basis diagram in $\mathbf{TL}_n$ is a nonempty product of the $e_i$ by Section 7C. Thus two solutions $J,J'$ of the turnback relations with identity coefficient $1$ satisfy $JJ'=J=J'$. In particular $J$ is idempotent and unique and $J\mathbf{TL}_n J$ is spanned by $J$. Over a field it is primitive and every mixed projector equals $J$ whenever $J$ exists. Indeed $J\mathsf{P}_n=J=\mathsf{P}_n J$, so primitivity of $\mathsf{P}_n$ forces equality.

#### Proposition 9B.1 (Wenzl recursion)

Work over $\mathbb{Q}(v)$ and put $\mathsf{J}_0=1_0$, $\mathsf{J}_1=1_1$. For $n\ge1$ write $H=\mathsf{J}_n\otimes1$. Then

**(9B.2)**

$$
\mathsf{J}_{n+1}=H+\frac{[n]}{[n+1]}H e_n H,\qquad
 \partial\mathsf{J}_n=-\frac{[n+1]}{[n]}\mathsf{J}_{n-1}.
$$

~~~latex
\[
 \picqt[.91]{
 \foreach \i in {0,1,2,3}\draw[usual](\i,0)--(\i,3.8);
 \draw[ROordinary](-.32,1.49)rectangle(3.32,2.31);\node at(1.5,1.9){$\ROJ_{n+1}$};}
 \quad=\quad
 \picqt[.91]{
 \foreach \i in {0,1,2,3}\draw[usual](\i,0)--(\i,3.8);
 \ROboxn[ROordinary]{1.51}{\ROJ_n}}
 \quad+\quad \frac{[n]}{[n+1]}
 \ \picqt[.91]{
 \foreach \i in {0,1}\draw[usual](\i,0)--(\i,3.8);
 \draw[usual](2,0)--(2,1.26)arc(180:0:.5)--(3,0)
 (2,3.8)--(2,2.54)arc(180:360:.5)--(3,3.8);
 \ROboxn[ROordinary]{.27}{\ROJ_n}\ROboxn[ROordinary]{2.75}{\ROJ_n}}
\]
~~~

The three leftmost strands represent $n$ strands. The rightmost strand is new.

**Proof.**

Closing $\mathsf{J}_1$ gives $\delta$. Suppose both formulas are known up to $\mathsf{J}_n$. Sandwiching $H$ between two copies of $e_n$ closes the last string of $\mathsf{J}_n$. We obtain

$$
e_n H e_n=-\frac{[n+1]}{[n]}(\mathsf{J}_{n-1}\otimes1_2)e_n .
$$

Also $\mathsf{J}_n$ absorbs $\mathsf{J}_{n-1}\otimes1$ on either side by the turnback relations. Thus the proposed $\mathsf{J}_{n+1}$ is killed on both sides by $e_n$. All earlier $e_i$ are killed by the outer boxes and the identity coefficient is $1$. Now close the last string, using Calculation 7F.2. This gives

$$
\partial\mathsf{J}_{n+1}=\left(\delta+\frac{[n]}{[n+1]}\right)\mathsf{J}_n
       =-\frac{[n+2]}{[n+1]}\mathsf{J}_n .
$$

∎

#### Example 9B.3

The first recursion gives $\mathsf{J}_2=1+e_1/[2]$. The next one simplifies to

$$
\mathsf{J}_3=1-\frac{\delta(e_1+e_2)-e_1e_2-e_2e_1}{[3]}.
$$

The simplified expression exists at $\delta=0$, even though $\mathsf{J}_2$ does not.

**Exactly which denominators are genuine?**

For a word with $a$ letters $y$ let $\operatorname{inv}(w)$ count the pairs consisting of a $y$ followed somewhere by an $x$. By Proposition 7D.2

~~~latex
\[
 z_a=F^{(a)}x^n=\sum_{\# y=a}v^{-\ROinv(w)}w,\qquad
 N_a=N_{n,a}=z_a^{\mathsf t}z_a=v^{-a(n-a)}\RObin na_v .
\]
~~~

Here the transpose is the ordinary transpose in the word basis. To see the last identity, separate words according to their last letter. The sum of $v^{-2\operatorname{inv}(w)}$ satisfies $N_{n,a}=N_{n-1,a-1}+v^{-2a}N_{n-1,a}$, as does the stated binomial, with the same initial values.

#### Theorem 9B.4 (Existence criterion)

Over a nonzero commutative $\mathbb{A}$-algebra $R$ the ordinary projector $\mathsf{J}_n$ exists if and only if every `$\RObin na_v$`, $0\le a\le n$, becomes a unit. When it exists, its matrix on the weight $n-2a$ space is

$$
\frac{z_a z_a^{\mathsf t}}{N_a}.
$$

**Proof.**

The common kernel of the adjacent caps on this space is $R z_a$. Indeed the coefficients at $xy$ and $yx$, with the other letters fixed, must be in the ratio $1:v^{-1}$. By adjacent switches all coefficients are determined by the one at $x^{n-a}y^a$, which in $z_a$ is $1$. The same argument applies to the $e_i$, since the cup is split injective as a linear map. Their matrices are symmetric.

Thus every column of a putative $\mathsf{J}_n$ in this block is proportional to $z_a$, and so is every row after transposing. The block has the form $c_a z_a z_a^{\mathsf t}$. It fixes $z_a$ because $\mathsf{J}_n$ fixes $x^n$ and commutes with divided powers. This forces $c_a N_a=1$.

Conversely work first in the localisation of $\mathbb{A}$ inverting the indicated binomials. Over the fraction field we already have $\mathsf{J}_n$ and have just computed its matrix. All its entries belong to this localisation. Bending and the unitriangular inverse of Theorem 8C.5 recover its diagram coefficients over the very same localisation. The relations hold there by injectivity into the fraction field. Now map this ring to $R$.

∎

#### Corollary 9B.5

Over a field the following conditions are equivalent.

**(a)** $\mathsf{J}_n$ exists.

**(b)** $\Delta(n)$ is simple.

**(c)** $T(n)=\Delta(n)$ up to isomorphism.

**Proof.**

The Weyl form on $F^{(a)}$ of a highest vector has diagonal entries `$\RObin na_q$` in the standard normalisation. This gives the first equivalence. A simple Weyl module is self-dual under $\mathsf{D}$ and hence tilting. Conversely a tilting Weyl module has a dual Weyl flag of length one, so the map to the dual Weyl module is an isomorphism.

∎

#### Remark 9B.6

The diagonal entry at $x^{n-a}y^a$ is $1/N_a$. Any common denominator of the diagram coefficients must clear all these entries. This also suffices by the same integral triangular inverse.

### 9C. Mixed digits and ordinary projectors

As in Definition 2B.4, use $p=\infty$ in characteristic zero. Put

$$
\ell=\min\{i>0\mid [i]_q=0\},\qquad \min\varnothing=\infty .
$$

If $q\ne\pm1$, then $\ell$ is the order of $q^2$, possibly infinite. For $q=\pm1$ we have $[i]_q=iq^{i-1}$ and $\ell=p$. In $\mathbb{F}_5$, for instance, $-1$ has order $2$ and $\ell=5$.

#### Definition 9C.1

The successive place values are

$$
\pi_0=1,\qquad \pi_1=\ell,\qquad \pi_2=\ell p,\qquad
 \pi_3=\ell p^2,\quad\ldots
$$

Stop before the first infinite place value. Write $d_0=\ell$ and $d_i=p$ for $i>0$. For a positive integer $m$ write

~~~latex
\[
 m=\ROdig{a_j,\ldots,a_1,a_0}_{p,\ell}
   =\sum_{i=0}^j a_i \pi_i,\qquad
 0\le a_i<d_i,\qquad a_j>0.
\]
~~~

For comparisons pad on the left with zeros. All digits of $0$ are zero. Divide first by $\ell$ and then repeatedly by $p$. If the next radix is infinite, the remaining quotient is the final digit. An *eve* is a positive integer with exactly one nonzero digit. Its *generation* is zero. In general the *generation* $g(m)$ is the number of nonzero digits of $m$ below the leading digit.

#### Examples 9C.2

Keep the same integer and change the field or the parameter.

~~~latex
\[
\begin{array}{c|c|c|c|l}
 k&q&(p,\ell)&\text{places used}&68\\\midrule
 \Q(v)&v&(\infty,\infty)&1&\ROdig{68}\\
 \C&\exp(2\pi\sqrt{-1}/3)&(\infty,3)&3,1&\ROdig{22,2}\\
 \F_7&1&(7,7)&49,7,1&\ROdig{1,2,5}\\
 \F_7&2&(7,3)&21,3,1&\ROdig{3,1,2}\\
 \F_7&3&(7,3)&21,3,1&\ROdig{3,1,2}
\end{array}
\]
~~~

The last two rows have the same digits and different circle values, $1$ and $-1$, respectively.

For one step put $h=\ell<\infty$ and $Q=q^{h^2}$. Then $q^{2h}=1$ and $Q=\pm1$. The sign matters when $q^h=-1$ and $h$ is odd.

#### Lemma 9C.3 (One step of Lucas)

For $a,b\ge0$ and $0\le t,s<h$ we have

**(9C.4)**

~~~latex
\begin{equation}\label{ro:lucasid}
 \RObin{ah+t}{bh+s}_q
   =q^{h(bt-as)}\RObin ab_Q\,\RObin ts_q .
\end{equation}
~~~

For $a$ of either sign, `$\RObin{ah}{j}_q$` is zero unless $h\mid j$, and `$\RObin{ah}{bh}_q=\RObin ab_Q$`.

**Proof.**

Use the symmetric binomial theorem

~~~latex
\[
 \sum_j\RObin nj_q X^j=\prod_{i=0}^{n-1}(1+q^{n-1-2i}X).
\]
~~~

Induction on $n$ proves it, by separating the first factor and replacing $X$ by $q^{-1}X$ in the other factors. For $n=ah$ the product on the right is

$$
(1+Q^{a-1}X^h)^a .
$$

Indeed for $q^2\ne1$ a full group of $h$ factors has product $1-(-q^{ah-1}X)^h$. The sign simplifies since $(-1)^{h+1}q^{h(h-1)}=1$. For $q^2=1$ use the characteristic $h=p$ binomial identity. This is exactly the generating polynomial for the $Q$-binomials with argument $X^h$.

Split the $ah+t$ factors into the first $ah$ with argument $q^t X$ and the last $t$ with argument $q^{-ah}X$. Comparing coefficients proves (9C.4). For negative upper index $-n$, $n>0$, the series is the reciprocal of the polynomial for $n$. Expand the factors geometrically, or use `$\RObin{-n}j_q=(-1)^j\RObin{n+j-1}j_q$`. This proves the remaining assertion.

∎

#### Corollary 9C.5

If $n=\sum b_i\pi_i$ and $r=\sum c_i\pi_i$, then `$\RObin nr_q\ne0$` precisely when $c_i\le b_i$ for every $i$. In particular the ordinary projector on $n$ strings exists exactly when the shifted label $m=n+1$ is an eve.

**Proof.**

Iterate (9C.4). A binomial with upper entry below the first vanishing integer can be evaluated by the factorial formula. If $\ell=\infty$ this already proves the assertion. Otherwise the next parameter is $\pm1$ and its first vanishing integer is $p$.

All $r\le n$ satisfy the digit inequalities precisely when every digit of $n$ below the leading digit is maximal. Indeed, if $b_i$ is smaller, $(b_i+1)\pi_i\le n$ is a counterexample. Adding one to such a string of maximal digits gives the single nonzero digit criterion, including a possible carry out of the leading place. The case $n=0$ is clear.

∎

#### Example 9C.6

For $(p,\ell)=(7,3)$, the list of $n$ starts

$$
0,1,2,5,8,11,14,17,20,41,62,83,\ldots .
$$

The corresponding eves are $1,2$, then $3,6,\ldots,18$, then $21,42,63,84,\ldots$.

### 9D. The Frobenius twist and its parameter

To separate the two radices in a tensor product, we first separate the divided powers whose indices are multiples of $h$.

#### Definition 9D.1

Suppose $h=\ell<\infty$. For a module $X$ at $Q=q^{h^2}$ define $\operatorname{Fr}_h X$ at $q$ on the same vector space. Replace weight $\mu$ by $h\mu$ and put

$$
E_q^{(r)}=\begin{cases}
 E_Q^{(r/h)}&h\mid r,\\0&h\nmid r,
 \end{cases}
 \qquad
 F_q^{(r)}=\begin{cases}
 F_Q^{(r/h)}&h\mid r,\\0&h\nmid r.
 \end{cases}
$$

The subscript indicates which parameter supplies the action. Thus the direction of this functor is from modules at $Q$ to modules at $q$.

#### Lemma 9D.2

The assignment $X\mapsto\operatorname{Fr}_h X$ defines an exact, fully faithful monoidal functor with
$\operatorname{ch}(\operatorname{Fr}_h X)(z)=(\operatorname{ch} X)(z^h)$.

**Proof.**

The divided powers of the same sign multiply by quantum binomials. When the two indices add to a multiple of $h$ without themselves being multiples of $h$, the binomial is zero. Otherwise the check follows at once from Lemma 9C.3. For opposite signs the relation on a vector of weight $h\mu$ reads

~~~latex
\[
 E^{(r)}F^{(s)}
   =\sum_{i=0}^{\min(r,s)}
       \RObin{h\mu+r-s}{i}_q F^{(s-i)} E^{(r-i)} .
\]
~~~

Only $r\equiv s\equiv i\pmod h$ can contribute. In that case the top of the binomial is divisible by $h$, forcing $i$ to be divisible by $h$ as well. What remains is exactly the relation at $Q$. These relations and the weight shifts suffice. Indeed they straighten every word to a sum of $F^{(a)}E^{(b)}1_t$. For fixed source and target, $a-b$ is fixed. To see independence, take the largest $b$ in a relation and a word of weight $t$ with at least $b$ letters $y$ and $a$ letters $x$. By Proposition 7D.2 the entry changing $b$ of those $y$'s to $x$ and $a$ of the original $x$'s to $y$ is a unit for that term and zero for all others. Descend on $b$.

In the divided power coproducts only terms with both indices divisible by $h$ survive. A factor $q^{\pm ij}$ there becomes $Q^{\pm(i/h)(j/h)}$ and $K_q^h$ acts as $K_Q$. Thus the tensor product acts as claimed. Exactness and full faithfulness follow by reading the weights and the operators with indices divisible by $h$. The character assertion is the weight convention.

∎

#### Examples 9D.3

At $q=1$ this is the usual pullback by the group Frobenius in characteristic $p$. There is no need to take $p$th roots of elements of the field. At $q=2$ in $\mathbb{F}_7$ the first twist uses $h=3$, $Q=1$, then the next twist uses $7$. At $q=3$ in the same field the first twist uses $h=3$, $Q=-1$. The next uses $h=7$ at $-1$. Their weight calculations agree. For the actual modules use Definition 9D.1.

#### Proposition 9D.4

Let $\mathrm{St}=\Delta_q(h-1)$. Then $\mathrm{St}$ is simple tilting and

$$
\mathrm{St}\otimes\operatorname{Fr}_h\Delta_Q(b)\ \cong\
 \Delta_q(hb+h-1)\ \cong\
 \operatorname{Fr}_h\Delta_Q(b)\otimes\mathrm{St} .
$$

The same formulas hold with both Weyl modules replaced by dual Weyl modules. Consequently $\mathrm{St}\otimes\operatorname{Fr}_h X$ is tilting whenever $X$ is tilting.

**Proof.**

The first assertion follows from Corollary 9C.5. On the tensor product of highest vectors apply $F^{(i+hj)}$, where $0\le i<h$ and $0\le j\le b$. In the coproduct exactly one term survives. It gives a unit times the tensor of the $i$th vector of $\mathrm{St}$ and the $j$th vector of $\Delta_Q(b)$. These are all the basis vectors. The map from the Weyl module of highest weight $hb+h-1$ is surjective, with equal dimensions on the two sides. The proof works in either order. Taking the ordinary rigid dual exchanges the orders, exchanges Weyl and dual Weyl modules in rank one, and commutes with the monoidal functor $\operatorname{Fr}_h$. Now apply these formulas to the two flags of $X$.

∎

### 9E. The rank-one tensor product theorem

Consider first the tilting modules

$$
A_a=T_q(h-1+a),\qquad 0\le a<h.
$$

Thus $A_0=\mathrm{St}$. In the next two lemmas, for $a>0$ put $m=h-1+a$ and $s=h-1-a$.

~~~latex
\[
\begin{tikzpicture}[anchorbase,scale=.89]
 \draw[->](-.2,0)--(12.8,0);
 \draw[thick,darkorchid](6,-.06)--(6,1.08);
 \draw[very thick,spinach,->](9,.14)to[bend right=34]node[above]{$a$ steps each way}(3,.14);
 \foreach \i/\j in {0/0,3/s,6/{h-1},9/m,12/{2h-2}}{
  \fill(\i,0)circle(.068);\node[below]at(\i,-.09){$\j$};}
\end{tikzpicture}
\]
~~~

#### Lemma 9E.1

For $0<a<h$ there is a nonsplit exact sequence

**(9E.2)**

$$
0\longrightarrow\Delta_q(m)\longrightarrow A_a
   \longrightarrow\Delta_q(s)\longrightarrow0.
$$

Also $A_a$ is a summand of $\Delta_q(a)\otimes\mathrm{St}$.

**Proof.**

Both tensor factors are simple tilting. Multiplying their characters gives the Weyl sections of highest weights $m,m-2,\ldots,m-2a=s$, each once. To separate those in $A_a$, we use a Casimir operator defined also at $q=\pm1$.

On weight $t$ put

$$
\Omega=FE+c(t),\qquad
  c(t)=\begin{cases}
     [t/2][t/2+1]&t\ \text{even},\\
     [(t+1)/2]^2&t\ \text{odd}.
  \end{cases}
$$

This commutes with all divided powers. Indeed $c(t)-c(t-2)=[t]$, so the commutation with $E,F$ follows from their commutator. Commute with the divided powers over $\mathbb{Q}(v)$ and specialise the resulting integral identities in the modified form. Equivalently perform this calculation on the free tensor product lattice in question. On the section of highest weight $m-2i$ the scalar is $c(m-2i)$ and

$$
c(m)-c(m-2i)=[i][m+1-i]=[i][h+a-i].
$$

It vanishes only for $i=0,a$ in our range. Decompose into generalised eigenspaces. Since $A_a$ is indecomposable with top weight $m$, only these two sections can occur in it.

The Weyl module $\Delta_q(m)$ is not simple. For example `$\RObin ma_q=0$` by Lemma 9C.3, since the last digit of $m$ is $a-1$. Hence it cannot by itself be tilting. Both sections must occur. Put the highest section at the bottom of a Weyl filtration. The extension cannot split by indecomposability.

∎

#### Lemma 9E.3 (Two kernels in $A_a$)

Let $0<a<h$ and let $t_0$ be a highest weight vector in the submodule $\Delta_q(m)$ of (9E.2). Put $t_i=F^{(i)}t_0$. Then

$$
\ker(E|_{A_a})=k t_0\oplus k t_a,\qquad
   \ker E\cap\ker F^{(s+1)}=k t_a .
$$

The vector $t_a$ generates a copy of $\Delta_q(s)$.

**Proof.**

On the submodule $Et_i=[m-i+1]t_{i-1}$ and $Ft_i=[i+1]t_{i+1}$, with the usual zero boundary vectors. The $E$-kernel there is precisely as stated. A new vector in the kernel outside the submodule would give, after taking a weight component, a lift of the highest vector of $\Delta_q(s)$ killed by $E$. All divided powers $E^{(r)}$, $0<r<h$, would kill it. The larger ones do so by weights, since $m-s=2a<2h$. This would split the sequence by the highest weight property. Thus there is no new vector.

The string $t_a,\ldots,t_{h-1}$ is stable under $E,F$, and the higher divided powers with indices at least $h$ kill it by the ambient weight bounds. It is the required simple submodule. Finally $F^{(s+1)}t_0=t_{h-a}\ne0$.

∎

#### Example 9E.4

Take $h=5$, $a=2$. The simple submodule in the Weyl module is shown in green. Arrows point in the direction of $F$ above and $E$ below. A missing arrow means a zero coefficient.

~~~latex
\[
\begin{tikzpicture}[anchorbase]
 \foreach \i in {0,...,6}{
   \node[box,minimum width=8mm] (w\i) at(1.7*\i,0){$t_{\i}$};}
 \foreach \i/\j in {0/1,1/2,2/3,3/4,5/6}
  \draw[->,thick,darkorchid](w\i)to[bend left=26](w\j);
 \foreach \i/\j in {0/1,2/3,3/4,4/5,5/6}
  \draw[->,thick,darkorchid](w\j)to[bend left=26](w\i);
 \draw[spinach,very thick,rounded corners](2.78,-.62)rectangle(7.43,.62);
 \node[below,spinach]at(5.1,-.69){$\Delta(2)$};
 \node[above]at(.85,.45){$F$};\node[below]at(.85,-.45){$E$};
\end{tikzpicture}
\]
~~~

In particular $Et_2=0$ and $Ft_4=0$. The second copy of $\Delta(2)$ occurs as the quotient of $A_2$ by the whole picture.

#### Theorem 9E.5 (Rank-one tensor product theorem)

For $0\le a<h$ and $b\ge0$,

$$
T_q(h-1+a+hb)\ \cong\
 A_a\otimes\operatorname{Fr}_h T_Q(b),\qquad Q=q^{h^2}.
$$

**Proof.**

Put $X=T_Q(b)$. The proposed module is tilting. Indeed by Lemma 9E.1 and Proposition 9D.4 it is a summand of the tilting module

$$
\Delta_q(a)\otimes\mathrm{St}\otimes\operatorname{Fr}_h X.
$$

Its highest weight has multiplicity one. It remains to prove indecomposability.

For $a>0$ the space

$$
L=\ker E\cap\ker F^{(s+1)}\ \subseteq\ A_a\otimes\operatorname{Fr}_h X
$$

is exactly $t_a\otimes X$ by Lemma 9E.3, since both indices are smaller than $h$ and the extra torus factor for $F$ is invertible. For $a=0$ take $s=h-1$, $t_a=t_0$ and $L=\ker E=t_0\otimes X$. Every endomorphism preserves $L$.

On $L$ the total weight is $s+h\mu$ for a weight $\mu$ of $X$. For $j\ge0$ the actions are

$$
E^{(hj)}(t_a\otimes x)=q^{hjs}t_a\otimes E_Q^{(j)}x,\qquad
 F^{(hj)}(t_a\otimes x)=t_a\otimes F_Q^{(j)}x .
$$

On the simple submodule generated by $t_a$, all divided powers with positive indices divisible by $h$ vanish. Thus restriction to $L$ induces an endomorphism of $X$.

Every nonzero submodule meets $L$. To see this, apply $E$ repeatedly to a nonzero weight vector until obtaining a nonzero vector in its kernel. For $a=0$ we are done. Otherwise we are in $(k t_0\oplus k t_a)\otimes X$. The weights in $X$ all have the same parity. Thus the two types of total weights differ modulo $2h$ by $2a$ and cannot coincide. If we landed in $t_0\otimes X$, apply $F^{(a)}$ to reach $t_a\otimes X$ with an invertible torus factor.

An idempotent now restricts to zero or the identity on $L$ by indecomposability of $X$. In the first case its image must be zero and in the second case its kernel must be zero. This proves the theorem.

∎

### 9F. Signed digits and tilting characters

In the shifted notation $m=n+1$ write

$$
\mathsf{t}_m(z)=\operatorname{ch} T(m-1),\qquad
 \mathsf{w}_m(z)=\chi_{m-1}(z)=[m]_z,\qquad m\ge1 .
$$

The parameter of a module is still $q$. The subscript $z$ on a quantum integer means a formal Laurent polynomial with integer coefficients. For $c>0$ write $X_c(z)=z^c+z^{-c}$.

#### Definition 9F.1

The *Weyl support* of a shifted label `$m=\ROdig{a_j,\ldots,a_0}_{p,\ell}$` is

$$
\mathcal{S}(m)=\left\{a_j\pi_j+\sum_{\substack{i<j\\a_i\ne0}}\epsilon_i a_i\pi_i
          \ \middle|\ \epsilon_i\in\{1,-1\}\right\}.
$$

For $S\subseteq\{i<j:a_i\ne0\}$ write $m[S]=m-2\sum_{i\in S}a_i\pi_i$ for the element with negative signs precisely at the positions in $S$. The leading digit is positive and the zero digits contribute no choices.

All these numbers are positive. They are distinct, since the highest place where two sign choices differ outweighs all lower places put together.

#### Theorem 9F.2 (Signed digits)

For any field $k$, $q\in k^\times$ and $m,n\ge1$, the following formulas hold.

~~~latex
\begin{align*}
 \ROt_m(z)
   &=[a_j\pi_j]_z\prod_{\substack{i<j\\a_i\ne0}}X_{a_i\pi_i}(z)
     =\sum_{r\in\ROsupp(m)}[r]_z,\\
 \dim T(m-1)&=a_j\pi_j\,2^{g(m)},\\
 \dim\Hom(T(m-1),T(n-1))&=|\ROsupp(m)\cap\ROsupp(n)|.
\end{align*}
~~~

In particular $\dim\mathrm{End}\,T(m-1)=2^{g(m)}$.

**Proof.**

For a single digit the Weyl module is simple. For $m=h u+a$, $u>0$, $0\le a<h$, the character of $A_a$ is $[h]_z$ if $a=0$. If $a>0$ it is

$$
[h+a]_z+[h-a]_z=[h]_z X_a(z).
$$

Apply Theorem 9E.5 with $b=u-1$. We get

**(9F.3)**

$$
\mathsf{t}_{hu+a}(z)=[h]_z\,\mathsf{t}'_u(z^h)
       \begin{cases}1&a=0,\\X_a(z)&a>0,\end{cases}
$$

where the prime means parameter $Q$. Iterate, using $[h]_z[d]_{z^h}=[hd]_z$. This proves the product formula. Expand from the highest place downwards using $[r]_z X_c(z)=[r+c]_z+[r-c]_z$. Evaluation at $z=1$ gives the ordinary dimension over the integers. Finally the two flags have the same multiplicities. Apply the Hom formula of Theorem 4B.3.

∎

#### Example 9F.4

Let $q=2$ in $\mathbb{F}_7$. For $T(67)$ we write $68=3\cdot21+1\cdot3+2$. The calculation is

~~~latex
\[
\begin{tikzpicture}[anchorbase,scale=.89]
 \node[box](a)at(0,0){$63$};
 \node[box](b)at(2.7,1){$66$};\node[box](c)at(2.7,-1){$60$};
 \node[box](d)at(5.35,1.55){$68$};\node[box](e)at(5.35,.5){$64$};
 \node[box](f)at(5.35,-.5){$62$};\node[box](g)at(5.35,-1.55){$58$};
 \foreach \i/\j/\k in {a/b/3,b/d/2,c/f/2}
  \draw[->,thick,spinach](\i)--node[above]{$+\k$}(\j);
 \foreach \i/\j/\k in {a/c/3,b/e/2,c/g/2}
  \draw[->,thick,darkorchid](\i)--node[below]{$-\k$}(\j);
\end{tikzpicture}
\qquad
 \begin{aligned}
 \ROt_{68}&=[63]_z X_3 X_2\\
   &=[68]_z+[64]_z\\
   &\quad+[62]_z+[58]_z,\\
 \dim T(67)&=252,\qquad \dim\End\,T(67)=4 .
 \end{aligned}
\]
~~~

Thus $68[\varnothing],68[\{0\}],68[\{1\}],68[\{0,1\}]$ give the four Weyl sections of highest weights $67,63,61,57$, respectively. For $T(65)$ the shifted label `$66=\ROdig{3,1,0}_{7,3}$` has support $\{66,60\}$. The supports are disjoint, so both Hom spaces vanish.

#### Example 9F.5 (The missing invariant)

For $T(4)$ at these parameters, $5=3+2$ has support $\{5,1\}$. There is a nonzero map each way between $T(4)$ and $T(0)$, unique up to scalars.

~~~latex
\[
 \begin{tikzpicture}[anchorbase]
  \node[box](a)at(0,0){$T(0)$};\node[box](b)at(3,0){$T(4)$};
  \draw[->,thick,spinach](a)to[bend left=31]node[above]{$i$}(b);
  \draw[->,thick,darkorchid](b)to[bend left=31]node[below]{$p$}(a);
 \end{tikzpicture}
 \qquad pi=0,\qquad ip\ne0,\qquad (ip)^2=0 .
\]
~~~

A nonzero $pi$ would split off $T(0)$. Conversely $p$ is surjective and $i$ injective since $T(0)$ is simple. The image of $i$ gives the other invariant in Calculation 8E.5.

**A small Hom table.**
The entries are dimensions over $\mathbb{F}_7$ at $q=2$, with *unshifted* labels down the side and across the top. The last column lists the shifted supports used to calculate them.

$$
\begin{array}{r|rrrrrrrr|l}
 &0&2&4&6&8&10&12&14&\mathcal{S}(n+1)\\\midrule
 0&1&0&1&0&0&0&0&0&1\\
 2&0&1&0&0&0&0&0&0&3\\
 4&1&0&2&1&0&0&0&0&5,1\\
 6&0&0&1&2&0&1&0&0&7,5\\
 8&0&0&0&0&1&0&0&0&9\\
10&0&0&0&1&0&2&1&0&11,7\\
12&0&0&0&0&0&1&2&0&13,11\\
14&0&0&0&0&0&0&0&1&15
\end{array}
$$

A $2$ on this diagonal means a two-dimensional local endomorphism algebra with residue field $k$. Its radical has dimension one and is square-zero.

**Simple characters.**
For simple modules one should expand $n$ itself. If $n=\sum b_i\pi_i$, then

**(9F.6)**

$$
\operatorname{ch} L(n)=\prod_i[b_i+1]_{z^{\pi_i}}.
$$

Indeed the simple is the image of the Weyl form. Its weight $n-2r$ occurs exactly when the digits of $r$ are bounded by the corresponding $b_i$, by Corollary 9C.5. Multiply the resulting geometric sums.

To find the simple factors of a Weyl module, subtract simple characters, starting at the highest remaining weight. For the field of Example 9F.4 this gives

$$
\begin{array}{c|c|r}
 \text{factor of }\Delta(67)&\text{digits of its highest weight}&\dim\\\midrule
 L(67)&3,1,1&16\\
 L(63)&3,0,0&4\\
 L(57)&2,5,0&18\\
 L(55)&2,4,1&30
\end{array}
\qquad 16+4+18+30=68.
$$

For a check multiply out (9F.6). For instance $L(57)$ contributes $[3]_{z^{21}}[6]_{z^3}$. The supports in the signed digit theorem answer a different question. Using them for simple factors here would replace $L(55)$ by $L(61)$ and give the wrong answer.

### 9G. Tensor products and carries

For an arbitrary pair, first multiply the Weyl characters.

#### Algorithm 9G.1

To decompose $T(m-1)\otimes T(n-1)$, start with a list of zero multiplicities. For each pair $a\in\mathcal{S}(m)$, $b\in\mathcal{S}(n)$, add $1$ at each position

$$
a+b-1,\ a+b-3,\ \ldots,\ |a-b|+1 .
$$

Then process the highest occupied position $c$. If the entry is $d$, record $d$ copies of $T(c-1)$ and subtract $d$ at all positions in $\mathcal{S}(c)$. Repeat until the list is empty.

**Proof.**

The first operation is multiplication of Weyl characters $[a]_z[b]_z$. The tensor product is tilting. Its largest character term is contributed precisely by its highest tilting summands, each with coefficient one. Subtraction removes their characters, so no negative entries occur.

∎

#### Example 9G.2

Over $\mathbb{F}_7$ at $q=2$ compute $T(7)\otimes T(4)$. The supports are $\{8,4\}$ and $\{5,1\}$. Here is the addition before any subtraction.

$$
\begin{array}{c|rrrrrr}
 (a,b)\backslash c&12&10&8&6&4&2\\\midrule
 (8,5)&1&1&1&1&1&0\\
 (8,1)&0&0&1&0&0&0\\
 (4,5)&0&0&1&1&1&1\\
 (4,1)&0&0&0&0&1&0\\\midrule
 \text{sum}&1&1&3&2&3&1
\end{array}
$$

First remove $12$ alone, then $10,8$ together. The two copies left at $8$ take two copies at $4$ with them. Removing both $6$'s leaves $4,2$, which go together. Hence

$$
T(7)\otimes T(4)\cong
 T(11)\oplus T(9)\oplus T(7)^{\oplus2}\oplus T(5)^{\oplus2}\oplus T(3).
$$

Dimensions give $12\cdot6=12+18+24+12+6$.

For tensoring with $V=T(1)$ let $B_h(m)$ be the multiset of shifted labels in $T_q(m-1)\otimes V$, with $h=\ell$ and $p$ understood. Write $\sqcup$ for multiset union, $d\{r\}$ for $d$ copies, and $hB$ for multiplication of each label by $h$.

#### Proposition 9G.3 (The carry rule)

For $1\le m<h$, including $h=\infty$, $B_h(m)=\{m+1,m-1\}$ with $0$ omitted. Otherwise write $m=hu+a$, $u>0$, $0\le a<h$, and put $c_a=1+\mathbf 1_{\{a=1\}}$. Then

$$
B_h(m)=
 \begin{cases}
 \{m+1\}&a=0,\\
 \{m+1\}\sqcup c_a\{m-1\}&0<a<h-1,\\
 h B_p(u)\sqcup c_a\{m-1\}&a=h-1 .
 \end{cases}
$$

In the last case all subsequent steps use radix $p$.

**Proof.**

The first case follows from (8C.1), since $m+1=h$ is still allowed as a single nonzero digit. Now multiply (9F.3) by $X_1$. At $a=0$ this inserts precisely the missing $X_1$. At $a>0$ use

$$
X_1 X_a=X_{a+1}+
   \begin{cases}2&a=1,\\ X_{a-1}&a>1.\end{cases}
$$

The second term accounts for $c_a$ copies at $m-1$. The first supplies $m+1$ until $a=h-1$. Then $X_h(z)=X_1(z^h)$ multiplies the higher character $\mathsf{t}'_u(z^h)$. Each label $d$ there produces a label $hd$ here, by (9F.3) with zero last digit. This proves the last line, including $h=2$, $a=1$.

∎

#### Example 9G.4

Here are two calculations in shifted labels.

$$
\begin{aligned}
 (p,h)=(7,3)\qquad B_3(68)
   &=\{67\}\sqcup 3B_7(22)
     =\{67,69,63,63\},\\
 (p,h)=(2,2)\qquad B_2(7)
   &=2\{6\}\sqcup 2B_2(3)
     =\{6,6,4,4,8\}.
\end{aligned}
$$

Thus $2B_2(3)$ doubles each *label*, whereas $2\{6\}$ gives two copies of $6$.

**The fusion rule in digits.**
Let `$m=\ROdig{a_j,\ldots,a_0}_{p,\ell}$`. Its *tail length* $\operatorname{tl}(m)$ counts consecutive maximal digits starting at $a_0$. Stop at the first nonmaximal digit, or after $a_j$ if all are maximal. A digit with infinite radix is never maximal. Put $t=\min(j,\operatorname{tl}(m))$. For $0\le i\le t$ define $x_i$ as below, and set $x_i=0$ for $i>t$. In highest weights the same rule reads

**(9G.5)**

$$
T(m-1)\otimes V\cong T(m)\oplus
 \bigoplus_{\substack{0\le i\le t\\ x_i>0}}
 T(m-2\pi_i)^{\oplus x_i},
 \qquad
 x_i=\begin{cases}
 0&a_i=0\text{ or }(i=j,\ a_j=1),\\
 2&a_i=1,\ i<j,\\
 1&a_i>1 .
 \end{cases}
$$

Indeed the carry reaches place $i$ precisely when all lower digits are maximal. They then sum to $\pi_i-1$. Writing $m=u\pi_i+(\pi_i-1)$, the lower shifted label $(u-1)\pi_i$ gives highest weight $m-2\pi_i$. Its multiplicity is the one in Proposition 9G.3 at that place.

For $(p,\ell)=(7,3)$ and $m=68$ the carry stops at $a_1$. The two lower weights are $68-2$ and $68-6$.

~~~latex
\[
 \picqt[.92]{
   \foreach \x/\d/\p/\i in {0/3/21/2,2/1/3/1,4/2/1/0}{
    \node[above]at(\x,.43){\small$\pi_{\i}=\p$};
    \node[box,minimum width=1.04cm](a\i)at(\x,0){$\d$};}
   \draw[darktomato,thick,->](a0.west)--node[below,font=\scriptsize]{carry}(a1.east);
   \draw[darkorchid,thick,->](a1.south)--++(0,-.94)node[below]{$T(62)^{\oplus2}$};
   \draw[spinach,thick,->](a0.south)--++(0,-.94)node[below]{$T(66)$};}
 \qquad T(67)\otimes V\cong T(68)\oplus T(66)\oplus T(62)^{\oplus2}.
\]
~~~

**Tensoring with the natural module.**
For $k=\mathbb{F}_7$, $q=2$, the columns headed $T(n)\otimes V$ list highest weights with multiplicities.

$$
\begin{array}{r|r|l@{\qquad\qquad}r|r|l}
 n&\mathcal{S}(n+1)& T(n)\otimes V& n&\mathcal{S}(n+1)&T(n)\otimes V\\\midrule
 0&1&1& 7&8,4&8,6,2\\
 1&2&2,0& 8&9&9\\
 2&3&3& 9&10,8&10,8,8\\
 3&4,2&4,2,2& 10&11,7&11,9,5\\
 4&5,1&5,3& 19&20,16&20,18,14\\
 5&6&6& 20&21&21\\
 6&7,5&7,5,5& 21&22,20&22,20,20\\
 &&& 24&25,23,19,17&25,23,23
\end{array}
$$

Each arrow $n\to r$ denotes a summand $T(r)$ of $T(n)\otimes V$. Unlabelled arrows have multiplicity one.

~~~latex
\[
\begin{tikzpicture}[anchorbase,x=1.32cm,y=.85cm]
 \foreach \i in {0,...,9}{\node[draw=darkorchid,thick,fill=cream,circle,inner sep=2.8pt](s\i)at(\i,0){$\i$};}
 \foreach \i/\j in {0/1,1/2,2/3,3/4,4/5,5/6,6/7,7/8,8/9}
    \draw[->,thick](s\i)--(s\j);
 \foreach \i/\j in {1/0,4/3,7/6}
    \draw[->,thick,spinach](s\i)to[bend right=51](s\j);
 \foreach \i/\j in {3/2,6/5,9/8}
    \draw[->,thick,darkorchid](s\i)to[bend right=51]node[above]{$2$}(s\j);
 \draw[->,thick,darktomato](s7)to[bend left=29](s2);
 \draw[->,thick](s9)--++(.68,0);
\end{tikzpicture}
\]
~~~

The red arrow $7\to2$ comes from $m=8=2\cdot3+2$ and $\pi_1=3$ in (9G.5).

#### Calculation 9G.6

At $p=\ell=2$ the first tensor powers go as follows.

~~~latex
\[
\begin{array}{lcl}
 \ROve2&\cong&T(2),\\
 \ROve3&\cong&T(3)\oplus T(1)^{\oplus2},\\
 \ROve4&\cong&T(4)\oplus T(2)^{\oplus2},\\
 \ROve5&\cong&T(5)\oplus T(3)^{\oplus4}\oplus T(1)^{\oplus4}.
\end{array}
\]
~~~

Compare the example after Theorem 8F.1. The singular $5$ by $5$ Gram matrix $G_{5,1}$ has rank $4$.

### 9H. Endomorphisms of an indecomposable tilting module

To split off $T(m-1)$ we will have to invert endomorphisms of this module. Their action on the highest weight line determines invertibility, but generally leaves part of the inverse undetermined.

#### Theorem 9H.1

Let $g=g(m)$ be the number of nonzero digits of $m$ below the leading one. There is a $k$-algebra isomorphism

$$
\mathrm{End}\,T(m-1)\ \cong\
     k[u_1,\ldots,u_g]/(u_1^2,\ldots,u_g^2).
$$

On the right take the ordinary commutative polynomial algebra, in every characteristic. The ideal of endomorphisms killing the highest weight line corresponds to $(u_1,\ldots,u_g)$.

**Proof.**

For $a>0$ the factor $A_a$ admits the composite

$$
A_a \ \onto\ \Delta_q(s)\ \incl\ A_a,
$$

using the quotient of (9E.2) and the submodule of Lemma 9E.3. The composite $u$ is nonzero and has square zero. Its span together with the identity is the entire endomorphism algebra by Theorem 9F.2. A zero digit contributes the Steinberg module, with scalar endomorphisms only.

Iterate Theorem 9E.5. On every factor belonging to a nonzero lower digit put either this $u$ or the identity, with the appropriate twist. Put the identity on the simple leading factor. These tensor products of maps are linearly independent. Indeed the tensor product of the full vector space endomorphism algebras maps isomorphically to the full vector space endomorphism algebra of the tensor product, and twisting did nothing to the underlying linear maps. We have obtained $2^g$ maps. By Theorem 9F.2 this is the required number. The different $u$'s commute, and precisely the nonconstant monomials kill the highest line.

∎

#### Example 9H.2

For $T(67)$ in Example 9F.4 the algebra looks as follows. Arrows denote multiplication by the indicated generator. An absent outgoing arrow of either colour means zero.

~~~latex
\[
 \begin{tikzpicture}[anchorbase]
 \node[box](a)at(0,1){$1$};\node[box](b)at(2,2){$u_1$};
 \node[box](c)at(2,0){$u_2$};\node[box](d)at(4,1){$u_1u_2$};
 \draw[thick,->,spinach](a)--node[above]{$u_1$}(b);
 \draw[thick,->,spinach](c)--node[below]{$u_1$}(d);
 \draw[thick,->,darkorchid](a)--node[below]{$u_2$}(c);
 \draw[thick,->,darkorchid](b)--node[above]{$u_2$}(d);
 \end{tikzpicture}
 \qquad
 \begin{aligned}
 (1+u_1+u_2)^{-1}
    &=1-u_1-u_2+2u_1u_2,\\
 (1+u_1u_2)^{-1}
    &=1-u_1u_2 .
 \end{aligned}
\]
~~~

A first-order correction in the first line would miss an actual basis element.

#### Corollary 9H.3

Write $J=\operatorname{rad}\mathrm{End}\,T(m-1)$. We have $J^{g+1}=0$ and $J^g\ne0$. If $N$ is any square matrix with entries in $J$, then

$$
(I+N)^{-1}=I-N+N^2-\cdots+(-1)^gN^g.
$$

The bound on the powers of matrices is sharp, even in characteristic two. For a single element of $J$ the optimal uniform nilpotence exponent is $\min(p,g+1)$.

**Proof.**

In a product of $g+1$ nonconstant monomials some variable repeats. The product $u_1\cdots u_g$ survives. Put $u_1,\ldots,u_g$ on the first superdiagonal of a matrix of size $g+1$, zeros elsewhere. Its $g$th power still has this product in the top right corner. For a single radical element the $p$th power in positive characteristic vanishes by commutativity. Conversely $(\sum u_i)^d$ has coefficient $d!$ at $u_1\cdots u_d$ for $d\le g$. Choose $d=\min(p-1,g)$ in positive characteristic, $d=g$ otherwise.

∎

The multiplicities $x_i$ in (9G.5) are at most two and the weights $m-2\pi_i$ are distinct. Thus the matrices to be inverted have size at most two.

### 9I. The mixed Jones–Wenzl recursion

Write $H\le H'$ for idempotents satisfying $HH'=H=H'H$. A family is *left-aligned* if $\mathsf{P}_n\le\mathsf{P}_r\otimes1_{n-r}$ for every $r<n$. As in Section 8E, $*$ denotes reflection in a horizontal line.

**Splitting off the lower summands.**
Apply (9G.5) with $m=n$. For each $i$ with $x_i>0$ put $r_i=n-2\pi_i$. The recursion decomposes $\mathsf{P}_{n-1}\otimes1$ into orthogonal idempotents. We group the $x_i$ copies of $T(r_i)$ together in $Q_i$.

**(9I.1)**

~~~latex
\begin{equation}\label{ro:mixedfusion}
 \picqt[.75]{
  \foreach\x in {0,1,2,3}\draw[usual](\x,0)--(\x,2.32);
  \ROboxn{.77}{\ROP_{n-1}}}
 \ =\
 \picqt[.75]{
  \foreach\x in {0,1,2,3}\draw[usual](\x,0)--(\x,2.32);
  \draw[ROmixed](-.32,.77)rectangle(3.32,1.55);\node at(1.5,1.16){$\ROP_n$};}
 \ +\sum_{\substack{0\le i\le t\\x_i>0}}
 \underbrace{\picqt[.75]{
  \foreach\x in {0,1,2,3}\draw[usual](\x,0)--(\x,.66)(\x,3.35)--(\x,3.95);
  \draw[ROmap](-.32,.28)rectangle(3.32,1.05);\node at(1.5,.665){$P$};
  \draw[ROmap](-.32,2.90)rectangle(3.32,3.67);\node at(1.5,3.285){$I$};
  \draw[usual](.92,1.05)--(.92,2.90)(2.08,1.05)--(2.08,2.90);
  \draw[ROmap](.43,1.6)rectangle(2.57,2.35);\node at(1.5,1.975){$G^{-1}$};}}_{Q_i=I G^{-1}P}\ .
\end{equation}
~~~

At step $i$ the remaining idempotent is $H$. Read the last diagram from the bottom up,

$$
(n,H)\xrightarrow{\ P\ }(r_i,\mathsf{P}_{r_i})^{\oplus x_i}
 \xrightarrow{\ G^{-1}\ }(r_i,\mathsf{P}_{r_i})^{\oplus x_i}
 \xrightarrow{\ I\ }(n,H),\qquad G=PI .
$$

The middle strands stand for the indicated direct sum. The down and up maps $P$ and $I=P^*$ depend on $i$. The following algorithm chooses them from half diagrams. It uses the identity coefficient to find them, then inverts the full matrix of composites.

#### Algorithm 9I.2 (Mixed projectors)

Set $\mathsf{P}_0=1_0$ and $\mathsf{P}_1=1_1$. For $n\ge2$ initialise $H=\mathsf{P}_{n-1}\otimes1$. For $r=n-2,n-4,\ldots\ge0$ in decreasing order, perform the following steps.

**(a)** Form the scalar matrix

$$
M_{D,E}=\operatorname{top}_r(D^*H E),\qquad D,E\in\mathcal H_{n,r}.
$$

Skip the step if this matrix has rank zero.

**(b)** Choose a nonsingular principal submatrix $M_0$ of size $\operatorname{rank} M$, indexed by $D_1,\ldots,D_d$. Make a row of maps $I$ and a column of maps $P$,

$$
I_j=H D_j\mathsf{P}_r,\qquad P_i=\mathsf{P}_r D_i^* H .
$$

**(c)** Put $G=PI$ and $N=M_0^{-1}G-1$ in the matrix ring over $\mathsf{P}_r\mathbf{TL}_r(k)\mathsf{P}_r\cong\mathrm{End} T(r)$, whose coefficient algebra has identity $\mathsf{P}_r$. Replace

$$
H\ \longleftarrow\ H-I
       \left(\sum_{j=0}^{g(r+1)}(-N)^j\right) M_0^{-1}P .
$$

After the last step put $\mathsf{P}_n=H$.

#### Theorem 9I.3

The algorithm produces a left-aligned family of mixed projectors with $\mathsf{P}_n^*=\mathsf{P}_n$. The nonzero subtractions are the mutually orthogonal idempotents $Q_i$ in (9I.1). It suffices to process the weights $r_i$ with $x_i>0$, in decreasing order.

**Proof.**

Assume inductively that $H$ and all $\mathsf{P}_r$ already made are self-adjoint idempotents. By the proof of Theorem 8E.4, with $H$ inserted, the rank of $M$ counts the copies of $T(r)$ in the image of $H$. Indeed maps to or from the summand can be extended by composing with $H$, and all diagrams with fewer than $r$ propagating strings on the $r$ side still contribute zero. The top coefficient on that side is unchanged by inserting $\mathsf{P}_r$.

The matrix is symmetric. Pass to the quotient of the coordinate space by the radical of this form and choose a basis from among the images of the coordinate vectors. The corresponding principal submatrix is nonsingular. This works in characteristic two even when every diagonal entry vanishes.

In the additive completion the maps fit into

~~~latex
\[
 \begin{tikzpicture}[anchorbase]
 \node[box](a)at(0,0){$(r,\ROP_r)^{\oplus d}$};
 \node[box](b)at(5.4,0){$(n,H)$};
 \draw[thick,->,darkorchid](a)to[bend left=21]node[above]{$I$}(b);
 \draw[thick,->,spinach](b)to[bend left=21]node[below]{$P=I^*$}(a);
 \end{tikzpicture}
 \qquad PI=G.
\]
~~~

On the $d$ highest weight lines $G$ acts by $M_0$, so every entry of $N$ lies in $\operatorname{rad}\mathrm{End} T(r)$. By Corollary 9H.3 the sum in the algorithm times $M_0^{-1}$ is $G^{-1}$. Hence

$$
Z=IG^{-1}P,\qquad Z^2=Z,\qquad Z^*=Z,\qquad Z\le H .
$$

Here the star on matrices includes transposition, so $G^*=G$ and $(G^{-1})^*=G^{-1}$. The image of $Z$ is precisely a direct sum of $d$ copies of $T(r)$, since $G^{-1}P$ is a retraction of $I$. Replacing $H$ by $H-Z$ removes all these copies. It keeps the top line at weight $n$ and preserves the relation $H\le\mathsf{P}_{n-1}\otimes1$.

Each subsequent subtraction lies under $H-Z$, so the subtracted idempotents are pairwise orthogonal. By (9G.5) they remove precisely the $x_i$ copies of $T(r_i)$, leaving one $T(n)$. Transitivity of $\le$ gives left alignment.

∎

#### Remark 9I.4

The projector onto all $d$ copies is self-adjoint. The individual copies need not admit mutually orthogonal self-adjoint projectors. For $\delta=0$ over $\mathbb{F}_2$ the form in (7C.3) is nondegenerate and every vector pairs to zero with itself.

**One copy and a square-zero endomorphism.**
For $d=1$ suppose $PI=\gamma\mathsf{P}_r+\beta u$, where $\gamma\in k^\times$ and $u^2=0$ in $\mathrm{End} T(r)$. The lower projector is

~~~latex
\[
 Q_i=\gamma^{-1}IP-\beta\gamma^{-2}IuP.
\]
~~~

Indeed $(\gamma\mathsf{P}_r+\beta u)^{-1}=\gamma^{-1}\mathsf{P}_r-\beta\gamma^{-2}u$. The second term will occur on five strings.

**Lifting the recursion.**

#### Proposition 9I.5 (Lifting a finite family)

Let $\mathfrak p$ be a prime of $\mathbb{A}$. Fix the choices in Algorithm 9I.2 over $\kappa(\mathfrak p)$ for $n\le L$. There is an element $s\in\mathbb{A}\setminus\mathfrak p$ such that this whole family lifts to self-adjoint left-aligned idempotents over $\mathbb{A}[1/s]$. Over $\mathbb{A}_{\mathfrak p}$ these idempotents are primitive. At another field point of the open set, the lifted $n$th idempotent is primitive precisely if the dimension of $T(n)$ there equals its dimension at $\mathfrak p$.

**Proof.**

Use the same diagrams over $\mathbb{A}_{\mathfrak p}$ and let $e$ be the lift of $\mathsf{P}_r$ already constructed. At each nonempty step form $G$ over $e\mathbf{TL}_r(\mathbb{A}_{\mathfrak p})e$. The matrix algebra over this idempotent truncation is finite projective over the local ring, hence free. It is a direct summand of a matrix algebra over $\mathbf{TL}_r$ by multiplication on both sides by the lifted projector. Formation of this summand commutes with reduction. Left and right multiplication by $G$ reduce to invertible maps by Theorem 9I.3. Their determinants are units. Thus $G$ has a two-sided inverse, and the same identities prove that $H-IG^{-1}P$ lifts the required projector. The truncated geometric series in the algorithm would have been justified only after reduction.

A nonzero summand idempotent over the local ring cannot reduce to zero. Its image by left multiplication is finite projective and would vanish by Nakayama. This proves primitivity there. Only finitely many diagram coefficients have been used, all in $\mathbb{A}_{\mathfrak p}$. Clear their denominators by inverting one product $s\notin\mathfrak p$. The identities still hold since all the diagram spaces inject into their fraction field versions.

On this open set the module image is finite projective, with constant rank since the base is integral. It always contains the highest line. In each fibre it is tilting and contains exactly one $T(n)$. Equality of dimensions is therefore equivalent to the absence of lower summands.

∎

At $\ell=3$ the ordinary $\mathsf{J}_3$ does not specialise, but $f=\mathsf{J}_2\otimes1$ does. We use yellow for the generic fibre of the lift and white throughout for eves.

~~~latex
\[
  \ROsample{ROordinary}{\ROJ_3}\quad\text{ordinary}
  \qquad\qquad
  \ROsample{ROlifted}{f}\quad\xrightarrow{\ \text{specialise}\ }\quad
  \ROsample{ROmixed}{\ROP_3}\,.
\]
~~~

#### Example 9I.6

At a point with $[2]=0$ we can take $\mathsf{P}_2=1$ and lift it without localising anything. The lifted image has rank four. Where $[2]\ne0$ the tilting module $T(2)$ has dimension three and a copy of the trivial module has appeared inside this same image. Even a lift which is as integral as possible need not stay primitive on a neighbourhood.

### 9J. Four and five strings

Work over $\mathbb{F}_7$ at $q=2$, so $\ell=3$ and $\delta=1$. Put

$$
g=\mathsf{P}_2=1-e_1,\quad f=\mathsf{P}_3=g\otimes1,\quad u=f e_2 f.
$$

By (9A.1), $u^2=0$ and $u\ne0$. Read the two steps of (9G.5) in succession,

~~~latex
\[
 \begin{tikzpicture}[anchorbase,x=1cm,y=1cm]
  \node[box](a)at(0,0){$T(3)$};
  \node[box](b)at(4,0){$T(4)$};
  \node[box](c)at(8,0){$T(5)$};
  \node[box](d)at(4,-1.22){$T(2)^{\oplus2}$};
  \node[box](e)at(8,-1.22){$T(3)$};
  \draw[->,thick,spinach](a)--node[above]{$4=\ROdig{1,1}_{7,3}$}(b);
  \draw[->,thick,spinach](b)--node[above]{$5=\ROdig{1,2}_{7,3}$}(c);
  \draw[->,thick,darkorchid](a.south east)to[out=-48,in=180]node[below,pos=.58]{$x_0=2$}(d);
  \draw[->,thick,darkorchid](b.south east)to[out=-48,in=180]node[below,pos=.58]{$x_0=1$}(e);
 \end{tikzpicture}
\]
~~~

At each step tensor the upper module with $V$. The lower branch gives the summands to remove.

**Four strings.**
Set $H=f\otimes1$. For the two copies of $T(2)$ take the following up maps and their reflections, with $c_i=c_i^{(4)}$ as in Section 7C.

$$
I_2=H c_2 g,\qquad I_3=H c_3 g,\qquad P_i=I_i^*.
$$

Here $P_i$ is a down map and $\mathsf{P}_i$ is the projector on $i$ strings. The fourth strand passes to the right of $f$.

~~~latex
\[
 I_2=
 \picqt[.94]{
  \draw[usual](0,0)--(0,3.9)(3,0)--(3,3.9)
      (1,3.9)--(1,2.06)arc(180:360:.5)--(2,3.9);
  \draw[ROordinary](-.32,.3)rectangle(3.32,1.08);\node at(1.5,.69){$g$};
  \ROboxn{2.75}{f}}
 \qquad\qquad
 I_3=
 \picqt[.94]{
  \draw[usual](0,0)--(0,3.9)(1,0)--(1,3.9)
      (2,3.9)--(2,2.06)arc(180:360:.5)--(3,3.9);
  \draw[ROordinary](-.32,.3)rectangle(1.32,1.08);\node at(.5,.69){$g$};
  \ROboxn{2.75}{f}}
\]
~~~

The map with $c_1$ vanishes since $g$ kills the first cup. The other pairings and their inverse are

$$
(P_i I_j)_{i,j=2,3}=
  \begin{pmatrix}0&g\\g&g\end{pmatrix},
  \qquad
  (P_i I_j)_{i,j=2,3}^{-1}=
  \begin{pmatrix}-g&g\\g&0\end{pmatrix}.
$$

Before applying $H$, the scalar pairing is the bottom right $2\times2$ block of $G_{4,2}$ in Calculation 8E.5. Inserting $H=1-e_1$ changes only the upper left entry, from $1$ to $0$. Since $g\mathbf{TL}_2(k)g=kg$, this determines the full pairing. Thus

**(9J.1)**

$$
\mathsf{P}_4=H+I_2P_2-I_2P_3-I_3P_2 .
$$

To see the two orthogonal idempotents separately, take $\alpha+\beta=-1$. Then

$$
A=I_2(P_3+\alpha P_2),\qquad
 A'=(I_3+\beta I_2)P_2,\qquad
 H=\mathsf{P}_4+A+A'.
$$

Indeed $(P_3+\alpha P_2)(I_3+\beta I_2)=(1+\alpha+\beta)g=0$ and $P_2I_2=0$. The two remaining pairings are $g$. Each idempotent has image $T(2)$, and the correction $I_2P_2$ in (9J.1) squares to zero.

**Partial trace on four strings.**
Close the fourth string in (9J.1), leaving the outer copies of $f$ until the last step.

$$
\begin{array}{c|c|c}
 \text{term}&\text{inside the two copies of }H&
    \text{after closing, including the }f\text{'s}\\\midrule
 H&1&f\\
 I_2P_2&c_2(1-e_1)c_2^*&0\\
 I_2P_3&c_2 c_3^*=e_2e_3&u\\
 I_3P_2&c_3 c_2^*=e_3e_2&u
 \end{array}
$$

For the last two rows use $c_3g=Hc_3$. In the second row the two closures before applying $f$ are

~~~latex
\[
\picqt[.79]{
 \draw[usual](0,0)--(0,2.73)
  (1,0)--(1,.41)arc(180:0:.5)--(2,0)
  (1,2.73)--(1,2.32)arc(180:360:.5)--(2,2.73)
  (3,0)--(3,2.73)arc(180:0:.48)--(3.96,0)arc(360:180:.48);}
 \quad=\quad\delta e_2,
 \qquad
\picqt[.79]{
 \draw[usual](0,0)--(0,.22)arc(180:0:1.5 and .96)--(3,0)
  (1,0)--(1,.22)arc(180:0:.5)--(2,0)
  (0,2.73)--(0,2.51)arc(180:360:1.5 and .96)--(3,2.73)
  (1,2.73)--(1,2.51)arc(180:360:.5)--(2,2.73)
  (3,0)arc(180:360:.48)--(3.96,2.73)arc(0:180:.48);}
 \quad=\quad e_2 .
\]
~~~

Since $\delta=1$, they cancel. Consequently

**(9J.2)**

$$
\partial\mathsf{P}_4=f-2u.
$$

**Five strings.**
Set $Y=\mathsf{P}_4\otimes1$. For the single copy of $T(3)$ take

~~~latex
\[
 I=Y c_4^{(5)} f=
 \picqt[.83]{
 \foreach \i in {0,1,2}\draw[usual](\i,0)--(\i,3.92);
 \draw[usual](3,3.92)--(3,1.99)arc(180:360:.5)--(4,3.92);
 \ROboxn{.29}{f}
 \draw[ROmixed](-.32,2.76)rectangle(3.32,3.54);\node at(1.5,3.15){$\ROP_4$};}
 \qquad
 P=I^*, \qquad
 PI=f(\partial\ROP_4)f=f-2u .
\]
~~~

On the highest weight line $PI$ acts by $1$, but its inverse on $T(3)$ is $f+2u$. Put $X=IP$ and $Z=IuP$. Then

$$
X^2=X-2Z,\qquad XZ=ZX=Z,\qquad Z^2=0.
$$

Since $PZI=(f-2u)u(f-2u)=u\ne0$, $X$ is not idempotent. Here are the two terms in the lower projector. The middle boxes act on three strands.

~~~latex
\[
 \newcommand{\ROlowerfive}[2]{\picqt[.68]{
   \foreach \i in {0,1,2}\draw[usual](\i,0)--(\i,4.92);
   \draw[usual](3,0)--(3,1.36)arc(180:0:.5)--(4,0)
      (3,4.92)--(3,3.56)arc(180:360:.5)--(4,4.92);
   \foreach \y in {.27,3.89}{
     \draw[ROmixed](-.32,\y)rectangle(3.32,{\y+.76});
     \node at (1.5,{\y+.38}){$\ROP_4$};}
   \ROboxn[#1]{2.07}{#2}}}
 \underbrace{\ROlowerfive{ROmixed}{f}}_{X=IP}
 \quad+\quad 2\,\underbrace{\ROlowerfive{ROmap}{u}}_{Z=IuP}
 \quad=\quad I(PI)^{-1}P .
\]
~~~

$$
\boxed{\ \mathsf{P}_5=Y-X-2Z\ }\qquad
 \begin{array}{l}
 X+2Z=I(f+2u)P\text{ projects onto }T(3),\\
 \mathsf{P}_5\text{ projects onto }T(5).
 \end{array}
$$

Since $6=2\cdot3$ is an eve, $\mathsf{P}_5=\mathsf{J}_5$ by Corollary 9C.5 and Section 9B. Neither $\mathsf{J}_3$ nor $\mathsf{J}_4$ exists here. The nilpotent on three strings enters the ordinary projector on five.

#### Remark 9J.3

The calculation used $\delta=1$. In characteristic three with $q=1$ the formula reads $PI=f+u$, with inverse $f-u$. In the notation above the projector onto the lower summand becomes $X-Z$.

**The lift over a local ring.**
To apply Proposition 9I.5, return to the variable $\delta=-v-v^{-1}$ and put

$$
g=1-\delta^{-1}e_1\quad\text{on two strings},\qquad
 f=g\otimes1,\qquad
 u=f e_2 f,\qquad
 \alpha=\delta-\delta^{-1},\qquad D=\delta^2-2.
$$

The relation is $u^2=\alpha u$. Keep exactly the same maps $H,I_i,P_i$ on four strings as before, using the new $f,g$. The pairing of $I_2,I_3$ now gives, with $g$ understood as the identity,

$$
G=\begin{pmatrix}\alpha&1\\1&\delta\end{pmatrix},
 \qquad
 G^{-1}=D^{-1}\begin{pmatrix}\delta&-1\\-1&\alpha\end{pmatrix}.
$$

Since $D=-1$ at $\delta=1$, the inverse exists locally. The lift $H-(I_2,I_3)G^{-1}(P_2,P_3)^{\mathsf t}$ has rank six but need not remain primitive after further base change.

Closing $I_2P_2$ now gives $\alpha u$, since the second drawing in the pair of closures has coefficient $-\delta^{-1}$. The two mixed terms still give $u$, and closing $I_3P_3$ gives $f$. Thus for the lifted box we get

~~~latex
\begin{align*}
 \partial\ROP_4
 &=\delta f-D^{-1}\big(\delta\alpha u-2u+\alpha f\big)
  =A f+B u,\\
 A&=\frac{[5]}{\delta D},\qquad B=\frac{3-\delta^2}{D}.
\end{align*}
~~~

Check that $A+B\alpha=\delta^{-1}$. It follows that

**(9J.4)**

$$
(A f+B u)^{-1}=A^{-1}(f-\delta B u).
$$

At $\delta=1$ this specialises to $f+2u$.

In particular the five-string construction $Y-I(Af+Bu)^{-1}P$ works over $\mathbb{A}[1/(\delta D[5])]$. Over the fraction field its image has character $[6]_z$. Indeed the lifted four-string box retains the sections of highest weights $4,0$, since the two removed summands there have character $[3]_z$ each and $H$ has character $[3]_z[2]_z^2$. Tensor those retained sections by $V$ and remove the image of $f$, of character $[3]_z[2]_z$. This leaves precisely $[6]_z$. Hence the answer is $\mathsf{J}_5$ already over this localisation.

#### Exercise 9J.5

One of the three factors we inverted to get this answer is superfluous. Which one?

**Answer.**
`$\RObin51=[5]$` and `$\RObin52=[5]D$`. Thus $\delta$ was needed by the intermediate boxes. The final answer extends over $\mathbb{A}[1/(D[5])]$ by Theorem 9B.4. At $q=\sqrt{-1}$ in $\mathbb{C}$ the difference is visible, since $\delta=0$, $D=-2$ and $[5]=1$.

### 9K. Exercises and a few answers

#### Exercise 9K.1

At $p=\ell=2$ find the ordinary projectors $\mathsf{J}_n$ that exist for $0\le n\le16$. Find the dimensions of $T(14)$ and its endomorphism algebra, and the largest possible nilpotence exponent of one radical endomorphism.

#### Exercise 9K.2

Work at $q=2$ over $\mathbb{F}_7$. Compute $T(24)\otimes V$ in two ways. Which of the tiltings $T(16),T(18),T(22)$ can have nonzero maps to $T(24)$?

#### Exercise 9K.3

In the algebra of Theorem 9H.1, find the elements killed by the radical. Show that the image of a nonzero such map is simple. Determine its highest weight directly from the digits.

#### Exercise 9K.4

Use the mixed projectors in the half diagrams of Lemma 8E.6. At a cut of height $r$ insert $\mathsf{P}_r$ on the available strings. Show that the resulting changes of basis on each half have determinant one. Is a generic orthogonal path basis guaranteed to specialise whenever this new basis does?

**Answers.**
The allowed $n$ are $0,1,3,7,15$. For $14+1=8+4+2+1$ we get dimension $64$ and endomorphism dimension $8$. The radical has nonzero cube, although every individual radical element squares to zero.

For the second exercise $25=21+3+1$ so the shifted labels are $26,24,24$. In Weyl characters, multiplying $[25]+[23]+[19]+[17]$ by $[2]$ gives

$$
[26]+2[24]+[22]+[20]+2[18]+[16].
$$

The first tilting takes $26,22,20,16$ and each of the others takes $24,18$. All three proposed source modules have nonzero maps to $T(24)$, since their top shifted labels themselves already occur in $\mathcal{S}(25)$.

For Exercise 9K.3 the common annihilator of the variables is the span of $u_1\cdots u_g$, including the empty product. A nonzero map on that line has image the tensor product of the small simple strings, with twists, and the leading simple. Its highest weight is

$$
(a_j-1)\pi_j+\sum_{i<j}(d_i-1-a_i)\pi_i
   =a_j\pi_j-1-\sum_{i<j}a_i\pi_i.
$$

The product character agrees with the simple character of this weight by (9F.6). Since the highest weight occurs, that simple is a composition factor, and the dimension leaves no room for anything else.

Finally each projector has top coefficient one, so the determinant assertion follows from the cut calculation. The generic orthogonalisation in (8F.2) can fail already at $[2]=0$. In particular the form (7C.3) in characteristic two with $\delta=0$ has no orthogonal basis.

**A last exercise.**
Can the same family of mixed projectors be left-aligned and right-aligned? Right-aligned means $\mathsf{P}_n\le 1_{n-r}\otimes\mathsf{P}_r$ for all $r<n$. Determine the largest $N$ for which both requirements can hold through $\mathsf{P}_N$.

**Answer.**
The largest $N$ is $\infty$ if $\ell=\infty$, $\ell-1$ if $2<\ell<\infty$, and $3$ if $\ell=2$.

Whenever $\mathsf{J}_r$ exists, any mixed projector with the same label equals $\mathsf{J}_r$ by the absorption argument in Section 9B. A family of ordinary projectors is aligned on both sides. Conversely, with both alignment conditions one can place $\mathsf{P}_r$ on *any* consecutive $r$ strings inside $\mathsf{P}_n$ and it will be absorbed. To see this, first align with a prefix, then within the prefix with a suffix.

~~~latex
\[
 \picqt[.83]{
 \foreach \i in {0,...,5}\draw[usual](\i,0)--(\i,2.92);
 \draw[ROmixed](-.27,1.85)rectangle(5.27,2.55);\node at(2.5,2.2){$\ROP_n$};
 \draw[ROmixed](1.73,.37)rectangle(3.27,1.07);\node at(2.5,.72){$\ROP_r$};}
 \quad=\quad
 \picqt[.83]{
 \foreach \i in {0,...,5}\draw[usual](\i,0)--(\i,2.92);
 \draw[ROmixed](-.27,1.11)rectangle(5.27,1.81);\node at(2.5,1.46){$\ROP_n$};}
\]
~~~

For $2<\ell<\infty$ the box on two strings kills a turnback. Hence all boxes would kill all turnbacks, impossible at $n=\ell$. For $\ell=2$ we have $\mathsf{P}_2=1$ and $\mathsf{J}_3$ exists. The two conditions hold through three strings. On four strings every turnback belongs to a block of three strings. Both alignments would therefore give an ordinary projector on four strings, contradicted by $[4]=0$.

## Lecture 10. The web category and its evaluation functor

*Merges, splits and the Schur relation*

### 10A. Generators and relations

Read upwards and tensor from left to right. A dot joins strands. At a crossing the strand with the gap passes underneath.

#### Definition 10A.1 (Upward webs)

Let $\mathcal{S}$ be the strict $\mathbb{A}=\mathbb{Z}[v,v^{-1}]$-linear monoidal category with the following presentation.

**Objects.** The objects are words in positive integers, with tensor unit the empty word $\mathbf{1}$. Thin black strands have label $1$. Green strands carry the indicated labels. Write $1_{a,b}$ for the identity of $(a,b)$.

**Generators.** For $a,b>0$ take the merge and split

~~~latex
\[
 m_{a,b}=\TAm{a}{b}{a+b}\colon(a,b)\to(a+b)
 \qquad
 s_{a,b}=\TAs{a}{b}{a+b}\colon(a+b)\to(a,b),
\]
~~~

and the crossing

~~~latex
\[
 R^-_{a,b}=\TAXm{a}{b}\colon(a,b)\longrightarrow(b,a).
 \qquad C^-_{a,b}=(-1)^{ab}R^-_{a,b}.
\]
~~~

The left strand passes under the right one in $R^-$. We use the signed crossing $C^-$ for the matrix basis. Erase strands of label $0$ and interpret the corresponding vertices and crossings as identities. A negative label makes the diagram zero.

**Relations.** Impose associativity and coassociativity (T), and digon removal.

~~~latex
\[
 \text{(T)}\quad \wTree1=\wTree{-1}\,,
 \qquad \wCoTree1=\wCoTree{-1}\,,
 \qquad
 \TAbigon{a}{b}{a+b}=\TAbs{a+b}{a}\ \TAstem{a+b}.
\]
~~~

For $a,b,c,d>0$ with $a+b=c+d$ impose the *Schur relation*

**(Sch)**

~~~latex
\begin{equation}\label{ta:schur}
 \tag{Sch}
 \picqt[.8]{
  \draw[we](-.94,0)node[below,wlab]{$a$}to[out=90,in=210](0,.98)
    (.94,0)node[below,wlab]{$b$}to[out=90,in=-30](0,.98)
    (0,.98)--(0,2.02)node[midway,right,wlab]{$a+b$}
    (0,2.02)to[out=150,in=-90](-.94,3)node[above,wlab]{$c$}
    (0,2.02)to[out=30,in=-90](.94,3)node[above,wlab]{$d$};
  \wJ{(0,.98),(0,2.02)}}
 \ =\!
 \sum_{\substack{0\le i\le\min(a,c)\\0\le j\le\min(b,d)\\j-i=d-a}}
 (-1)^{(a-i)(b-j)}v^{-ij}\quad
 \picqt[.8]{
   \draw[we](-1.55,0)node[below,wlab]{$a$}--(-1.55,3)node[above,wlab]{$c$}
    (1.55,0)node[below,wlab]{$b$}--(1.55,3)node[above,wlab]{$d$};
   \node[left,wlab]at(-1.55,1.5){$i$};
   \node[right,wlab]at(1.55,1.5){$j$};
   \draw[we](-1.55,.48)to[out=24,in=204](1.55,2.52);
   \draw[we,wpass](1.55,.48)to[out=156,in=-24](-1.55,2.52);
   \node[above,wlab]at(-.86,.03){$a-i$};
   \node[above,wlab]at(.86,.03){$b-j$};
   \wJ{(-1.55,.48),(1.55,.48),(-1.55,2.52),(1.55,2.52)}}
 \ .
\end{equation}
~~~

Here $i$ and $j$ are the amounts that stay on their respective sides. The pieces of sizes $a-i$ and $b-j$ cross. With $C^-$ in place of $R^-$ the coefficient is simply $v^{-ij}$.

The smallest case fixes both the sign and the power of $v$.

~~~latex
\[
 \picqt[.68]{\wDB11{we}2}
   =v^{-1}\,\picqt[.68]{\wTwo{wo}}-\picqt[.68]{\wCross11-}
 \qquad\qquad s_{1,1}m_{1,1}=v^{-1}1_{1,1}-R^-_{1,1}.
\]
~~~

**The presentation by merges and splits.**
We also use the equivalent presentation with the crossing eliminated.
A *rung* transfers $r$ units between adjacent strands.

**(10A.2), (10A.3)**

~~~latex
\begin{align}
 \TAE^{(r)}1_{a,b}
   &=\picqt[.62]{\draw[we](0,0)node[below]{$a$}--(0,1.9)node[above]{$a+r$}(1.85,0)node[below]{$b$}--(1.85,1.9)node[above]{$b-r$};
   \wRung{1.85}{0}{.66}{r}}
  =(m_{a,r}\otimes1)(1\otimes s_{r,b-r}),\label{ta:rungE}\\
 \TAF^{(r)}1_{a,b}
   &=\picqt[.62]{\draw[we](0,0)node[below]{$a$}--(0,1.9)node[above]{$a-r$}(1.85,0)node[below]{$b$}--(1.85,1.9)node[above]{$b+r$};
   \wRung{0}{1.85}{.66}{r}}
  =(1\otimes m_{r,b})(s_{a-r,r}\otimes1).\label{ta:rungF}
\end{align}
~~~

The rung of label $0$ is the identity. In this presentation the relations are the two tree relations (T) and the *square switch*. For $a,b,c,d\ge0$, $d\le a$ and $c\le b+d$, it reads

**(S)**

~~~latex
\begin{equation}\label{ta:switch}
 \tag{S}
 \wSw abdc = \sum_{t=0}^{\min(c,d)} \TAbs{a-b+c-d}{t}\wWs ab{c-t}{d-t}.
\end{equation}
~~~

In symbols this is the divided power relation

~~~latex
\[
 \TAE^{(c)}\TAF^{(d)}1_{a,b}
 =\sum_t\TAB{a-b+c-d}{t}\TAF^{(d-t)}\TAE^{(c-t)}1_{a,b}.
\]
~~~

We use symmetric binomials, so `$\TAB{-m}{t}=(-1)^t\TAB{m+t-1}{t}$` for $m>0$. The case $b=0$, $c=d$ gives digon removal.

In $R^+$ the left strand passes over the right one. The two crossings $R^\pm_{a,b}$ have target $(b,a)$, with $R^+_{a,b}=(R^-_{b,a})^{-1}$. In terms of rungs,

**(10A.4)**

$$
C^\pm_{a,b}=(-1)^{ab}R^\pm_{a,b}
 =\sum_{t=0}^{\min(a,b)}(-v)^{\pm t}
       \mathsf{E}^{(b-t)}\mathsf{F}^{(a-t)}1_{a,b}.
$$

We use the equivalence of these presentations without proof. The Schur relation expands a merge followed by a split into diagrams with splits below the crossing and merges above it. The square switch commutes two rungs, which is how the second quantum group will act.

**Polynomial $\mathrm{GL}_N$.** Fix $N\ge2$. Set $\mathcal{U}_N=\mathcal{S}/\langle1_a\mid a>N\rangle_\otimes$ and keep words in $1,\ldots,N$. A strand of label $>N$ makes the entire term zero, including an internal strand. Both (Sch) and (S) still hold when their left sides vanish.

#### Definition 10A.5 (Special linear webs)

Write $D=(N)$, drawn in purple to mark the determinant. To obtain $\mathbf{Web}_N^{\mathrm{SL}}$ from $\mathcal{U}_N$ add two tags

~~~latex
\[
 \epsilon=\picqt[.72]{\draw[det,dr=.5](0,0)node[below]{$N$}--(0,1.3)--(.38,1.3);\fill[darkorchid](0,1.3)circle(2pt);}
 \colon D\to\one,\qquad
 \epsilon^{-1}=\picqt[.72]{\draw[det,dr=.5](.38,0)--(0,0)--(0,1.3)node[above]{$N$};\fill[darkorchid](0,0)circle(2pt);}
 \colon\one\to D,\qquad
 \epsilon\epsilon^{-1}=1_{\one},\quad \epsilon^{-1}\epsilon=1_D .
\]
~~~

The only further relation is the following slide for $1\le a\le N$.

**(10A.6)**

~~~latex
\begin{equation}\label{ta:tags}
  v^a\,\picqt[.62]{\draw[wd](0,0)node[below]{$N$}to[out=90,in=-90](1.2,1.82)--(1.56,1.82);
    \fill[darkorchid](1.2,1.82)circle(2pt);
    \draw[we,wpass](1.2,0)node[below]{$a$}to[out=90,in=-90](0,1.82)--(0,2.25);}
  \quad=\quad
  \picqt[.62]{\draw[wd](0,0)node[below]{$N$}--(0,.92)--(.36,.92);\fill[darkorchid](0,.92)circle(2pt);
     \draw[we](1.2,0)node[below]{$a$}--(1.2,2.25);}
 \qquad
 (1_a\otimes\epsilon)\tau_a=\epsilon\otimes1_a,\quad
 \tau_a=v^a R^-_{N,a}.
\end{equation}
~~~

#### Definition 10A.7 (Rational general linear webs)

To $\mathcal{U}_N$ adjoin a letter $J$ and invertible generators $c_D\colon\mathbf{1}\to D J$, $b_D\colon J D\to\mathbf{1}$. Impose the two inverse laws for each and the two snakes

$$
(1_D\otimes b_D)(c_D\otimes1_D)=1_D,\qquad
 (b_D\otimes1_J)(1_J\otimes c_D)=1_J.
$$

Here $D$ becomes invertible. In the previous definition it became trivial. See Corollary 12D.6 for the calculation with $J$.

**Two ways of interchanging a one and a two.**

~~~latex
\[
 R^-_{1,2}=\TAXm12
 \qquad\qquad
 L=\picqt[.74]{\wSlide\wCrossLabels12}
 \qquad
 (1,2)\longrightarrow(2,1).
\]
~~~

Precompose both with the same split. Take $N\ge3$.

~~~latex
\[
 \picqt[.59]{\wStart\wSlide}
 =\picqt[.59]{\draw[we](.615,-1.4)--(.615,-.98)(0,.9)to[out=90,in=-90](0,1.72);
 \draw[we](.615,-.98)to[out=150,in=-90](0,-.55);
 \draw[wo](0,-.55)..controls(-.76,-.13)and(-.76,.48)..(0,.9)
 (0,-.55)..controls(.76,-.13)and(.76,.48)..(0,.9);\wJ{(0,-.55)}
 \draw[wo](.615,-.98)to[out=25,in=-90](1.23,1.72);
 \wJ{(.615,-.98),(0,.9)}}
 =[2]\ \picqt[.59]{\wEnd}
 \qquad
 \picqt[.59]{\wStart\wCross12{-}}
 =\bigl([3]-v^{-1}[2]\bigr)\ \picqt[.59]{\wEnd}
 =v^2\ \picqt[.59]{\wEnd}\,.
\]
~~~

On the left apply (T) and remove the digon. On the right expand by (10A.4). At $q=1$ in characteristic two the rung kills the split, whereas the crossing preserves it up to the order of the outputs.

### 10B. Columns and the two vertices

The strand $(a)$ will represent $W_a=\bigwedge_v^a V$, the integral form of $V_a$ in Section 5B. The natural module $V$ has basis $x_1,\ldots,x_N$ with

$$
E_i x_{i+1}=x_i,\qquad F_i x_i=x_{i+1},\qquad
 K_i x_j=v^{\delta_{i,j}-\delta_{i+1,j}}x_j.
$$

The unlisted $E_i,F_i$ actions vanish. We use

$$
\Delta(E_i)=E_i\otimes1+K_i\otimes E_i,\qquad
 \Delta(F_i)=F_i\otimes K_i^{-1}+1\otimes F_i.
$$

Use the divided power form with $\mathrm{wt} x_j=\varepsilon_j$. In Lectures 10–13 we use $\mathrm{GL}_N$ coordinates $\lambda=\sum_i\lambda_i\varepsilon_i$, so $\langle h_i,\lambda\rangle=\lambda_i-\lambda_{i+1}$.

#### Definition 10B.1

The exterior algebra is generated by the $x_i$ with

$$
x_i^2=0,\qquad x_jx_i=-v x_ix_j\quad(i<j).
$$

Its degree $a$ component is $W_a$. For $I=\{i_1<\dots<i_a\}$ write $x_I=x_{i_1}\cdots x_{i_a}$. Our pictures use

~~~latex
\[
   \TAstem{a}\ \longmapsto\ W_a,\qquad
   \picqt{\draw[ext](0,0)--(0,1.6);\node[right] at(0,.8){$\scriptstyle 3$};
   \node[tadot] at(0,0){$\scriptstyle I$};}
   \quad\longmapsto\quad
   \TAfill{{1,3,4}}\ =\ x_{134}\quad\text{if }I=\{1,3,4\}.
\]
~~~

Thus $W_0=\mathbb{A}$, $W_N=D$ and $W_a=0$ for $a>N$.

#### Lemma 10B.2

The $x_I$ with $|I|=a$ form a basis of $W_a$. The operator $E_i$ replaces $i+1$ by $i$ in $I$, and $F_i$ replaces $i$ by $i+1$. The result is zero if the element to be replaced is absent or the replacement would give a repetition. Higher divided powers vanish. For $0\le a\le N$, $W_a$ is the highest weight lattice of weight $\varepsilon_1+\cdots+\varepsilon_a$, simple in every fibre.

**Proof.**

Sort a monomial, multiplying by $-v$ per inversion. Kill repetitions. This fixes increasing monomials and kills every relation in context, proving the basis assertion.

For equivariance take the span of the relations in $V^{\otimes2}$. Applying $E_i$ to $x_{i+1}\otimes x_{i+1}$ gives $x_i\otimes x_{i+1}+v^{-1}x_{i+1}\otimes x_i$. Applying it to $x_{i+1}\otimes x_i+v x_i\otimes x_{i+1}$ gives $(1+v^2)x_i\otimes x_i$. If only one of $i,i+1$ occurs in a two-letter relation involving distinct letters, the order relative to the other letter is unchanged. The $F_i$ calculation uses the same two cases, with the roles of the two repeated letters reversed. Hence the ideal is stable over $\mathbb{Q}(v)$ under all divided powers. The quotient is free, so stability descends to $\mathbb{A}$.

For a nonzero replacement in an increasing word, each preceding $K_i$ for $E_i$ and each following $K_i^{-1}$ for $F_i$ contributes $1$. This gives the action. Weight idempotents separate all basis lines in every fibre. Each subset can be raised to `$\TAp a$` and lowered back with coefficient one.

∎

#### Notation 10B.3

Write $W_{\mathbf{a}}=\bigotimes_jW_{a_j}$, $|\mathbf{a}|=\sum a_j$ and $W_{\mathbf{a},R}=R\otimes_\mathbb{A} W_{\mathbf{a}}$ after base change. The highest tensor has weight $\lambda(\mathbf{a})$.

~~~latex
\[
 u_{\TAa}=\bigotimes_j x_{\TAp{a_j}},\qquad
 \lambda(\TAa)_i=\#\{j\mid a_j\ge i\}.
\]
~~~

Its column heights are the $a_j$ in decreasing order.

~~~latex
\[
  \picqt[.64]{\draw[wo](0,0)node[below]{$1$}--(0,1.55);
  \foreach \x/\y in {1/3,2/2,3/3}\draw[we](\x,0)node[below]{$\y$}--(\x,1.55);}
 \quad\longmapsto\quad
 \TAfill{{1},{1,2,3},{1,2},{1,2,3}}
 \qquad\longmapsto\qquad
 \TAshape{3,3,2,1}\quad=\quad(4,3,2).
\]
~~~

Write $\operatorname{inv}(I,J)=\#\{(i,j)\in I\times J\mid i>j\}$. For $|I|=a,|J|=b$ put

**(10B.4), (10B.5)**

~~~latex
\begin{align}
  \TAm{a}{b}{a+b}
     &\quad m_{a,b}(x_I\otimes x_J)=
   \begin{cases}
      (-v)^{\TAinv(I,J)}x_{I\cup J}& I\cap J=\varnothing,\\
      0&\text{otherwise},
   \end{cases}\label{ta:merge}\\[3pt]
  \TAs{a}{b}{a+b}
     &\quad s_{a,b}(x_H)=v^{-ab}
          \sum_{\substack{I\sqcup J=H\\ |I|=a,\ |J|=b}}
               (-v)^{\TAinv(I,J)}x_I\otimes x_J .
       \label{ta:split}
\end{align}
~~~

Write $\Gamma$ for evaluation on free diagrams. We use the presentation by merges and splits, so it suffices to check (T) and (S).

#### Example 10B.6

For $N\ge5$ the split of $x_{135}$ into $1,2$ gives

~~~latex
\[
\picqt[.77]{\draw[we](0,0)node[below]{$135$}--(0,.68)to[out=30,in=-90](.65,1.52)node[above]{$J$};
\draw[wo](0,.68)to[out=150,in=-90](-.65,1.52)node[above]{$I$};\wJ{(0,.68)}}
\quad\mapsto\quad
 v^{-2}\,\TAfill{{1},{3,5}}
 \ -\ v^{-1}\,\TAfill{{3},{1,5}}
 \ +\ \TAfill{{5},{1,3}}.
\]
~~~

Merging gives $(v^{-2}+1+v^2)x_{135}=[3]x_{135}$. In particular, a split followed by a merge need not be invertible.

#### Lemma 10B.7

The maps $m_{a,b}$ and $s_{a,b}$ are intertwiners. Reflection in a horizontal line, interchanging $m$ and $s$, sends a vertex diagram $f\colon\mathbf{a}\to\mathbf{b}$ to a diagram $f^*$ with matrix

**(10B.8)**

$$
\Gamma(f^*)=v^{b(\mathbf{a})-b(\mathbf{b})}\Gamma(f)^{\mathsf{t}},
   \qquad b(\mathbf{a})=\sum_j\binom{a_j}{2}.
$$

Here $\mathsf{t}$ denotes ordinary transpose. The star on a diagram denotes reflection with coefficients fixed, and on a module it denotes the left dual.

**Proof.**

Multiplication intertwines by Lemma 10B.2. To see why transposing it works, transpose the matrices of the action. On one letter $W_a$ the transpose of $E_i$ is $F_i=v^{-1}F_i K_i$ as operators. On any word the transpose is $v^{-1}F_i K_i$, since

$$
\Delta(F_i K_i)=F_i K_i\otimes1+K_i\otimes F_i K_i .
$$

The analogous identity for $F_i$ gives transpose $vK_i^{-1}E_i$. Thus the transpose of a weight-preserving intertwiner is an intertwiner in the other direction, initially over $\mathbb{Q}(v)$ and then on the lattices. In (10B.5) we have multiplied the transpose by $v^{-ab}$. The exponents telescope since $\binom{a+b}2-\binom a2-\binom b2=ab$.

∎

#### Proposition 10B.9 (Trees and digons)

The matrices satisfy (T) and `$m_{a,b}s_{a,b}=\TAB{a+b}{a}\,1_{a+b}$`.

**Proof.**

Associativity and reflection give (T). On $x_H$ the digon has coefficient

$$
v^{-ab}\sum_{I\sqcup J=H,\ |I|=a}v^{2\operatorname{inv}(I,J)}.
$$

According as the largest letter is in $I$ or $J$ we get `$v^b\TAB{a+b-1}{a-1}+v^{-a}\TAB{a+b-1}{a}$`, the binomial recurrence.

∎

#### Warning 10B.10

Split a strand of label $3$ into three thin strands and merge them again.

~~~latex
\[
 \picqt[.72]{\draw[we](0,0)--(0,.42)(0,2.60)--(0,3.02);
 \draw[wo](0,.42)..controls(-1.36,.96)and(-1.36,2.06)..(0,2.60);
 \draw[we](0,.42)to[out=30,in=-90](.48,.85)(.48,2.17)to[out=90,in=-30](0,2.60);
 \draw[wo](.48,.85)..controls(-.19,1.23)and(-.19,1.79)..(.48,2.17)
 (.48,.85)..controls(1.15,1.23)and(1.15,1.79)..(.48,2.17);
 \wJ{(0,.42),(.48,.85),(.48,2.17),(0,2.60)}}
 = [2]\ \TAbigon123
 = [2][3]\,\TAstem{3}.
\]
~~~

At $[2]=0$ the composite vanishes, although $W_3\ne0$ for $N\ge3$.

### 10C. Crossings and signs

Put $U=sm$ on two thin strings. Then (10A.4) reads

**(10C.1)**

~~~latex
\begin{equation}\label{ta:thin}
 \begin{aligned}
 R^+_{1,1}&=\picqt[.63]{\wCross11+}
 =v\ \picqt[.6]{\wTwo{wo}}-\picqt[.6]{\wDB11{we}2}=v\,\id-U,\\
 R^-_{1,1}&=\picqt[.63]{\wCross11-}
 =v^{-1}\ \picqt[.6]{\wTwo{wo}}-\picqt[.6]{\wDB11{we}2}=v^{-1}\id-U .
 \end{aligned}
\end{equation}
~~~

Thus both $R^+$ and $R^-$ give the flip at $q=1$, as in Calculation 1B.3. At $N=2$ we have $U=-e_1$ and recover (7E.1). Write $ij=x_i\otimes x_j$ and, for $i<j$, $x_{ij}=x_i x_j$. For $i<j$ the signed switches act by

**(10C.2)**

$$
\begin{array}{c|ccc}
   &ii&ij&ji\\\hline
 C^-&-v^{-1}ii &-ji & -ij+(v-v^{-1})ji\\
 C^+&-v\,ii &-ji+(v^{-1}-v)ij &-ij .
\end{array}
$$

#### Lemma 10C.3

The two thin crossing matrices are mutually inverse and satisfy the braid relations. The crossings of blocks of thin strands induce maps on exterior powers,

~~~latex
\[
  R^+_{a,b}=\TAXp{a}{b}\,,\qquad R^-_{a,b}=\TAXm{a}{b}\,,
  \qquad R^-_{b,a} R^+_{a,b}=1.
\]
~~~

The families $R$ and $C$ are natural for merges and splits and satisfy the hexagon identities.

**Proof.**

Remove the digon in the product.

~~~latex
\[
 \picqt[.53]{\wCross11+\begin{scope}[yshift=1.72cm]\wCross11-\end{scope}}
 =\picqt[.62]{\wTwo{wo}}-[2]\ \picqt[.62]{\wDB11{we}2}
 +\picqt[.53]{\wDB11{we}{}\begin{scope}[yshift=1.84cm]\wDB11{we}{}\end{scope}}
 =\picqt[.62]{\wTwo{wo}}\, .
\]
~~~

For $H=R^-_{1,1}$ put $z=v^{-1}-v$. On an increasing pair $H$ interchanges the letters. On a decreasing pair it also adds $z$ times the original word. On equal letters it acts by $v^{-1}$. On three distinct letters either side of the braid relation gives

$$
\begin{array}{c@{\qquad}l}
 123&321\\
 132&231+z\,321\\
 213&312+z\,321\\
 231&132+z(231+312)+z^2\,321\\
 312&213+z(231+312)+z^2\,321\\
 321&123+z(132+213+321)+z^2(231+312)+z^3\,321 .
\end{array}
$$

For $112,121,211$ the answers are $t\,211$, $t\,121+tz\,211$, $t\,112+tz\,121+t^2z\,211$ respectively, where $t=v^{-1}$ and $1+tz=t^2$. Reversing both order and positions gives the cases with two large letters. On three equal letters the scalar is $t^3$.

Cross the blocks by switching each pair once. Here $a=2$, $b=1$.

~~~latex
\[
 \picqt[.79]{\draw[wo](0,0)to[out=90,in=210](.56,.72)(1.12,0)to[out=90,in=-30](.56,.72);
 \draw[we](.56,.72)to[out=90,in=-90](1.68,2.75);
 \draw[wo,wpass](2.24,0)--(2.24,.69)to[out=90,in=-90](0,2.75);\wJ{(.56,.72)}}
 \ =\
 \picqt[.79]{\draw[wo](0,0)to[out=90,in=-90](1.12,1.98)to[out=90,in=210](1.68,2.36)
 (1.12,0)to[out=90,in=-90](2.24,1.98)to[out=90,in=-30](1.68,2.36);
 \draw[wo,wpass](2.24,0)to[out=90,in=-90](0,1.98)--(0,2.75);
 \draw[we](1.68,2.36)--(1.68,2.75);\wJ{(1.68,2.36)}}
 \quad\Longleftrightarrow\quad
 R^-_{2,1}(m\otimes1)=(1\otimes m)R^-_1R^-_2 .
\]
~~~

An internal crossing slides through by the braid relation. Over $\mathbb{Q}(v)$ the kernel of each thin merge is the $-v^{-1}$-eigenspace of $C^-$. The defining ideal is the sum of these local kernels. Hence the block crossing descends and slides past merges. On an increasing representative switch, then multiply. This gives integral entries. Freeness of the target gives the same identities over $\mathbb{A}$.

Over $\mathbb{Q}(v)$ the complete split identifies $W_a$ with the simultaneous $v$-eigenspace of the adjacent $C^-$'s. Indeed adjacent permutations have coefficient ratio $-v$, and a repetition gives zero. Sliding preserves this space. The induced crossing agrees with the quotient crossing since complete merge after split is $[a]!$. This proves naturality for complete splits, hence for partial splits by coassociativity and injectivity. Descend the identities to $\mathbb{A}$. Concatenation gives both hexagons and the inverses. The sign $(-1)^{ab}$ multiplies under either concatenation.

∎

The comparison with the rung expansion (10A.4) is made in Theorem 10E.2.

#### Observation 10C.4

If the letters of $I$ are all smaller than those of $J$, then

$$
C^-_{a,b}(x_I\otimes x_J)=(-1)^{ab} x_J\otimes x_I .
$$

More generally, for `$I=\TAp a$` and arbitrary $J$,

$$
C^-_{a,b}(x_I\otimes x_J)=(-1)^{ab}v^{-|I\cap J|}\,x_J\otimes x_I .
$$

**Proof.**

Follow the strands of the original left block through the thin crossings. Each correction term strictly decreases the sum of its entries. For `$I=\TAp a$` such a term must contain a repetition at the end, since the smallest sum of $a$ distinct entries is $1+\cdots+a$. Only the uncorrected switches survive.

∎

#### Exercise 10C.5

Verify that $12-v\,21$ is an eigenvector of $R^+$ and $R^-$ with eigenvalues $-v^{-1}$ and $-v$, respectively.

### 10D. Multiplying matrix diagrams

To check a relation on twelve thin strings for $\mathrm{SL}_3$, try $\mathrm{GL}_{12}$ first. There one input suffices. We work with the block crossing matrices of Lemma 10C.3.

#### Definition 10D.1 (Matrix diagrams)

Let $\mathbf{a}=(a_1,\ldots,a_r)$, $\mathbf{b}=(b_1,\ldots,b_s)$, $d=|\mathbf{a}|=|\mathbf{b}|$. For each nonnegative integer matrix $A$ with column sums $\mathbf{a}$ and row sums $\mathbf{b}$, define $D_A\colon\mathbf{a}\to\mathbf{b}$ as follows.

**(a)** Split string $j$ at the bottom into pieces $A_{1j},A_{2j},\dots$ in that order. Omit zeros.

**(b)** Sort the pieces by destination $i$, keeping the order among pieces going to the same place. Use $C^-$ for every interchange, crossing two pieces at most once.

**(c)** Merge all pieces with destination $i$ into string $i$ at the top.

Fix the order of these crossings and the merge and split trees for each $A$.

For $(a,b)\to(c,d)$ the Schur relation (Sch) reads

$$
s_{c,d}m_{a,b}=\sum_{i,j}v^{-ij}D_{\left(\begin{smallmatrix}i&b-j\\a-i&j\end{smallmatrix}\right)}.
$$

The column sums are $a,b$ and the row sums are $c,d$. The sign is already in $D_A$.

#### Example 10D.2

We abbreviate $x_{12}\otimes x_3\otimes x_{45}$ to $12|3|45$. For $\mathbf{a}=(2,1,2)$, $\mathbf{b}=(2,3)$ we might have

~~~latex
\[
 A=\begin{pmatrix}1&0&1\\1&1&1\end{pmatrix}
 \quad\longleftrightarrow\quad
 \picqt[.79]{
 \draw[we](.5,0)node[below]{$2$}--(.5,.45)(3.5,0)node[below]{$2$}--(3.5,.45);
 \draw[wo](.5,.45)to[out=150,in=-90](0,1)--(0,2.58)
 (.5,.45)to[out=30,in=-90](1,1)to[out=90,in=-90](2,2.58)
 (2,0)node[below]{$1$}--(2,1)to[out=90,in=-90](3,2.58)
 (3.5,.45)to[out=30,in=-90](4,1)--(4,2.58);
 \draw[wo,wpass](3.5,.45)to[out=150,in=-90](3,1)to[out=90,in=-90](1,2.58);
 \draw[wo](0,2.58)to[out=90,in=210](.5,3.14)(1,2.58)to[out=90,in=-30](.5,3.14)
 (2,2.58)to[out=90,in=210](2.5,3.14)(3,2.58)to[out=90,in=-30](2.5,3.14)
 (4,2.58)to[out=90,in=-30](3,3.76);
 \draw[we](.5,3.14)--(.5,4.2)node[above]{$2$}(2.5,3.14)to[out=90,in=210](3,3.76)--(3,4.2)node[above]{$3$};
 \wJ{(.5,.45),(3.5,.45),(.5,3.14),(2.5,3.14),(3,3.76)}}
 \quad
 \begin{array}{r@{\quad}l}
       14|235&1\\
       1|4|2|3|5&(-1)^2\\
       1|2|3|4|5&v^{-2}\\
       12|3|45&\text{input}
 \end{array}
\]
~~~

Read the states and the factors up the page. The two crossing signs cancel. None of the other three splits gives $14|235$. Its coefficient is $v^{-2}$.

#### Notation 10D.3

Take auxiliary rank $M\ge d$, with $M\ge2$. Cut $1,\dots,d$ into consecutive intervals $B_j$ of lengths $a_j$ and put $z_{\mathbf{a}}=\bigotimes x_{B_j}$. For a matrix $A$ as above, cut $B_j$ into consecutive intervals $B_{ij}$ of lengths $A_{ij}$, in order of increasing $i$. Set

$$
z_A=\bigotimes_i x_{\bigcup_j B_{ij}},\qquad
 \eta_A=(-1)^{\sum_{j<k,\ i>l} A_{ij}A_{lk}}
           v^{-\sum_j\sum_{i<l} A_{ij}A_{lj}} .
$$

The number $M$ does not appear in these formulas.

#### Lemma 10D.4 (One input)

With $[z]y$ denoting a coefficient in the tensor basis,

**(10D.5)**

$$
[z_A]\Gamma(D_B)z_{\mathbf{a}}=\delta_{A,B}\eta_A.
$$

Over $\mathbb{Q}(v)$ in rank $M\ge\max(2,d)$ the maps $\Gamma(D_A)$ form a basis of the intertwiners. The coefficients on the left of (10D.5) determine an intertwiner uniquely.

**Proof.**

At every switch the left piece comes from an earlier interval than the right one. Thus there is only a sign by Observation 10C.4. Merges are in increasing order across the intervals. Every output records exactly how many elements of $B_j$ travelled to position $i$. This recovers $B$ from the output. For $B=A$ exactly the increasing split gives the indicated output. The signs and the prefactors of the splits give $\eta_A$.

For the count use the scalar product making Schur functions orthonormal. All partitions of $d$ fit, so Theorem 4B.3 gives, in elementary and complete symmetric functions,

$$
\dim\mathrm{Hom}(W_{\mathbf{a}},W_{\mathbf{b}})
       =\langle e_{\mathbf{a}},e_{\mathbf{b}}\rangle
       =\langle h_{\mathbf{a}},h_{\mathbf{b}}\rangle
       =[y_1^{b_1}\cdots y_s^{b_s}]\prod_j h_{a_j}(y_1,\dots,y_s).
$$

Subscripts denote products. The last expression counts our matrices column by column. Indeed

$$
\prod_{i,j}(1-X_iY_j)^{-1}
       =\sum_\lambda s_\lambda(X)s_\lambda(Y)
       =\sum_\lambda h_\lambda(X)m_\lambda(Y).
$$

For the first equality expand $\det((1-X_iY_j)^{-1})$ by Cauchy–Binet and divide by both Vandermondes. The determinant evaluation follows by clearing denominators, factoring by alternation and comparing lowest terms. Expanding in monomials $m_\lambda(Y)$ gives the second equality, hence duality of $h_\lambda,m_\lambda$. The involution $h_i\leftrightarrow e_i$ transposes Schur functions by Jacobi–Trudi, so preserves the scalar product.

∎

#### Calculation 10D.6 (Multiplication)

Compose $D_A$ with a single vertex or crossing $Y$ tensored with identities. Then

**(10D.7)**

$$
\Gamma(Y D_A)=\sum_B
   \eta_B^{-1}\bigl([z_B]\,\Gamma(Y)\Gamma(D_A)z_{\mathbf{a}}\bigr)\Gamma(D_B).
$$

Here $B$ runs over matrices for the new boundary. In rank $\max(d,2)$ use (10B.4), (10B.5) and (10C.2). For a thick switch cross increasing representatives and merge at the end.

#### Proposition 10D.8

In degree $d$ and rank $M\ge\max(2,d)$ the matrices $\Gamma(D_A)$ form a basis of the intertwiners over $\mathbb{A}$ and after arbitrary change of scalars. Formula (10D.7) holds in every rank with the coefficients computed in this auxiliary rank.

**Proof.**

Expand an integral map over $\mathbb{Q}(v)$ by Lemma 10D.4. The tests (10D.5) recover the coefficients over $\mathbb{A}$ since each $\eta_A$ is a unit. This proves (10D.7). The exterior words are tilting in every fibre, so Hom commutes with base change by Theorem 6B.2. Finally every entry uses only letters already present at the input. Restrict to the first $N$ letters for smaller rank, setting terms with an oversized string to zero.

∎

#### Calculation 10D.9

On two thin strings $D_{\rm swap}=C^-=-R^-$. The test $12\mapsto-21\mapsto 12-(v-v^{-1})21$ proves

~~~latex
\[
 \picqt[.53]{\wCross11-\begin{scope}[yshift=1.72cm]\wCross11-\end{scope}}
 =\picqt[.62]{\wTwo{wo}}+(v^{-1}-v)\ \picqt[.65]{\wCross11-}
 \qquad\text{or}\qquad (C^-)^2=1+(v-v^{-1})C^- .
\]
~~~

For $(2,2)$ the three matrix diagrams $D_A$ in (Sch) have $i=j=2,1,0$, respectively. Their coefficients are $v^{-4},v^{-1},1$ since the middle sign belongs to $D_A$. Below each diagram we give its distinguished output on $12|34$ and the coefficient of that output.

~~~latex
\[
 \underset{12|34\ :\ 1}{\picqt[.62]{\wTwo{we}}}
 \qquad
 \underset{13|24\ :\ -v^{-2}}{-\picqt[.57]{
 \foreach\x in {0,2}{\draw[we](\x,0)--(\x,.5)(\x,3.5)--(\x,4);
 \foreach\k in {-.6,.6}\draw[wo](\x,.5)to[out={90-70*\k},in=-90](\x+\k,1.14)(\x+\k,2.86)to[out=90,in={270+70*\k}](\x,3.5);
 \wJ{(\x,.5),(\x,3.5)}}
 \draw[wo](-.6,1.14)--(-.6,2.86)(2.6,1.14)--(2.6,2.86)(.6,1.14)to[out=90,in=-90](1.4,2.86);
 \draw[wo,wpass](1.4,1.14)to[out=90,in=-90](.6,2.86);}}
 \qquad
 \underset{34|12\ :\ 1}{\picqt[.68]{\wCross22-}} .
\]
~~~

**Three thin strands.**
Write $U_i=sm$ in positions $i,i+1$. Straightening $U_1U_2U_1$ gives

~~~latex
\[
 \picqt[.515]{\foreach\x/\y in {0/0,1.23/1.84,0/3.68}{
 \begin{scope}[shift={(\x,\y)}]\wDB11{we}{}\end{scope}}
 \draw[wo](2.46,0)--(2.46,1.84)(2.46,3.68)--(2.46,5.52)(0,1.84)--(0,3.68);}
 =\picqt[.60]{\wDB11{we}{}\draw[wo](2.46,0)--(2.46,1.84);}
 +\picqt[.55]{\foreach\sign in {1,-1}{\begin{scope}[yscale=\sign]
 \draw[wo](0,-2.36)to[out=90,in=210](.615,-1.58)(1.23,-2.36)to[out=90,in=-30](.615,-1.58)
 (2.46,-2.36)to[out=90,in=-30](1.23,-.72);
 \draw[we](.615,-1.58)to[out=90,in=210](1.23,-.72)--(1.23,0);
 \wJ{(.615,-1.58),(1.23,-.72)}\end{scope}}}\qquad
 \begin{array}{l}
   (U_1U_2U_1-U_1)(123)\\
   \quad=v^{-3}123-v^{-2}(132+213)\\
   \qquad{}+v^{-1}(231+312)-321.
 \end{array}
\]
~~~

The last column is the complete split of $x_{123}$, so Lemma 10D.4 proves the identity. At $N=2$ the last web is zero and we recover the Temperley–Lieb relation.

### 10E. Evaluation of the square switch

#### Proposition 10E.1

The merge and split matrices satisfy (S). They define a monoidal functor

~~~latex
\[
 \Gamma\colon\TAU_N\longrightarrow
 \{\text{tensor words in the $W_a$ and all $\GL_N$-intertwiners}\}.
\]
~~~

**Proof.**

Use Lemma 10D.4 with `$A=\TAp a$`, $B=\{a+1,\dots,a+b\}$. Omit the superscript $(1)$. In $\mathsf{E}\mathsf{F}$, moving $i\in A$ to the right and back gives the coefficient

$$
v^{-(a-1)}(-v)^{a-i}\,v^{-b}(-v)^{a-i}.
$$

Summing gives $v^{-b}[a]$. For $\mathsf{F}\mathsf{E}$ the sum is $v^{-a}[b]$. If $i$ and $a+j$ exchange places, the two products both give

$$
v^{1-a-b}(-v)^{a-i+j}.
$$

Indeed in the first order the returning $a+j$ passes $j$ smaller elements, including the newly arrived $i$. In the other order $i$ passes one extra larger element. This proves

$$
(\mathsf{E}\mathsf{F}-\mathsf{F}\mathsf{E})1_{a,b}=[a-b]1_{a,b}.
$$

Reassociate twice and remove the digon between parallel rungs.

~~~latex
\[
 \picqt[.64]{\wMain ab\wRung{1.85}0{.42}s\wRung{1.85}0{1.72}r}
 =\picqt[.64]{\draw[we](0,0)--(0,2.74)(2.75,0)--(2.75,2.74)
 (2.75,.64)--(2.14,1)..controls(1.3,.39)and(.61,.98)..(.61,1.74)--(0,2.1)
 (2.14,1)..controls(2.14,1.76)and(1.45,2.35)..(.61,1.74);
 \node[above,wlab]at(1.49,2.09){$r$};\node[below,wlab]at(1.26,.6){$s$};
 \wJ{(2.75,.64),(2.14,1),(.61,1.74),(0,2.1)}}
 =\TAbs{r+s}{r}\ \picqt[.64]{\wMain ab\wRung{1.85}0{1.08}{r+s}} .
\]
~~~

Likewise for $\mathsf{F}$. Thus over $\mathbb{Q}(v)$ the rungs are divided powers. Put $n=a-b$. Commuting $\mathsf{E}$ through $d$ copies of $\mathsf{F}$ and using
$\sum_{j=0}^{d-1}[n-2j]=[d][n-d+1]$ gives

$$
\mathsf{E}\mathsf{F}^{(d)}1_{a,b}=(\mathsf{F}^{(d)}\mathsf{E}+[n-d+1]\mathsf{F}^{(d-1)})1_{a,b} .
$$

Multiply the proposed formula for $c$ on the left by $\mathsf{E}$ and divide by $[c+1]$. With $m=n+c-d$ the coefficient for $t$ before division is

~~~latex
\[
 [c+1-t]\TAbs m t+[m+c-t+2]\TAbs m{t-1}
   =[c+1]\TAbs{m+1}t .
\]
~~~

This is the quantum integer identity
$[c+1-t][m-t+1]+[m+c-t+2][t]=[c+1][m+1]$
after clearing the common products. Negative upper entries follow by the same identity, or first treat $v^m$ as an indeterminate. We have proved (S) over $\mathbb{Q}(v)$. The matrices are integral. Restriction to fewer letters and specialisation preserve the identity. Since $W_a=0$ for $a>N$, evaluation factors through $\mathcal{U}_N$.

∎

#### Theorem 10E.2 (The stable web theorem)

Under evaluation, (10A.4) gives the block crossings of Lemma 10C.3. For each pair of words the corresponding $D_A$ form a basis of the morphism space in $\mathcal{S}$. In degree $d$, evaluation is fully faithful in rank $M\ge\max(2,d)$ over $\mathbb{A}$ and after arbitrary base change.

**Proof.**

Use the same $A,B$ as above and consider $x_L\otimes x_T$ in the output, with $|L|=b$ and $L\sqcup T=A\sqcup B$. In the $t$-summand, let $J\subseteq A\cap L$ be the letters which stay on the left during the first rung. The two splits cost $v^{-t(a-t)-a(b-t)}$. The power of $(-v)$ from the inversions is

$$
\operatorname{inv}(J,A\setminus J)+\operatorname{inv}(L\setminus J,T)+\operatorname{inv}(J,L\setminus J)
       =\operatorname{inv}(L,T)+2\operatorname{inv}(J,L\setminus J).
$$

For the minus sign in (10A.4) this gives the coefficient

~~~latex
\begin{align*}
  v^{-ab}(-v)^{\TAinv(L,T)}
       \sum_{J\subseteq A\cap L}(-1)^{|J|}
           v^{|J|(|J|-1)+2\TAinv(J,L\setminus J)}
  &=v^{-ab}(-v)^{\TAinv(L,T)}
       \prod_{i=0}^{|A\cap L|-1}(1-v^{2i}).
\end{align*}
~~~

To see the product, number the elements of $A\cap L$ starting at $0$. The exponent in a summand is twice the sum of the numbers picked. Only $L=B$ survives. Its coefficient is $(-1)^{ab}$, precisely Observation 10C.4.

For the other sign apply the semilinear operation $v\mapsto v^{-1}$, $x_I\mapsto x_{\{M+1-i\mid i\in I\}}$ in each exterior factor of rank $M$. It conjugates $m_{a,b}$ to $(-v)^{-ab}m_{a,b}$ and $s_{a,b}$ to $(-v)^{ab}s_{a,b}$. These factors cancel between words with the same multiset of letters, by telescoping as in (10B.8). On thin switches it interchanges the two signs. The same holds on blocks by the construction with merges.

This checks the formula in stable rank by Lemma 10D.4 and hence in all ranks by restriction.

We use the straightening theorem for the Schur presentation without proof. Before imposing the rank bound, each morphism space is free of rank equal to the number of matrices with the prescribed row and column sums. Equivalently one can use (T) and (S), where terms with $t<c-b$ vanish by the negative label convention.

By Proposition 10D.8 evaluation takes the $D_A$ to a basis. The resulting surjection between free modules of the same finite rank is an isomorphism. In particular (10D.7) holds in $\mathcal{S}$ with the outer $\Gamma$'s omitted. Every identity in stable rank therefore passes to the quotient $\mathcal{U}_N$.

∎

#### Example 10E.3 (Crossings of exterior powers)

Here are the crossings on $(1,2)$ and $(2,2)$, with the switch read from the bottom up.

~~~latex
\[
 \begin{aligned}
 \TAXm12&=\picqt[.72]{\wDB12{we}3}
 -v^{-1}\,\picqt[.76]{\wSlide}\,,\\[3pt]
 \TAXm22&=\picqt[.72]{\wDB22{we}4}
 -v^{-1}\,\picqt[.68]{\draw[we](0,0)--(0,.44)(0,2.16)--(0,2.60)(1.44,0)--(1.44,2.60);
 \draw[wo](0,.44)--(0,2.16)(0,.44)--(1.44,1.04)(1.44,1.56)--(0,2.16);
 \wJ{(0,.44),(0,2.16),(1.44,1.04),(1.44,1.56)}
 \node[left,wlab]at(0,1.3){$1$};\node[right,wlab]at(1.44,1.3){$3$};}
 +v^{-2}\,\picqt[.72]{\wTwo{we}}\,.
 \end{aligned}
\]
~~~

The first line completes the calculation with $L$ in Section 10A. In the second line the terms containing $4$ and $3$ vanish for $N<4$ and $N<3$, respectively. Replacing $v$ by $v^{-1}$ in the coefficients gives the opposite crossing. At $N=2$ the crossings on determinants thus have scalars $v^{-2}$ and $v^2$.

### 10F. The second quantum group

Take $r$ uprights and allow zeros as placeholders. On the direct sum

**(10F.1)**

$$
\mathcal H_{N,r,d}=
       \bigoplus_{a_1+\dots+a_r=d} W_{a_1}\otimes\cdots\otimes W_{a_r}
$$

let $\mathsf{E}_j^{(t)},\mathsf{F}_j^{(t)}$ be the rungs in the $j$th gap. The individual summands are the weight spaces for the new set of operators. Thus we have $N$ rows for the old weight and $r$ columns for the new one. A tensor basis is labelled by zero-one matrices.

~~~latex
\[
 \TAfill{{1,4},{2},{1,3,4}}
 \quad\longleftrightarrow\quad
 \left(
 \begin{array}{ccc}
  1&0&1\\0&1&0\\0&0&1\\1&0&1
 \end{array}\right)
 \quad
 \begin{array}{l}
   \text{row sums }(2,1,1,2),\\
   \text{column sums }(2,1,3).
 \end{array}
\]
~~~

The row action commutes with each rung by Lemma 10B.7.

#### Proposition 10F.2

The rung operators and the projections to the words in (10F.1) give a commuting action of the modified divided power quantum $\mathfrak{gl}_r$.

**Proof.**

Over $\mathbb{Q}(v)$ the weight relations follow from the labels and the commutator at one gap from (S). For different gaps $\mathsf{E}_i$ and $\mathsf{F}_j$ commute by interchange or by reassociating a split or merge of three strands. Generators of the same sign at distant gaps also commute.

For the Serre relation, black rungs have label $1$ and green rungs label $2$. The common input is $(a,b,c)$.

~~~latex
\[
 \picqt[.61]{\foreach\x in {0,1.4,2.8}\draw[we](\x,0)--(\x,3);
 \draw[wo](1.4,.35)--(0,.86)(2.8,1.24)--(1.4,1.75)(1.4,2.12)--(0,2.63);
 \wJ{(1.4,.35),(0,.86),(2.8,1.24),(1.4,1.75),(1.4,2.12),(0,2.63)}}
 =\picqt[.61]{\foreach\x in {0,1.4,2.8}\draw[we](\x,0)--(\x,3);
 \draw[wo](2.8,.65)--(1.4,1.16);\draw[we](1.4,1.84)--(0,2.35)node[midway,above,wlab]{$2$};
 \wJ{(2.8,.65),(1.4,1.16),(1.4,1.84),(0,2.35)}}
 +\picqt[.61]{\foreach\x in {0,1.4,2.8}\draw[we](\x,0)--(\x,3);
 \draw[we](1.4,.65)--(0,1.16)node[midway,above,wlab]{$2$};\draw[wo](2.8,1.84)--(1.4,2.35);
 \wJ{(1.4,.65),(0,1.16),(2.8,1.84),(1.4,2.35)}} .
\]
~~~

Split the incoming $1$ off the third column and merge the two arrivals at the first together. Between these trees we need just the switch on $(b,1)$ with output $(2,b-1)$,

$$
\mathsf{E}\mathsf{F}^{(b-1)}1_{b,1}
  =(\mathsf{F}^{(b-1)}\mathsf{E}+\mathsf{F}^{(b-2)})1_{b,1}.
$$

Indeed $b-1+1-(b-1)=1$. The first term moves two units after the arrival, the second before it. Omit negative exponents. For $b=0$ all three webs vanish. Reflect vertically and horizontally for the other relations, using the switch with $\mathsf{E},\mathsf{F}$ and $a,b$ interchanged. All divided powers preserve our lattice.

∎

### 10G. The volume form and duality

Evaluate $\epsilon$ by `$x_{\TAp N}\mapsto 1$`. This is $\mathrm{SL}_N$-equivariant. For $\mathrm{GL}_N$ the determinant character is nontrivial. The slide (10A.6) holds by Observation 10C.4 since `$\tau_a(x_{\TAp N}\otimes x_I)=v^av^{-a}x_I\otimes x_{\TAp N}$`. This extends $\Gamma$ to $\mathbf{Web}_N^{\mathrm{SL}}$. For rational $\mathrm{GL}_N$ use the ordinary dual line $J=D^*$.

#### Convention 10G.1

Put $b=N-a$. For the right dual $(b)$ of $(a)$ use the cap and cup below. The subscript now records the colour $a$.

**(10G.2)**

~~~latex
\begin{align}
  b_a&=(-v)^{-ab}\epsilon m_{a,b}\colon (a,b)\to\one,
  &c_a&=v^{ab}s_{b,a}\epsilon^{-1}\colon\one\to(b,a).
       \label{ta:duals}
\end{align}
~~~

Use the same prescription with $a,b$ exchanged for bends the other way. A downward $a$ may now be drawn in place of an upward $b$, with bends interpreted literally by (10G.2).

~~~latex
\[
 \picqt{\draw[we,dr=.23](0,0)--(0,.31)arc(180:0:.63)--(1.26,0);
 \node[below]at(0,0){$a$};\node[below]at(1.26,0){$b$};}
  =(-v)^{-ab}
 \picqt{\draw[we](0,0)node[below]{$a$}--(.63,.68)--(1.26,0)node[below]{$b$};
 \draw[det](.63,.68)--(.63,1.12)--(.97,1.12);\wJ{(.63,.68)}}
 \qquad
 \picqt{\draw[we,dr=.76](0,1.1)--(0,.79)arc(180:360:.63)--(1.26,1.1);
 \node[above]at(0,1.1){$b$};\node[above]at(1.26,1.1){$a$};}
   =v^{ab}
 \picqt{\draw[we](0,1.12)node[above]{$b$}--(.63,.44)--(1.26,1.12)node[above]{$a$};
 \draw[det](.63,.44)--(.63,0)--(.97,0);\wJ{(.63,.44)}}
\]
~~~

#### Lemma 10G.3

The evaluated bends satisfy both snake relations and

~~~latex
\[
  \picqt{\draw[we,dr=.68](0,0)circle(.68);\node[right]at(.72,0){$a$};}
  \quad=b_{N-a} c_a=(-1)^{ab}\TAbs N a .
\]
~~~

**Proof.**

For a given subset $I$, only its complement can pair with it, namely $I^c$. In either snake the coefficient is

$$
(-v)^{-ab}(-v)^{\operatorname{inv}(I,I^c)}(-v)^{\operatorname{inv}(I^c,I)}=1.
$$

Close the digon of Proposition 10B.9 to get the last formula. The web identities themselves follow once faithfulness is proved in Theorem 11H.2.

∎

#### Example 10G.4

For $N=2$ put $x=x_1$, $y=x_2$. Then $\Gamma(c_1)=C$, $\Gamma(b_1)=B$ as in Definition 7B.2, so the circle is $-[2]$. At $N=3$ both circles evaluate to $[3]$.

#### Exercise 10G.5 (The tag slide)

Express the tag slide using $C^+_{a,N}$. Then calculate the scalar of $C^-_{N,N}$ on $D\otimes D$ in two ways. Compare the answer with the case $N=2$ of Example 10E.3. For the first calculation remember to invert *both* the crossing and its coefficient.

#### Calculation 10G.6 (Moving the seam of a pairing)

Here is a practical test for a rotated tag. Take $I=\{i_1<\dots<i_a\}$ and write $r(I)=\sum_{s=1}^a(i_s-s)$. This counts the pairs contributing to $\operatorname{inv}(I,I^c)$. The two orders on a complementary pair give

$$
b_a(x_I\otimes x_{I^c})=(-v)^{r(I)-ab},\qquad
 b_{N-a}(x_{I^c}\otimes x_I)=(-v)^{-r(I)}.
$$

The ratio is

$$
(-1)^{ab}v^{2r(I)-ab}
      =(-1)^{ab}v^{\sum_{s=1}^a(2i_s-N-1)}.
$$

In general it depends on $I$. Moving a label from one side of a bend to the other by an ordinary vector space flip misses this factor. Here is the whole check for $N=3$, $a=1$.

~~~latex
\begin{center}
\begin{tabular}{@{}cccc@{}}\toprule
 $I$&$I^c$&$b_1(x_I\otimes x_{I^c})$&$b_2(x_{I^c}\otimes x_I)$\\\midrule
 $1$&$23$&$v^{-2}$&$1$\\
 $2$&$13$&$-v^{-1}$&$-v^{-1}$\\
 $3$&$12$&$1$&$v^{-2}$\\\bottomrule
\end{tabular}
\end{center}
~~~

The powers in the ratio are the negative of the $2\rho$ pairing with the weight of $x_I$. Thus the pivotal convention for these bends differs from Lemma 2H.2 by the sign $(-1)^{a(N-a)}=(-1)^{a(N-1)}$ on colour $a$. This is a character of the degree modulo $N$.

**Bending a determinant.**
For rational $\mathrm{GL}_N$ draw $D$ up and $J$ down in purple. With `$x=x_{\TAp N}$` and $x^*(x)=1$, the left duality maps of Definition 10A.7 give

~~~latex
\[
 c_D=\picqt[.68]{\draw[wd,dr=.23](1.2,1.38)--(1.2,.6)arc(0:-180:.6)--(0,1.38);}
 \colon 1\mapsto x\otimes x^*,
 \qquad b_D=\picqt[.68]{\draw[wd,dr=.23](1.2,0)--(1.2,.78)arc(0:180:.6)--(0,0);}
 \colon x^*\otimes x\mapsto 1 .
\]
~~~

Both maps are invertible. Both snakes straighten with coefficient $1$, even in rank two.

**A theta web.**
Let $r=a+b\le N$. Close the $r$-strand on the right with $c_{N-r}$ and $b_r$. First remove the digon. Then remove the circle.

~~~latex
\[
 \picqt[.81]{\draw[we,dr=.49](0,0)..controls(-1.12,.62)and(-1.12,1.68)..(0,2.3)node[midway,left,wlab]{$a$};
 \draw[we,dr=.49](0,0)--(0,2.3)node[midway,right=3pt,wlab]{$b$};
 \draw[we,dr=.49](0,2.3)..controls(0,3.32)and(1.35,3.32)..(1.35,2.3)--(1.35,0)..controls(1.35,-1.02)and(0,-1.02)..(0,0);
 \node[right,wlab]at(1.47,1.15){$r$};\wJ{(0,0),(0,2.3)}}
 =\TAbs ra\ \picqt[.78]{\draw[we,rd=.75](0,0)circle(1.15);\node[right,wlab]at(1.15,0){$r$};}
 =(-1)^{r(N-r)}\TAbs ra\TAbs Nr .
\]
~~~

For $a=b=1$, $N=3$ this gives $[2][3]$. In characteristic two at $q=1$ the closed diagram vanishes, although neither vertex vanishes.

## Lecture 11. Light ladders and the equivalence for $\mathrm{SL}_N$

*Which crossings can we change?*

From three thin strands to $(2,1)$, either crossing gives a basis change.

~~~latex
\[
 \begin{aligned}
   \wHalf{-}&=v^{-1}\ \wPlain-\wBreak\,,\\[2pt]
   \wHalf{+}&=v\ \wPlain-\wBreak\,.
 \end{aligned}
\]
~~~

Read the first line as $A'=v^{-1}A-B$ and the second as $A''=vA-B$.
Modulo maps through $W_3$, pair $A$ with any of $B,A',A''$. Each pair gives a basis over $\mathbb{A}$.
For $N\ge3$ a basis of the full Hom space includes one more web,

~~~latex
\[
 \picqt[.65]{
 \draw[wo](0,0)to[out=90,in=210](.6,.74)(1.2,0)to[out=90,in=-30](.6,.74)
 (2.4,0)to[out=90,in=-30](1.2,1.55);
 \draw[we](.6,.74)to[out=90,in=210](1.2,1.55)--(1.2,2.42)node[midway,right,wlab]{$3$}
 (1.2,2.42)to[out=150,in=270](.6,3.21)node[above,wlab]{$2$};
 \draw[wo](1.2,2.42)to[out=30,in=270](2.4,3.21)node[above,wlab]{$1$};
 \wJ{(.6,.74),(1.2,1.55),(1.2,2.42)}}
 \quad=\quad s_{2,1}m_{2,1}(m_{1,1}\otimes1).
\]
~~~

We will see why the choice at each crossing is independent. First we fix the total degree. We return to tags in Section 11H.

### 11A. Three ways of writing a path

A partition $\lambda$ of $d$ has at most $N$ rows unless explicitly stated otherwise. Append zeros to make $N$ parts. Write

$$
\operatorname{col}(\lambda)=(h_1,\dots,h_l),\qquad
 h_j=\#\{i\mid\lambda_i\ge j\},\qquad
 X_\lambda=W_{\operatorname{col}(\lambda)}.
$$

Put $u_\lambda=u_{\operatorname{col}(\lambda)}$, the highest tensor of $X_\lambda$. Thus $\lambda$ lists row lengths and $\operatorname{col}(\lambda)$ lists column heights, including $N$.

#### Definition 11A.1

A *path* $P$ of type $\mathbf{a}=(a_1,\dots,a_r)$ is a sequence of subsets
`$S_1,\dots,S_r\subseteq\TAp N$`, $|S_i|=a_i$, such that every partial sum

$$
\lambda^j(P)=\sum_{i\le j}\sum_{l\in S_i}\varepsilon_l
$$

is dominant. Equivalently, starting at $\varnothing$, at step $j$ we add a vertical strip of size $a_j$ in the rows $S_j$. A vertical strip has at most one box in any row. Put

$$
\mathcal{P}(\mathbf{a},\lambda)=\{P\mid \lambda^r(P)=\lambda\},
   \qquad x(P)=x_{S_1}\otimes\cdots\otimes x_{S_r}.
$$

The empty path counts once on the empty boundary.

#### Example 11A.2

For $N\ge4$ and $\mathbf{a}=(2,1,2,1)$ the following describe the same path.

~~~latex
\begin{gather*}
    12\ \big|\ 1\ \big|\ 23\ \big|\ 4,\\
    \varnothing\quad\longrightarrow\quad
      \TAsteps{0}{0/2}\quad\longrightarrow\quad
      \TAsteps{2,0}{2/0,0/1}\quad\longrightarrow\quad
      \TAsteps{2,1}{2/1,1/1}\quad\longrightarrow\quad
      \TAsteps{3,2}{3/1,2/0}
      \qquad\longleftrightarrow\qquad
      \TAfill{{1,1,3,4},{2,3}} .
\end{gather*}
~~~

Each box contains the step at which it was added. Entries increase strictly along rows and weakly down columns. Deleting entries greater than $j$ recovers $\lambda^j(P)$. The transpose is a semistandard tableau of shape $\lambda^{\mathsf{t}}$ and content $\mathbf{a}$.

#### Warning 11A.3

The tensor $12|1|23|4$ has four factors. The filling has two columns. Its two $1$'s record the arrival time of the two boxes of the first factor.

#### Lemma 11A.4 (Pieri count)

In $W_{\mathbf{a}}$ the multiplicities of $\Delta(\lambda)$ and $\nabla(\lambda)$ in their respective filtrations both equal $\#\mathcal{P}(\mathbf{a},\lambda)$. If $|\mathbf{a}|=|\mathbf{b}|$, then over any field

**(11A.5)**

$$
\dim\mathrm{Hom}(W_{\mathbf{a}},W_{\mathbf{b}})=
   \sum_\lambda \#\mathcal{P}(\mathbf{a},\lambda)\,\#\mathcal{P}(\mathbf{b},\lambda).
$$

The formula holds for both $\mathrm{SL}_N$ and $\mathrm{GL}_N$.

**Proof.**

For a single step use the alternating sum $A(\gamma)=\sum_{\sigma\in\mathfrak S_N}(-1)^{\ell(\sigma)}x^{\sigma\gamma}$ and put $\rho'=(N-1,\dots,0)$. The central shift $\rho'-\rho$ cancels in the Weyl quotient. Multiplying by an elementary symmetric function gives

$$
A(\lambda+\rho')e_a=\sum_{|S|=a} A(\lambda+\rho'+\varepsilon_S),
   \qquad \varepsilon_S=\sum_{i\in S}\varepsilon_i.
$$

The entries of $\lambda+\rho'+\varepsilon_S$ are weakly decreasing. A repeated entry makes the alternant zero. Otherwise $\lambda+\varepsilon_S$ is a partition. Divide by $A(\rho')$ and iterate Weyl's character formula. Tensor closure gives both filtrations, so Theorem 4B.3 gives (11A.5). In fixed degree restriction to $\mathrm{SL}_N$ is injective on weights, since the only multiple of $(1,\dots,1)$ of degree zero is zero.

∎

#### Example 11A.6 (Three thin strands)

For $\mathbf{a}=(1,1,1)$ and $N\ge3$ each edge is labelled by the row of the new box.

~~~latex
\[
\begin{tikzpicture}[anchorbase,x=1cm,y=1cm]
 \node (o) at (0,0) {$\varnothing$};
 \node (a) at (2.47,0){$\TAshape{1}$};
 \node (aa) at (4.94,1.05){$\TAshape{1,1}$};
 \node (b) at (4.94,-1.05){$\TAshape{2}$};
 \node (aaa) at (7.41,1.84){$\TAshape{1,1,1}$};
 \node (ba) at (7.41,0){$\TAshape{2,1}$};
 \node (c) at (7.41,-1.84){$\TAshape{3}$};
 \foreach \s/\t/\r in {o/a/1,a/aa/1,a/b/2,aa/aaa/1,b/c/3}
   \draw[->,thick] (\s)--(\t)node[midway,above,sloped]{$\scriptstyle\r$};
 \draw[->,darktomato,thick](aa)--(ba)node[midway,above,sloped]{$2$};
 \draw[->,darkspinach,thick](b)--(ba)node[midway,below,sloped]{$1$};
 \node[right=5mm] at(ba.east){$\color{darktomato}1|1|2\quad\color{darkspinach}1|2|1$};
\end{tikzpicture}
\]
~~~

The endomorphism space has dimension $1+4+1=6$, or $5$ if $N=2$ and the bottom endpoint is omitted. The two paths to $(2,1)$ count Weyl sections. The summand multiplicity requires a pairing, as in Lecture 13.

### 11B. How to draw the next step

Let $h_1\ge\dots\ge h_l$ be the current column heights. Append a zero if necessary. For the next strip, in rows $S$, put

$$
k_j=\#\{\text{new boxes in column }j\},\qquad \sum_j k_j=|S|.
$$

Since the strip uses each row at most once,

**(11B.1)**

$$
h_i\ge h_j+k_j\qquad(i<j,\ k_i k_j\ne0).
$$

Indeed the intervals of rows $h_i+1,\dots,h_i+k_i$ and $h_j+1,\dots,h_j+k_j$ are disjoint. For the same reason at most one new column is needed.

#### Algorithm 11B.2 (Light ladders with crossings)

For $P\in\mathcal{P}(\mathbf{a},\lambda)$ construct the *light ladder* $L_P\colon W_{\mathbf{a}}\to X_\lambda$ upwards from the empty diagram. For each strip proceed as follows.

**(a)** Place the next letter $a=|S|$ on the right. Split it into the nonzero $k_j$ in *increasing* order of $j$.

**(b)** In that order, move $k_j$ left across all old columns to the right of column $j$. Merge it on the right of column $j$, or leave it in place if the column is new.

**(c)** Continue with the new heights $h_j+k_j$.

Each interchange of $h,k$ uses $C^\pm_{h,k}=(-1)^{hk}R^\pm_{h,k}$, with $C^-$ the default. The sign is written in front of the diagram.

#### Example 11B.3

For $N\ge6$ and $S=\{1,3,5,6\}$ the column heights change from $(4,3,2,2,1)$ to $(6,3,3,2,1,1)$.

~~~latex
\[
  \TAsteps{4,3,2,2,1,0}{4/2,3/0,2/1,2/0,1/0,0/1}
 \qquad\quad
 \begin{array}{c|rrrrrr}
 j&1&2&3&4&5&6\\\hline
 h_j&4&3&2&2&1&0\\
 k_j&2&0&1&0&0&1
 \end{array}
\]
~~~

The moving strands carry the indicated subsets and pass over the old columns.

~~~latex
\[
 -\,\begin{tikzpicture}[anchorbase,x=1.32cm,y=.97cm]
 \foreach \x/\h/\k in {0/4/6,1/3/3,2/2/3,3/2/2}{
    \draw[we](\x,0)node[below]{$\h$}--(\x,4.85)node[above]{$\k$};}
 \draw[wo](4,0)node[below]{$1$}--(4,4.85)node[above]{$1$};
 \draw[we](5,0)node[below]{$4$}--(5,.53)to[out=35,in=-90](5.56,1.26);
 \draw[we,wpass](5,.53)to[out=140,in=-22](0,3.04);
 \draw[wo](5.56,1.26)to[out=36,in=-90](6,2.03)to[out=90,in=-90](5,4.85)node[above]{$1$};
 \draw[wo,wpass](5.56,1.26)to[out=130,in=-27](2,4.1);
 \node[above left,wlab]at(4.94,.88){$2$};
 \node[right,wlab]at(5.67,.77){$2$};
 \node[right]at(6.46,1){$\{5,6\}$};
 \node[right]at(6.46,2.48){$\{3\}$};
 \node[right]at(6.46,4.11){$\{1\}$};
 \wJ{(5,.53),(5.56,1.26),(0,3.04),(2,4.1)}
\end{tikzpicture}
\]
~~~

The $2$ crosses $3,2,2,1$ and the $1$ crosses $2,1$. The sign $(-1)^{2(3+2+2+1)+2+1}=-1$ cancels the sign $(-1)^{2+2+1}=-1$ of the split.

#### Example 11B.4

For $12|1|23|4$ the last two steps have one crossing each. Tensor the first step shown with the identity of the fourth factor and stack.

~~~latex
\[
 -\picqt[.77]{
   \draw[we](0,0)node[below]{$2$}--(0,3.7)node[above]{$3$}(2.5,0)node[below]{$2$}--(2.5,.54);
   \draw[wo](1.25,0)node[below]{$1$}--(1.25,2.9)(2.5,.54)to[out=32,in=-30,looseness=1.42](1.25,2.9);
   \draw[wo,wpass](2.5,.54)to[out=133,in=-27](0,1.96);
   \draw[we](1.25,2.9)--(1.25,3.7)node[above]{$2$};\wJ{(2.5,.54),(1.25,2.9),(0,1.96)}}
 \qquad,\qquad
 \picqt[.77]{
   \draw[we](0,0)node[below]{$3$}--(0,2.4)(1.25,0)node[below]{$2$}--(1.25,3.7)node[above]{$2$};
   \draw[wo,wpass](2.5,0)node[below]{$1$}to[out=90,in=-27](0,2.4);
   \draw[we](0,2.4)--(0,3.7)node[above]{$4$};\wJ{(0,2.4)}}
 \qquad\leadsto\qquad
 -\picqt[.77]{
   \draw[we](0,0)node[below]{$2$}--(0,4.56)node[above]{$4$}(2.5,0)node[below]{$2$}--(2.5,.52);
   \draw[wo](1.25,0)node[below]{$1$}--(1.25,2.4)(2.5,.52)to[out=32,in=-30,looseness=1.35](1.25,2.4);
   \draw[wo,wpass](2.5,.52)to[out=138,in=-29](0,1.61);
   \draw[we](1.25,2.4)--(1.25,4.56)node[above]{$2$};
   \draw[wo,wpass](3.75,0)node[below]{$1$}--(3.75,1.5)to[out=90,in=-20](0,3.84);
   \node[left,wlab] at(0,2.74){$3$};\wJ{(0,1.61),(2.5,.52),(1.25,2.4),(0,3.84)}}
\]
~~~

For $N=4$ the output still contains the determinant.

### 11C. Local choices at a crossing

Let $R$ be a commutative $\mathbb{A}$-algebra. At each crossing in Algorithm 11B.2, independently replace the switch of an old column $h$ and a moving strand $k$ by a map

**(11C.1)**

~~~latex
\begin{equation}\label{ta:box}
 B_{h,k}=\sum_{t=0}^{\min(h,k)} \gamma_t
      \TAE^{(k-t)}\TAF^{(h-t)}1_{h,k},
 \qquad \gamma_0\in R^\times,\quad \gamma_t\in R\ (t>0)
\end{equation}
~~~

from $(h,k)$ to $(k,h)$. Three choices with $\gamma_0=1$ are

~~~latex
\[
  \underbrace{(-1)^{hk}\,\TAXm{h}{k}}_{\gamma_t=(-v)^{-t}}
       \qquad
  \underbrace{(-1)^{hk}\,\TAXp{h}{k}}_{\gamma_t=(-v)^t}
       \qquad
  \underbrace{\picqt[.8]{\wDB hk{we}{h+k}\begin{scope}[yscale=1.06977]\wCrossLabels hk\end{scope}}}_{\gamma_t=0\ (t>0)} .
\]
~~~

In the last web $h+k$ is at most the new height of the destination column. This web need not be invertible.

#### Lemma 11C.2 (A single strip)

Let $L\colon X_\lambda\otimes W_{|S|}\to X_\mu$ be the map for a single vertical strip $S$ from $\lambda$ to $\mu$, with local maps as in (11C.1). Then

**(11C.3)**

~~~latex
\begin{equation}\label{ta:leading}
 L(u_\lambda\otimes x_S)=
  (-1)^{\sum_{i<j}k_i k_j+\sum_{j<l} k_j h_l}
   \left(\prod_{\text{boxes }B}\gamma_0(B)\right) u_\mu .
\end{equation}
~~~

The product ranges over all occurrences of (11C.1) in $L$.

**Proof.**

Suppose the first strand moves to a column of height $H$. Each column it crosses has height $h\le H$ and carries `$\TAp h$`. In the $t$th summand of (11C.1) the left output continues towards the destination.

~~~latex
\[
 \picqt[.92]{\draw[we](0,0)node[below]{$h$}--(0,2.63)node[above]{$k$}
 (2.16,0)node[below]{$k$}--(2.16,2.63)node[above]{$h$};
 \draw[we](0,.53)--(2.16,1.1)node[midway,below,wlab]{$h-t$}
 (2.16,1.52)--(0,2.09)node[midway,above,wlab]{$k-t$};
 \draw[darktomato,dashed,thick](-.25,1.31)ellipse(.55 and .65);
 \node[left,wlab]at(0,1.31){$t$};\wJ{(0,.53),(2.16,1.1),(2.16,1.52),(0,2.09)}}
 \qquad\begin{array}{l}
  t>0\colon\ \text{the circled edge carries at least}\\
  \text{one of }1,\dots,h\text{ into the moving piece.}
 \end{array}
\]
~~~

For $t=0$ the merge followed by the split either returns the moving set on the left or puts some entry $\le h$ in it. In the first case, if all moving entries exceed $H$, the coefficient is $\gamma_0(-1)^{hk}$ by (10B.4) and (10B.5).

Once the moving set contains an entry $\le H$, every subsequent switch either preserves the set or introduces another such entry. The final merge with `$\TAp H$` then vanishes.

By (11B.1) the only available entries above $H$ are $H+1,\ldots,H+k_j$. All crossed columns remain unchanged in the surviving term. Repeat for the next strand, which stops before the previous destination. Thus the split takes the largest entries first, giving the sign $(-1)^{\sum_{i<j}k_i k_j}$. The switches give the remaining factors and the final merges have coefficient one.

∎

#### Example 11C.4

In Example 11B.4 split $23$ and apply $C^-$. The labels show the subsets after crossing. The scalar in front includes the split and the crossing sign.

~~~latex
\[
 -v^{-1}\,\wStripState23{\draw[darktomato,thick](-.21,1.8)--(.21,2.22)(-.21,2.22)--(.21,1.8);}
 \ \longmapsto\ 0,
 \qquad
 \wStripState32{\node[above,wlab]at(0,3.37){$123$};\node[above,wlab]at(1.68,3.37){$12$};}
 \ \longmapsto\ 123|12 .
\]
~~~

The left merge vanishes for $12|2$, whereas $12|3$ gives $123$. The final $4$ crosses $12$ with sign $+1$, giving $12|1|23|4\mapsto1234|12$ for either choice of crossings.

### 11D. Cutting a ladder

For paths with a common starting word write $Q\preceq P$ if

$$
\lambda^j(Q)\le\lambda^j(P)\quad\text{for every }j,
$$

using dominance order. Recall that $\nu\le\lambda$ for partitions of the same size means
$\nu_1+\cdots+\nu_i\le\lambda_1+\cdots+\lambda_i$ for all $i$.

#### Lemma 11D.1 (Cut lemma)

If $L_P x(Q)\ne0$, then $Q\preceq P$. Moreover

$$
L_P x(P)=d_P u_\lambda,\qquad d_P\in R^\times,
$$

with $d_P$ the product of the step coefficients (11C.3).

**Proof.**

Cut after $j$ steps, before the remaining inputs enter the ladder.

~~~latex
\[
\begin{tikzpicture}[anchorbase,x=1cm,y=.9cm]
  \foreach \x/\i in {0/1,1/2,2.7/j,4.35/{j+1},6/r}
     \draw[usual](\x,0)node[below,font=\small]{$x_{S_{\i}(Q)}$}--(\x,2.89);
  \node at(1.85,.28){$\cdots$};\node at(5.24,.28){$\cdots$};
  \filldraw[ip](-.41,.78)--(3.08,.78)--(2.78,1.54)--(-.12,1.54)--cycle;
  \node at(1.32,1.14){$L_{P_{\le j}}$};
  \draw[darktomato,thick,dashed](-.72,1.98)--(3.43,1.98);
  \node[left,darktomato]at(-.78,1.98){$X_{\lambda^j(P)}$};
  \filldraw[ip](-.41,2.62)--(6.44,2.62)--(5.68,3.58)--(.35,3.58)--cycle;
  \node at(3.05,3.1){remaining steps};
  \foreach\x in {1.6,2.89,4.3}\draw[ext](\x,3.58)--(\x,4.04);
\end{tikzpicture}
\]
~~~

The dashed cut has weight $\lambda^j(Q)$ in $X_{\lambda^j(P)}$. An $h$-subset contains at most $\min(h,i)$ entries in the first $i$ rows, so this weight is bounded by $\lambda^j(P)$ in dominance order. On the diagonal apply Lemma 11C.2 at each cut.

∎

#### Remark 11D.2

The proof uses only that each strip map sends $u_\lambda\otimes x_S$ to a unit multiple of $u_\mu$. We may reorder intermediate columns if we use the corresponding highest tensors. At the endpoint fix one order, or identify different orders by maps acting by units on the highest lines. Examples include braids and the following rungs.

#### Example 11D.3 (Neutral rungs)

For $a\ge b$ the *neutral rung* on $(a,b)$ transfers $a-b$ units to the right. On $(b,a)$ reflect it in a horizontal line, transferring $a-b$ units to the left. Below each web is the coefficient of $12\cdots b\,|\,12\cdots a$ on input $12\cdots a\,|\,12\cdots b$.

~~~latex
\[
 \underset{(-1)^{b(a-b)}}{\picqt[.82]{\draw[we](0,0)node[below]{$a$}--(0,1.78)node[above]{$b$}(1.85,0)node[below]{$b$}--(1.85,1.78)node[above]{$a$};
 \wRung{0}{1.85}{.55}{a-b}}}
 =\TAF^{(a-b)}1_{a,b}\,,\qquad
 \underset{v^{-b}}{\TAXm a b}=R^-_{a,b}.
\]
~~~

In the rung the first $b$ entries must stay left. The split contributes $v^{-b(a-b)}$, the merge $(-v)^{b(a-b)}$. For the crossing use Observation 10C.4. For $(a,b)=(2,1)$ subtract the two maps normalised on the highest line. By (10A.4),

~~~latex
\[
 \picqt[.7]{\begin{scope}[shift={(1.23,0)},xscale=-1]\wSlide\end{scope}}
 +v\,\picqt[.7]{\wCross21-}=v\,\picqt[.7]{\wDB21{we}3}\,.
\]
~~~

On $12|1$ the right side vanishes. On $12|3$ it is $v\,s_{1,2}(x_{123})$.

#### Observation 11D.4 (Light ladders as matrix diagrams)

If every crossing is $C^-$, then in $\mathcal{S}$

**(11D.5)**

$$
L_P=D_{A(P)},\qquad A(P)_{ji}=
 \#\{\text{boxes added to column }j\text{ at time }i\}.
$$

Slide each merge through the subsequent crossings of its output. By naturality its inputs cross separately, so each pair of pieces in reverse order crosses once and no other pair crosses. This gives Definition 10D.1. The braid relations identify all reduced expressions.

For example, count the entries $i$ in column $j$ of the filling in Example 11A.2.

~~~latex
\[
 \TAfill{{1,1,3,4},{2,3}}\quad\longmapsto\quad
 A(P)=\begin{pmatrix}2&0&1&1\\0&1&1&0\end{pmatrix}.
\]
~~~

Reversing all crossings gives the analogous formula with $C^+$. Mixed choices require Lemma 11C.2.

### 11E. Elementary ladders

Here is a second construction of a strip map. We use its normalisation for the intersection forms in Lecture 13.

Write the indicator of $S$ as a string of zeroes and ones, starting with a possibly empty string of ones. Let $y_1$ be the length of this initial string. Each subsequent run of ones occupies $x_i+1,\dots,y_{i+1}$, $1\le i\le l$. Thus

$$
0\le y_1<x_1<y_2<x_2<\dots<x_l<y_{l+1}\le N .
$$

When $l=0$ the step is just appending the new column, followed by reordering. Otherwise a column of height $x_i$ exists for each $i$. Indeed row $x_i+1$ receives a box, while row $x_i$ does not, so the old row lengths have a strict drop there.

Move one column of each required height to the far right of the old word in increasing order $x_1,\dots,x_l$. Append $a=|S|$. Set

~~~latex
\[
      \alpha_i=|S\cap\TAp{x_i}|,\qquad \beta_i=x_i-\alpha_i.
\]
~~~

For $i=l,\ldots,1$, transfer $\beta_i$ units from the column initially of height $x_i$ to its right neighbour by one rung. This *elementary ladder* has output heights $y_1,\dots,y_{l+1}$. Reorder using neutral rungs or crossings.

#### Example 11E.1

For $S=\{1,3,5,6\}$ as in Example 11B.3, we have

$$
\textcolor{darkspinach}{1}0\textcolor{darkspinach}{1}0\textcolor{darkspinach}{11},
     \qquad (x_1,x_2)=(2,4),\qquad
     (y_1,y_2,y_3)=(1,3,6).
$$

Here are the three active strings and their surviving states.

~~~latex
\[
 \picqt[1.01]{
    \draw[we](0,0)node[below]{$2$}--(0,2.08)(1.55,0)node[below]{$4$}--(1.55,3.42)node[above]{$3$}(3.1,0)node[below]{$4$}--(3.1,3.42)node[above]{$6$};
    \draw[wo](0,2.08)--(0,3.42)node[above]{$1$}(0,2.08)--(1.55,2.86)node[above,midway,wlab]{$1$};
    \draw[we](1.55,.56)--(3.1,1.34)node[above,midway,wlab]{$2$};
    \node[right]at(1.55,1.65){$\scriptstyle 2$};
    \wJ{(0,2.08),(1.55,2.86),(1.55,.56),(3.1,1.34)}}
  \qquad\qquad
  \begin{array}{ccccc}
    1&|&123&|&123456\\
    &&\uparrow\ {\scriptstyle\{2\}}&&\\
    12&|&13&|&123456\\
    &&\uparrow\ {\scriptstyle\{2,4\}}&&\\
    12&|&1234&|&1356
  \end{array}
\]
~~~

Only this construction requires moving the old $2$ and $4$ next to each other.

#### Lemma 11E.2

Before reordering, the coefficient of the highest output tensor on input $u_\lambda\otimes x_S$ is $(-1)^{\sum_i\alpha_i\beta_i}$, with the factors of $u_\lambda$ ordered as above.

**Proof.**

At the rightmost transfer, the receiving set already contains the chosen rows up to $y_{l+1}$. The only $\beta_l$ available letters are the missing rows of `$\TAp{x_l}$`. The receiving column becomes full up to $y_{l+1}$, while `$S\cap\TAp{x_l}$` is left for the next step. Repeat towards the left. At step $i$ split the initial interval `$\TAp{x_i}$` into the chosen rows and the gaps. The inversions for the split and the subsequent merge count complementary pairs between the two parts. Their total is $\alpha_i\beta_i$, which cancels the power of $v$ in the prefactor of the split. This gives the sign claimed.

∎

In the example the coefficient is $(-1)^{1\cdot1+2\cdot2}=-1$ before reordering.

### 11F. Two ladders make a basis

For reflection (10B.8), expand crossings first. The rungs in (10A.4) exchange places, preserving the crossing sign.

~~~latex
\[
 \left(\TAXm ab\right)^*=\TAXm ba\,,\qquad
 \left(\TAm ab{a+b}\right)^*=\TAs ab{a+b}\,,\qquad
 (C^\pm_{a,b})^*=C^\pm_{b,a}.
\]
~~~

#### Definition 11F.1

For $P\in\mathcal{P}(\mathbf{a},\lambda)$ and $Q\in\mathcal{P}(\mathbf{b},\lambda)$ put

**(11F.2)**

~~~latex
\begin{equation}\label{ta:doublemap}
 C^\lambda_{Q,P}=L_Q^*L_P
  \quad=\quad
 \picqt[.76]{\foreach \x in {0,1.25,2.5,3.75}\draw[we](\x,0)--(\x,.56);
 \foreach \x in {.27,1.875,3.48}\draw[we](\x,3.68)--(\x,4.24);
 \foreach \x in {.81,1.875,2.94}\draw[we](\x,1.56)--(\x,2.68);
 \filldraw[ip](-.3,.56)--(4.05,.56)--(3.29,1.56)--(.46,1.56)--cycle;
 \filldraw[ip](.46,2.68)--(3.29,2.68)--(4.05,3.68)--(-.3,3.68)--cycle;
 \node at(1.87,1.08){$L_P$};\node at(1.87,3.17){$L_Q^*$};
 \node[left]at(-.5,2.12){$X_\lambda$};
 \node[right]at(4.24,0){$W_{\TAa}$};\node[right]at(4.24,4.24){$W_{\TAb}$};}
 \quad\in\Hom(W_{\TAa},W_{\TAb}).
\end{equation}
~~~

This composite is the *double ladder* with input path $P$ and output path $Q$.

**Three strands.** The two paths to $(2,1)$ in Example 11A.6 give four webs. Take $A=m\otimes1$ and $B=A(1\otimes sm)$ as at the start of the lecture. Stack the row above the column.

~~~latex
\[
 \begin{array}{c@{\quad}|@{\quad}c@{\qquad}c}
 & A & B \\ \hline\noalign{\vskip8pt}
 A^*&
 \picqt[.45]{\draw[wo](0,0)to[out=90,in=210](.615,.77)(1.23,0)to[out=90,in=-30](.615,.77)
 (0,3.34)to[out=-90,in=150](.615,2.57)(1.23,3.34)to[out=-90,in=30](.615,2.57)(2.46,0)--(2.46,3.34);
 \draw[we](.615,.77)--(.615,2.57);\wJ{(.615,.77),(.615,2.57)}}&
 \picqt[.45]{\wLower\begin{scope}[xshift=1.23cm,yscale=.82065]\wDB11{we}{}\end{scope}
 \draw[wo](0,3.77)to[out=-90,in=150](.615,2.96)(1.23,3.77)to[out=-90,in=30](.615,2.96)(2.46,2.96)--(2.46,3.77);\wJ{(.615,2.96)}}\\ \noalign{\vskip10pt}
 B^*&
 \picqt[.45]{\begin{scope}[yscale=-1]\wLower\begin{scope}[xshift=1.23cm,yscale=.82065]\wDB11{we}{}\end{scope}
 \draw[wo](0,3.77)to[out=-90,in=150](.615,2.96)(1.23,3.77)to[out=-90,in=30](.615,2.96)(2.46,2.96)--(2.46,3.77);\wJ{(.615,2.96)}\end{scope}}&
 \picqt[.45]{\foreach\k in {1,-1}{\begin{scope}[yscale=\k]
 \draw[wo](0,2.48)--(0,1.2)to[out=-90,in=150](.615,.45)(1.23,1.2)to[out=-90,in=30](.615,.45)(2.46,1.2)--(2.46,0);
 \begin{scope}[shift={(1.23,1.2)},yscale=.69565]\wDB11{we}{}\end{scope}
 \draw[we](.615,.45)--(.615,0);\wJ{(.615,.45)}\end{scope}}}
 \end{array}
\]
~~~

#### Theorem 11F.3 (Double ladders with independent choices)

Let $|\mathbf{a}|=|\mathbf{b}|$ and let $R$ be a commutative $\mathbb{A}$-algebra. For each triple $(\lambda,Q,P)$ choose the local maps (11C.1) independently in both halves of (11F.2). The resulting double ladders form bases of

$$
(R\otimes_\mathbb{A}\mathcal{U}_N)(\mathbf{a},\mathbf{b})
         \qquad\text{and of}\qquad
         \mathrm{Hom}_{\dot{U}_R(\mathfrak{gl}_N)}(W_{\mathbf{a},R},W_{\mathbf{b},R}).
$$

In particular the choice for $P$ may depend on $Q$.

**Proof.**

Take the square minor whose rows and columns are indexed by the triples above. Row $(\lambda,Q',P')$ evaluates a morphism $f$ at

**(11F.4)**

$$
[x(Q')]\,f x(P').
$$

On a diagram of middle shape $\mu$ this vanishes unless $\lambda\le\mu$, by the weight at the middle cut. When $\lambda=\mu$, the weight space at the cut is a line. The test on $C^\lambda_{Q,P}$ is

**(11F.5)**

$$
v^{b(\mathbf{b})-b(\operatorname{col}(\lambda))}
    \bigl([u_\lambda] L_Q x(Q')\bigr)
    \bigl([u_\lambda] L_P x(P')\bigr).
$$

By Lemma 11D.1 this vanishes unless $Q'\preceq Q$ and $P'\preceq P$. Order shapes by a linear extension of dominance and path pairs by a linear extension of the product order. The matrix is triangular with units on the diagonal, independently of the choices in each column.

Over a field the number of diagrams is the dimension of the target by Lemma 11A.4. Over $\mathbb{A}$ first take $C^-$ throughout and expand over the fraction field. Triangular substitution recovers integral coefficients for every integral intertwiner. The tests therefore identify the Hom space with a free coordinate module, also after base change by Theorem 6B.2. For arbitrary choices over $R$ the same tests again give an invertible triangular matrix.

For spanning in the presented category take $M\ge\max(2,|\mathbf{a}|)$. By Theorem 10E.2 evaluation in this rank is an isomorphism, so double ladders for all partitions of the degree span $\mathcal{S}(\mathbf{a},\mathbf{b})$. Extend the prescribed choices arbitrarily to shapes with more than $N$ rows. Their middle words contain a label $>N$, so they vanish in $\mathcal{U}_N$. The remaining diagrams span and their evaluations are independent by the same minor.

∎

#### Corollary 11F.6 (A description of the kernel)

In $\mathcal{S}$ the ideal generated by the identities $1_a$ with $a>N$ has basis the double ladders whose middle shape has more than $N$ rows. The quotient has free Hom spaces. Both assertions hold after arbitrary specialisation.

**Proof.**

Each indicated diagram belongs to the ideal, while the remaining diagrams give a basis of the quotient by Theorem 11F.3.

∎

#### Corollary 11F.7 (Sharpness of the unit test)

Fix the construction of Algorithm 11B.2 with reflection (10B.8), but allow arbitrary $\gamma_0$ in (11C.1). For a fixed boundary the double ladders form a basis if and only if each occurrence of $\gamma_0$ is a unit.

**Proof.**

Test (11F.4) is an isomorphism on Hom by the basis just proved. For the new list the same triangular matrix has diagonal entries given by (11F.5) and (11C.3), without the unit assumption. Its determinant is a unit times the product of the $\gamma_0$'s over all occurrences in the list. In a commutative ring a finite product is a unit precisely when all its factors are.

∎

#### Corollary 11F.8 (All local intertwiners)

At each switch of heights $h,k$ in Algorithm 11B.2 let $B\colon W_h\otimes W_k\to W_k\otimes W_h$ be an arbitrary intertwiner. The criterion in Corollary 11F.7 is equivalent to requiring at each switch that

~~~latex
\[
       [x_J\otimes x_I] B(x_I\otimes x_J)\in R^\times,
       \qquad I=\TAp h,\quad J=\{h+1,\dots,h+k\}.
\]
~~~

**Proof.**

Recall that $h+k\le N$ at every such switch. The terms in (11C.1) without their $\gamma_t$'s form a basis of *all* local maps. Indeed on the input just specified test the output with left set
`$\TAp r\cup\{h+1,\dots,h+k-r\}$`, right set its complement in $I\cup J$, for $0\le r\le\min(h,k)$, taking `$\TAp0=\varnothing$`. The $t$th term vanishes on this test if $t>r$, since at least $t$ old letters stay on the left. At $t=r$ there is a unique split at each rung, with unit coefficient. The number of tests is the Hom rank by Lemma 11A.4, or by Lemma 10D.4 in this stable degree. This proves the basis assertion. The $r=0$ entry of $B$ is $(-1)^{hk}\gamma_0$. Apply Corollary 11F.7.

∎

#### Remark 11F.9

Composites of neutral rungs are called *neutral ladders*. They reorder columns around the elementary ladder in Section 11E. With either construction of a light ladder, cellularity in Lecture 13 uses a fixed choice for each path.

### 11G. The first nontrivial transition matrix

Put $P=1|2|1$, $Q=1|1|2$. At the only switch take $\gamma_0=1$, $\gamma_1=t$. Then

~~~latex
\[
 A=\wPlain\,,\qquad B_t=\wBreak+t\,\wPlain\,,\qquad
 B_{-v}=-\wHalf{+}\,.
\]
~~~

Taking the coefficient of $12|1$ gives

**(11G.1)**

$$
\begin{array}{c|rr}
       &x(P)&x(Q)\\\hline
   A   &1&0\\
   B_t &v+t&-1
 \end{array}.
$$

Indeed $sm(2|1)=-(1|2)+v(2|1)$. Hence $B_{-v}$ kills $x(P)$, while $B_{-v^{-1}}$ sends it to $(v-v^{-1})(12|1)$. More generally $B_t-B_s=(t-s)A$. The paths have the same endpoint but differ at the second cut.

#### Exercise 11G.2

In the order $AA,AB,BA,BB$ (upper half first), recover the test block from (11F.5). For a common $t$, put $u=v+t$. The answer is

$$
v^{-1}\begin{pmatrix}
  1&u&u&u^2\\0&-1&0&-u\\0&0&-1&-u\\0&0&0&1
 \end{pmatrix}.
$$

Give the four occurrences of $B$ different parameters. The determinant is still $v^{-4}$.

### 11H. Restoring the tags

Let $\mathbf{Fund}_R(\mathrm{SL}_N)$ be the full subcategory on tensor words in the restrictions of the $W_a$ to quantum $\mathrm{SL}_N$, including $D=W_N\simeq\mathbf{1}$. Denote evaluation from Definition 10A.5 by $\Gamma$. Already in the web category the tags identify $D$ with $\mathbf{1}$.

#### Lemma 11H.1 (Removing a common column)

For words of the same degree the map

$$
\mathcal{U}_N(\mathbf{a},\mathbf{b})\longrightarrow\mathcal{U}_N(\mathbf{a} N,\mathbf{b} N),
        \qquad f\longmapsto f\otimes1_N
$$

is an isomorphism, also after base change. Concatenation with $N$ means appending one string of thickness $N$.

**Proof.**

Tensoring with $D$ shifts every weight by $(1,\dots,1)$ and preserves the matrices of the simple root divided powers, since each root $K_i$ acts by $1$ on $D$. The intertwining equations are unchanged. Apply Theorem 11F.3 to both spaces.

∎

#### Theorem 11H.2 (The special linear web theorem)

The functor $\Gamma$ is a monoidal equivalence on words over $\mathbb{A}$ and after arbitrary base change. In particular for every field $k$ and every $q\in k^\times$,

$$
\operatorname{Kar}^{\oplus}(k\otimes_\mathbb{A}\mathbf{Web}_N^{\mathrm{SL}})\ \simeq\ \mathbf{Tilt}_{k,q}(\mathrm{SL}_N).
$$

**Proof.**

Let $d=|\mathbf{a}|$, $e=|\mathbf{b}|$. If $d\not\equiv e\pmod N$ both Hom spaces vanish by degree. Otherwise choose the unique nonnegative integers $r,s$ satisfying

$$
d+rN=e+sN,\qquad \min(r,s)=0 .
$$

The required normal form is

**(11H.3)**

~~~latex
\begin{equation}\label{ta:tagnormal}
 \begin{tikzpicture}[anchorbase,x=.9cm,y=.8cm]
  \foreach\x in {0,.69,1.54,2.23}\draw[we](\x,0)--(\x,1.47)(\x,2.44)--(\x,3.91);
  \draw[det](3.55,.52)--(3.22,.52)--(3.22,1.47)(3.22,2.44)--(3.22,3.39)--(3.55,3.39);
  \node[right]at(3.66,.77){$r$ copies};\node[right]at(3.66,3.14){$s$ copies};
  \filldraw[ip](-.26,1.47)rectangle(3.64,2.44);\node at(1.7,1.955){$g$};
  \node[left]at(-.6,.13){$\TAa$};\node[left]at(-.6,3.77){$\TAb$};
 \end{tikzpicture}
 \qquad
 \begin{gathered}
   (1_{\TAb}\otimes\epsilon^{\otimes s})\,
    g\,(1_{\TAa}\otimes(\epsilon^{-1})^{\otimes r}),\\
   g\in\TAU_N(\TAa N^r,\TAb N^s).
 \end{gathered}
\end{equation}
~~~

Initially allow $r,s$ satisfying just the degree equation. Slide each tag to the right by (10A.6) or its inverse. Extend unused determinant strands past the remaining vertices by interchange. The extra crossings go into $g$. Here are the cancellations at the right margin.

~~~latex
\[
 \picqt[.67]{\draw[wd](0,0)--(0,.8)--(.38,.8)(.38,1.34)--(0,1.34)--(0,2.14);}
 =\picqt[.67]{\draw[wd](0,0)--(0,2.14);}
 \qquad\qquad
 \picqt[.67]{\draw[wd](.38,0)--(0,0)--(0,1.4)--(.38,1.4);}
 =1_{\one}
 \qquad\qquad
 v^N\,\picqt[.67]{\draw[wd](0,0)to[out=90,in=-90](1.32,2.14);
 \draw[wd,wpass](1.32,0)to[out=90,in=-90](0,2.14);}
 =\picqt[.67]{\draw[wd](0,0)--(0,2.14)(1.32,0)--(1.32,2.14);}\,.
\]
~~~

The last is $\tau_N=1$ by Theorem 11F.3. Thus we may pad a composite to a common intermediate degree and cancel adjacent inverse tags. If $r,s>0$, write $g=g'\otimes1_N$ by Lemma 11H.1 and remove the last tagged strand. Repeat until $\min(r,s)=0$.

In the common degree an $\mathrm{SL}_N$ weight determines its $\mathrm{GL}_N$ lift and the divided power equations agree. Hence Theorem 11F.3 gives exactly one $g$ for each map between the padded words. Conjugate by the tags to get existence and uniqueness on the original boundary.

The exterior powers of degrees $1,\dots,N-1$ have minuscule highest weights. They are the fundamental Weyl modules and are tilting by Lemma 10B.2. Apply Theorem 5A.2 and Theorem 1D.5.

∎

#### Example 11H.4

Take $N=3$ and $\mathbf{1}\to1^6$. Pad the input by $(3,3)$. Its only path ends at $(2,2,2)$. Here are *all five* webs, using the signed choice $C^-$.

~~~latex
\[
 \begin{array}{ccccc}
 -\wSix231 & \wSix218 & \wSix238 & -\wSix288 & \wSix888\\[3pt]
 112233&112323&121233&121323&123123\\
 135|246&134|256&125|346&124|356&123|456
 \end{array}
\]
~~~

The two rows record the path and the ends of the two triples. For $112233$ the first occurrences of $1,2,3$ go to the first column. Starting from $123|456$, swap positions $3,4$, then $4,5$, then $2,3$. The three crossings give the minus sign. All five webs remain a basis over $\mathbb{F}_2$. This leaves open how many copies of $\mathbf{1}$ split off.

#### Exercise 11H.5

Go back to Algorithm 11B.2, before sliding the merges. Use the merge-split choice in (11C.1) at each switch. Which local unit proves that the resulting webs still form a basis?

### 11I. Oriented webs for $\mathrm{SL}_3$

For $N=3$ draw a $1$-strand upwards, a $2$-strand downwards and remove a $3$-strand by a tag. The two trivalent vertices become a source and a sink.

~~~latex
\[
  \picqt{\foreach\a in {90,210,330}\draw[usual,dr=.55](0,0)--(\a:1.08);}
  \qquad\qquad
  \picqt{\foreach\a in {90,210,330}\draw[usual,rd=.55](0,0)--(\a:1.08);}
\]
~~~

Pair the $2$-strand of $m_{1,1}$ with a $1$-strand. The resulting functional is

$$
v^{-2}\epsilon\,m_{2,1}(m_{1,1}\otimes1)
           =v^{-2}\epsilon\,m_{1,2}(1\otimes m_{1,1}).
$$

Thus either bend gives the same vertex. Dually the invariant triple is $v^2$ times the complete split of $\epsilon^{-1}$. The vertices of types $1+2$ and $2+1$ are bends with the scalars of (10G.2). Together with (10A.4) this translates all generators.

#### Proposition 11I.1

Oriented trivalent webs satisfy the following circle, digon and square relations, including their rotations and arrow reversals.

~~~latex
\[
\begin{gathered}
 \picqt{\draw[usual,dr=.63](0,0)circle(.64);}
    =[3],\qquad
 \picqt{\draw[usual,dr=.54](0,0)--(0,.63);
   \draw[usual,rd=.5](0,.63)arc(-90:90:.54 and .67);
   \draw[usual,rd=.5](0,.63)arc(270:90:.54 and .67);
   \draw[usual,dr=.54](0,1.97)--(0,2.6);}
   =[2]\ \picqt{\draw[usual,dr=.51](0,0)--(0,2.6);},\\[6pt]
 \picqt{\draw[usual,rd=.5](0,0)--(0,.63);
    \draw[usual,dr=.5](1.54,0)--(1.54,.63);
    \draw[usual,dr=.52](0,.63)--(1.54,.63);
    \draw[usual,dr=.52](0,.63)--(0,2.17);
    \draw[usual,rd=.52](1.54,.63)--(1.54,2.17);
    \draw[usual,rd=.52](0,2.17)--(1.54,2.17);
    \draw[usual,rd=.5](0,2.17)--(0,2.8);
    \draw[usual,dr=.5](1.54,2.17)--(1.54,2.8);}
 \quad=\quad
 \picqt{\draw[usual,rd=.52](0,0)--(0,2.8);\draw[usual,dr=.52](1.54,0)--(1.54,2.8);}
 \quad+\quad
 \picqt{\draw[usual,rd=.53](0,0)--(0,.21)arc(180:0:.77)--(1.54,0);
  \draw[usual,dr=.53](0,2.8)--(0,2.59)arc(180:360:.77)--(1.54,2.8);}
 \ .
\end{gathered}
\]
~~~

**Proof.**

Use Lemma 10G.3 for the circle. Orient a digon so that its two internal edges carry $1,1$ and use Proposition 10B.9. For the square apply the square switch (S) with $(a,b,c,d)=(2,1,1,1)$. At the middle height on the left we have $(1,2)$. The two terms on the right are the identity and the composite through a $3$. The latter is $s_{2,1}m_{2,1}=c_1b_2$. Thus the second smoothing has coefficient $+1$.

∎

Every reduction removes vertices or a circle. For a connected closed trivalent plane web, $3V=2E$ and Euler's formula give $\sum_f(6-\mathrm{length}(f))=12$. Sources and sinks alternate. A bridge would give flux one across a cut, impossible modulo three. Hence there is a bounded digon or square. Start with an innermost component.

#### Theorem 11I.2 (Oriented webs for $\mathrm{SL}_3$)

Let the objects be words in $\uparrow,\downarrow$ and the morphisms be $\mathbb{A}$-linear combinations of oriented plane webs generated by bends, a trivalent source and a trivalent sink, modulo isotopy fixing the boundary and the relations of Proposition 11I.1. Sending $\uparrow,\downarrow$ to $1,2$ induces a monoidal equivalence with $\mathbf{Web}_3^{\mathrm{SL}}$ over $\mathbb{A}$ and after arbitrary base change. Webs without circles, digons or squares form a basis.

**Proof.**

Check the rotation of a vertex. On $ijk$ a permutation of $123$, the source has coefficient $v^{-1}(-v)^{\operatorname{inv}(ijk)}$ and the sink has value $v^{-2}(-v)^{\operatorname{inv}(ijk)}$, using the ordinary inversion number. Repetitions give zero. Moving the last leg of $jki$ to the front contributes

$$
[x_i\otimes x_{\{i\}^c}]\,c_2(1)\ \cdot\ b_1(x_i\otimes x_{\{i\}^c})
   =(-v)^{i-1}(-v)^{i-3}=v^{2i-4}.
$$

This is exactly the change from $jki$ to $ijk$. Together with the snakes this gives isotopy. Every tagged diagram between these words translates into an oriented web by the formulas above. Thus the functor is full, and $3$ is isomorphic to $\mathbf{1}$.

By the counting theorem for oriented webs, the number of reduced webs equals the generic dimension of the intertwiner space. For a general boundary bend the inputs upwards to apply the count for invariants. By Theorem 11H.2 the target is free of this rank. The reduced webs span both source and target, hence their images form a basis and the functor is faithful. The basis survives every specialisation.

∎

**One fork, two notations.**
With $U_i=s_{1,1}m_{1,1}$ in positions $i,i+1$, the translation reads

~~~latex
\[
 \picqt[.86]{\wDB11{we}2}
 =\picqt[.86]{\foreach\x/\a/\b in {0/210/150,1.23/-30/30}{
 \draw[wo,dr=.42](\x,0)to[out=90,in=\a](.615,.61);
 \draw[wo,dr=.57](.615,1.69)to[out=\b,in=-90](\x,2.3);}
 \draw[wo,dr=.5](.615,1.69)--(.615,.61);\wJ{(.615,.61),(.615,1.69)}}
 \qquad\quad
 \picqt[.70]{\draw[wd](1.55,0)--(1.05,0)--(1.05,.6);
 \draw[we](1.05,.6)to[out=150,in=-90](.53,1.32);
 \draw[wo](1.05,.6)to[out=30,in=-90](2.1,2.36)
 (.53,1.32)to[out=150,in=-90](0,2.36)(.53,1.32)to[out=30,in=-90](1.05,2.36);
 \wJ{(1.05,.6),(.53,1.32)}}
 =v^{-2}\ \picqt[.74]{\foreach\x/\a in {-1.3/160,0/90,1.3/20}
 \draw[wo,dr=.58](0,0)to[out=\a,in=-90](\x,1.8);\wJ{(0,0)}}\,.
\]
~~~

In particular $U_1$ on the triple on the right produces a digon and hence $[2]$ times that triple. The scalar $v^{-2}$ belongs to the tag.

**The cube.** Resolve the inside square. Each summand has two digons. Removing one leaves a theta web.

~~~latex
\[
 \picqt[.78]{\wSquare{1.51}
  \foreach\x in {-1,1}{
   \draw[wo,dr=.5](\x*1.51,\x*1.51)--(\x*.64,\x*.64);
   \draw[wo,dr=.5](-\x*.64,\x*.64)--(-\x*1.51,\x*1.51);
   \draw[wo,dr=.5](-\x*.64,\x*.64)--(\x*.64,\x*.64);
   \draw[wo,dr=.5](-\x*.64,\x*.64)--(-\x*.64,-\x*.64);}}
 =\wSide0+\wSide1
 =2[2]\ \picqt[.76]{\draw[wo,dr=.5](0,0)--(0,2.2);
  \foreach\x in {-1,1}\draw[wo,dr=.5](0,0)..controls(\x*1.23,.45)and(\x*1.23,1.75)..(0,2.2);}
 =2[2]^2[3].
\]
~~~

At $v=1$ this is $24$. Fix the colours at one corner of the cube and you get four extensions to a proper three-edge-colouring.
**Six ends, again.**
Consider the five ladders on p. 121 as oriented webs. Number the six outputs clockwise starting at the left, keeping the cut between $6$ and $1$. Each source with three outputs is $v^2$ times the tagged split. The following five diagrams are reduced.

~~~latex
\[
 \begin{array}{ccccc}
 \wPlanar0&\wPlanar1&\wPlanar2&\wCentral0&\wCentral1\\
 F_0&F_1&F_2&A&B
 \end{array}
\]
~~~

The two tripods of $F_0$ end at $123$ and $456$. Rotating one place gives $F_1$, then $F_2$. Put $U_i=sm$ on ends $i,i+1$. Thus $U_3F_0=A$. One square reduction gives $U_2A$.

~~~latex
\[
 U_2 A=
 \picqt[.78]{\wRim
 \foreach\x in {-1,1}{
 \draw[wo,dr=.54](.88*\x,0)--(2.05*\x,0);
 \draw[wo,dr=.54](.88*\x,0)--(0,.59);
 \draw[wo,dr=.54](.88*\x,0)--(0,-.59);
 \draw[wo,dr=.54](0,1.19)--(\x*1.025,1.775);
 \draw[wo,dr=.54](0,-1.19)--(\x*1.025,-1.775);}
 \draw[wo,dr=.54](0,1.19)--(0,.59);
 \draw[wo,dr=.54](0,-1.19)--(0,-.59);
 \wJ{(-.88,0),(.88,0),(0,.59),(0,-.59),(0,1.19),(0,-1.19)}}
 \ =\ \wPlanar0\ +\ \wPlanar1\ = F_0+F_1 .
\]
~~~

Rotate this square two places clockwise to get $U_4A=F_0+F_2$. Also $U_2F_2=U_4F_1=B$ by inspection and $U_2 F_0=U_4 F_0=[2]F_0$ by the digon.

Write $w=v^{-1}$, so $C_i^-=U_i-w$. Multiply each signed ladder $L_P^*$ with its two tags by $v^4$ to account for the two sources. Denote the result by $D(P)$.

$$
\begin{array}{c|l|l}
  P & D(P)&\text{after reduction}\\\hline
  123123 &F_0&F_0\\
  121323 &C_3^-F_0&A-w F_0\\
  121233 &C_4^- C_3^-F_0&F_2-w A\\
  112323 &C_2^- C_3^-F_0&F_1-w A\\
  112233 &C_2^- C_4^- C_3^-F_0&B-w(F_0+F_1+F_2)+w^2 A
 \end{array}
$$

For example, in the third row the coefficient of $F_0$ is $1-w[2]+w^2=0$. Order the planar webs $F_0,A,F_2,F_1,B$. The unitriangular change of basis works over every ground ring, even at $[2]=0$.
**Determinants of the path tests.**
For $N=4$ put a separate $\gamma_{i,t}$ at every box, even on repeated paths. Put $P_m=\prod_{i=1}^m \gamma_{i,0}$. Order both axes of (11F.4) alike.

$$
\begin{array}{c|r|r|l}
 \text{word}&\text{double ladders}&\text{boxes}&\text{determinant}\\ \hline
 111&6&4&v^{-7}P_4\\
 222&16&18&v^{-46}P_{18}\\
 2121&48&102&v^{-166}P_{102}
\end{array}
$$

The $f_\lambda$ paths to $\lambda$ contribute $f_\lambda^2(b(\mathbf{a})-b(\operatorname{col}(\lambda)))$ to the exponent of $v$. The signs in (11C.3) pair off. Of the $48^2$ entries in the last matrix, only the diagonal is needed.

## Lecture 12. The determinant and $\mathrm{GL}_N$

*A full column, a negative column and two commuting quantum groups*

The distinction between $\mathrm{SL}_N$ and $\mathrm{GL}_N$ is visible on a single determinant strand $D=W_N$.

~~~latex
\[
 \begin{array}{c|cc}
      &\Hom(\one,D)&\Hom(D,D)\\\hline
  \SL_N&\A\,\cw{\draw[cwD](0,0)--(0,1.18);\cwTags{0/0}}&
           \A\,\cw{\draw[cwD](0,0)--(0,1.18);}\\
  \GL_N&0&\A\,\cw{\draw[cwD](0,0)--(0,1.18);}
 \end{array}
\]
~~~

You can compute $\mathrm{End}(V^{\otimes d})$ for years without noticing the difference.

**For $\mathrm{GL}_N$ keep the determinant. For rational representations also allow its inverse.**

### 12A. Polynomial weights

Use $\mathbb{Z}^N$ with simple roots $\varepsilon_i-\varepsilon_{i+1}$ and weight projections indexed by *all* integer $N$-tuples. The divided powers preserve $\deg\gamma=\sum_i\gamma_i$. Thus every module splits by degree, even at a root of unity where a single central eigenvalue need not detect it.

#### Definition 12A.1

A weight module is *polynomial* if its weights have nonnegative entries. Denote the polynomial tilting category by $\mathbf{Tilt}^+(\mathrm{GL}_N)$. Write $\mathbf{Fund}^+(\mathrm{GL}_N)$ for the full category of words in $W_1,\dots,W_N$.

#### Lemma 12A.2

Let $\lambda=(\lambda_1,\dots,\lambda_N)$ be dominant. Each of $\Delta(\lambda)$, $\nabla(\lambda)$, $L(\lambda)$ and $T(\lambda)$ is polynomial if and only if $\lambda_N\ge0$.

**Proof.**

Necessity follows from the highest weight. The characters are symmetric by the Weyl character formula, a Weyl filtration for tiltings and triangular subtraction for simples. Thus the decreasing rearrangement $\nu^+$ of any weight $\nu$ is a weight. As $\nu^+\le\lambda$ and the degrees agree, the dominance inequality at $N-1$ gives $\nu^+_N\ge\lambda_N$.

∎

#### Theorem 12A.3 (Polynomial webs)

Evaluation induces an equivalence $\mathcal{U}_N\simeq\mathbf{Fund}^+(\mathrm{GL}_N)$ over $\mathbb{A}$ and after arbitrary base change. For every field specialisation it induces

$$
\operatorname{Kar}^{\oplus}(k\otimes_\mathbb{A}\mathcal{U}_N)
             \ \simeq\ \mathbf{Tilt}^+_{k,q}(\mathrm{GL}_N).
$$

Under the hypotheses of Theorem 6C.1 the equivalence on sums and summands holds for integral polynomial tiltings.

**Proof.**

Use Theorem 11F.3 in equal degrees. Otherwise both Hom spaces vanish. The highest line of $X_\lambda$ gives one copy of $T(\lambda)$ for every partition $\lambda$. Conversely, summands of words are polynomial and tilting. By Lemma 12A.2 all dominant weights below $\lambda$ are polynomial. Thus the proof of Theorem 6C.1 applies degree by degree using only the finitely many polynomial words $X_\lambda$ in that degree.

∎

#### Example 12A.4

For $N=4$ and $\lambda=(5,3,3,2)$ take

~~~latex
\[
   \TAshape{4,4,3,1,1}
   \quad\longleftrightarrow\quad
   D^{\otimes2}\otimes W_3\otimes V^{\otimes2}.
\]
~~~

This word has degree $13$ and dimension $64$. Removing the two determinants preserves the highest $\mathrm{SL}_4$-weight. For $\mathrm{GL}_4$ there is no nonzero map between the two words.

### 12B. Matrices and the $q$-Schur algebra

For fixed degree $d$ distinguish three uses of matrices.

~~~latex
\begin{center}
\begin{tabular}{@{}ll@{}}
\toprule
Matrix&What it records\\\midrule
$A\in\Mat_{s\times r}(\Zge)$&A possible diagram $D_A$ in stable rank.\\
$B\in\Mat_{N\times r}(\{0,1\})$&A single tensor in the standard basis of $W_{\TAa}$.\\
$([x_J]\Gamma(f)x_I)_{J,I}$&The actual linear map on a pair of words.\\
\bottomrule
\end{tabular}
\end{center}
~~~

#### Example 12B.1

For $(2,2)$ the first row lists the stable matrix basis indices, the second the possible endpoint shapes. There is no prescribed matching of the two rows.

~~~latex
\[
 \begin{array}{ccc}
 \begin{pmatrix}2&0\\0&2\end{pmatrix}&
 \begin{pmatrix}1&1\\1&1\end{pmatrix}&
 \begin{pmatrix}0&2\\2&0\end{pmatrix}\\[4pt]
 \TAshape{2,2}&\TAshape{3,1}&\TAshape{4}
 \end{array}
\]
~~~

For $N=3$ the last shape disappears. The Schur relation (Sch) in the order of the three matrices reads

~~~latex
\[
 0=
 \cw{\foreach\x/\a/\b in {0/90/215,2/90/-35}{
 \draw[cwB](\x,0)node[below]{$2$}to[out=\a,in=\b](1,1);
 \draw[cwB](1,2)to[out=-\b,in=270](\x,3);}
 \draw[cwB](1,1)--(1,2)node[midway,right=1pt]{$4$};\cwNodes{1/1,1/2}}
 =
 v^{-4}\cw{\foreach\x in {0,1.6}{\draw[cwB](\x,0)node[below]{$2$}--(\x,3);}}
 -v^{-1}\cw{
 \foreach\x in {0,2}{
   \draw[cwB](\x,0)node[below]{$2$}--(\x,.65);
   \draw[cwB](\x,2.35)--(\x,3);}
 \draw[cwA](0,.65)..controls(-1,1.15)and(-1,1.85)..(0,2.35);
 \draw[cwA](2,.65)..controls(3,1.15)and(3,1.85)..(2,2.35);
 \draw[usual](0,.65)to[out=35,in=215](2,2.35);
 \draw[usual,tacross](2,.65)to[out=145,in=-35](0,2.35);\cwNodes{0/.65,2/.65,0/2.35,2/2.35}}
 +\cw{\draw[ext](0,0)node[below]{$2$}to[out=90,in=270](1.6,3);
  \draw[ext,tacross](1.6,0)node[below]{$2$}to[out=90,in=270](0,3);}.
\]
~~~

To check the coefficients, work first in rank four. On $12|34$ the three tests of Section 10D give $v^{-4},-v^{-3},1$ on $s_{2,2}m_{2,2}$. Divide by $1,-v^{-2},1$ respectively and use $C^-_{1,1}=-R^-_{1,1}$ in the middle web. Each coefficient is a unit, so any one diagram can be eliminated.

We now use the integral $q$-Schur category $\mathcal{S}$ of Theorem 10E.2.

#### Definition 12B.2

Fix $r\ge1$ and include zero entries in words of length $r$. The *degree $d$ Schur algebra in $r$ variables* is

$$
\bigoplus_{|\mathbf{a}|=|\mathbf{b}|=d}
                \mathcal{S}(\mathbf{a},\mathbf{b})
$$

where the sum runs over $r$-tuples and multiplication is composition on matching blocks and zero otherwise. Replacing $\mathcal{S}$ by $\mathcal{U}_N$ and omitting tuples with an entry greater than $N$ defines $S^{\le N}(r,d)$. In each algebra the unit is the sum of the word identities.

#### Warning 12B.3

The isomorphic words $(2,0,1)$ and $(0,2,1)$ have distinct identity blocks. The dashed positions are empty. Composing the two shifts gives the first identity.

~~~latex
\[
 \cw{\draw[cwB](0,0)node[below]{$2$}to[out=90,in=270](1,1.2);
 \draw[cwB](1,1.2)to[out=90,in=270](0,2.4);
 \draw[dashed,gray](1,0)node[below]{$0$}to[out=90,in=270](0,1.2)to[out=90,in=270](1,2.4);
 \draw[cwA](2,0)node[below]{$1$}--(2,2.4);}
 =\cw{\draw[cwB](0,0)node[below]{$2$}--(0,2.4);\draw[dashed,gray](1,0)node[below]{$0$}--(1,2.4);\draw[cwA](2,0)node[below]{$1$}--(2,2.4);}
 \ \ne\ \cw{\draw[dashed,gray](0,0)node[below]{$0$}--(0,2.4);\draw[cwB](1,0)node[below]{$2$}--(1,2.4);\draw[cwA](2,0)node[below]{$1$}--(2,2.4);}.
\]
~~~

#### Proposition 12B.4

The degree $d$ Schur algebra in $r$ variables is free of rank $\binom{d+r^2-1}{r^2-1}$. The quotient $S^{\le N}(r,d)$ is free of rank

~~~latex
\[
     \sum_{\substack{\lambda\vdash d\\ \lambda_1\le r,\ \ell(\lambda)\le N}}
        \bigl(\#\{\text{semistandard tableaux of shape }
                 \lambda^{\TAtr}\text{ on }\TAp r\}\bigr)^2.
\]
~~~

Here $\ell(\lambda)$ denotes the number of nonzero parts.

**Proof.**

Count $r\times r$ matrices of nonnegative entries summing to $d$ for the first assertion. For the second, count pairs of paths with the same endpoint, allowing all contents. The transpose comes from the vertical strips in Example 11A.2.

∎

#### Example 12B.5

For $r=2,d=4$ the transposes $(4),(3,1),(2,2)$ have $5,3,1$ fillings. At $N=4,3,2$ the ranks are $25+9+1$, $9+1$, $1$. The last surviving word is a pair of determinants.

### 12C. Skew Howe duality without a genericity assumption

Let $N,r\ge2$. On $\mathcal H=\mathcal H_{N,r,d}$ of (10F.1) the modified quantum groups $\dot{U}^{(N)},\dot{U}^{(r)}$ of $\mathfrak{gl}_N,\mathfrak{gl}_r$ act from the left, on letters and by rungs respectively. The actions commute by Proposition 10F.2. Projection onto a word is a weight projection for $\dot{U}^{(r)}$.

#### Theorem 12C.1 (Skew Howe duality)

Over $\mathbb{A}$ and after arbitrary base change the images of $\dot{U}^{(N)}$ and $\dot{U}^{(r)}$ are mutual centralisers,

$$
\operatorname{im} \dot{U}^{(r)}=\mathrm{End}_{\dot{U}^{(N)}}(\mathcal H)\cong S^{\le N}(r,d),
     \qquad
     \operatorname{im} \dot{U}^{(N)}=\mathrm{End}_{\dot{U}^{(r)}}(\mathcal H)\cong S^{\le r}(N,d).
$$

Both actions include the weight projections and all divided powers.

**Proof of the first equality.**

By the block decomposition and Theorem 11F.3, $\mathrm{End}_{\dot{U}^{(N)}}(\mathcal H)\cong S^{\le N}(r,d)$. It remains to realise each block by rungs on $r$ uprights.

Allow extra empty uprights for now. Merging and shifting a zero position use rungs of full thickness. Reflection gives the reverse moves.

~~~latex
\[
 \TAm a b{a+b}
 \quad=\quad
 \cw[.8]{\draw[ext](0,0)node[below]{$a$}--(0,1.86)node[above]{$a+b$};
 \draw[ext](1.37,0)node[below]{$b$}to[out=90,in=-25](0,1.09);
 \draw[dashed,gray](1.37,.53)--(1.37,1.86)node[above]{$0$};\cwNodes{0/1.09}}
 \qquad
 \cw[.8]{\draw[ext](0,0)node[below]{$a$}to[out=90,in=270](1.37,1.86)node[above]{$a$};
 \draw[dashed,gray](0,.46)--(0,1.86)node[above]{$0$}(1.37,0)node[below]{$0$}--(1.37,1.09);}
 \quad=\quad\TAstem a .
\]
~~~

After expanding crossings by (10A.4), at most $d$ nonzero strands meet any horizontal line. Thus $m=\max(r,d)$ uprights suffice. Shift empty positions as needed and append zeros on the right of both boundaries.

In $\dot{U}^{(m)}$ commute the $\mathsf{E}$'s to the right, using the square switch (S) at equal indices. With $0$ denoting the added zeros, the terms have the form

$$
1_{(\mathbf{b},0)}\,\mathsf{F}_{i_1}^{(a'_1)}\dots \mathsf{F}_{i_l}^{(a'_l)}
                     \mathsf{E}_{j_1}^{(b'_1)}\dots \mathsf{E}_{j_s}^{(b'_s)}
                      1_{(\mathbf{a},0)}\,.
$$

All exponents are positive. No $\mathsf{E}$ can move a letter left out of the empty positions. Once a $\mathsf{F}$ moves a letter into them, no subsequent $\mathsf{F}$ can move it back. Thus only indices $<r$ contribute. For example,

~~~latex
\[
 \cw{\draw[ext](0,0)node[below]{$a$}--(0,2.28)node[above]{$a$};
  \draw[usual](0,.48)..controls(1.62,.95)and(1.62,1.33)..(0,1.8);
  \node[right]at(1.2,1.14){$1$};\node[left]at(0,1.14){$a{-}1$};
  \draw[dashed,gray](1.2,0)node[below]{$0$}--(1.2,.55)(1.2,1.73)--(1.2,2.28)node[above]{$0$};
  \cwNodes{0/.48,0/1.8}}
 \ =\ \TAE_r\TAF_r1_{(\ldots,a,0)}
 \ =\ [a]\,
 \cw{\draw[ext](0,0)node[below]{$a$}--(0,2.28)node[above]{$a$};\draw[dashed,gray](1.2,0)node[below]{$0$}--(1.2,2.28)node[above]{$0$};}.
\]
~~~

∎

To interchange the actions we must account for the signs and the order of the tensor factors.

#### Lemma 12C.2 (A signed transpose)

For a zero-one matrix $A$ with $N$ rows and $r$ columns write $x_A$ for its tensor, and $p_i$ for its row sums. Put

~~~latex
\begin{align*}
    I(A)&=\sum_{\substack{i>i'\\j<j'}} A_{ij}A_{i'j'},&
    b(p)&=\sum_i\binom{p_i}2,&
    A^\sharp_{j,N+1-i}&=A_{ij}.
\end{align*}
~~~

The map

**(12C.3)**

$$
x_A\longmapsto (-1)^{I(A)+b(p)} x_{A^\sharp}
         \colon \mathcal H_{N,r,d}\longrightarrow\mathcal H_{r,N,d}
$$

interchanges the rung and tensor actions. The rungs $\mathsf{E}_j,\mathsf{F}_j$ become $E_j,F_j$, and the tensor operators $E_i,F_i$ become $\mathsf{F}_{N-i},\mathsf{E}_{N-i}$, respectively. The same formulas hold for divided powers. Row weight projections become word projections with the order reversed.

**Proof.**

Let $X,Y$ be the row sets in columns $j,j+1$. Move a letter $i$ from $Y$ to $X$, requiring $i\notin X$. Write $X_{>i}$ for the number of elements of $X$ greater than $i$, and similarly for the other inequalities. By (10A.2) the rung coefficient is

$$
(-1)^{Y_{<i}+X_{>i}} v^{X_{>i}-Y_{>i}}.
$$

This sign is the change in $(-1)^{I(A)}$, since $X_{>i}$ inversions disappear, $Y_{<i}$ appear and the other columns contribute the same total. The row sums are unchanged. In reversed row order the exponent of $v$ is the contribution of the $K_j$'s before the changed factor. Moving $i$ from $X$ to $Y$ gives the same sign rule and exponent $Y_{<i}-X_{<i}$, from the $K_j^{-1}$'s after that factor. This proves the first assertion.

Now an ordinary $E_i$ changes $i+1$ to $i$ in column $j$. Write $X$ for the column set of row $i+1$ and $Y$ for that of row $i$. The coefficient is $v^{Y_{<j}-X_{<j}}$. In $A^\sharp$ we require a right-moving rung, and this is precisely its exponent. For the sign, the change of $I(A)$ modulo two is $X_{<j}+Y_{>j}$. The change of $b(p)$ modulo two is $|X|+|Y|-1$. Thus

$$
X_{<j}+Y_{>j}+|X|+|Y|-1\equiv X_{>j}+Y_{<j}\pmod2,
$$

as required for that rung. The reverse move has the same change of sign, with exponent $X_{>j}-Y_{>j}$ when the sets are taken before the reverse move, again the coproduct rule. Finally prove the divided power equalities first over $\mathbb{Q}(v)$ and descend the equality of integral matrices.

∎

#### Example 12C.4

For $N=3,r=2$, read the rows from bottom to top to form the new columns. The green entries mark the letter $2$ before it moves.

~~~latex
\[
 \newcommand{\wBit}[1]{\picqt[.52]{
  \foreach \row [count=\i from 1] in {#1}{
   \foreach \entry [count=\j from 1] in \row{
    \ifnum\entry=2\relax
     \filldraw[draw=darkspinach,fill=spinach!22](\j,-\i)rectangle++(1,1);
     \node[darkspinach,font=\small\bfseries]at(\j+.5,-\i+.5){1};
    \else
     \draw[gray,thin](\j,-\i)rectangle++(1,1);
     \node[font=\small]at(\j+.5,-\i+.5){$\entry$};
    \fi}}}}
  13|23\quad\longleftrightarrow\quad
  \wBit{{1,0},{0,2},{1,1}}\quad
  \xrightarrow{\ \ A\mapsto A^\sharp\ \ }
  \quad\wBit{{1,0,1},{1,2,0}}
  \quad\longleftrightarrow\quad12|2|1 .
\]
~~~

The rung moves $2$ to the left. Moving $3$ would repeat it. The horizontal maps below are the signed transpose.

~~~latex
\[
 \cw[.8]{\draw[cwB](0,0)node[below]{$13$}--(0,1.64);
  \draw[det](0,1.64)--(0,2.25)node[above]{$123$};
  \draw[ext](1.82,0)node[below]{$23$}--(1.82,.61);
  \draw[cwA](1.82,.61)--(1.82,2.25)node[above]{$3$};
  \draw[cwA](1.82,.61)--(0,1.64)node[pos=.32,above=1pt]{$2$};\cwNodes{0/1.64,1.82/.61}}
 \quad
 \begin{array}{ccc}
  -123|3&\longmapsto&12|1|1\\
  {\scriptstyle\TAE_1}\uparrow&&\uparrow{\scriptstyle E_1}\\
  13|23&\longmapsto&12|2|1
 \end{array}
 \qquad v^{-1}(-v)=-1 .
\]
~~~

The change from $(I,b)=(1,1)$ to $(0,1)$ cancels the minus sign.

**End of the proof of Theorem 12C.1.**

Conjugate by the signed transpose. The first assertion applied with the ranks exchanged gives the second. Reversing all indices and interchanging positive and negative rungs leaves their generated algebra unchanged.

∎

#### Remark 12C.5

For $d>Nr$ both centralisers vanish. At $d=Nr$ both consist of scalars.

### 12D. Inverting the determinant

In Definition 10A.7 the letter $J$ represents $D^{-1}$. Moving every $J$ to the right gives the following normal form.

#### Definition 12D.1 (Rational words)

The objects of $\mathcal{U}_N[D^{-1}]$ are pairs $(\mathbf{a},r)$ with $r\ge0$, representing the *rational words* $W_{\mathbf{a}}\otimes D^{-r}$. Their morphisms are

**(12D.2)**

$$
\mathrm{Hom}((\mathbf{a},r),(\mathbf{b},s))=
    \underset{t\ge\max(r,s)}{\operatorname{colim}}\;
       \mathcal{U}_N(\mathbf{a} N^{t-r},\mathbf{b} N^{t-s}),
$$

with transition maps $f\mapsto f\otimes1_N$. Composition is stacking representatives at a common $t$.

Every transition map is an isomorphism by Lemma 11H.1, including between zero spaces in unequal degrees. Hence $t=\max(r,s)$ suffices, though composition may use a larger $t$.

#### Example 12D.3

In rank three $((2),1)$ represents $W_2\otimes D^{-1}$. The perfect pairing $m_{1,2}$ identifies this with the right dual of $V$. For the cap take $t=1$ in (12D.2).

~~~latex
\[
 \Hom\bigl(((1,2),1),(\one,0)\bigr)
  =\TAU_3((1,2),(3))
  =\A\,
 \cw[.77]{\draw[cwA](0,0)node[below]{$1$}to[out=90,in=215](.7,.89);
  \draw[cwB](1.4,0)node[below]{$2$}to[out=90,in=-35](.7,.89);
  \draw[cwD](.7,.89)--(.7,1.8)node[above]{$3$};\cwNodes{.7/.89}}
 \qquad
 \begin{array}{c|ccc}
    &1|23&2|13&3|12\\\hline
   [123]m_{1,2}&1&-v&v^2
 \end{array}
\]
~~~

The extra $3$ preserves degree. To match the cap $b_1$ in (10G.2) multiply this row by $v^{-2}$.

#### Definition 12D.4 (Tensor product)

Put $(\mathbf{a},r)\otimes(\mathbf{b},s)=(\mathbf{a}\mathbf{b},r+s)$. For $f,g$ represented at $t,t'$ respectively, represent $f\otimes g$ at $t+t'$. Move the extra determinant strands of $f$ left across the second input word by $\tau^{-1}$, apply $f$ and $g$ side by side, and return the strands to the right by $\tau$ as in (10A.6).

~~~latex
\[
\begin{tikzpicture}[anchorbase,x=1.25cm,y=.85cm]
 \draw[ext](0,0)node[below]{$\TAa$}--(0,1.67)(0,2.49)--(0,4.16)node[above]{$\TAc$};
 \draw[det](2.4,0)node[below]{$D^i$}to[out=90,in=270](1.2,1.67);
 \draw[det](1.2,2.49)to[out=90,in=270](2.4,4.16)node[above]{$D^{i'}$};
 \draw[ext,tacross](1.2,0)node[below]{$\TAb$}to[out=90,in=270](2.4,1.67);
 \draw[ext,tacross](2.4,2.49)to[out=90,in=270](1.2,4.16)node[above]{$\mathbf d$};
 \draw[det](3.6,0)node[below]{$D^j$}--(3.6,1.67)(3.6,2.49)--(3.6,4.16)node[above]{$D^{j'}$};
 \filldraw[ip](-.32,1.67)rectangle(1.52,2.49);\node at(.6,2.08){$f$};
 \filldraw[ip](2.08,1.67)rectangle(3.92,2.49);\node at(3,2.08){$g$};
 \node[right] at(4,3.34){$\tau_{\mathbf d}$};
 \node[right] at(4,.83){$\tau_{\TAb}^{-1}$};
\end{tikzpicture}
\]
~~~

Here $i,i'$ are the extra columns in the representative of $f$, and $j,j'$ those for $g$.

#### Proposition 12D.5

Evaluation induces a monoidal equivalence from $\mathcal{U}_N[D^{-1}]$ to the full subcategory of rational words. Over any field $k$ with $q\in k^\times$,

$$
\operatorname{Kar}^{\oplus}\bigl(k\otimes_\mathbb{A}\mathcal{U}_N[D^{-1}]\bigr)
                \ \simeq\ \mathbf{Tilt}_{k,q}(\mathrm{GL}_N).
$$

**Proof.**

Tensoring both words with $D^t$ is fully faithful, with inverse shift by $D^{-t}$. Thus (12D.2) and Theorem 11F.3 identify the web and module Hom spaces. By (10A.6) each normalised switch interchanges the chosen determinant generator with the other factor. The displayed tensor product therefore evaluates to the tensor product of rational words. Faithfulness gives independence of representatives, interchange and associativity.

For dominant $\lambda\in\mathbb{Z}^N$ put $r=\max(0,-\lambda_N)$. Then $\mu=\lambda+r(1,\dots,1)$ is polynomial. Tensoring with $D^{-r}$ shifts the torus weights and preserves the simple root actions. It takes $\Delta(\mu),\nabla(\mu)$ to $\Delta(\lambda),\nabla(\lambda)$ and preserves indecomposability, so $T(\mu)$ goes to $T(\lambda)$. Apply Theorem 12A.3.

∎

#### Corollary 12D.6 (The presentation with one negative letter)

The generators and relations of Definition 10A.7 present $\mathcal{U}_N[D^{-1}]$ up to monoidal equivalence.

**Proof.**

Send $J$ to $D^{-1}$ and use the pairings of inverse lines. Append enough copies of $D$ on the right to cancel every $J$ at any horizontal cut. At each cut move the first spare $D$ left to the rightmost $J$ using $\tau^{-1}$, then cancel by $b_D$. For one intervening strand this is the isomorphism

~~~latex
\[
 (b_D\otimes1_a)(1_J\otimes\tau_a^{-1})=
 v^{-a}\,
 \picqt[.77]{
   \draw[wd,dr=.16](2.6,0)node[below,wlab]{$D$}to[out=90,in=-90](1.3,1.32)
      --(1.3,1.55)arc(0:180:.65)--(0,0)node[below,wlab]{$J$};
   \draw[we,wpass](1.3,0)node[below,wlab]{$a$}to[out=90,in=-90](2.6,1.32)
      --(2.6,2.54)node[above,wlab]{$a$};}
 \ \colon J\otimes W_a\otimes D\longrightarrow W_a .
\]
~~~

Naturality of $\tau$ preserves each positive vertex between cuts. At $c_D$ and $b_D$ the cancellations use

~~~latex
\[
 \picqt[.75]{
   \draw[wd,dr=.18](2.4,0)node[below,wlab]{$D$}--(2.4,1.62)arc(0:180:.6)
    --(1.2,.88)arc(0:-180:.6)--(0,2.5)node[above,wlab]{$D$};}
 =\picqt[.75]{\draw[wd,dr=.5](0,0)node[below,wlab]{$D$}--(0,2.5)node[above,wlab]{$D$};}
 \quad\text{and}\quad
 \tau_N=1_{D\otimes D}.
\]
~~~

The first is $(1_D\otimes b_D)(c_D\otimes1_D)=1_D$. The second lets either adjacent $D$ cancel against $J$ at $b_D$. Only opposite moves of a $D$ across the remaining positive word survive. Inverse vertices reverse the moves. This gives an ordinary positive web, on which evaluation is faithful by Theorem 11F.3. Appending $D^t$ is reversible. Conversely, undoing the cancellations and tensoring back by $J^t$ realises every representative in (12D.2). Each pair $(\mathbf{a},r)$ is represented by $\mathbf{a} J^r$.

∎

#### Example 12D.7

For $\mathrm{GL}_4$ the weight $\lambda=(3,1,0,-2)$ has degree two, but its polynomial shift has degree ten,

~~~latex
\[
   \lambda+2(1,1,1,1)=(5,3,2,0)
    \quad\longleftrightarrow\quad
    \TAshape{3,3,2,1,1}.
\]
~~~

Thus $T(\lambda)$ is the unique top summand of
$W_3\otimes W_3\otimes W_2\otimes V\otimes V\otimes D^{-2}$.

#### Corollary 12D.8

The left dual $W_a^*$ is isomorphic to $W_{N-a}\otimes D^{-1}$ for $0\le a\le N$.

**Proof.**

The pairing $m_{N-a,a}$ takes values in $D$. Its matrix has one unit in each row and column, pairing a subset with its complement. Move $D^{-1}$ past $W_a$, apply the pairing and cancel $D\otimes D^{-1}$. Interchanging $a$ and $N-a$ gives the opposite dual as well.

∎

### 12E. Restriction and the missing degree

Work over a field with rational words, their sums and summands.

#### Proposition 12E.1

For $M,L$ as above there is a natural isomorphism

**(12E.2)**

$$
\bigoplus_{t\in\mathbb{Z}}\mathrm{Hom}_{\mathrm{GL}_N}(M,L\otimes D^t)
   \ \xrightarrow{\ \sim\ }\ 
 \mathrm{Hom}_{\mathrm{SL}_N}(M|_{\mathrm{SL}_N},L|_{\mathrm{SL}_N}).
$$

The isomorphism uses the chosen generator of $D$ to identify determinant factors with $\mathbf{1}$ on restriction. For homogeneous $M,L$ at most one $t$ contributes, determined by
$\operatorname{deg} M-\operatorname{deg} L=Nt$.

**Proof.**

Decompose both modules by degree. Two components can share an $\mathrm{SL}_N$-weight only if their degrees agree modulo $N$. In this case the shift by $D^t$ identifies the $\mathrm{GL}_N$-weights above each common $\mathrm{SL}_N$-weight. The intertwining equations then agree. Sum over all pairs of components.

∎

#### Corollary 12E.3

Indecomposable tilting modules for quantum $\mathrm{GL}_N$ remain indecomposable on restriction to quantum $\mathrm{SL}_N$. Two restrict to isomorphic modules precisely when their highest weights differ by a multiple of $(1,\dots,1)$.

**Proof.**

The module $T(\lambda)$ is homogeneous since it is indecomposable. In its endomorphism ring only $t=0$ contributes to (12E.2). In particular this endomorphism ring stays local. Restricting a word containing the module shows that the restriction is tilting. Its highest weight is the image of $\lambda$. Finally use the classification of indecomposables.

∎

#### Example 12E.4 (Two determinant shifts)

Take $M=\mathbf{1}\oplus D$. In row and column order $\mathbf{1},D$ the two off-diagonal matrix units come from shifts $1,-1$.

~~~latex
\[
 \End_{\GL_N}(M)=k\oplus k,\qquad
 \End_{\SL_N}(M|_{\SL_N})=
 \begin{pmatrix}
 k\,1_{\one}&k\,\cw{\draw[cwD](0,0)--(0,1.04);\cwTags{0/1.04}}\\[3pt]
 k\,\cw{\draw[cwD](0,0)--(0,1.04);\cwTags{0/0}}&
 k\,\cw{\draw[cwD](0,0)--(0,1.04);}
 \end{pmatrix}\cong\Mat_2(k).
\]
~~~

### 12F. Braiding and a root of the parameter

Sliding a tag through an unnormalised crossing gives

~~~latex
\[
   \picqt{\draw[det](0,0)node[below]{$N$}to[out=90,in=270](1.2,1.68);\cwTags{1.2/1.68}
   \draw[usual,tacross](1.2,0)node[below]{$1$}to[out=90,in=270](0,1.68)--(0,2.26);}
    \quad=\quad v^{-1}
   \picqt{\draw[cwD](0,0)node[below]{$N$}--(0,.81);\cwTags{0/.81}
    \draw[cwA](1.2,0)node[below]{$1$}--(1.2,2.26);}
\]
~~~

Naturality with respect to $D\simeq\mathbf{1}$ would require coefficient one.

#### Proposition 12F.1

Consider a braiding whose value on $V\otimes V$ is $zR^-_{1,1}=-z C^-_{1,1}$, with $z$ a scalar unit. On the upward words the hexagons and naturality force

$$
\widetilde R^-_{a,b}=z^{ab}R^-_{a,b}=(-z)^{ab} C^-_{a,b}.
$$

This formula defines a braiding on the tagged category if and only if $z^N=v$, or $z^N=q$ after specialisation.

**Proof.**

The hexagon identities determine the braiding on tensor powers. The maps onto the exterior powers are surjective even when the digon vanishes, so naturality forces the formula. Conversely, the scalar is multiplicative in both degrees and the upward generators preserve degree. Thus the hexagon identities and naturality hold on upward webs.

With $a=N$ the scalar on the switched generator of $D$ is $z^{Nb}v^{-b}$ by Observation 10C.4. Thus $z^N=v$ is necessary. For sufficiency we also need the other order. In (10A.4) for $(b,N)$ the intermediate second thickness is $N+b-t$, so only $t=b$ survives. For $0<b<N$ the only surviving state of $R^-_{b,N}$ is

~~~latex
\[
 \cw[.82]{\draw[ext](0,0)node[below]{$I$}to[out=90,in=270](1.9,2.65)node[above]{$I$};
 \draw[det,tacross](1.9,0)node[below]{$1\cdots N$}to[out=90,in=270](0,2.65)node[above]{$1\cdots N$};}
 \quad =\quad
 (-1)^{Nb}(-v)^{-b}\,
 \cw[.82]{
 \draw[cwB](0,0)node[below]{$I$}--(0,1.94);
 \draw[cwD](0,1.94)--(0,2.65)node[above]{$1\cdots N$};
 \draw[cwD](2.34,0)node[below]{$1\cdots N$}--(2.34,.71);
 \draw[cwB](2.34,.71)--(2.34,2.65)node[above]{$I$};
 \draw[cwB](2.34,.71)--(0,1.94)node[pos=.32,above=1pt]{$I^c$};\cwNodes{0/1.94,2.34/.71}}.
\]
~~~

Every other transfer repeats a letter on the left. Including the crossing sign gives

$$
(-1)^{Nb}(-v)^{-b}\,v^{-(N-b)b}
          (-v)^{\operatorname{inv}(I^c,I)+\operatorname{inv}(I,I^c)}
            =v^{-b}.
$$

For instance at $N=3$, $b=1$, $I=\{2\}$, the coefficient of $13|2$ in $s_{2,1}(123)$ is $-v^{-1}$. The final merge contributes $-v$. In pictures,

~~~latex
\[
 \cw[.74]{\draw[usual](0,0)node[below]{$2$}to[out=90,in=270](1.94,2.62)node[above]{$2$};
 \draw[det,tacross](1.94,0)node[below]{$123$}to[out=90,in=270](0,2.62)node[above]{$123$};}
 \quad=\quad v^{-1}
 \cw[.74]{\draw[usual](0,0)node[below]{$2$}--(0,1.9)(2.38,.72)--(2.38,2.62)node[above]{$2$};
 \draw[det](0,1.9)--(0,2.62)node[above]{$123$}(2.38,0)node[below]{$123$}--(2.38,.72);
 \draw[ext](2.38,.72)--(0,1.9)node[midway,above=1pt]{$13$};\cwNodes{0/1.9,2.38/.72}}
 \quad\leadsto\quad v^{-1}(-v^{-1})(-v)=v^{-1}.
\]
~~~

For $b=N$ no transfer is needed and the same formula holds. Multiplying by $z^{Nb}$ gives one in both slides.

∎

#### Warning 12F.2

This criterion concerns scalar multiples of the given braiding. For $N=2$ and $z^2=q$, $zR^-_{1,1}$ is the inverse of the crossing in Proposition 7E.4 with $s=z$. If $N=2$ and $q$ is nonsquare, no such multiple works on the tagged category. The basis in Theorem 11F.3 is unaffected.

#### Exercise 12F.3

Check that composing a determinant shift with its inverse in (12E.2) gives the usual composition rule after adding the two shifts. Where does the choice of generator of $D$ enter? Replace this generator by $u$ times itself and compute the rescaling on the $t$th summand.

**Answer.** Write $d$ for the generator and $d^{-1}$ for the linear form with $d^{-1}(d)=1$. A map $f$ of shift $t$ takes $x$ to $f_d(x)\otimes d^t$. Hence

$$
f_{ud}=u^{-t}f_d,\qquad (g*f)_d=g_d f_d
 \quad\text{for}\quad
 g*f=(\mathrm{id}\otimes\mathrm{mult})(g\otimes\mathrm{id}_{D^t})f,
$$

where $g$ has shift $s$ and $\mathrm{mult}$ identifies $D^s\otimes D^t$ with $D^{s+t}$. For $s=-t$ the two scalars cancel. In pictures the two tags cancel as well.

~~~latex
\[
 \picqt[.77]{
 \draw[usual](0,0)--(0,2.3);
 \draw[det](.94,0)--(.94,.89);\cwTags{.94/.89,.94/1.41}
 \draw[det](.94,1.41)--(.94,2.3);
 \node[right]at(1.34,.82){$u^{-1}$};
 \node[right]at(1.34,1.48){$u$};}
 \qquad =\qquad
 \picqt[.77]{\draw[usual](0,0)--(0,2.3);
 \draw[det](.94,0)--(.94,2.3);}
\]
~~~

Here $t=1$. The two scalars record the change of generator on the two tags.

## Lecture 13. Cellular bases, clasps and multiplicities

*Which sections split off?*

Put $d=[2]$ and take $A,B_0$ from Section 11G.

~~~latex
\[
 A=
 \cw[.68]{\draw[usual](0,0)to[out=90,in=215](.65,1.46);
 \draw[usual](1.3,0)to[out=90,in=-35](.65,1.46)(2.6,0)--(2.6,2.87);
 \draw[ext](.65,1.46)--(.65,2.87)node[above]{$2$};\cwNodes{.65/1.46}}
 \quad B_0=
 \cw[.68]{\draw[usual](0,0)to[out=90,in=215](.65,2.16);
 \draw[usual](1.3,0)to[out=90,in=215](1.95,.69);
 \draw[usual](2.6,0)to[out=90,in=-35](1.95,.69);
 \draw[ext](1.95,.69)--(1.95,1.34);
 \draw[usual](1.95,1.34)to[out=145,in=-35](.65,2.16);
 \draw[usual](1.95,1.34)to[out=35,in=270](2.6,2.87);
 \draw[ext](.65,2.16)--(.65,2.87)node[above]{$2$};\cwNodes{1.95/.69,1.95/1.34,.65/2.16}}
 \quad\leadsto\quad
 \underbrace{\begin{pmatrix}1&0\\v&-1\end{pmatrix}}_{\text{test on paths}}
 \qquad
 \underbrace{\begin{pmatrix}d&1\\1&d\end{pmatrix}}_{\text{glue and reduce}} .
\]
~~~

The determinants are $-1$ and $[3]$, respectively.

**The first matrix detects a basis. The second counts summands.**

Work in a fixed polynomial degree over a commutative $\mathbb{A}$-algebra $R$. For $\mathrm{SL}_N$ first apply (11H.3) in each residue class modulo $N$, and for rational $\mathrm{GL}_N$ apply (12D.2).

### 13A. The lower terms

Fix one ladder $L_P$ per path as in Algorithm 11B.2 or Section 11C. Use its reflection for the upper half. For the unique path from $\operatorname{col}(\lambda)$ to $\lambda$ take the identity.

#### Definition 13A.1

For a downward closed set $\Omega$ of partitions of the fixed degree, let $J_\Omega(A,B)$ be the span of double ladders from $A$ to $B$ with endpoint in $\Omega$. Write $J_{<\lambda}$ and $J_{\le\lambda}$ for the corresponding spans when $\Omega$ is given by $\mu<\lambda$ or $\mu\le\lambda$, respectively.

#### Proposition 13A.2

The spaces $J_\Omega(A,B)$ form a two-sided ideal of the word category in fixed degree. Its morphisms are precisely the sums of maps factoring through $X_\mu$ with $\mu\in\Omega$.

**Proof.**

A composite through $X_\mu$ vanishes on the tests (11F.4) of weight $\nu\not\le\mu$. Eliminate such shapes in descending order. At a maximal remaining one the diagonal test block is invertible, and neither smaller nor incomparable shapes contribute. Conversely each basis diagram already factors through its middle word.

∎

Every map to $X_\lambda$ factors through $X_\lambda$ itself. As its top path is unique,

**(13A.3)**

$$
\mathrm{Hom}(W_{\mathbf{a}},X_\lambda)/J_{<\lambda}
      \ =\ \bigoplus_{P\in\mathcal{P}(\mathbf{a},\lambda)} R\,\overline{L_P}.
$$

#### Theorem 13A.4 (Cellularity)

The double ladders form a cellular basis of the word category in fixed degree over $R$, with involution $*$ and the dominance order. Explicitly,

**(13A.6)**

~~~latex
\begin{align}
    (C^\lambda_{Q,P})^*&=C^\lambda_{P,Q},\\
    C^\lambda_{Q,P}f&\equiv
       \sum_{P'} r_f(P,P') C^\lambda_{Q,P'}
                      \pmod {J_{<\lambda}},
                         \label{ta:celldef}
\end{align}
~~~

where $f\colon W_{\mathbf{c}}\to W_{\mathbf{a}}$, $P'$ runs over paths of type $\mathbf{c}$ to $\lambda$.

**Proof.**

Expand $L_P f$ in (13A.3) and multiply on the left by $L_Q^*$. The discarded terms stay in the ideal by Proposition 13A.2. Reflection is an involution by (10B.8) and faithfulness. This proves both formulas and their left-handed counterparts.

∎

For a single object this gives a cellular algebra. On three strands put $U_i=s_{1,1}m_{1,1}$ in positions $i,i+1$. Then (13A.6) gives

~~~latex
\[
 \cw{\draw[usual](0,0)to[out=90,in=215](.6,.7)(1.2,0)to[out=90,in=-35](.6,.7);
  \draw[ext](.6,.7)--(.6,1.35);
  \draw[usual](.6,1.35)..controls(-.18,1.8)and(-.18,2.36)..(.6,2.81);
  \draw[usual](.6,1.35)..controls(1.38,1.8)and(1.38,2.36)..(.6,2.81);
  \draw[ext](.6,2.81)--(.6,3.42);
  \draw[usual](2.4,0)--(2.4,3.42);
  \cwNodes{.6/.7,.6/1.35,.6/2.81}}
 =d\,A,\qquad
 A U_2=B_0,\qquad B_0 U_2=dB_0.
\]
~~~

The first diagram represents $A U_1$. Composing on top with any $L_Q^*$ preserves the coefficients.

#### Remark 13A.7 (Reflection and contravariant duality)

The reflection $*$ is linear in $v$. It comes from the contravariant duality of Definition 2H.3 after changing the weight normalisation. Indeed use the anti-involution with

$$
E_i\longmapsto v^{-1}F_i K_i,\qquad F_i\longmapsto v K_i^{-1} E_i,\qquad
 1_\mu\longmapsto1_\mu .
$$

The matrices on a word are ordinary transposes as in Lemma 10B.7. To compare with $E_i\leftrightarrow F_i$ in Definition 2H.3, multiply the old dual weight space of weight $\mu$ by $v^{\sum_i\binom{\mu_i}2}$ to map it into the new one. The difference of exponents when adding $\alpha_i$ is $\mu_i-\mu_{i+1}+1$, exactly the extra scalar in the action of $E_i$ on this dual. The check for $F_i$ is the inverse calculation. Finally use $v^{-b(\mathbf{a})}$ times the ordinary dot product on each word to identify it with its new dual. Its adjoint operation is (10B.8). Bending a string into a cap uses the ordinary rigid dual instead.

#### Observation 13A.8 (Computing cellular coefficients)

The coefficients $r_f(P,P')$ are determined by the $u_\lambda$ row of $L_P f$ on the path columns $x(P')$. Indeed, maps in $J_{<\lambda}$ kill weight $\lambda$, and Lemma 11D.1 gives a triangular system with units on the diagonal. Triangular substitution works even over rings with zero divisors.

### 13B. The lifts and the pairing

Over a field choose maps

$$
\Delta(\lambda)\ \xrightarrow{\iota}\ X_\lambda\
                   \xrightarrow{\pi}\ \nabla(\lambda)
$$

through the unique summand $T(\lambda)$, normalised to be the identity on highest lines. Their composite is the normalised map from Weyl to dual Weyl.

#### Proposition 13B.1

The maps $\pi L_P$ form a basis of $\mathrm{Hom}(W_{\mathbf{a}},\nabla(\lambda))$. The maps $L_P^*\iota$ form a basis of $\mathrm{Hom}(\Delta(\lambda),W_{\mathbf{a}})$.

**Proof.**

Independence of the first family follows from the path tests since $\pi$ preserves the top line. The Hom formula gives its cardinality. For the second family use the columns of $L_P^*$ on the top line and (10B.8). These are the transposed rows of the first calculation times a common unit. Apply the Hom formula again.

∎

Projection onto $T(\lambda)$ removes only summands of smaller highest weight, each a summand of its own $X_\nu$. Hence modulo $J_{<\lambda}$ the ladders give the tilting lifts.

#### Definition 13B.2 (Cell form)

The *cell form* on the basis (13A.3) has Gram matrix $G_{\mathbf{a}}^\lambda=(G(P,Q))$ defined by

$$
L_P L_Q^*\equiv G(P,Q)\,1_{X_\lambda}
             \pmod{J_{<\lambda}}.
$$

Equivalently

~~~latex
\[
 \picqt[.89]{\foreach \x in {.25,1.39,2.53}\draw[ext](\x,0)--(\x,.56)(\x,3.63)--(\x,4.19);
   \foreach \x in {0,.82,1.96,2.78}\draw[ext](\x,1.49)--(\x,2.7);
   \filldraw[ip](-.08,.56)--(2.86,.56)--(3.25,1.49)--(-.47,1.49)--cycle;
   \filldraw[ip](-.47,2.7)--(3.25,2.7)--(2.86,3.63)--(-.08,3.63)--cycle;
   \node at(1.39,1.03){$L_Q^*$};\node at(1.39,3.17){$L_P$};
   \node[left]at(-.64,2.09){$W_{\TAa}$};
   \node[right]at(3.25,0){$u_\lambda$};
   \node[right]at(3.25,4.19){$u_\lambda$};}
 \qquad\rightsquigarrow\qquad
 G(P,Q)=[u_\lambda]L_P L_Q^*u_\lambda .
\]
~~~

Over a field $G(P,Q)$ is the coefficient of $\pi\iota$ in $(\pi L_P)(L_Q^*\iota)$. Reflection gives symmetry.

#### Theorem 13B.3 (Rank formula in coordinates)

Write $x_I=x_{I_1}\otimes\cdots\otimes x_{I_r}$ for a tuple of subsets. Let $M$ have entries

$$
M_{P,I}=[u_\lambda]L_P x_I,\quad
      I=(I_1,\ldots,I_r),\quad
      |I_j|=a_j,\quad\sum_j\varepsilon_{I_j}=\lambda .
$$

Then

**(13B.4)**

$$
G_{\mathbf{a}}^\lambda=
       v^{b(\mathbf{a})-b(\operatorname{col}(\lambda))}\, M M^{\mathsf{t}},
 \qquad
 [W_{\mathbf{a},k}:T_k(\lambda)]_\oplus
       =\operatorname{rank}_k G_{\mathbf{a}}^\lambda(q).
$$

The first identity holds over $\mathbb{A}$ and the second for every field specialisation.

**Proof.**

Apply (10B.8) to the full rows. For the rank use Theorem 4H.3. Each copy of $T(\lambda)$ contributes a rank one block. A nonzero composite through any other indecomposable would lift, by the two flags, to an endomorphism of $T(\lambda)$ invertible on its top line and hence invertible. This would split off $T(\lambda)$ there as well.

∎

**A common mistake.**
Use *all* tensors of weight $\lambda$ in $M$. The path columns suffice to detect a basis by Observation 13A.8. Using only those columns in $M M^{\mathsf{t}}$ would give an invertible matrix at every parameter. The tilting character problem is not quite that easy.

#### Corollary 13B.5

Changing the ladders for fixed paths replaces $G$ by $U G U^{\mathsf{t}}$ with $U$ invertible over the coefficient ring. If the path coefficients $d_P$ are unchanged, $U$ is unitriangular in a linear extension of $\preceq$. In particular all determinantal ideals are unchanged.

**Proof.**

Compare the two bases of (13A.3) using the triangular path columns. The same coefficients apply to the full rows since lower maps have zero row. Apply (13B.4), and Cauchy–Binet in both directions for the last assertion.

∎

### 13C. The tensor cube

Assume $N\ge3$. Abbreviate the *partitions* $(3),(2,1),(1,1,1)$ by $3,21,111$. In particular a single $3$-strand has highest weight $111$.

For the word $(1,1,1)$ the form at $3$ is $(1)$. At $21$ choose $A,B_0$ from Section 11G. The full matrix and the form are

**(13C.1)**

$$
M=
 \begin{array}{c|rrr}
    &121&112&211\\\hline
    A&1&0&-v\\
    B_0&v&-1&0
 \end{array},
 \quad
 G^{21}=v^{-1}M M^{\mathsf{t}}=
       \begin{pmatrix}[2]&1\\1&[2]\end{pmatrix},
 \quad\det G^{21}=[3].
$$

The path columns omit $211$. At $111$ take the complete merge $C$ and remove the two digons, starting with the thin one.

~~~latex
\[
 CC^*=
 \cw{
 \draw[ext](0,0)node[below]{$3$}--(0,.55)(0,3.42)--(0,3.97);
 \draw[usual](0,.55)..controls(1.55,1.37)and(1.55,2.6)..(0,3.42);
 \draw[ext](0,.55)to[out=145,in=270](-.8,1.28)(-.8,2.69)to[out=90,in=215](0,3.42);
 \draw[usual](-.8,1.28)..controls(-1.63,1.72)and(-1.63,2.25)..(-.8,2.69)
 (-.8,1.28)..controls(.03,1.72)and(.03,2.25)..(-.8,2.69);
 \cwNodes{0/.55,0/3.42,-.8/1.28,-.8/2.69}}
 \ =\ [2]\,\cwLens{ext}{usual}{3}
 \ =\ [2][3]\,\cwLine{3}.
\]
~~~

Thus $G^{111}=([2][3])$. For $X_{21}=W_2\otimes V$ with sections $21,111$ only the last digon remains. Its value $[3]$ gives

$$
X_{21}\cong
    \begin{cases}
       T(21)\oplus T(111)&[3]\ne0,\\
       T(21)&[3]=0 .
    \end{cases}
$$

#### Proposition 13C.2

Write $\chi_\lambda=\operatorname{ch}\Delta(\lambda)$. Over any field the decomposition of $V^{\otimes3}$ and the character of $T(3)$ are given by

~~~latex
\begin{center}
\small
\begin{tabular}{@{}lll@{}}\toprule
Condition&$V^{\otimes3}$&$\ch T(3)$\\\midrule
$[2][3]\ne0$&$T(3)\oplus 2T(21)\oplus T(111)$&$\chi_3$\\
$[2]=0$&$T(3)\oplus 2T(21)$&$\chi_3+\chi_{111}$\\
$[3]=0$&$T(3)\oplus T(21)$&$\chi_3+\chi_{21}$\\
\bottomrule
\end{tabular}
\end{center}
~~~

In all cases $\operatorname{ch} T(111)=\chi_{111}$. The character of $T(21)$ is $\chi_{21}$ in the first two cases and $\chi_{21}+\chi_{111}$ in the third.

**Proof.**

Use the ranks above and $[3]=[2]^2-1$. The three conditions are exhaustive and disjoint. Subtract from $\chi_3+2\chi_{21}+\chi_{111}$ the known characters of the smaller summands, with the computed multiplicities.

∎

#### Calculation 13C.3 (Dimensions as a check)

At $N=3$ the three Weyl dimensions are $10,8,1$. The three sums giving $27$ are

$$
10+8+8+1,\qquad 11+8+8,\qquad18+9.
$$

At $q=1$ the three cases occur in characteristics $5,2,3$, respectively. At $q=2$ in $\mathbb{F}_7$ the last row applies since $[2]=6$ and $[3]=0$. For $N=2$ omit the $111$ section throughout, since $W_3=0$.

### 13D. Primitive idempotents and nilpotents

Assume again that $N\ge3$. Put $Y=V^{\otimes3}$, $X=X_{21}$, $B=B_0$ and $m=m_{2,1}\colon X\to W_3$. Then $C=m A$ and

**(13D.1)**

$$
AA^*=[2]1_X,\quad mm^*=[3]1_{W_3},\quad CC^*=[2][3]1_{W_3}.
$$

In each singular case we compute the endomorphism algebra of $T(3)$.

#### Calculation 13D.2 ($[2]=0$)

Put $p=1_X-[3]^{-1}m^*m$, the projection onto the simple summand $T(21)$ of $X$. The maps $pA,pB$ from $Y$ pair with their reflections as follows.

$$
\begin{pmatrix}pAA^*p&pAB^*p\\pBA^*p&pBB^*p\end{pmatrix}
   =\begin{pmatrix}0&p\\p&0\end{pmatrix}.
$$

The off-diagonal entries give mutually orthogonal idempotents $A^*pB$ and $B^*pA$, exchanged by reflection. Hence

$$
f=1_Y-A^*pB-B^*pA
$$

is a primitive idempotent with image $T(3)$ by Proposition 13C.2. Put $n=C^*C$. The maps $pA C^*$ and $pB C^*$ vanish since they go from $T(111)$ to $T(21)$. Thus $fnf=n$. The complete merge and its reflection give

~~~latex
\[
 \newcommand{\wTripEnd}{%
   \draw[wo](0,0)to[out=90,in=210](.59,.65)
      (1.18,0)to[out=90,in=-30](.59,.65)
      (2.36,0)to[out=90,in=-30](1.18,1.41);
   \draw[we](.59,.65)to[out=90,in=210](1.18,1.41)--(1.18,1.78);
   \wJ{(.59,.65),(1.18,1.41)}}
 \newcommand{\wTripN}{\wTripEnd\begin{scope}[shift={(0,3.56)},yscale=-1]\wTripEnd\end{scope}}
 n=\picqt[.57]{\wTripN\node[right,wlab]at(1.18,1.78){$3$};},
 \qquad
 n^2=\picqt[.51]{\wTripN\begin{scope}[yshift=3.56cm]\wTripN\end{scope}
    \draw[darktomato,dashed,thick](-.31,1.78)rectangle(2.67,5.34);
    \node[right,wlab]at(2.72,3.56){$CC^*$};}
  =[2][3]\,n=0 .
\]
~~~

Here the dashed part is (13D.1). Since $C$ is surjective and $C^*$ injective, $n\ne0$. The Hom formula gives

$$
f\mathrm{End}(Y)f=k f\oplus k n\ \cong\ k[t]/(t^2).
$$

#### Calculation 13D.3 ($[3]=0$)

Here $[2]$ is a unit and $X=T(21)$. Put

$$
f=1_Y-[2]^{-1}A^*A,\qquad n=f B^*B f .
$$

The first map projects onto $T(3)$. The scalar of $B f B^*$ on the highest line is

$$
[2]-[2]^{-1}=[3]/[2]=0.
$$

Thus $B f B^*$ is a sum of maps factoring through $W_3$. Since $T(3)$ has no $111$ section, $\mathrm{Hom}(W_3,T(3))=\mathrm{Hom}(T(3),W_3)=0$, so $n^2=0$. On weight $21$ the row of $B f$ is that of $B$ minus $[2]^{-1}$ times that of $A$, by (13C.1). It is nonzero. The matrix of $n$ on this weight is a unit times the outer product of that row with itself, so $n\ne0$. Again

$$
f\mathrm{End}(Y)f\cong k[t]/(t^2).
$$

At $[3]=0$ the Hom formula gives one-dimensional Hom spaces between $T(3)$ and $T(21)$ in both directions. Write $u=Bf$, $w=fB^*$, so $wu=n$.

~~~latex
\[
 \begin{tikzcd}[column sep=4em]
    T(3)\ar[r,bend left=19,"u"]\ar[loop left,"n"]&
    T(21)\ar[l,bend left=19,"w"]\ar[loop right,"m^*m"]
 \end{tikzcd}
\]
~~~

#### Lemma 13D.4

If $[3]=0$, then $uw=-[2]^{-1}m^*m$.

**Proof.**

Assume $d=[2]$ is invertible. In $\mathrm{End}(X)$ the square switch (S) gives

~~~latex
\[
 BA^*=AB^*=
 \cw{\draw[ext](0,0)--(0,.61)(0,2.76)--(0,3.37);
   \draw[usual](0,.61)..controls(-1.1,1.18)and(-1.1,2.19)..(0,2.76);
   \draw[usual](0,.61)to[out=30,in=210](1.45,1.3)(1.45,2.07)to[out=150,in=-30](0,2.76);
   \draw[usual](1.45,0)--(1.45,1.3)(1.45,2.07)--(1.45,3.37);
   \draw[ext](1.45,1.3)--(1.45,2.07);
   \cwNodes{0/.61,0/2.76,1.45/1.3,1.45/2.07}}
  =\cwPair+\cwH=1_X+h,\qquad h=m^*m .
\]
~~~

Also $BB^*=dBA^*$ by $U_2^2=dU_2$. Thus

$$
B f B^*= d(1+h)-d^{-1}(1+2h+h^2),
        \qquad h^2=[3]h .
$$

Set $[3]=0$, so $d^2=1$. This gives the asserted scalar.

∎

#### Exercise 13D.5

Show that every composite of three arrows between the two different vertices in the last picture vanishes. Deduce the multiplication table of the six-dimensional endomorphism algebra from the two identities, the two arrows and the two length-two loops. This works in characteristic three as well.

### 13E. Two kinds of top projector

Let $Y=W_{\mathbf{a}}$ have highest weight $\lambda$. Over a field, a primitive idempotent projecting onto $T(\lambda)$ exists and is unique up to conjugacy. A clasp also satisfies the following vanishing conditions.

#### Definition 13E.1

A *clasp* on $Y$ is an endomorphism $p$ acting by $1$ on the highest line such that

$$
g p=0,\qquad p f=0
$$

for all maps $g\colon Y\to X_\nu$, $f\colon X_\nu\to Y$ with $\nu<\lambda$.

~~~latex
\[
 \picqt{\foreach\x in {0,.81,1.62,2.43}\draw[usual](\x,0)--(\x,1.72);
    \filldraw[ip](-.32,.45)rectangle(2.75,1.13);\node at(1.215,.79){$p$};
    \filldraw[ip](-.32,1.72)--(2.75,1.72)--(2.28,2.49)--(.15,2.49)--cycle;
    \node at(1.215,2.1){$g$};
    \foreach\x in {.48,1.95}\draw[ext](\x,2.49)--(\x,3.12);
    \node[right]at(3,2.88){$X_\nu$};}
  \quad=\quad 0
  \quad=\quad
 \picqt{\foreach\x in {0,.81,1.62,2.43}\draw[usual](\x,1.4)--(\x,3.12);
    \filldraw[ip](-.32,1.99)rectangle(2.75,2.67);\node at(1.215,2.33){$p$};
    \filldraw[ip](-.32,1.4)--(2.75,1.4)--(2.28,.63)--(.15,.63)--cycle;
    \node at(1.215,1.01){$f$};
    \foreach\x in {.48,1.95}\draw[ext](\x,0)--(\x,.63);
    \node[right]at(3,.24){$X_\nu$};}
\]
~~~

#### Proposition 13E.2

If a clasp exists, it is unique, self-adjoint and idempotent. Over a field it exists if and only if $\Delta(\lambda)$ is simple. Its image is then $T(\lambda)=\Delta(\lambda)$.

**Proof.**

By Proposition 13A.2 and the single top block of the endomorphism algebra, $1-p$ is a sum of maps factoring through the lower words. Thus $p(1-p)=(1-p)p=0$. For a second clasp $p'$ the same argument gives $p'=p'p=p$. Reflection exchanges the two conditions, so $p^*=p$.

Over a field $\operatorname{im} p$ is tilting. If it contained a Weyl section of weight $\nu<\lambda$, the Hom formula would give a nonzero map $\operatorname{im} p\to X_\nu$. Precomposing with the projection would contradict $gp=0$. Thus it has just the top section. Its two flags identify $\Delta(\lambda)$ with $\nabla(\lambda)$, which forces simplicity. Conversely if the Weyl module is simple, the top summand is this module, and there are no maps to or from a lower word by the Hom formula. The projection onto the summand is a clasp.

∎

#### Example 13E.3

In Calculation 13D.3 the primitive idempotent $f$ for $T(3)$ fails the clasp condition since $Bf\ne0$. For $[2]=0$ and $N\ge3$ the merge $C$ into $W_3$ detects the obstruction instead. At $N=2$ this merge vanishes.

#### Corollary 13E.4 (Regularity, cf. Theorem 6E.2)

The coefficients of the generic clasp on a fixed word belong to $\mathbb{A}_{\mathfrak p}$ if and only if the Weyl module of its highest weight is simple over the residue field. The criterion holds in any integral double ladder basis.

**Proof.**

One direction follows by specialising the defining equations. For the other, realise the highest Weyl lattice inside $Y$ by the map sending its highest vector to the highest tensor. Use also the dual map to the dual Weyl lattice, normalised on the top line. These maps exist integrally, by the highest weight universal property and contravariant duality. Their composite is the normalised map $c_\lambda\colon\Delta(\lambda)\to\nabla(\lambda)$. If this is an isomorphism on the residue field, it is invertible over the local ring by its determinant. Form

$$
Y\longrightarrow\nabla(\lambda)
       \xrightarrow{\ c_\lambda^{-1}\ }\Delta(\lambda)\longrightarrow Y .
$$

Over the fraction field this is the clasp. It is already an integral intertwiner over the local ring. Theorem 11F.3 now gives regular coefficients.

∎

For example on $W_2\otimes V$, $N\ge3$, use $h^2=[3]h$.

~~~latex
\[
 \cw{\draw[ext](0,0)node[below]{$2$}--(0,2.5);\draw[usual](1.3,0)--(1.3,2.5);
 \filldraw[ip](-.33,.83)rectangle(1.63,1.67);\node at(.65,1.25){$p_{21}$};}
 \quad=\quad \cwPair -\frac1{[3]}\,\cwH,\qquad
 mp_{21}=m-\frac{[3]}{[3]}m=0 .
\]
~~~

At $[3]=0$ the top primitive idempotent is $1_X$ and $m$ survives.

### 13F. The generic recursion

Work over $\mathbb{Q}(v)$, where the category is semisimple. Denote the clasp on $X_\lambda$ by $p_\lambda$ and that on a word $Y$ by $p_Y$. Let $L_S$ be the map of Algorithm 11B.2 for a vertical strip $S$ of size $a$ from $\lambda$ to $\mu=\lambda+\varepsilon_S$. Unless stated otherwise take $\gamma_0=1$ at each switch. Put

**(13F.1)**

~~~latex
\begin{align}
    A_S &= p_\mu L_S(p_\lambda\otimes1_a),&
    A_S A_S^*&=\kappa_{\lambda,S}\,p_\mu .
        \label{ta:kappa}
\end{align}
~~~

The second equality defines the *local intersection form*. It is a scalar since each Pieri section has multiplicity one.

~~~latex
\[
 \picqt[.8]{\foreach\x in {0,1,2}\draw[usual](\x,0)--(\x,4.93);
    \draw[usual](3.27,0)--(3.27,1.91);
    \filldraw[ip](-.3,.43)rectangle(2.3,1.12);\node at(1,.78){$p_\lambda$};
    \filldraw[ip](-.3,1.84)--(3.57,1.84)--(2.32,2.78)--(-.3,2.78)--cycle;
    \node at(1.25,2.29){$L_S$};
    \filldraw[ip](-.3,3.47)rectangle(2.3,4.16);\node at(1,3.82){$p_\mu$};
    \node[below]at(3.27,0){$a$};}
 \quad=\ A_S,\qquad
 \picqt[.8]{\foreach\x in {0,1,2}\draw[usual](\x,0)--(\x,5.68);
    \draw[usual](3.27,2.07)--(3.27,3.61);
    \foreach\h in {.38,4.64}{\filldraw[ip](-.3,\h)rectangle++(2.6,.66);\node at(1,\h+.33){$p_\mu$};}
    \filldraw[ip](-.3,2.51)rectangle(2.3,3.17);\node at(1,2.84){$p_\lambda$};
    \filldraw[ip](-.3,1.31)--(2.32,1.31)--(3.57,2.14)--(-.3,2.14)--cycle;
    \node at(1.25,1.69){$L_S^*$};
    \filldraw[ip](-.3,4.37)--(2.32,4.37)--(3.57,3.54)--(-.3,3.54)--cycle;
    \node at(1.25,3.99){$L_S$};}
  \quad=\ \kappa_{\lambda,S}\,
 \picqt{\foreach\x in {0,1,2}\draw[usual](\x,0)--(\x,2.07);
    \filldraw[ip](-.3,.67)rectangle(2.3,1.4);\node at(1,1.035){$p_\mu$};}
\]
~~~

The rightmost string runs past the middle clasp.

#### Lemma 13F.2

The scalar $\kappa_{\lambda,S}$ is nonzero and independent of the coefficients $\gamma_t$ for $t>0$ in (11C.1). Multiplying the leading coefficient of the step by a unit $u$ multiplies $\kappa_{\lambda,S}$ by $u^2$.

**Proof.**

By Pieri the space of maps between the images of $p_\lambda\otimes1_a$ and $p_\mu$ is one-dimensional. Evaluation at $u_\lambda\otimes x_S$ is nonzero by Lemma 11C.2, so this coefficient determines $A_S$. On the unique copy of the corresponding simple, $A_S$ and $A_S^*$ are inverse up to a nonzero scalar. Reflection is linear, so rescaling affects both factors equally.

∎

#### Theorem 13F.3 (Triple clasp expansion)

On $Y=X_\lambda\otimes W_a$, let `$S_0=\TAp a$`. Then

**(13F.4)**

$$
p_Y=p_\lambda\otimes1_a-
        \sum_{\substack{S\ne S_0\\\lambda+\varepsilon_S\ {\rm dominant}}}
           \kappa_{\lambda,S}^{-1} A_S^* A_S ,
      \qquad |S|=a\text{ in the sum}.
$$

**Proof.**

By (13F.1) each $\kappa_{\lambda,S}^{-1} A_S^* A_S$ is idempotent. Distinct strips give distinct simple objects, so these idempotents are orthogonal. By Pieri their sum, including $S_0$, is $p_\lambda\otimes1_a$. The term for $S_0$ projects onto the highest summand.

∎

To recurse, take $a$ to be the last column. The remaining clasps have smaller total degree or the same degree and smaller weight. For other orders conjugate by a block crossing.

**One step of the recursion.**
For the step from $(2)$ to $(2,1)$ take the output in order $(1,2)$, with top clasp $p$. Expand the small clasp on the first two thin edges as $1-U_1/d$.

~~~latex
\[
 \cw[.68]{\draw[ext](1.95,0)--(1.95,.95)(1.95,3.42)--(1.95,4.37);
  \draw[usual](1.95,.95)..controls(.98,1.48)and(.98,2.89)..(1.95,3.42)
    (1.95,.95)..controls(2.92,1.48)and(2.92,2.89)..(1.95,3.42);
  \draw[usual](0,0)--(0,4.37);
  \foreach\y in {.28,3.59}{\filldraw[ip](-.32,\y)rectangle++(3.29,.5);\node at(1.325,\y+.25){$p$};}
  \filldraw[ip](-.32,1.86)rectangle(1.56,2.51);\node at(.62,2.185){$p_{(2)}$};
  \cwNodes{1.95/.95,1.95/3.42}}
 \ =\ d\,p-\frac1d\,
 \cw[.68]{\draw[ext](1.95,0)--(1.95,.95)(1.95,3.42)--(1.95,4.37);
  \draw[usual](1.95,.95)..controls(2.92,1.48)and(2.92,2.89)..(1.95,3.42);
  \draw[usual](1.95,.95)to[out=150,in=-30](.62,1.84)(.62,2.53)to[out=30,in=210](1.95,3.42);
  \draw[ext](.62,1.84)--(.62,2.53);
  \draw[usual](0,0)--(0,1.16)to[out=90,in=210](.62,1.84)
    (.62,2.53)to[out=150,in=270](0,3.21)--(0,4.37);
  \foreach\y in {.28,3.59}{\filldraw[ip](-.32,\y)rectangle++(3.29,.5);\node at(1.325,\y+.25){$p$};}
  \cwNodes{1.95/.95,1.95/3.42,.62/1.84,.62/2.53}}
  \ =\ \left(d-\frac1d\right)p=\frac{[3]}{[2]}p .
\]
~~~

The square switch gives the identity and a term through $W_3$, which $p$ kills. The merge sends $1|1|2$ to $1|12$ with coefficient one. Returning to $(2,1)$ by the neutral rung introduces a sign whose square is one.

#### Theorem 13F.5 (Product formula for a single step)

In the normalisation above,

**(13F.6)**

$$
\kappa_{\lambda,S}
   =\prod_{\substack{i<j\\i\notin S,\ j\in S}}
       \frac{[\lambda_i-\lambda_j+j-i]}
            {[\lambda_i-\lambda_j+j-i-1]}.
$$

The empty product is one.

**Reduction to the product formula for elementary ladders.**

For $a=N$ the only strip adds a full column. The input and output have the same column heights up to order, so (10B.8) gives the same sign on both highest lines. Thus $\kappa_{\lambda,S}=1$, the empty product. For $1\le a<N$ we use the product formula for elementary ladders with neutral rungs. In the final row coordinates the pairs in (13F.6) index the positive roots reversed when moving the initial interval to $S$. Pairing $\lambda+\rho$ with $\varepsilon_i-\varepsilon_j$ gives the numerator index. A zero denominator index would violate dominance of $\lambda+\varepsilon_S$ at consecutive rows.

Use Section 11E and neutral rungs to order the columns. If a full column appears at the output, the tag ending it and the inverse tag on the reflected map cancel. A full input column can be left unchanged since subtracting $(1,\dots,1)$ preserves all differences. The elementary ladder and each neutral rung have leading coefficient $\pm1$ by Lemma 11E.2 and Example 11D.3. So does the step with $\gamma_0=1$ by Lemma 11C.2. By Lemma 13F.2 the two maps between the images of the clasps agree up to sign, giving the same scalar.

∎

#### Example 13F.7

For $\lambda=(2,1,0,0)$ draw the two new boxes first.

~~~latex
\[
 \begin{array}{c@{\qquad\qquad}c@{\qquad\qquad}c}
  S=\{2,4\}& S=\{2,3\}& S=\{1,3\}\\[4pt]
  \picqt[.4]{\TAgrid{2,1}
   \filldraw[fill=spinach!25,draw=darkspinach,thin](1,-2)rectangle++(1,1);
   \draw[darktomato,dashed](0,-3)rectangle++(1,1);
   \filldraw[fill=tomato!20,draw=darktomato,thin](0,-4)rectangle++(1,1);}
  &\TAsteps{2,1}{2/1,1/1}&\TAsteps{2,1,0}{2/1,1/0,0/1}\\[4pt]
  (2,2,0,1)&(2,2,1,0)&(3,1,1,0)
 \end{array}
\]
~~~

The gap in the first column rules out $\{2,4\}$ by dominance. For $S=\{2,3\}$,

$$
\kappa_{\lambda,S}=
       \frac{[2]}{[1]}\frac{[4]}{[3]} .
$$

For $S=\{1,3\}$ only $(2,3)$ contributes, giving $[2]$.

### 13G. Gram determinants and specialisation

Insert a clasp at every cut in $L_P$, including the last, and denote the resulting map by $\widehat L_P$. Idempotence removes adjacent copies of the same clasp.

~~~latex
\[
  \picqt[.94]{
  \foreach\x in {0,1,2,3,4}\draw[usual](\x,0)--(\x,.51);
  \filldraw[ip](-.23,.51)--(2.23,.51)--(1.81,1.24)--(-.23,1.24)--cycle;\node at(.88,.85){$L_1$};
  \draw[usual](0,1.24)--(0,2.53)(1.54,1.24)--(1.54,2.53)(3,.51)--(3,2.53)(4,.51)--(4,4.45);
  \filldraw[ip](-.24,1.59)rectangle(1.79,2.15);\node at(.775,1.87){$p_{\lambda^j}$};
  \filldraw[ip](-.23,2.53)--(3.23,2.53)--(2.62,3.23)--(-.23,3.23)--cycle;\node at(1.29,2.87){$L_2$};
  \foreach\x in {0,1.15,2.35}\draw[usual](\x,3.23)--(\x,4.45);
  \filldraw[ip](-.24,3.53)rectangle(2.62,4.1);\node at(1.19,3.81){$p_{\lambda^{j+1}}$};
  \filldraw[ip](-.23,4.45)--(4.23,4.45)--(3.5,5.15)--(-.23,5.15)--cycle;\node at(1.81,4.79){$L_3$};
  \foreach\x in {.1,1.5,3.13}\draw[usual](\x,5.15)--(\x,6.12);
  \filldraw[ip](-.19,5.39)rectangle(3.45,5.95);\node at(1.63,5.67){$p_{\lambda^{j+2}}$};
  }
 \qquad
 \begin{gathered}
    \widehat L_P=A_{S_r}
        (A_{S_{r-1}}\otimes1)\cdots
        (A_{S_1}\otimes1\otimes\cdots\otimes1),\\
    \displaystyle K(P)=\prod_{j=1}^r
                 \kappa_{\lambda^{j-1}(P),S_j}.
 \end{gathered}
\]
~~~

Here $L_i$ denotes a portion of the path.

#### Proposition 13G.1

For the cell form of Definition 13B.2 with $\gamma_0=1$ at every switch,

$$
\widehat L_P\widehat L_Q^*
        =\delta_{P,Q}K(P)p_\lambda,\qquad
    \det G_{\mathbf{a}}^\lambda=\prod_{P\in\mathcal{P}(\mathbf{a},\lambda)} K(P).
$$

The determinant equality is an identity in $\mathbb{Q}(v)$ whose left side belongs to $\mathbb{A}$.

**Proof.**

For distinct paths, the composite along the common prefix is a scalar times its final clasp. At the first different step the composite is then a map between distinct simples, hence zero. For equal paths apply (13F.1) successively.

A clasp fixes the highest vector and its image has no higher weights. Thus the path tests on the modified maps have the same triangular vanishing and diagonal coefficients. As in Corollary 13B.5 the two families of rows differ by a unitriangular matrix over the fraction field. Take determinants.

∎

#### Example 13G.2 (Cancellation in the determinant)

The two paths to $(2,1)$ on three strands have norms $[2]$ via $(1,1)$ and $[3]/[2]$ via $(2)$. Their product is $[3]$. At $[2]=0$ one norm vanishes and the other has a pole, but the original Gram form is invertible. Specialise that form to compute the rank.

#### Observation 13G.3 (Generic matrix units)

Over $\mathbb{Q}(v)$ define

$$
e_{Q,P}^\lambda=K(P)^{-1}\widehat L_Q^*\widehat L_P
$$

for paths on one word to one endpoint. The multiplication law is
$e^\lambda_{Q,P}e^\mu_{S,R}=\delta_{\lambda,\mu}\delta_{P,S}e^\lambda_{Q,R}$,
and the diagonal terms sum to the identity by iterating (13F.4). The denominators can prevent specialisation of these matrix units.

### 13H. Four paths, thirty-four tensors

For $N=4$ we compute the multiplicity of $D\otimes W_2$ in the $576$-dimensional word

$$
Y=W_2\otimes V\otimes W_2\otimes V,\qquad
       \lambda=(2,2,1,1),\qquad X_\lambda=D\otimes W_2 .
$$

Place a box in row one or three at the second step and in row two or four at the last step. This gives four paths. The last column uses (13F.6).

~~~latex
\begin{center}
\begin{tabular}{@{}c@{\qquad}c@{\qquad}c@{\qquad}c@{}}
\toprule
 &Subsets&Filling by arrival time&$K(P)$\\\midrule
 $P_1$&$12|1|23|4$&$\TAfill{{1,1,3,4},{2,3}}$&$\displaystyle\frac{[2]^2[4][5]}{[3]^2}$\\[4pt]
 $P_2$&$12|1|34|2$&$\TAfill{{1,1,3,3},{2,4}}$&$[2][5]$\\[4pt]
 $P_3$&$12|3|12|4$&$\TAfill{{1,1,2,4},{3,3}}$&$[2][5]$\\[4pt]
 $P_4$&$12|3|14|2$&$\TAfill{{1,1,2,3},{3,4}}$&$[2][3]^2$\\
\bottomrule
\end{tabular}
\end{center}
~~~

Use $s_{k,h}m_{h,k}$ at each switch. In path order the maps are as follows, with black strands of thickness one and unlabelled green strands of thickness two.

~~~latex
\[
\cw[.63]{\cwBegin
 \draw[ext](0,0)--(0,2.95);
 \draw[ext](2.8,0)--(2.8,.64);
 \draw[usual](1.4,0)to[out=90,in=210](1.84,1.36);
 \draw[usual](2.8,.64)to[out=150,in=-30](1.84,1.36);
 \draw[ext](1.84,1.36)--(1.84,2.06);
 \draw[usual](1.84,2.06)to[out=150,in=-25](0,2.95);
 \draw[usual](1.84,2.06)to[out=30,in=210](2.8,2.79);
 \draw[usual](2.8,.64)..controls(3.79,1.12)and(3.79,2.31)..(2.8,2.79);
 \draw[ext](2.8,2.79)--(2.8,3.16);
 \draw[ext](0,2.95)to[out=90,in=235](.7,4.94);\node[left]at(.23,4.01){$3$};
 \cwNodes{0/2.95,2.8/.64,1.84/1.36,1.84/2.06,2.8/2.79}
 \cwRightTop\cwEnd}
 \quad
\cw[.63]{\cwBegin
 \draw[usual](1.4,0)to[out=90,in=215](2.1,1.43);
 \draw[ext](2.8,0)to[out=90,in=-35](2.1,1.43);
 \draw[ext](2.1,1.43)--(2.1,2.78)node[midway,right]{$3$};
 \draw[ext](0,0)to[out=90,in=220](.7,4.94);
 \draw[ext](2.1,2.78)to[out=145,in=-40](.7,4.94);
 \draw[usual](2.1,2.78)to[out=35,in=220](3.5,4.94);
 \draw[usual](4.2,0)to[out=90,in=-40](3.5,4.94);
 \cwNodes{2.1/1.43,2.1/2.78,.7/4.94,3.5/4.94}\cwEnd}
 \quad
\cw[.63]{\cwBegin\cwLeftBase
 \draw[ext](.7,.98)--(.7,4.94)node[midway,left]{$3$};
 \draw[ext](2.8,0)--(2.8,3.16);
 \cwRightTop\cwEnd}
 \quad
\cw[.63]{\cwBegin\cwLeftBase
 \draw[ext](.7,.98)--(.7,4.94)node[midway,left]{$3$};
 \draw[ext](2.8,0)--(2.8,2.95);
 \draw[usual](2.8,2.95)to[out=145,in=-30](.7,4.94);
 \draw[usual](2.8,2.95)to[out=35,in=230](3.5,4.94);
 \draw[usual](4.2,0)to[out=90,in=-40](3.5,4.94);
 \cwNodes{2.8/2.95,.7/4.94,3.5/4.94}\cwEnd}
\]
~~~

For example, the fourth map merges $12|3$ to $123$ on input $12|3|14|2$. Only $4|1$ in $s_{1,1}(14)$ survives, with coefficient $-1$, giving $-(1234|12)$.
For the remaining calculations put

**(13H.1)**

$$
d=[2],\qquad t=d^2,\qquad g=t-1=[3],\qquad h=t-2,\qquad
 f=t^2-3t+1=[5].
$$

#### Proposition 13H.2

In the order of paths just given, the cell matrix is

**(13H.3)**

$$
G=d
 \begin{pmatrix}
  3t^2-t&t^2&t^2&d(2t-1)\\
  t^2&g^2&t&dg\\
  t^2&t&g^2&dg\\
  d(2t-1)&dg&dg&g^2
 \end{pmatrix}.
$$

Over $\mathbb{Z}[d]$ it is equivalent by invertible row and column operations to

**(13H.4)**

$$
\operatorname{diag}(d,df,df,df\,t h).
$$

**Proof.**

Take the $1234|12$ row of each web. In (13B.4) the exponent is $2-7=-5$. On the four path columns we get

$$
\begin{pmatrix}
      1&v^2+1&v^2+1&-v(v^2+2)\\
      0&1&0&-v\\
      0&0&1&-v\\
      0&0&0&-1
    \end{pmatrix}.
$$

Put $z=-v$, $a=1+z^2$ and $b=2+z^2$. The table lists all columns of $M$. For each listed exponent $e$, take one copy of the indicated vector times $z^e$, counting repetitions.

~~~latex
\begin{center}
\begin{tabular}{@{}ll@{}}
\toprule
Column vector written horizontally&Exponents\\\midrule
$(1,0,0,0)$&$0,1,1,2$\\
$(a,1,0,0)$&$0,1$\\
$(a,0,1,0)$&$0,1$\\
$(zb,z,z,-1)$&$0,1,1,2$\\
$(1,1,0,0)$&$1,2,3,4$\\
$(1,0,1,0)$&$1,2,2,3$\\
$(2z,z,z,-1)$&$1,2$\\
$(z,0,z,-1)$&$2,2,3,3$\\
$(z,z,0,-1)$&$2,3,3,4$\\
$(a,1,z^2,-z)$&$2,3$\\
$(0,0,0,-1)$&$4,5$\\
\bottomrule
\end{tabular}
\end{center}
~~~

For instance the first group comes from $12|1|23|4$, $12|1|24|3$, $12|2|13|4$ and $12|2|14|3$. To reproduce the table subtract the indicators of two pairs $I,K$ from $(2,2,1,1)$. For each nonnegative remainder distribute its two letters in the single slots in either order, just once if equal. Use (10B.5) and discard overlaps at merges. Sum the outer products with weights $v^{-5}z^{2e}$ for the listed exponents $e$ to get (13H.3).

To check $G_{33}$ diagrammatically, glue the third web to its reflection, remove the two $(2,1)$ digons and apply the square switch on $(4,2)$.

~~~latex
\[
 L_{P_3}L_{P_3}^*=g^2
 \cw{\draw[det](0,0)node[below]{$4$}--(0,.56)(0,2.96)--(0,3.52);
 \draw[ext](0,.56)..controls(-.91,1.1)and(-.91,2.42)..(0,2.96);\node[left]at(-.69,1.76){$3$};
 \draw[usual](0,.56)to[out=30,in=210](1.8,1.35)(1.8,2.17)to[out=150,in=-30](0,2.96);
 \draw[ext](1.8,0)node[below]{$2$}--(1.8,3.52);
 \node[left]at(1.8,1.76){$3$};\cwNodes{0/.56,0/2.96,1.8/1.35,1.8/2.17}}
 =g^2\left(
  \cw{\draw[det](0,0)node[below]{$4$}--(0,1.35)(0,2.17)--(0,3.52);
  \draw[ext](1.8,0)node[below]{$2$}--(1.8,.56)(1.8,2.96)--(1.8,3.52);
  \draw[usual](1.8,.56)to[out=150,in=-30](0,1.35)(0,2.17)to[out=30,in=210](1.8,2.96);
  \draw[usual](1.8,.56)..controls(2.71,1.1)and(2.71,2.42)..(1.8,2.96);
  \draw[ext](0,1.35)--(0,2.17)node[left,midway]{$5$};\cwNodes{0/1.35,0/2.17,1.8/.56,1.8/2.96}}
   +d\,\cw{\draw[det](0,0)node[below]{$4$}--(0,2.5);\draw[ext](1.5,0)node[below]{$2$}--(1.5,2.5);}
 \right)=d g^2\,1_{4,2}.
\]
~~~

The term with a $5$-edge vanishes.

For (13H.4) work on the matrix inside the factor $d$, without inverting $d$. Replace row two by row two minus $(t-2)$ times row three. The entry $(2,2)$ is $g^2-(t-2)t=1$. Clear its row and column. The remaining block is $f$ times

$$
\begin{pmatrix}
      tg(t+1)&t^2g&d(t^2-t-1)\\
      t^2&t^2-t+1&dg\\
      d(t^2-t-1)&dg^2&g^2
     \end{pmatrix}.
$$

On this smaller matrix simultaneously replace the first two columns by
$-t C_1+(t+1)C_2$ and $-C_1+C_2$. This change has determinant one. The entry $(2,1)$ is one. Clearing again leaves

$$
\begin{pmatrix}-tg&d(t^2-t-1)\\ d&-g\end{pmatrix}.
$$

Add $d$ times the first column to the second. The bottom entry becomes $t-g=1$. The determinant before that operation was $-th$, giving the last factor up to sign. These invertible operations over $\mathbb{Z}[d]$ give row and column equivalence. They need not yield an orthogonal basis.

∎

#### Corollary 13H.5

For $Y$ as above, in every field,

$$
[Y:T(2,2,1,1)]_\oplus
 =\begin{cases}
    0&\ell=2,\\
    1&\ell=5,\\
    3&\ell=4,\\
    4&\text{otherwise}.
  \end{cases}
$$

At $v=1$ over $\mathbb{Z}$ the four diagonal entries in (13H.4) are $2,10,10,80$.

**Proof.**

Use (13H.4), $[4]=dh$, $[5]=f$, and $f=1$ at $t=0$, $f=-1$ at $t=1,2$. The determinant is $d^6 h f^3$, in agreement with the product of the four norms. The determinant alone would have missed the distinction between the three singular ranks.

∎

#### Example 13H.6

At $v=1$ over $\mathbb{Z}$ the choices $C^-$ and $s_{k,h}m_{h,k}$ give the left and right matrices respectively.

$$
\begin{pmatrix}
  18&-6&-6&-2\\-6&12&2&-6\\-6&2&12&-6\\-2&-6&-6&18
 \end{pmatrix}
 \qquad\qquad
 \begin{pmatrix}
  88&32&32&28\\32&18&8&12\\32&8&18&12\\28&12&12&18
 \end{pmatrix}.
$$

Their determinantal ideals agree by Corollary 13B.5. Before specialisation the planar matrix already lies in $\mathbb{Z}[v+v^{-1}]$.

### 13I. A small character table with a mixed entry

Still with $N=4$, compute the ranks for all partitions dominated by $(4,2)$. The arrows show covers in decreasing dominance order. Below each shape is the word of its column heights.

~~~latex
\[
 \begin{tikzpicture}[anchorbase,x=1cm,y=1cm,
                      every node/.style={inner sep=2pt,font=\small}]
  \newcommand{\wWeight}[5]{
   \node (s#1) at #2 {$\TAshape{#4}$};
   \node[above] at (s#1.north) {$\lambda^{(#1)}=#3$};
   \node[below,darkspinach] at (s#1.south) {$#5$};}
  \wWeight{1}{(0,0)}{42}{2,2,1,1}{2211}
  \wWeight{2}{(2.94,1.43)}{411}{3,1,1,1}{3111}
  \wWeight{3}{(2.94,-1.43)}{33}{2,2,2}{222}
  \wWeight{4}{(5.88,0)}{321}{3,2,1}{321}
  \wWeight{5}{(8.82,1.43)}{3111}{4,1,1}{411}
  \wWeight{6}{(8.82,-1.43)}{222}{3,3}{33}
  \wWeight{7}{(11.76,0)}{2211}{4,2}{42}
  \foreach \i/\j in {1/2,1/3,2/4,3/4,4/5,4/6,5/7,6/7}
    \draw[->,thick,darkorchid,shorten <=2pt,shorten >=2pt] (s\i.east)--(s\j.west);
 \end{tikzpicture}
\]
~~~

Write $X_i=X_{\lambda^{(i)}}$, $T_i=T(\lambda^{(i)})$ and $\chi_i=\operatorname{ch}\Delta(\lambda^{(i)})$. One block switch identifies $X_1$ with $Y$ in Section 13H. Put

$$
B_{ij}=(X_i:\Delta(\lambda^{(j)})),\qquad
 R_{ij}=[X_i:T_j]_\oplus,\qquad
 H_{ij}=(T_i:\Delta(\lambda^{(j)})).
$$

These are integer matrices even over $\mathbb{F}_2$. The path counts and the decomposition into summands give

**(13I.1)**

$$
B=R H,\qquad
 B=\begin{pmatrix}
  1&1&1&4&3&2&4\\
  0&1&0&2&3&1&3\\
  0&0&1&2&1&1&3\\
  0&0&0&1&1&1&2\\
  0&0&0&0&1&0&1\\
  0&0&0&0&0&1&1\\
  0&0&0&0&0&0&1
 \end{pmatrix}.
$$

For example $B_{37}=3$. Here are the three maps $222\to42$ with their path tensors.

~~~latex
\[
 \cw[.62]{
 \draw[ext](0,0)to[out=90,in=215](.75,3.48);
 \draw[ext](1.5,0)to[out=90,in=215](2.25,1.15);
 \draw[ext](3,0)to[out=90,in=-35](2.25,1.15);
 \draw[det](2.25,1.15)--(2.25,2.07);
 \draw[ext](2.25,2.07)to[out=145,in=-35](.75,3.48)
 (2.25,2.07)to[out=35,in=270](3,4.12);
 \draw[det](.75,3.48)--(.75,4.12);
 \cwNodes{2.25/1.15,2.25/2.07,.75/3.48}
 \foreach\x/\a in {0/12,1.5/12,3/34}\node[below]at(\x,0){$\a$};}
 \qquad\qquad
 \cw[.62]{
 \draw[ext](0,0)--(0,1.31)--(0,3.48)node[midway,left]{$3$};
 \draw[ext](1.5,0)--(1.5,.6)(3,0)--(3,1);
 \draw[usual](1.5,.6)to[out=150,in=-30](0,1.31)
 (1.5,.6)to[out=30,in=210](2.15,1.82)
 (3,1)to[out=150,in=-30](2.15,1.82);
 \draw[ext](2.15,1.82)--(2.15,2.58);
 \draw[usual](2.15,2.58)to[out=150,in=-25](0,3.48)
 (2.15,2.58)to[out=30,in=210](3,3.48)
 (3,1)..controls(4.26,1.67)and(4.26,2.81)..(3,3.48);
 \draw[det](0,3.48)--(0,4.12);\draw[ext](3,3.48)--(3,4.12);
 \cwNodes{0/1.31,1.5/.6,3/1,2.15/1.82,2.15/2.58,0/3.48,3/3.48}
 \foreach\x/\a in {0/12,1.5/13,3/24}\node[below]at(\x,0){$\a$};}
 \qquad\qquad
 \cw[.62]{
 \draw[ext](0,0)to[out=90,in=215](.75,2.07)
 (1.5,0)to[out=90,in=-35](.75,2.07)(3,0)--(3,4.12);
 \draw[det](.75,2.07)--(.75,4.12);
 \cwNodes{.75/2.07}
 \foreach\x/\a in {0/12,1.5/34,3/12}\node[below]at(\x,0){$\a$};}
\]
~~~

Green means two unless labelled otherwise. Since $R$ and $H$ are upper unitriangular, solve $B=RH$ for $H$ from the last row up.

#### Proposition 13I.2

For $1\le i\le6$, the character $\operatorname{ch} T_i$ is $\chi_i$ plus the sum of the $\chi_j$ indexed by the corresponding entry below, with repetitions counted. A dash denotes the empty sum. In all cases $\operatorname{ch} T_7=\chi_7$. For $\ell>6$, including $\ell=\infty$, all seven characters are Weyl characters.

~~~latex
\begin{center}
\begin{tabular}{@{}l@{\qquad}cccccc@{}}
\toprule
 & $T_1$&$T_2$&$T_3$&$T_4$&$T_5$&$T_6$\\\midrule
$\ell=2$, $\operatorname{char} k\ne3$&$2,3,5,6,7$&$5,6,7$&$5,6,7$&--&$7$&$7$\\
$\ell=2$, $\operatorname{char} k=3$&$2,3,5,6,7$&$5,6,7$&$5,6,7,7$&--&$7$&$7$\\
$\ell=3$&--&$4,5$&$4$&$5,6$&--&--\\
$\ell=4$&$6$&--&$7$&--&--&--\\
$\ell=5$&$4$&--&--&$7$&--&--\\
$\ell=6$&--&$5$&--&--&--&--\\
\bottomrule
\end{tabular}
\end{center}
~~~

**Proof.**

Use (13H.1) and put $j_0=t-3$, so $[6]=d g j_0$. Let $G_{ij}$ be the form of shape $\lambda^{(j)}$ on $X_i$. Use $s_{k,h}m_{h,k}$ at each switch and order paths lexicographically by successive subsets, with each subset increasing. Then $G_{ii}=(1)$ and $G_{ij}$ is empty for $B_{ij}=0$. The blocks of size one are

$$
\begin{array}{c|ccccccccc}
  ij&12&13&26&35&36&45&46&57&67\\\hline
  G_{ij}&d&d&dg&dg&dg&g&g&d&d
 \end{array}
$$

and for the blocks of size two,

**(13I.3)**

$$
G_{16}=g\begin{pmatrix}g&d\\d&t\end{pmatrix},
 \quad G_{24}=G_{34}=\begin{pmatrix}d&1\\1&d\end{pmatrix},
 \quad G_{47}=d\begin{pmatrix}g&d\\d&g\end{pmatrix}.
$$

For example, suppress the unchanged right strand in $G_{45}$ and apply (S). The term with a $5$-edge vanishes.

~~~latex
\[
 G_{45}\colon\
 \cw{\draw[det](0,0)node[below]{$4$}--(0,.53)(0,2.73)--(0,3.26);
  \draw[ext](0,.53)..controls(-.95,1.01)and(-.95,2.25)..(0,2.73);
  \node[left]at(-.72,1.63){$3$};
  \draw[usual](0,.53)to[out=30,in=210](1.54,1.25)(1.54,2.01)to[out=150,in=-30](0,2.73);
  \draw[usual](1.54,0)node[below]{$1$}--(1.54,1.25)(1.54,2.01)--(1.54,3.26);
  \draw[ext](1.54,1.25)--(1.54,2.01);
  \cwNodes{0/.53,0/2.73,1.54/1.25,1.54/2.01}}
 = [4-1]\,1_{4,1},\qquad
 G_{46}\colon\
 \cw{\draw[ext](0,0)node[below]{$3$}--(0,3.26);
 \draw[ext](1.74,0)node[below]{$3$}--(1.74,.58)(1.74,2.68)--(1.74,3.26);
 \draw[ext](1.74,.58)..controls(.58,1.22)and(.58,2.04)..(1.74,2.68);
 \draw[usual](1.74,.58)..controls(2.90,1.22)and(2.90,2.04)..(1.74,2.68);
 \cwNodes{1.74/.58,1.74/2.68}}
 =[3]\,1_{3,3}.
\]
~~~

The next five blocks are

~~~latex
\begin{align*}
  G_{14}&=\begin{pmatrix}t&d&d&1\\ d&g&1&d\\d&1&t&d\\1&d&d&t\end{pmatrix},&
  G_{15}&=g\begin{pmatrix}t&d&0\\d&2t-1&g\\0&g&h\end{pmatrix},\\[3pt]
  G_{25}&=\begin{pmatrix}dg&g&0\\g&dg&g\\0&g&dh\end{pmatrix},&
  G_{27}&=\begin{pmatrix}tg&d^3&t\\d^3&tg&dg\\t&dg&th\end{pmatrix},\\[3pt]
  G_{37}&=\begin{pmatrix}gh&d^3&1\\d^3&d^6&dg^2\\1&dg^2&gh\end{pmatrix}.
\end{align*}
~~~

For $G_{17}$ use (13H.4) on $Y$. The isomorphism $Y\simeq X_1$ need not preserve a dot product, but applying it and its inverse on opposite sides preserves the rank of the composition pairing.

At a switch the merge and split give the following coefficient.

~~~latex
\[
 \cw[.65]{\draw[ext](0,0)node[below]{$I_j$}to[out=90,in=215](.98,.85)
 (1.96,0)node[below]{$C$}to[out=90,in=-35](.98,.85)
 (.98,.85)--(.98,1.64)
 (.98,1.64)to[out=145,in=270](0,2.49)node[above]{$C'$}
 (.98,1.64)to[out=35,in=270](1.96,2.49)node[above]{$I'_j$};
 \cwNodes{.98/.85,.98/1.64}}
 \quad\leadsto\quad
 \begin{cases}
 v^{-|C||I_j|}(-v)^{\TAinv(I_j,C)+\TAinv(C',I'_j)}
       & I_j\sqcup C=C'\sqcup I'_j,\\
 0&\text{otherwise}.
 \end{cases}
\]
~~~

Write $I_i$ for the old sets, $T$ for the next input. Start with coefficient one.

**(a)** Sum over ordered partitions $T=\bigsqcup T_i$ of the sizes $k_i$ of the strip. Multiply by

$$
v^{-\sum_{i<j} k_i k_j}(-v)^{\sum_{i<j}\operatorname{inv}(T_i,T_j)} .
$$

**(b)** For $i$ increasing with $k_i>0$ set $C=T_i$. Run $j$ from the last old column down to $i+1$. Sum over the switch above with $|C'|=|C|$, replacing $C,I_j$ by $C',I'_j$ on each branch.

**(c)** At $i$ discard overlaps and multiply by $(-v)^{\operatorname{inv}(I_i,C)}$, replacing $I_i$ by the union. Use an empty set for a new column. Continue to the next piece and then the next step.

**(d)** Sum the coefficients landing on the top tensor for each input of the target weight. Take the row products of (13B.4).

These are (10B.4) and (10B.5). All sums are in $\mathbb{Z}[v,v^{-1}]$.

The determinants of the five larger displayed matrices are

$$
\begin{array}{c|ccccc}
 ij&14&15&25&27&37\\\hline
 \det G_{ij}&g^2 f&t g^4 j_0&d g^3 j_0&t^2 f^2&t h f^2.
\end{array}
$$

Determine the first zero among $d,g,dh,f,dg j_0$ in that order. If there is none, $R=B$. Otherwise start with $B$ and change exactly the following entries to obtain $R$. We list the rank substitutions as $ij\mapsto R_{ij}$.

~~~latex
\begin{center}
\small
\begin{tabular}{@{}cl@{}}
\toprule
$\ell$&Substitutions\\\midrule
$2$&$12,13,17,26,27,35,36,47,57,67\mapsto0$\\
   &$15,25\mapsto2,\quad16\mapsto1,\quad37\mapsto 2-\mathbf1_{\operatorname{char} k=3}$\\[2pt]
$3$&$15,16,26,35,36,45,46\mapsto0,\quad14\mapsto2,\quad24,25,34\mapsto1$\\
$4$&$16\mapsto1,\quad17\mapsto3,\quad37\mapsto2$\\
$5$&$14\mapsto3,\quad17,27,37,47\mapsto1$\\
$6$&$15,25\mapsto2$\\
\bottomrule
\end{tabular}
\end{center}
~~~

For instance $g=0$ makes rows one, three and four of $G_{14}$ proportional, with row two independent. At $f=0$ its minor on rows $1,2,3$ and columns $2,3,4$ is $-g^2\ne0$. In the same case $g^2=t$ and $gh=1$ make $G_{27},G_{37}$ rank one. For $G_{15},G_{25}$ substitute $d=0$ or $g=0$ directly. At $j_0=0$ with $dg\ne0$ the upper left two-by-two minors are nonzero. In $G_{37}$ at $h=0$ with $d\ne0$ the principal minor on indices $1,3$ is $-1$.

At $d=0$ the matrix $G_{37}$ becomes

**(13I.4)**

$$
\begin{pmatrix}2&0&1\\0&0&0\\1&0&2\end{pmatrix}.
$$

The principal minor on indices $1,3$ is $4-1=3$. In characteristic three the first and third rows sum to zero, accounting for the repeated $7$ in the table. Substituting the ranks into (13I.1) and subtracting the known rows gives the stated characters.

∎

#### Example 13I.5 (Two fields with $\ell=2$)

Take $q^2=-1$, with $q=2$ over $\mathbb{F}_5$ and $q=u$ over $\mathbb{F}_9=\mathbb{F}_3[u]/(u^2+1)$. In both fields $[2]=0$. The multiplicity of $D\otimes W_2$ in $W_2^{\otimes3}$ is the rank $m$ of (13I.4), respectively two and one. Thus

$$
W_2^{\otimes3}\cong T_3\oplus 2T_4\oplus m T_7,\qquad
     \operatorname{ch} T_3=\chi_3+\chi_5+\chi_6+(3-m)\chi_7.
$$

The path count and determinant agree in the two fields. One copy of $\chi_7$ has moved into $\operatorname{ch} T_3$.

#### Exercise 13I.6

At $\ell=2$ compute the dimension of $T(3,3)$ for the two characteristics in the last example. One can do this with no Weyl dimension formula. The dimensions of $X_3,X_4,X_5,X_6,X_7$ are $216,96,16,16,6$. Use the rows of $B$ starting at the bottom. The answers for the two fields in order are $76$ and $82$.

**Two entries of $G_{37}$ by hand.**
In $G_{37}$ let $A=m_{2,2}\otimes1_2$ be the third path and $B=A(1_2\otimes s_{2,2}m_{2,2})$ the first. The two entries of interest are

~~~latex
\[
 AA^*=
 \cw{\draw[det](0,0)node[below]{$4$}--(0,.5)(0,2.36)--(0,2.86);
   \draw[ext](0,.5)..controls(-1.05,1.06)and(-1.05,1.8)..(0,2.36)
   (0,.5)..controls(1.05,1.06)and(1.05,1.8)..(0,2.36);
   \draw[ext](1.66,0)node[below]{$2$}--(1.66,2.86);\cwNodes{0/.5,0/2.36}}
 =\TAbs42 1_{4,2},\qquad
 BA^*=
 \cw{\draw[det](0,0)node[below]{$4$}--(0,.5)(0,2.85)--(0,3.35);
  \draw[ext](0,.5)..controls(-.94,1.03)and(-.94,2.32)..(0,2.85);
  \draw[ext](0,.5)to[out=30,in=210](1.57,1.27)(1.57,2.08)to[out=150,in=-30](0,2.85);
  \draw[ext](1.57,0)node[below]{$2$}--(1.57,1.27)(1.57,2.08)--(1.57,3.35);
  \draw[det](1.57,1.27)--(1.57,2.08)node[midway,right]{$4$};
  \cwNodes{0/.5,0/2.85,1.57/1.27,1.57/2.08}}
 =\TAE^{(2)}\TAF^{(2)}1_{4,2}=1_{4,2}.
\]
~~~

All green edges here have thickness two. In (S) every term except the one indexed by $2$ creates a $5$- or $6$-edge. Also `$BB^*=\TAbs42 BA^*$`. Now `$\TAbs42=gh=2$` when $d=0$.

## Lecture 14. Four, five or six?

*Two web categories for the rank two symplectic group*

The natural module $\mathsf{V}$ for $\mathrm{Sp}_4$ has dimension four. Which module should we put on the green edge? The numbers below are dimensions.

~~~latex
\[
 \picqt[.93]{
 \draw[usual](-.55,0) .. controls (-.55,.43) and (-.27,.52) .. (0,.65) .. controls (.27,.52) and (.55,.43) .. (.55,0);\byJunction{0}{.65}
 \draw[ext](0,.65)--(0,1.72);
 \node[below]at(-.55,0){$4$};\node[below]at(.55,0){$4$};
 \node[above,darkspinach]at(0,1.72){$5$};
 \node at(2.1,.86){or};
 \begin{scope}[xshift=4.2cm]
 \draw[usual](-.55,0) .. controls (-.55,.43) and (-.27,.52) .. (0,.65) .. controls (.27,.52) and (.55,.43) .. (.55,0);\byJunction{0}{.65}
 \draw[ext](0,.65)--(0,1.72);
 \node[below]at(-.55,0){$4$};\node[below]at(.55,0){$4$};
 \node[above,darkspinach]at(0,1.72){$6$};
 \end{scope}
 \node at(6.3,.86){?};
 \begin{scope}[xshift=8.4cm]
 \draw[ext](0,0)--(0,.65)(0,1.07)--(0,1.72);
 \foreach \y in {.65,1.07}\fill[darkorchid](0,\y)circle(2.8pt);
 \node[right]at(.24,.86){$\one$};
 \node[below,darkspinach]at(0,0){$6$};\node[above,darkspinach]at(0,1.72){$6$};
 \end{scope}}
\]
~~~

The second fundamental Weyl module $\mathsf{W}$ has dimension five, the full exterior square $\mathsf{L}$ dimension six. The difference is a copy of the trivial module. Whether it splits off is another matter.

Put $h=[2]_v=v+v^{-1}$. On a green edge labelled by $\mathsf{L}$, a dot starting a strand denotes $z\colon\mathbf{1}\to\mathsf{L}$ and a dot ending it denotes $\tau\colon\mathsf{L}\to\mathbf{1}$. Since $\tau z=h$, stacking gives

~~~latex
\[
 \picqt[.65]{\draw[ext](0,0)--(0,.48)(0,.97)--(0,1.96)(0,2.45)--(0,2.93);
 \foreach \y in {.48,.97,1.96,2.45}{\byEnd{0}{\y}}}
 =\picqt[.65]{\draw[ext](0,0)--(0,1);\byEnd{0}{0}\byEnd{0}{1}}
 \ \byDD=h\,\byDD,\qquad
 \underbrace{\byStick{ext}-\dfrac1h\,\byDD}_{\text{projector onto }\byW}\quad(h\text{ invertible}).
\]
~~~

At $q=\mathrm i$ over $\mathbb{C}$, $z\tau$ is nonzero and squares to zero. We give local relations for $\mathsf{W}$ when $h$ is invertible and an integral double ladder basis using $\mathsf{L}$.

### 14A. The fundamental spider for $\mathrm{Sp}_4$

The short and long roots are $\alpha_s=\varepsilon_1-\varepsilon_2$, $\alpha_t=2\varepsilon_2$, with parameters $v,v^2$. Write $(r,s)=r\varepsilon_1+s(\varepsilon_1+\varepsilon_2)$ in fundamental coordinates. Put $\mathbb{A}=\mathbb{Z}[v,v^{-1}]$, $g=v^3+v^{-3}$.

#### Definition 14A.1 ($\mathbf{Web}_5$)

**Objects.** The objects are words in $\mathsf{V}$ (thin) and $\mathsf{W}$ (green). The tensor product is concatenation, with unit the empty word $\mathbf{1}$. The coefficient ring is $\mathbb{A}[h^{-1}]$.

**Generators.** Morphisms are linear combinations of unoriented planar diagrams up to isotopy relative to the boundary. The generators are the two bends of each colour and one trivalent vertex in all rotations.

~~~latex
\[
 \byCap{usual}\quad\byCup{usual}\qquad\byCap{ext}\quad\byCup{ext}
 \qquad p=\byMerge\quad i=\bySplit .
\]
~~~

**Relations.** Take the quotient by the tensor ideal generated by the following six relations and their rotations.

~~~latex
\[
 \byLoop{usual}=-gh,\qquad
 \byLoop{ext}=g[5]_v/h,\qquad
 \byTad
 =0,\qquad
 \byLens=-h\,\byStick{ext}.
\]
~~~

~~~latex
\[
 \picqt[.75]{
 \draw[ext](0,0)--(0,.39)(-.77,1.56)--(-.77,2)(.77,1.56)--(.77,2);
 \draw[usual](0,.39) .. controls (-.62,.52) and (-1.14,.81) .. (-.77,1.56)
 --(.77,1.56) .. controls (1.14,.81) and (.62,.52) .. (0,.39);
 \byJunction{0}{.39}\byJunction{-.77}{1.56}\byJunction{.77}{1.56}}
 =0,\qquad
 \picqt[.62]{\draw[usual](0,0)--(0,1.64)(1.12,0)--(1.12,1.64);\draw[ext](0,.82)--(1.12,.82);\byJunction{0}{.82}\byJunction{1.12}{.82}}
 =\frac1h\,\byIdPair +\byForkPair-\frac1h\,\byUD{usual}.
\]
~~~

**Evaluation.** Take the fundamental modules of weights $(1,0),(0,1)$ in that order. The forms, inverse cups and forks are given in Section 14C. The thin circle is often written $-[6][2]/[3]$. Cancel $[3]$ *before* substituting a third root.

#### Theorem 14A.2

Let $k$ be a field and $q\in k^\times$ with $[2]_q\ne0$. The evaluation functor is fully faithful and induces an equivalence

$$
\operatorname{Kar}^{\oplus}(\mathbf{Web}_{5,k})\simeq\mathbf{Tilt}_q(\mathrm{Sp}_4).
$$

Every word is a retract of a word in $\mathsf{V}$ alone. Indeed, the digon and the loop at a trivalent vertex give

~~~latex
\[
 \picqt[.63]{\draw[usual](0,0)--(.56,.43)--(1.12,0)(0,2.65)--(.56,2.22)--(1.12,2.65);
 \draw[ext](.56,.43)--(.56,.82)(.56,1.83)--(.56,2.22);
 \draw[usual](.56,.82)..controls(-.2,1.13)and(-.2,1.52)..(.56,1.83)..controls(1.32,1.52)and(1.32,1.13)..(.56,.82);
 \foreach\y in {.43,.82,1.83,2.22}{\byJunction{.56}{\y}}}
 =-h\,\byForkPair,\qquad
 \byUD{usual}\,\circ\,\byForkPair=0,\qquad
 \byForkPair\,\circ\,\byUD{usual}=0 .
\]
~~~

Since $pi=-h\,1_{\mathsf{W}}$, the maps $i$ and $-p/h$ exhibit $\mathsf{W}$ as the image of the idempotent $-ip/h$ on $\mathsf{V}\mathsf{V}$.

### 14B. The actions on the natural module and its exterior square

Use bases $a,b,c,d$ of $\mathsf{V}$ and $A,B,X,Y,D,H$ of $\mathsf{L}$. The labels below the vectors give their weights. The arrows point in the direction of lowering. On $\mathsf{V}$ all coefficients are one in both directions.

~~~latex
\[
 \picqt[1]{
 \foreach \x/\letter/\w in {0/a/{1,0},2.5/b/{-1,1},5/c/{1,-1},7.5/d/{-1,0}}{
 \node[circle,draw,minimum size=.76cm,fill=cream](\letter)at(\x,0){$\letter$};
 \node[below]at(\x,-.47){$(\w)$};}
 \foreach \x/\y/\lab in {a/b/s,b/c/t,c/d/s}
 \draw[usual,->](\x)--node[above]{$F_\lab$}(\y);}
\]
~~~

~~~latex
\[
 \picqt[1]{
 \foreach \x/\letter/\w in {0/A/{0,1},2.1/B/{2,-1},6.9/D/{-2,1},9/H/{0,-1}}{
 \node[circle,draw=darkspinach,minimum size=.76cm,fill=spinach!10](\letter)at(\x,0){$\letter$};
 \node[below]at(\x,-.48){$(\w)$};}
 \foreach \y/\letter in {.76/X,-.76/Y}
 \node[circle,draw=darkspinach,minimum size=.72cm,fill=spinach!10](\letter)at(4.5,\y){$\letter$};
 \node at(4.5,0){\small $(0,0)$};
 \foreach \x/\y in {A/B,D/H}\draw[ext,->](\x)--node[above]{$F_t$}(\y);
 \foreach \x/\y/\u in {B/X/1,X/D/v}\draw[ext,->](\x)--node[above]{$\u$}(\y);
 \foreach \x/\y/\u in {B/Y/v^{-1},Y/D/1}\draw[ext,->](\x)--node[below]{$\u$}(\y);}
\]
~~~

The four middle arrows are $F_s$. For $E_s$ read the diagram from right to left, keeping the coefficients in the same order of travel. With $C=X+v^{-1}Y$ this gives

$$
\begin{array}{c|cccc}
       & B& X& Y& D\\ \hline
 F_s & C& vD&D&0\\
 E_s & 0& vB&B&C
 \end{array}
 \qquad F_s^{(2)}B=D,\qquad E_s^{(2)}D=B .
$$

The $t$-arrows reverse with coefficient one. Unlisted positive divided powers are zero. The two toral generators have eigenvalues $v^r,v^{2s}$ in weight $(r,s)$.

#### Lemma 14B.1

These formulas define $\mathbb{A}$-lattices for the divided-power quantum group. After specialisation to a field $k$, $\mathsf{V}\simeq\Delta_q(\omega _1)$ and there is a short exact sequence

~~~latex
\[
 0\longrightarrow\Delta_q(\omega _2)
   \longrightarrow\byL\xrightarrow{\ \tau\ } k\longrightarrow 0,
 \qquad \tau(X)=q^{-1},\quad \tau(Y)=-1 .
\]
~~~

The map $\tau$ vanishes on the other basis vectors. Both $\mathsf{V}$ and $\mathsf{L}$ are tilting modules.

**Proof.**

Over $\mathbb{Q}(v)$ the $s$-strings in the diagram for $\mathsf{L}$ are the three-dimensional string on $B,C,D$ and the trivial one on $z=X-vY$. This gives the required commutator $[E_s,F_s]$. The mixed commutators vanish since no mixed two-step path in opposite directions survives. In the $t,t,s$ Serre relation even the middle path $t,s,t$ vanishes. In the $s,s,s,t$ relation every path vanishes. The same checks apply to $\mathsf{V}$. The displayed divided powers preserve both lattices.

The highest vector $A$ generates precisely the free span of $A,B,C,D,H$, with basis given by successive lowering, using $F_s^{(2)}$ for the jump from $B$ to $D$. This is the highest weight lattice of weight $\omega _2$ since the generic module it generates is simple. Indeed its five distinct weights are connected in both directions. The quotient is free of rank one via $\tau$. The same argument for $a$ gives the first assertion about $\mathsf{V}$.

For the dual filtrations use the two diagonal forms

**(14B.2)**

~~~latex
\begin{equation}\label{by:forms}
 \byN_{\byV}=\operatorname{diag}(1,v,v^3,v^4),\qquad
 \byN_{\byL}=\operatorname{diag}(1,v^2,v^3,v^3,v^4,v^6).
\end{equation}
~~~

For either form $E_i^\dagger=K_iF_i$ and $K_i^\dagger=K_i$. For example $(E_sX,B)=v^3=(X,K_s F_sB)$. These identities extend to divided powers by checking generically. The forms are perfect and $\sigma$-contravariant as in Lemma 2H.4. Dualising supplies the other flags.

∎

On tensor products $(E_i\otimes1+K_i\otimes E_i)^\dagger=K_iF_i\otimes1+K_i\otimes K_iF_i=\Delta(K_iF_i)$. Thus $\dagger$ is weighted transposition, with scalars unchanged. For the scalar factors in horizontal reflection see Definition 14C.1.

#### Corollary 14B.3

The sequence in Lemma 14B.1 splits if and only if $[2]_q\ne0$. In this case $\mathsf{L}\simeq\mathsf{W}\oplus k$, where $\mathsf{W}=\Delta_q(\omega_2)$. If $[2]_q=0$, then $\mathsf{L}\simeq T_q(\omega_2)$.

**Proof.**

On the zero weight space with basis $X,Y$ the invariants form the kernel of $(q,1)$, spanned by $z=X-qY$. The composite is

~~~latex
\[
  k\ \xrightarrow{\quad z\quad}\ \byL\ \xrightarrow{\quad\tau\quad}\ k,
  \qquad
  \underbrace{\picqt[.72]{\draw[ext](0,0)--(0,1.27);
    \byEnd00\byEnd{0}{1.27}}}_{\tau z}=q^{-1}+q .
\]
~~~

By the Weyl filtration and the Hom formula, $z$ and $\tau$ span the respective Hom spaces. A trivial summand therefore exists precisely when $[2]_q\ne0$. It is the only possible additional summand by the Weyl filtration.

∎

### 14C. The tensors at a vertex

For $\mathbf{Web}_6$ the green edge denotes $\mathsf{L}$. We specify the four generating maps and their adjoints now, and the relations in Section 14G.

~~~latex
\[
 \underbrace{\byMerge}_{m\colon\byV\byV\to\byL}
 \qquad
 \underbrace{\byCap{usual}}_{\beta\colon\byV\byV\to\one}
 \qquad
 \underbrace{\byCap{ext}}_{\gamma\colon\byL\byL\to\one}
 \qquad
 \underbrace{\byDot{1}}_{\tau\colon\byL\to\one}
\]
~~~

Disjoint generators commute. Reflection in a horizontal line gives the adjoint up to the scalars below. Arbitrary rotations of a vertex are not allowed.

#### Definition 14C.1

Use $\tau$ from Lemma 14B.1 and write $ab=a\otimes b$, and similarly for other basis vectors. The row and column of the following table specify the first and second input of $m$, respectively.

$$
\begin{array}{c|rrrr}
 m& a& b& c& d\\ \hline
 a&0&A&B&X\\
 b&-vA&0&Y&D\\
 c&-vB&-v^2Y&0&H\\
 d&-v^2 X+(v^3-v)Y&-vD&-vH&0 .
\end{array}
$$

The caps $b_{\mathsf{V}}=\beta$ and $b_{\mathsf{L}}=\gamma$ have nonzero entries

~~~latex
\[
 \begin{array}{c|rrrr}
         &ad&bc&cb&da\\ \hline
 \beta   &1&-v&v^3&-v^4
 \end{array}
 \qquad
 \begin{array}{c|rrrrrr}
         &AH&BD&XX&YY&DB&HA\\ \hline
 \gamma &1&-v^2&v^3&v^3&-v^4&v^6
 \end{array}
\]
~~~

The adjoints are taken with respect to (14B.2). The reflected generators are normalised by

~~~latex
\[
 \bySplit=m^\dagger,\quad
 \byCup{usual}=c_{\byV}=-\beta^\dagger,\quad
 \byCup{ext}=c_{\byL}=\gamma^\dagger,\quad
 \byDot{0}=z=v^4\tau^\dagger .
\]
~~~

In particular $\tau z=h$.

The cups invert the caps. For input $b$ on the left, only the term $cb$ contributes.

~~~latex
\[
 \byCup{usual}=-v^{-4}ad+v^{-3}bc-v^{-1}cb+da,\qquad
 \picqt[.83]{\draw[usual](0,0)node[below]{$b$}--(0,1)arc(180:0:.38)--(.76,.63)arc(180:360:.38)--(1.52,1.64);
 \node[right]at(.76,.81){$\scriptstyle c$};}
 =(-v^{-1})(-v)\,b=b .
\]
~~~

#### Lemma 14C.2

The maps $m,\beta,\gamma,\tau$ and their adjoints are intertwiners over $\mathbb{A}$.

**Proof.**

For example, $F_sm$ and $m(F_s\otimes K_s^{-1}+1\otimes F_s)$ have the common table

$$
\begin{pmatrix}
 0&0&C&vD\\0&0&D&0\\-vC&-v^2D&0&0\\-vD&0&0&0
 \end{pmatrix}.
$$

For $F_t$ the only nonzero entries are $ab,ba,bd,db$, with values $B,-vB,H,-vH$. For $E_s$ the nonzero entries are $ad,bc,cb,da,bd,db$, giving $vB,B,-v^2 B,-vB,C,-vC$. For $E_t$ use $ac,ca,cd,dc$, giving $A,-vA,D,-vD$. For example

$$
m\Delta(E_s)(da)=m(ca)=-vB
     =-v^3 B+(v^3-v)B .
$$

For a cap with matrix $J$, check $E_i^{\mathsf t}J+K_i^{\mathsf t}JE_i=0$ and $F_i^{\mathsf t}JK_i^{-1}+JF_i=0$. In the diamond the two required rows on $X,Y$ are proportional to $(v,1)$, since $\gamma(C,X)=v^3$ and $\gamma(C,Y)=v^2$. On the outer arrows the identities reduce to ratios of consecutive entries. The dot was checked in Lemma 14B.1. All maps preserve weights. Check divided powers by passing to $\mathbb{Q}(v)$ and back inside the free lattices. The observation after (14B.2) takes care of adjoints.

∎

**The five-dimensional summand.**
Over $\mathbb{A}[h^{-1}]$ set $e=1-z\tau/h$. Its image is the span of $A,B,C,D,H$. The evaluation of Definition 14A.1 uses $\beta,\gamma|_{\mathsf{W}\mathsf{W}}$ and their inverse cups. Its forks are

~~~latex
\[
       i=m^\dagger|_{\byW},\qquad p=-e\,m .
\]
~~~

Indeed $i(A)=v^{-1}ab-ba$ and $p(ab)=-A$. On the zero weight space $\gamma(C,C)=v^2 h$ and

$$
i(C)=v^{-1}ad+v^{-2}bc-cb-v^{-1}da,\qquad
 p(ad)=-vC/h,\quad p(bc)=-C/h .
$$

This gives the minus sign in the digon relation. The vertex for $\mathsf{W}$ can be rotated freely, unlike the one for $\mathsf{L}$.

#### Calculation 14C.3

For the green edge $\mathsf{L}$ the following relations hold over $\mathbb{A}$.

~~~latex
\[
 \byLens=h\,\byStick{ext}+v^2(v^2-1)\,\byDD,\qquad
 \byTad=(1+v^6)\,\byDot{1}.
\]
~~~

The loop at the vertex, $\beta m^\dagger$, takes $X,Y$ to $v^{-1}+v^5,-1-v^6$. The digon $mm^\dagger$ acts by $h$ on $A,B,D,H$. On $X,Y$ its difference from $h\,1_{\mathsf{L}}$ factors as

$$
v^2(v^2-1)\binom{1}{-v}\begin{pmatrix}v^{-1}&-1\end{pmatrix}.
$$

Thus at $q=\mathrm i$ over $\mathbb{C}$ the digon is a nonzero multiple of $z\tau$.

### 14D. Mixed crossings

A map can be invertible on the highest weight line and singular on the next weight space.

#### Definition 14D.1

Let $d_m=m^\dagger$ and define

~~~latex
\[
 I=(m\otimes1)(1\otimes d_m)\colon\byV\byL\longrightarrow\byL\byV .
\]
~~~

Thus

~~~latex
\[
 I=\picqt[.92]{
 \draw[usual](0,0)--(.5,1.45)--(1.5,.63)--(2,2.08);
 \draw[ext](.5,1.45)--(.5,2.08)(1.5,.63)--(1.5,0);\byJunction{.5}{1.45}\byJunction{1.5}{.63}}
 \qquad\qquad
 I(aA)=-Aa.
\]
~~~

The reflection of this diagram in a horizontal line represents $I^\dagger$.

#### Observation 14D.2

In the ordered product bases the map $I$ has determinant $(v^4+1)^4$.

**Proof.**

Group the basis vectors by weight. The weights $w(\omega _1+\omega _2)$ in the Weyl orbit each occur once, the weights $w\omega _1$ four times. Relative to the ordinary flip, $I$ acts by $-1$ on the eight one-dimensional weight spaces. At weight $\omega_1$ its matrix in columns $aX,aY,bB,cA$ and rows $Xa,Ya,Bb,Ac$ is

$$
\begin{pmatrix}
 -v& v^2-1&0&0\\
 0&0&-1&v^2\\
 0&-v&0&-1\\
 0&v^{-1}&-1&0
 \end{pmatrix}.
$$

Each of the four blocks has determinant $-(v^4+1)$ with rows ordered by the flip of the columns. This completes the computation, taking into account the sign $(-1)^{\binom42\binom62}=1$ of the flip.

∎

At $q=1$ the determinant is $16$. At a primitive eighth root over $\mathbb{C}$ it vanishes although $[2]_q\ne0$. To construct invertible crossings, use four maps factoring the correction through copies of $\mathsf{V}$.

~~~latex
\[
\begin{array}{c@{\qquad}c@{\qquad}c@{\qquad}c}
 \picqt[.78]{\draw[usual](0,0)--(0,1.4);\draw[ext](1,0)--(1,.77);\fill[darkorchid](1,.77)circle(3pt);}
 &
 \picqt[.78]{\draw[usual](0,0)--(0,.77)arc(180:0:.36)--(1.14,.45)--(1.72,1.4);
 \draw[ext](1.14,0)--(1.14,.45);\byJunction{1.14}{0.45}}
 &
 \picqt[.78]{\draw[usual](1,0)--(1,1.4);\draw[ext](0,1.4)--(0,.63);\fill[darkorchid](0,.63)circle(3pt);}
 &
 \picqt[.78]{\draw[usual](0,0)--(.58,.95)--(1,.63)arc(180:360:.36)--(1.72,1.4);
 \draw[ext](.58,.95)--(.58,1.4);\node at(1.37,.65){$\scriptstyle-$};\byJunction{0.58}{0.95}}
 \\[4pt]
 T=1\otimes\tau&B_0=(\beta\otimes1)(1\otimes d_m)&
 U_0=z\otimes1&C_0=(m\otimes1)(1\otimes\beta^\dagger).
\end{array}
\]
~~~

The minus sign on the last cup gives $\beta^\dagger$. Write $P=\binom{T}{B_0}$ and $S=(U_0\ \ C_0)$. A scalar matrix between $S$ and $P$ acts on $\mathsf{V}\oplus\mathsf{V}$.

#### Proposition 14D.3 (Two mixed crossings)

Set

$$
\begin{split}
 X_-&=-v^{-1}I+(U_0+v^2 C_0)(vT+v^{-1}B_0),\\
 X_+&=-v I+S\begin{pmatrix}v&v^{-1}\\v^3&v^{-1}\end{pmatrix}P .
 \end{split}
$$

Then $X_\pm\colon\mathsf{V}\mathsf{L}\to\mathsf{L}\mathsf{V}$ are isomorphisms over $\mathbb{A}$, with $X_\pm^{-1}=X_\mp^\dagger$ and $X_\pm(aA)=v^{\pm1}Aa$. The map $X_-+v^{-1}I$ factors through $\mathsf{V}$.

**Proof.**

Substitution in Definition 14C.1 gives

$$
\begin{array}{rl@{\qquad}rl}
 S^\dagger S&=\begin{pmatrix}v^4 h&-v^3\\-v^3&v^3+v+v^{-3}\end{pmatrix}=G,
 &S^\dagger I&=\begin{pmatrix}0&v^3\\v^5+v&v^{-1}\end{pmatrix}P=H_0 P,\\[8pt]
 I^\dagger I&=1+P^\dagger J P,
 &J&=\begin{pmatrix}v^7&v^3\\v^3&v\end{pmatrix}.
\end{array}
$$

It suffices to check $S^\dagger S$ on $a$ and $S^\dagger I$ on $aX,aY$. Indeed on these two inputs $P$ has matrix

**(14D.4)**

$$
\begin{pmatrix}v^{-1}&-1\\-v&v^2-1\end{pmatrix}
$$

of determinant $-v^{-1}$, and the generic space of maps $\mathsf{V}\mathsf{L}\to\mathsf{V}$ has dimension two. Check the third identity on the eight one-dimensional spaces and the four blocks of size four. For orthogonal bases $u_i,w_j$ of source and target, multiply entry $(j,i)$ by $(w_j,w_j)/(u_i,u_i)$ and transpose to obtain the adjoint.

Now let $M_-,M_+$ be the matrices between $S$ and $P$ in the two formulas, so the last row of $M_-$ is $(v^3,v)$. Multiply two by two matrices to get

$$
J-vH_0^{\mathsf t}M_- -v^{-1}M_+^{\mathsf t}H_0
            +M_+^{\mathsf t}G M_-=0 .
$$

This is $X_+^\dagger X_-=1$. A one-sided inverse for square matrices over $\mathbb{A}$ is a two-sided inverse. Take adjoints for the other assertion.

∎

**Resolving a crossing.**
In the six-dimensional convention put $Q_-=v^{-1}-d_m m$ and $Q_+=Q_-+(v-v^{-1})(1+\beta^\dagger\beta)$. Since the thin cup is $-\beta^\dagger$, we get

~~~latex
\[
 Q_-=\picqt[.68]{\ROneg}=v^{-1}\,\byIdPair-\byForkPair,\qquad
 \underbrace{\picqt[.68]{\ROpos}}_{Q_+}-\picqt[.68]{\ROneg}
 =(v-v^{-1})\left(\byIdPair-\byUD{usual}\right).
\]
~~~

The $Q_\pm$ are inverse braid operators. Sliding through a merge gives $X_\pm$.

**(14D.5)**

~~~latex
\begin{equation}\label{by:slide}
 \picqt[.96]{
 \draw[usual](0,0)--(2,2.4);
 \draw[usual](1,0)--(1.5,.53)--(2,0);
 \draw[ext,crossline](1.5,.53)--(0,2.4);
 \byJunction{1.5}{.53}}
 =
 \picqt[.96]{
 \draw[usual](0,0)--(2,2.4);
 \draw[usual,crossline](1,0)--(.12,1.36)--(.57,1.88);
 \draw[usual,crossline](2,0)--(1.02,1.36)--(.57,1.88);
 \draw[ext](.57,1.88)--(.57,2.4);\byJunction{.57}{1.88}}
 \qquad
 X_\pm(1\otimes m)=(m\otimes1)(1\otimes Q_\pm)(Q_\pm\otimes1).
\end{equation}
~~~

The picture gives the minus case. At $v=1$ both $Q$'s are flips. So are the $X$'s since $m$ is onto.
**The inverse.**
In this calculation only, abbreviate the fork pair by $M=d_m m$, the cap followed by a cup by $U=-\beta^\dagger\beta$. The merge table gives $\tau m=v^{-1}\beta$ and hence $d_m z=v^3\beta^\dagger$. For example, on $da$ the left side of the first formula is $-v-(v^3-v)=-v^3$. In pictures,

~~~latex
\[
 \picqt[.78]{\byY\byEnd{.56}{1.23}}=v^{-1}\byCap{usual},
 \qquad
 \picqt[.78]{\begin{scope}[yscale=-1]\byY\byEnd{.56}{1.23}\end{scope}}=-v^3\byCup{usual}.
\]
~~~

Apply Calculation 14C.3 to the middle digon. The two dots contribute $-v^2$.

~~~latex
\[
 \picqt[.71]{\byY
 \begin{scope}[yshift=3.46cm,yscale=-1]\byY\end{scope}
 
 \draw[usual](.56,1.23)..controls(-.18,1.57)and(-.18,1.89)..(.56,2.23)
 ..controls(1.30,1.68)and(1.30,1.22)..(.56,1.23);
 \byJunction{.56}{1.23}\byJunction{.56}{2.23}}
 =h\,\byForkPair+v^2(v^2-1)
 \picqt[.71]{\byY\byEnd{.56}{1.23}\begin{scope}[yshift=2.94cm,yscale=-1]\byY\byEnd{.56}{1.23}\end{scope}}
 =h\,\byForkPair-v^4(v^2-1)\,\byUD{usual}.
\]
~~~

Close the top fork instead. The loop at the vertex contributes $1+v^6$, the remaining dot $v^{-1}$. Thus $UM=(v^{-1}+v^5)U=MU$ by taking adjoints. We get

~~~latex
\[
 \picqt[.72]{
 \draw[usual](1,0)--(0,1)--(1,2);
 \draw[usual,crossline](0,0)--(1,1)--(0,2);}
 = Q_- Q_+
 =1+\big(-v^4(v^2-1)+(v-v^{-1})v^5\big)U
 =\byIdPair .
\]
~~~

**The slide.**
For $aab$ the two sides give

$$
\begin{array}{rl}
 aab\ \xrightarrow{1\otimes m}\ aA & \xrightarrow{X_-}\ v^{-1}Aa,\\
 aab\ \xrightarrow{Q_1}\ v^{-1}aab\
 \xrightarrow{Q_2}\ v^{-1}aba & \xrightarrow{m\otimes1}\ v^{-1}Aa .
 \end{array}
$$

In this example $Q_i$ denotes $Q_-$ acting on positions $i,i+1$ and we used $Q_-(aa)=v^{-1}aa$, $Q_-(ab)=ba$.

For the full check write $n_i,n_u$ for the diagonal entries of (14B.2) on thin and green letters. With output indices above and input indices below, we have

$$
(Q_-)^{ij}_{kl}=v^{-1}\delta_{ik}\delta_{jl}-\sum_u
 \frac{n_u m^u_{ij}m^u_{kl}}{n_i n_j},\qquad
 Q_+=Q_-+(v-v^{-1})\left(\delta_{ik}\delta_{jl}+\frac{\beta_{ij}\beta_{kl}}{n_i n_j}\right)_{ij,kl}.
$$

Multiplication gives $Q_+Q_-=1$. For either sign let $Q_i$ act by $Q=Q_\pm$ on positions $i,i+1$. Apply $Q_1$ by replacing $t_{abc}$ by $\sum_{xy}Q^{ab}_{xy}t_{xyc}$, and similarly for $Q_2$. On the $64$ inputs $t=ijk$, put $u=Q_2Q_1t$, $w=Q_1Q_2t$. Both $Q_1u-Q_2w$ and $(m\otimes1)u-X_\pm(i\otimes m(jk))$ have all coefficients zero.

### 14E. Paths for $\mathsf{V}$ and $\mathsf{L}$

Read a word $w$ from left to right. Start at $(0,0)$ and allow the following steps, staying in the dominant quadrant.

~~~latex
\[
\begin{array}{c|c|c}
 \text{letter}&\text{names}&\text{increments in fundamental coordinates}\\ \hline
 \byV&a,b,c,d&(1,0),\ (-1,1),\ (1,-1),\ (-1,0)\\
 \byL&A,B,0_1,0_2,D,H&(0,1),\ (2,-1),\ 0,\ 0,\ (-2,1),\ (0,-1)
\end{array}
\]
~~~

At $(r,s)$ always allow $0_1$. Allow $0_2$ just when $r>0$. Denote the set of paths ending at $\lambda$ by $\mathcal P_w(\lambda)$.

~~~latex
\[
 \picqt[.97]{
 \foreach \x/\r/\m in {0/0/1,4/1/2,8/2/2}{
 \begin{scope}[xshift=\x cm]
 \draw[gray!60,->](-.1,0)--(3.1,0);
 \draw[gray!60,->](0,-.12)--(0,2.6);
 \foreach \i in {0,...,4}\foreach \j in {0,1,2}\fill[black!45](.68*\i,\j)circle(1.15pt);
 \node[below]at(1.38,-.18){$r=\r$};
 \coordinate(p)at(.68*\r,1);
 \draw[ext,->](p)--(.68*\r,2);
 \draw[ext,->](p)--(.68*\r,0);
 \draw[ext,->](p)--(.68*\r+1.36,0);
 \ifnum\r>1\draw[ext,->](p)--(.68*\r-1.36,2);\fi
 \node[draw=darkorchid,fill=cream,circle,inner sep=1.7pt]at(p){$\m$};
 \end{scope}}}
\]
~~~

The arrows show the nonzero steps for $\mathsf{L}$ at $s=1$. The circled number counts the zero steps.

#### Lemma 14E.1

The number of paths in $\mathcal P_w(\lambda)$ equals the multiplicity of $\Delta_q(\lambda)$ in the Weyl flag of the evaluated word $w$.

**Proof.**

In the Weyl character formula for $(r,s)$ distribute the weights of the next letter over the alternating numerator. Their multiset is Weyl invariant, so a step $\mu$ contributes the formal Weyl character indexed by $(r,s)+\mu$. A coordinate $-1$ gives zero by the shifted wall rule. The only step beyond a wall is $(0,s)\mapsto(-2,s+1)$. The shifted short reflection returns this to $(0,s)$ with a minus sign, cancelling one zero step. Tensor products are tilting, so the coefficients count Weyl sections.

∎

#### Example 14E.2

The six paths for $\mathsf{L}\mathsf{L}$ are shown below. Read each path from left to right.

~~~latex
\[
\picqt[.84]{
  \node[box](o)at(0,0){$(0,0)$};
  \node[box](a)at(3.3,1.32){$(0,1)$};
  \node[box](b)at(3.3,-1.16){$(0,0)$};
  \foreach \j/\w/\h in {1/{0,2}/2.1,2/{2,0}/.7,3/{0,1}/-.7,4/{0,0}/-2.1}
   \node[box](t\j)at(9,\h){$(\w)$};
  \draw[ext,->](o)--node[above left]{$A$}(a);
  \draw[ext,->](o)--node[below left]{$0_1$}(b);
  \foreach \j/\lab in {1/A,2/B,3/{0_1},4/H}
   \draw[ext,->](a)--node[pos=.41,fill=white,inner sep=1.3pt]{$\lab$}(t\j);
  \draw[ext,->](b)--node[pos=.35,fill=white,inner sep=1.3pt]{$A$}(t3);
  \draw[ext,->](b)--node[pos=.35,fill=white,inner sep=1.3pt]{$0_1$}(t4);}
\]
~~~

Hence

~~~latex
\[
 \ch(\byL\byL)=\chi_{0,2}+\chi_{2,0}+2\chi_{0,1}+2\chi_{0,0},
 \qquad \dim\End(\byL\byL)=10,
\]
~~~

where $\chi_{r,s}$ is a Weyl character. As a check $14+10+2\cdot5+2=36$.

For $\lambda=(r,s)$ put $x_\lambda=x_{r,s}=\mathsf{V}^r\mathsf{L}^s$. Move the letters in the second column of the table to the right of $x_{r,s}$, append the incoming letter, apply the map and sort back into standard order. For sorting, fix a choice of mixed crossings or $I,I^\dagger$ and an order, for instance rightmost available letters first. Only the action on the highest weight line will matter. The last column evaluates the map on the highest vector of the old suffix tensored with the incoming basis vector.

~~~latex
\[
\begin{array}{c|c|c|c|c}
 \text{step}&\text{old suffix}&\text{new suffix}&\text{map on suffix}
 &\text{value}\\ \hline
 a&\varnothing&\byV&1&a\\
 b&\byV&\byL&m&A\\
 c&\byL&\byV&(1\otimes\beta)(d_m\otimes1)&-a\\
 d&\byV&\varnothing&\beta&1\\ \hline
 A&\varnothing&\byL&1&A\\
 B&\byL&\byV\byV&(1\otimes\beta\otimes1)(d_m\otimes d_m)&aa\\
 0_1&\varnothing&\varnothing&\tau&\text{row 1 of \eqref{by:twozero}}\\
 0_2&\byV&\byV&B_0&\text{row 2 of \eqref{by:twozero}, times }a\\
 D&\byV\byV&\byL&m(1\otimes B_0)&-A\\
 H&\byL&\varnothing&\gamma&1
\end{array}
\]
~~~

The four longer maps are

~~~latex
\[
 \picqt[.91]{
 \begin{scope}
 \draw[ext](.65,0)--(.65,.64);
 \draw[usual](0,1.86)--(.65,.64)--(1.13,.97)arc(180:0:.4)--(1.93,0);
\byJunction{0.65}{0.64}
 \node[below]at(1,-.18){$c$};
 \end{scope}
 \begin{scope}[xshift=3cm]
 \draw[ext](.53,0)--(.53,.65)(2.17,0)--(2.17,.65);
 \draw[usual](0,1.86)--(.53,.65)--(.95,.98)arc(180:0:.4)--(2.17,.65)--(2.7,1.86);
 \byJunction{.53}{.65}\byJunction{2.17}{.65}
 \node[below]at(1.35,-.18){$B$};
 \end{scope}
 \begin{scope}[xshift=6.8cm]
 \draw[usual](0,0)--(0,.94)arc(180:0:.37)--(1.18,.61)--(1.75,1.86);
 \draw[ext](1.18,0)--(1.18,.61);
\byJunction{1.18}{0.61}
 \node[below]at(.88,-.18){$0_2$};
 \end{scope}
 \begin{scope}[xshift=9.5cm]
 \draw[usual](0,0)--(1,1.47)--(2.42,.99)--(2.05,.44)--(1.6,.67)arc(0:180:.35)--(.9,0);
 \draw[ext](1,1.47)--(1,1.86)(2.05,0)--(2.05,.44);
 \byJunction{1}{1.47}\byJunction{2.05}{.44}
 \node[below]at(1,-.18){$D$};
 \end{scope}}
\]
~~~

For $c$ pair the second leg of $d_m(A)=v^{-1}ab-ba$ with $c$ to get $v^{-1}(-v)a=-a$. For $B$ the inner pair of $d_m(A)d_m(B)$ must be $bc$, giving $aa$. For $D$ use $B_0(aD)=-b$, then merge with the remaining $a$.

#### Definition 14E.3

For $P\in\mathcal P_w(\lambda)$ let $l_P\colon w\to x_\lambda$ be the composite of its step maps. For $R\in\mathcal P_u(\lambda)$ the associated double ladder is

$$
b_{RP}=l_R^\dagger l_P\colon w\longrightarrow u.
$$

The empty path on the empty word gives the identity of $\mathbf{1}$.

#### Example 14E.4

The paths for $\mathsf{V}\mathsf{L}$ end at $(1,1)$ once and at $(1,0)$ twice. Stack the two lower paths in all four ways. With the identity this gives

~~~latex
\[
 \underbrace{\picqt[.68]{\draw[usual](0,0)--(0,3.1);\draw[ext](1.2,0)--(1.2,3.1);}}_{1}
 \qquad\underbrace{v^{-4}\,\byBoth00}_{T^\dagger T}
 \qquad\underbrace{v^{-4}\,\byBoth01}_{T^\dagger B_0}
 \qquad\underbrace{-\byBoth10}_{B_0^\dagger T}
 \qquad\underbrace{-\byBoth11}_{B_0^\dagger B_0} .
\]
~~~

The factors $v^{-4}$ come from the dots, the minus signs from the cups.

### 14F. A minor with unit determinant

To invert (14D.4) change the test vectors of weight zero to

$$
Z_1=(v-v^3)X-v^2Y,\qquad
              Z_2=-vX-Y.
$$

This change of basis has determinant $-v$. We have $\tau(Z_i)=\delta_{1i}$ and $B_0(aZ_i)=\delta_{2i}a$.

For a path $P$ write $t_P$ for the pure tensor given by its names, taking $Z_i$ for $0_i$. Order names for each letter from large to small by

$$
a>b>c>d,\qquad A>B>0_1>0_2>D>H .
$$

Order paths lexicographically from the left. Except for the two zeroes these are the dominance orders on the weights of the letters. For $x_{r,s}$ let $u_\lambda=a^r A^s$ be its highest vector.

#### Lemma 14F.1 (One-sided triangularity)

For paths $P,P'$ of the same word to the same endpoint,

$$
l_P(t_{P'})=\begin{cases}
 0&P'>P,\\
 \epsilon_P u_\lambda&P'=P
 \end{cases}
 \qquad\text{with }\epsilon_P\in\{\pm v^j\mid j\in\mathbb{Z}\}.
$$

**Proof.**

Along the common initial segment the last column of the table gives a unit multiple of the highest vector at each step. Sorting preserves this property, even for $I,I^\dagger$. If $P'$ first differs by a higher weight, the prescribed output has no such weight. If the weights agree at that step, the two paths use $0_1$ and $0_2$ in some order. Each row of (14D.4) kills the other test vector. This proves both assertions.

∎

For a linear map $f\colon w\to u$ and a pair of paths with common endpoint $\lambda$ consider the entry

$$
\mathcal E_{R,P}(f)=(t_R,f(t_P))_u .
$$

It is an $\mathbb{A}$-linear combination of ordinary matrix entries. We use test vectors on *both* sides so that one triangularity calculation suffices.

#### Proposition 14F.2

The square matrix with entries $\mathcal E_{R,P}(b_{R'P'})$, indexed by all pairs of paths with common endpoint, has determinant a unit in $\mathbb{A}$.

**Proof.**

An entry is

$$
\big(l_{R'}t_R,\ l_{P'}t_P\big)_{x_{\lambda'}} .
$$

It vanishes unless $\lambda\le\lambda'$, since the word on the right has top weight $\lambda'$ and we are testing in weight $\lambda$. Choose any linear extension of dominance, largest first. Within a common endpoint the highest line has norm one, so the diagonal block is a tensor product of two triangular matrices from Lemma 14F.1. Its diagonal entries are $\epsilon_R\epsilon_P$.

∎

**The smallest block with two zeroes.**
Test the four nonidentity pictures for $\mathsf{V}\mathsf{L}$ on $aZ_i$ at the bottom and $aZ_j$ at the top. Here are two columns.

~~~latex
\[
 \mathcal E_{j,i}\left(v^{-4}\,\byBoth01\right)
 =(T(aZ_j),B_0(aZ_i))=\delta_{j1}\delta_{i2},\qquad
 \mathcal E_{j,i}\left(-\byBoth11\right)
 =\delta_{j2}\delta_{i2}.
\]
~~~

The two others have $i=1$. The test on $aA$ sees only the identity. Thus the five by five matrix is
$\left(\begin{smallmatrix}1&0\\ *&1_4\end{smallmatrix}\right)$
with matching row and column orders. No division by $h$ is needed.

#### Theorem 14F.3 (Double ladder basis)

For any two words in $\mathsf{V},\mathsf{L}$ and any fixed choice of the allowed sorting maps, the evaluated double ladders form a basis of the space of intertwiners over $\mathbb{A}$ and after specialisation to any field.

**Proof.**

By Lemma 14E.1 and the Hom formula (Theorem 4B.3), over any field the dimension required is

$$
\sum_\lambda
            |\mathcal P_w(\lambda)|\,|\mathcal P_u(\lambda)|.
$$

This is the number of columns in Proposition 14F.2, proving the assertion over fields. For an integral intertwiner solve for its coefficients using the same matrix over $\mathbb{A}$. The difference vanishes over $\mathbb{Q}(v)$, hence over $\mathbb{A}$. No freeness assumption on the integral Hom space is needed.

∎

#### Remark 14F.4

Testing on the invariant vector $z$ instead would give $\tau(z)=h$, precisely the scalar that can vanish. The two weight-zero test vectors $Z_1,Z_2$ need not be invariant.

### 14G. A presentation of $\mathbf{Web}_6$

We use the unit determinant to straighten diagrams over $\mathbb{A}$, including after specialisation at $[2]_q=0$.

#### Algorithm 14G.1 (Straightening)

For any diagram $D\colon w\to u$ compute numbers $c_{RP}(D)$ in order of decreasing endpoint as follows.

**(a)** Put $D'=D$. Form the array $A_\lambda$ with entries $\mathcal E_{R,P}(D')$ at the current endpoint $\lambda$. Use only the four local tables, their adjoints, sums and products. Sum over the four or six basis vectors on each internal edge.

**(b)** Write $L_w(P,P')$ for the coefficient of $u_\lambda$ in $l_{P'}t_P$. Solve

$$
A_\lambda=L_u C_\lambda L_w^{\mathsf t}
$$

by triangular substitution. Its solutions $C_\lambda(R,P)$ are the desired $c_{RP}(D)$ at this endpoint.

**(c)** Subtract $\sum_{R,P} c_{RP}(D)b_{RP}$ at this endpoint from $D'$ and proceed to the next one.

Write $\mathcal N(D)$ for the total linear combination subtracted.

#### Definition 14G.2 ($\mathbf{Web}_6$)

**Objects.** Words in $\mathsf{V},\mathsf{L}$ over $\mathbb{A}$, with concatenation and empty word $\mathbf{1}$.

**Generators.** The eight generating morphisms are listed below. The last row reverses the arrows, with the indicated scalar factors.

~~~latex
\[
\begin{array}{cccc}
 \byV\byV\to\byL&\byV\byV\to\one&\byL\byL\to\one&\byL\to\one\\[5pt]
 \byMerge=m &\byCap{usual}=\beta& \byCap{ext}=\gamma&\byDot1=\tau\\[10pt]
 \bySplit=m^\dagger &\byCup{usual}=-\beta^\dagger&\byCup{ext}=\gamma^\dagger&\byDot0=v^4\tau^\dagger .
\end{array}
\]
~~~

Here $\dagger$ is formal and linear, and reverses composition. In the free strict linear monoidal category disjoint generators commute. No rotation relations are imposed.

**Relations.** Use $I,I^\dagger$ for sorting in Definition 14E.3, moving rightmost available letters first. For every word $w$, every pair $P,R$ of paths on $w,u$ ending at the same weight and every layer $G\colon u\to u'$ impose

$$
\boxed{\quad 1_w=\mathcal N(1_w),\qquad
             G\,b_{RP}=\mathcal N(G\,b_{RP}).\quad}
$$

A layer is one of the eight arrows with arbitrary identity strings on either side. Take the tensor ideal generated by these differences. The boundary length is unbounded.

**Evaluation.** Send $\mathsf{V},\mathsf{L}$ to the lattices of Section 14B, the arrows to Definition 14C.1 and $\dagger$ to weighted transpose.

#### Theorem 14G.3

Evaluation is fully faithful from $\mathbf{Web}_6$ to the category of tensor words in $\mathsf{V},\mathsf{L}$ over $\mathbb{A}$. For every field $k$ and $q\in k^\times$ it induces an equivalence

$$
\operatorname{Kar}^{\oplus}(\mathbf{Web}_{6,k})\simeq\mathbf{Tilt}_q(\mathrm{Sp}_4).
$$

**Proof.**

The relations hold by Theorem 14F.3 and Proposition 14F.2. Straighten the identity on the lower boundary and then apply the second relation one layer at a time. The resulting double ladders evaluate to a basis. Since $\mathsf{V},\mathsf{L}$ are tilting with highest weights $\omega_1,\omega_2$, each of multiplicity one, every indecomposable tilting occurs as the highest weight summand of a suitable word.

∎

**Comparing the two categories.**
For invertible $h$, the decomposition $\mathsf{L}\simeq\mathsf{W}\oplus\mathbf{1}$ has inclusions and projections

~~~latex
\[
  \byW\ \underset{e}{\overset{\mathrm{incl}}{\rightleftarrows}}\ \byL
  \ \underset{z}{\overset{\tau/h}{\rightleftarrows}}\ \one,
  \qquad
  e=\byStick{ext}-\frac1h\,\byDD,\qquad
  p=-em,\quad i=d_m|_{\byW}.
\]
~~~

#### Example 14G.4 (A straightening with no division)

Take $w=u=\mathsf{L}$. The endpoint $\omega_2$ contributes the identity and $0$ contributes $\tau^\dagger\tau=v^{-4}z\tau$. For $D=mm^\dagger$ the first coefficient is $h$. The next test gives

$$
(Z_1,(D-h)Z_1)=v^2(v^2-1)(Z_1,z)\tau(Z_1)=v^6(v^2-1),
$$

since $(Z_1,z)=v^4$. This is the coefficient of $\tau^\dagger\tau$ because $\tau Z_1=1$. Thus we recover Calculation 14C.3.

**Two green strands.**
The two paths $\mathsf{L}\mathsf{L}\to\mathbf{1}$ are $\gamma$ and $\tau\otimes\tau$. To calculate a product, close them with the cup and the two starting dots. Read rows as the upper halves.

~~~latex
\[
 \begin{pmatrix}
 \byLoop{ext}&
 \picqt[.59]{\draw[ext](0,0)--(0,.49)arc(180:0:.55)--(1.1,0);\byEnd00\byEnd{1.1}0}\\[11pt]
 \picqt[.59]{\draw[ext](0,1)--(0,.55)arc(180:360:.55)--(1.1,1);\byEnd01\byEnd{1.1}1}&
 \picqt[.59]{\foreach\x in {0,1.1}{\draw[ext](\x,0)--(\x,1);\byEnd{\x}0\byEnd{\x}1}}
 \end{pmatrix}
 =
 \begin{pmatrix}
 v^6+v^2+2+v^{-2}+v^{-6}&v^4h\\
 v^{-4}h&h^2
 \end{pmatrix}.
\]
~~~

For instance $\gamma(zz)=v^3(1+v^2)=v^4h$. At $h=0$ the off-diagonal entries vanish. The loop is then $-2$, so even here the characteristic matters.

#### Calculation 14G.5 (Splitting off copies of $\mathsf{V}$)

For the two maps $\mathsf{V}\mathsf{L}\to\mathsf{V}$ of Example 14E.4 the composition pairing is

~~~latex
\[
    \begin{pmatrix}T\\B_0\end{pmatrix}
        \begin{pmatrix}T^\dagger&B_0^\dagger\end{pmatrix}
    =
   \begin{pmatrix}
       v^{-4}h&-v^{-1}\\
       -v^{-1}&v^3+v+v^{-3}
   \end{pmatrix}\otimes1_{\byV}.
\]
~~~

Evaluate on $a$. For the lower left entry $T^\dagger a=v^{-4}az$ and $B_0(az)=-v^3a$, giving the projector

~~~latex
\[
 \picqt[.8]{\draw[usual](0,0)--(0,1.15)arc(180:0:.38)..controls (.76,.88) and (1,.74)..(1.2,.62)..controls(1.55,.84) and (1.75,1.17)..(1.75,1.82);
 \draw[ext](1.2,.28)--(1.2,.62);\byJunction{1.2}{.62}\byEnd{1.2}{.28}}
 =-v^3\,\byStick{usual},\qquad
 \left(\byBoth01\right)^2=-v^3\,\byBoth01,\qquad
 e_1=-v^{-3}\,\byBoth01 .
\]
~~~

Thus $e_1=-vT^\dagger B_0$ splits off a copy of $\mathsf{V}$ in every fibre. A second splits off precisely when $q^{-4}[5]_q$, the determinant of the pairing, is nonzero. Hence $\dim T_q(\omega_1+\omega_2)$ is $20$ at $[5]_q=0$ and $16$ otherwise. The determinant in (14D.4) remains $-q^{-1}$ in either case.

**The second projector.**
Write the preceding scalar matrix as $\left(\begin{smallmatrix}\alpha&b\\ b&c\end{smallmatrix}\right)$.
To remove the first summand, put

$$
f=(1-e_1)B_0^\dagger=B_0^\dagger+vc\,T^\dagger,
 \qquad g=T(1-e_1)=T+v\alpha B_0 .
$$

Thus $e_1 f=0=g e_1$. Stack the two remaining halves.

~~~latex
\[
 gf=(b-\alpha c/b)\,\byStick{usual}
 =v^{-3}[5]_v\,\byStick{usual}.
\]
~~~

In the other order we get

~~~latex
\[
 fg=-\byBoth10-v\alpha\,\byBoth11
     +v^{-3}c\,\byBoth00+v^{-2}\alpha c\,\byBoth01.
\]
~~~

In particular $fg\ne0$ over *every* field by the first coefficient. At $[5]_q=0$ its square is zero. Otherwise $q^3fg/[5]_q$ is a second projector, orthogonal to $e_1$.

#### Problem 14G.6

Find bounded local relations for $\mathbf{Web}_6$. First try deriving the slide (14D.5) and the products of Proposition 14D.3 by reducing pictures.

## Lecture 15. A symplectic exterior algebra

*Full exterior powers and fundamental Weyl modules*

For $\mathrm{Sp}_6$ over $\mathbb{F}_7$, the dimension of $T_q(\omega_2)$ depends on $q$. The two boxes below add and then remove a pair of exterior generators.

~~~latex
\[
 \picqt[.8]{\draw[ext](0,0)--(0,1.4);
 \node[ip,inner sep=1.5pt]at(0,0){$\scriptstyle +1$};
 \node[ip,inner sep=1.5pt]at(0,1.4){$\scriptstyle -1$};
 \node[right]at(.14,.7){$2$};}
 =[3]_q=
 \begin{cases}3&q=1,\\4+1+2=0&q=2,\end{cases}
 \qquad
 \dim T_q(\omega_2)=
 \begin{cases}14&q=1,\\15&q=2.\end{cases}
\]
~~~

In characteristic three even $q=1$ gives $15$. Three is a good prime for $C_3$.

A green $a$-edge stands for the full exterior power $\Lambda^a$. A box $+r$ adds $r$ pairs and $-r$ removes them. We omit edges of degree zero. For $\mathrm{Sp}_{2n}$ with $n\ge8$ we shall prove

~~~latex
\[
 \picqt[.86]{
 \draw[ext](0,0)--(0,3);
 \foreach \y/\a in {0/6,.75/2,1.5/4,2.25/2,3/8}
 \node[right]at(.28,\y){$\a$};
 \foreach \y/\a in {.375/{-2},1.125/{+1},1.875/{-1},2.625/{+3}}
 \node[ip,inner sep=2pt]at(0,\y){$\a$};
 \node at(2.6,1.5){$\displaystyle=\quad[n-2]$};
 \foreach \x/\a in {4.4/2,9/0}{
 \begin{scope}[xshift=\x cm]
 \ifnum\a=0 \draw[ext](0,0)--(0,.75)(0,2.25)--(0,3);
 \else \draw[ext](0,0)--(0,3);\fi
 \node[right]at(.12,0){$6$};
 \node[right]at(.12,3){$8$};
 \ifnum\a>0 \node[right]at(.12,1.5){$\a$};\fi
 \pgfmathtruncatemacro{\b}{(6-\a)/2}
 \pgfmathtruncatemacro{\c}{(8-\a)/2}
 \node[ip,inner sep=2pt]at(0,.75){$-\b$};
 \node[ip,inner sep=2pt]at(0,2.25){$+\c$};
 \end{scope}}
 \node at(7,1.5){$\displaystyle +\quad [4][3]$};}
\]
~~~

### 15A. The algebra and the diagrams

Fix $n\ge2$. In type $C_n$ the parameters are $v$ at the first $n-1$ nodes and $v^2$ at the last node. Order the alphabet by

$$
1<2<\cdots<n<-n<\cdots<-2<-1 .
$$

Let $x_i$ be a vector of weight $\varepsilon_i$ and $x_{-i}$ one of weight $-\varepsilon_i$ for $1\le i\le n$. The lowering arrows on these $2n$ vectors have labels

~~~latex
\[
 \picqt[.9]{
 \foreach \i/\lab in {0/1,1/2,2/{\cdots},3/n,4/{-n},5/{\cdots},6/{-2},7/{-1}}
 \node(\i)at(1.6*\i,0){$x_{\lab}$};
 \foreach \i/\j/\lab in {0/1/1,1/2/2,2/3/{n-1},3/4/n,4/5/{n-1},5/6/2,6/7/1}
 \draw[->,usual](\i)--node[above]{$\scriptstyle\lab$}(\j);}
\]
~~~

where we omit repeated nodes for small $n$. The raising arrows go backwards. All coefficients are one.

#### Definition 15A.1

The type $C$ exterior algebra is the $\mathbb{A}$-algebra on generators $x_i$ with defining relations

~~~latex
\begin{align*}
 x_i^2&=0,\\
 x_jx_i&=-v x_i x_j &&(i<j,\ j\ne-i),\\
 x_{-i}x_i&=-v^2x_ix_{-i}
     +(v-v^{-1})\sum_{r=1}^{n-i}(-v)^{r+1}x_{i+r}x_{-i-r}
                       &&(1\le i\le n).
\end{align*}
~~~

Let $\Lambda^a$ denote its homogeneous component of degree $a$. For a subset $S$ of the alphabet let $x_S$ be the product of its generators in increasing order.

For $n=2$ write $(x_1,x_2,x_{-2},x_{-1})=(a,b,c,d)$ and $(x_1x_{-1},x_2x_{-2})=(X,Y)$. The last relation recovers the exceptional entry $m(da)$ of Definition 14C.1.

~~~latex
\[
 \picqt[.79]{\byY\node[below]at(0,0){$x_{-1}$};\node[below]at(1.12,0){$x_1$};}
 =-v^2\,\picqt[.79]{\byY\node[below]at(0,0){$x_1$};\node[below]at(1.12,0){$x_{-1}$};}
 +(v^3-v)\,\picqt[.79]{\byY\node[below]at(0,0){$x_2$};\node[below]at(1.12,0){$x_{-2}$};}
 =-v^2 X+(v^3-v)Y .
\]
~~~

#### Lemma 15A.2 (Ordered monomials)

The $x_S$ form an $\mathbb{A}$-basis. The divided-power action on the tensor algebra descends to this algebra, with each homogeneous part a submodule.

The simple arrows replace a letter by its neighbour. The result is sorted or zero. For $E_i$ multiply by $v$ to the power $(\alpha_i,\text{weight of the prefix})$. For $F_i$ use the negative of the pairing with the suffix, with $(\varepsilon_i,\varepsilon_j)=\delta_{ij}$.

#### Definition 15A.3

The diagram of $x_S$ has $n$ columns, with $i$ above $-i$ in column $i$. A dot marks an element of $S$.

~~~latex
\[
 x_1x_2x_5x_{-5}x_{-4}\longleftrightarrow\byDots{6}{1,2,5}{4,5},
 \quad
 o=\byDots100,\quad +=\byDots110,\quad -=\byDots101,\quad f=\byDots111.
\]
~~~

A column is *active* if it is empty ($o$) or full ($f$). A column containing one dot is a *singleton*, of sign $+$ or $-$ as indicated.

**A local calculation.**
In columns $i,i+1$ write $a,b,c,d$ for $i,i+1,-i-1,-i$. In degrees one and two use the $s$-arrows of Section 14B. In degree three the lowering arrows are $abc\to abd$ and $acd\to bcd$. In degrees zero and four nothing moves. For instance,

~~~latex
\[
 F_i\,\byDots210=\byDots220,\qquad
 F_i\,\byDots2{1,2}2=\byDots2{1,2}1,\qquad
 F_i\,\byDots212=\byDots211+v^{-1}\,\byDots222 .
\]
~~~

A singleton interchanges with either active column with coefficient one. The last equality is the middle of the weight diagram of $\mathsf{L}$. The long generator changes the sign of a singleton in the last column.

### 15B. The commuting rank one action

Assign weights $1,-1,0$ to full columns, empty columns and singletons, respectively. The total weight of $x_S\in\Lambda^a$ is $a-n$. Let $w_{<i},w_{>i}$ be the sums strictly before and after $i$, and put $\sigma_i=(-1)^{w_{<i}}$.
All coefficients in the following formulas are evaluated on the input diagram.

**(15B.1)**

$$
\begin{split}
 \mathsf E x_S&=\sum_{i\text{ empty}}\sigma_i v^{w_{>i}}\,x_{S\cup\{i,-i\}},\\
 \mathsf F x_S&=\sum_{i\text{ full}}\sigma_i v^{-w_{<i}}\,x_{S\setminus\{i,-i\}},\\
 \mathsf K x_S&=v^{a-n}x_S .
 \end{split}
$$

#### Example 15B.2

The second column affects the coefficient for removing the pair in the third column.

~~~latex
\[
 \begin{aligned}
 \mathsf F\,\byDots{4}{1,3,4}{1,3}
 &= \byDots{4}{3,4}{3}+\byDots{4}{1,4}{1},\\
 \mathsf F\,\byDots{4}{1,2,3,4}{1,3}
 &=\byDots{4}{2,3,4}{3}-v^{-1}\,\byDots{4}{1,2,4}{1}.
 \end{aligned}
\]
~~~

In the first row $w_{<3}=1-1=0$, in the second $w_{<3}=1+0=1$.

#### Lemma 15B.3

The operators in (15B.1) define a divided-power $U_v(\mathfrak{sl}_2)$-action commuting with the symplectic action. In `$\byUp r$` or `$\byDown r$` the coefficient for a permitted set of $r$ columns is a unit, namely $v^{\binom r2}$ times the product of the individual coefficients in (15B.1) evaluated on the input diagram.

**Proof.**

Fix the singleton positions and signs. Rescaling each diagram by $\prod_{i\text{ full}}\sigma_i$ removes the signs. The suffix exponent in $\mathsf E$ gives the tensor product of the two-dimensional modules on the active columns, read from right to left.

For a given choice of columns, each pair filled rightmost first contributes an extra $v^2$. Summing over all orders gives $\sum_{\pi\in S_r}v^{2\operatorname{inv}(\pi)}=v^{\binom r2}[r]_v!$ times the original product. For removal count the opposite order. Division over $\mathbb{Q}(v)$ leaves Laurent monomials.

For a short symplectic generator only columns $i,i+1$ matter. Their total weight and the parity of the number of active columns are unchanged, so the outside coefficients are common factors. Suppressing these, write

~~~latex
\[
  u=\byDots200,\qquad X=\byDots211,\qquad
  Y=\byDots222,\qquad w=\byDots2{1,2}{1,2}.
\]
~~~

The local action is

$$
\begin{array}{c|rrrr}
    &u&X&Y&w\\ \hline
 \mathsf E&v^{-1}X-Y&-w&vw&0\\
 \mathsf F&0&u&-vu&Y-v^{-1}X
\end{array}
$$

Both combinations of $X,Y$ obtained from $u,w$ are invariant under the short symplectic generator, and both rows kill $X+v^{-1}Y$. This proves commutation in even degree. In odd degree $\mathsf E$ fills the empty column next to a singleton and $\mathsf F$ reverses this, identifying the degree one and degree three arrows. The long generator changes only a singleton sign. Freeness over $\mathbb{A}$ extends generic commutation to all divided powers.

∎

#### Remark 15B.4 (Converting conventions)

For the signed action take $\epsilon\mathsf K,\epsilon\mathsf E,\mathsf F$, where $\epsilon=(-1)^{a-n}$ is constant on each parity. Thus $\epsilon\mathsf K$ has eigenvalue $(-v)^{a-n}$. The negative type vector module has raising coefficient $-1$. Untwisting gives $(-1)^{a-n+1}(-v)^{w_{>i}}$ at an empty site, precisely (15B.1). The auxiliary parameter is always $v$.

### 15C. Why the full exterior power is tilting

Fix a symplectic weight occurring in $\Lambda^a$, $0\le a\le n$. It prescribes the positions and signs of the $s$ singletons. Deleting them leaves $m=n-s$ active sites. In this subsection $k=(a-s)/2$ denotes the number of full sites. Thus $0\le 2k\le m$.

Let $M$ be a noncrossing matching with $b$ cups on the $m$ sites, with no free site inside a cup. Assign the following vector to each cup, left end first.

**(15C.1)**

~~~latex
\begin{equation}\label{by:cupvector}
 \picqt[.8]{\draw[usual](0,0)arc(180:360:.61);\foreach\x in {0,1.22}\fill(\x,0)circle(2pt);}
 \quad\longleftrightarrow\quad
 \byDots211+v^{-1}\byDots222=fo+v^{-1}of .
\end{equation}
~~~

Expand the cups independently, assign $o$ or $f$ to each free site, then reinsert the singletons. Denote by $p_M$ the vector with all free sites empty.

~~~latex
\[
 \picqt[.92]{
 \foreach \x in {0,1,...,7}\fill(\x,0)circle(2pt);
 \draw[usual](0,0)arc(180:360:1.5)(1,0)arc(180:360:.5)(5,0)arc(180:360:.5);
 \foreach \x in {4,7}\draw[ext](\x,0)--(\x,-1.65);
 \foreach \x/\a in {0/f,1/f,2/o,3/o,4/o,5/f,6/o,7/o}
 \node[above]at(\x,.12){$\a$};
 \node[right]at(7.65,-.45){$m=8,\ b=3$};
 \node[right]at(7.65,-1.2){$2^3$ terms};}
\]
~~~

The indicated term takes $f$ at every left end. There is no crossing sign in (15C.1).

#### Lemma 15C.2

For a fixed singleton pattern and $b$, the coordinate matrix of the vectors $p_M$ has a square minor of full column rank and determinant one. The number of vectors is

$$
\binom mb-\binom m{b-1}.
$$

For every $r>0$ one has `$\byDown r\,p_M=0$`.

**Proof.**

Order the states by $f>o$. The leading term puts $f$ at each left end. Reconstruct each cup by matching an empty site with the last unused full site to its left, if any. This succeeds exactly when every suffix has at least as many empty as full sites. Reflection at the first failure from the right counts $\binom m{b-1}$ exceptions. The minor on leading terms is unit triangular.

Apply $\mathsf F$ at the two ends. Every enclosed cup contributes total weight zero. Up to the common outside coefficient we get

~~~latex
\[
 \mathsf F\left(\byDots211+v^{-1}\byDots222\right)
 =\byDots200+v^{-1}(-v)\byDots200=0.
\]
~~~

This works cup by cup. For divided powers pass to the fraction field and back.

∎

#### Lemma 15C.3

For each $0\le r\le k$ and each matching $M$ with $b=k-r$ cups, let $p_{M,r}$ be the vector obtained by filling the first $r$ free sites and leaving the other free sites empty. The family $(p_{M,r})_{M,r}$ is an $\mathbb{A}$-basis of the given weight space. Moreover

~~~latex
\[
   \byDown t p_{M,r}=0\quad(t>r),\qquad
   \byDown r p_{M,r}=\text{a unit times }p_M .
\]
~~~

**Proof.**

There are $m-2k+2r\ge r$ free sites. Cancellation leaves only free sites for removal. Each cup lies wholly on one side of each free site, so the removal coefficients are independent of the choices inside cups. Apply Lemma 15B.3.

The count is $\sum_{b=0}^k(\binom mb-\binom m{b-1})=\binom mk$. To prove spanning, apply each `$\byDown t$`, and in its output retain the leading coordinates from Lemma 15C.2 with $b=k-t$. The resulting square array on the proposed vectors is block triangular with invertible diagonal blocks. A square matrix admitting a left inverse over $\mathbb{A}$ is invertible.

∎

#### Example 15C.4

For $m=4$ and $k=2$ the six basis vectors are as follows. A dot on a green line marks a full free site.

~~~latex
\[
 \picqt[.95]{
 \foreach \x/\y/\kind in {0/0/1,4/0/2,0/-1.8/3,4/-1.8/4,8/-1.8/5,0/-3.6/6}{
 \begin{scope}[xshift=\x cm,yshift=\y cm]
 \foreach \i in {0,...,3}\fill(\i,0)circle(1.7pt);
 \ifnum\kind=1 \draw[usual](0,0)arc(180:360:.5)(2,0)arc(180:360:.5);\fi
 \ifnum\kind=2 \draw[usual](1,0)arc(180:360:.5)(0,0)..controls (0,-1.62) and (3,-1.62)..(3,0);\fi
 \ifnum\kind=3 \draw[usual](0,0)arc(180:360:.5);\draw[ext](2,0)--(2,-.95)(3,0)--(3,-.95);\fill[darkspinach](2,-.95)circle(3.3pt);\fi
 \ifnum\kind=4 \draw[usual](1,0)arc(180:360:.5);\draw[ext](0,0)--(0,-.95)(3,0)--(3,-.95);\fill[darkspinach](0,-.95)circle(3.3pt);\fi
 \ifnum\kind=5 \draw[usual](2,0)arc(180:360:.5);\draw[ext](0,0)--(0,-.95)(1,0)--(1,-.95);\fill[darkspinach](0,-.95)circle(3.3pt);\fi
 \ifnum\kind=6 \foreach\i in {0,...,3}\draw[ext](\i,0)--(\i,-.95);\foreach\i in {0,1}\fill[darkspinach](\i,-.95)circle(3.3pt);\fi
 \end{scope}}
 \foreach\r in {0,1,2}\node[left]at(-.37,-.45-1.8*\r){$r=\r$};}
\]
~~~

At $q=1$ in characteristic two the sum of all six elementary states with two full sites contracts to the sum of the four states with one full site. Each site occurs three times. On the other hand, set

~~~latex
\[
 u=\byDots4{1,2}{1,2}+\byDots4{1,3}{1,3}+\byDots4{2,3}{2,3}.
 \qquad \mathsf Fu=0,\qquad \byDown2 u=\byDots400.
\]
~~~

Each occupied site occurs twice, but the divided contraction counts all three terms.

#### Theorem 15C.5 (Symplectic flag theorem)

Let $\omega_0=0$ and $0\le a\le n$. Over $\mathbb{A}$ and after specialisation to any field, $\Lambda^a$ is tilting with successive Weyl sections

$$
\Delta(\omega_a),\quad\Delta(\omega_{a-2}),\quad
               \ldots,\quad\Delta(\omega_{a\bmod 2}).
$$

**Proof.**

Write `$P^a=\bigcap_{t>0}\ker(\byDown t|_{\Lambda^a})$`. By Lemma 15C.3 its basis consists of the $p_M$ with all free sites empty. Indeed apply the highest relevant divided contraction first and proceed downwards.

We claim that $P^a$ is generated as a symplectic module by $x_1\cdots x_a$. One inclusion follows from commutation. For the converse, first consider diagrams with $a$ singletons. The local moves of Section 15A interchange a singleton and an empty site. The divided powers $E_i^{(2)},F_i^{(2)}$ interchange adjacent singletons of opposite signs. The long generator changes the sign at site $n$. This gives every configuration without cups.

Induct on the number of cups. Move the singletons aside and replace the ends of an innermost cup by $+,-$. The resulting vector belongs to the generated module by induction. Restore the cup with

~~~latex
\[
 F_i\,\byDots212=\byDots211+v^{-1}\byDots222
 \quad\longleftrightarrow\quad
 \picqt[.82]{\draw[usual](0,0)arc(180:360:.61);\foreach\x in {0,1.22}\fill(\x,0)circle(2pt);}.
\]
~~~

Slide the singletons back. The slides have the same coefficient on both active states.

Sum the count in Lemma 15C.2 over singleton patterns. The subtracted terms count the same patterns with one fewer full site. The rank is the Weyl dimension at $\omega_a$. For $a>0$, replace $d=n-a+1$ in $\rho=(n,\ldots,1)$ by $n+1$ and sort to obtain $\rho+\omega_a$. Then

$$
\frac{n+1}{d}
 \prod_{\substack{1\le j\le n\\ j\ne d}}
       \frac{(n+1)^2-j^2}{|d^2-j^2|}
   =\binom{2n}a-\binom{2n}{a-2}.
$$

Thus the highest weight lattice maps isomorphically onto $P^a$, also after specialisation.

Filter $\Lambda^a$ by the submodules `$P^a_r=\bigcap_{t>r}\ker\byDown t$`, with $P^a_{-1}=0$. In each weight space $P^a_r$ has basis the vectors $p_{M,i}$ with $i\le r$ from Lemma 15C.3. Hence

~~~latex
\[
   \byDown r\colon P^a_r/P^a_{r-1}\xrightarrow{\ \sim\ } P^{a-2r}.
\]
~~~

In particular the filtration has free quotients and commutes with specialisation.

For the dual flag give $x_S$ squared length $\prod_{i\in S}v^{c_i}$, where $c_i$ runs through $0,1,\ldots,2n$ skipping $n$, in alphabet order. Distinct monomials are orthogonal. For $n=2$ these forms on $\Lambda^1,\Lambda^2$ are $\mathsf{N}_{\mathsf{V}},v\mathsf{N}_{\mathsf{L}}$ from (14B.2). The diamond and singleton arrows give $E_i^\dagger=K_iF_i$. At the long node the exponents differ by two. This gives a perfect $\sigma$-contravariant form.

∎

**Mind the order.** Over $\mathbb{A}$, $P^a=\ker\mathsf F$ by passage to the fraction field. Specialise this lattice. The example with $m=4$ shows why taking the kernel of the specialised $\mathsf F$ can give a larger space.

### 15D. Maps between two exterior powers

#### Definition 15D.1 (One strand)

Consider the $\mathbb{A}$-linear category with objects $0,\ldots,n$ and generators $U_r\colon a\to a+2r$, $L_r\colon a\to a-2r$ for $r>0$ whenever both endpoints exist. They are drawn as boxes $+r,-r$, respectively. Set $U_0=L_0=1$. The defining relations are

~~~latex
\[
 \begin{aligned}
 X_u X_r&=\byBin{u+r}{r} X_{u+r}\qquad (X=U,L),\\
 L_w U_r 1_a&=\sum_{t=0}^{\min(w,r)}
          \byBin{n-a+w-r}{t}U_{r-t} L_{w-t}1_a .
 \end{aligned}
\]
~~~

The indices $r,u,w$ are nonnegative, and the relations are imposed whenever the left side exists. Terms leaving $[0,n]$ are zero. All binomials are symmetric quantum binomials.

**Evaluation.** Send $a$ to $\Lambda^a$ and $U_r,L_r$ to `$\byUp r,\byDown r$`. For $0\le j\le\min(a,b)$ with $j\equiv a\equiv b\pmod2$ write $D_j^{ba}=U_{(b-j)/2}L_{(a-j)/2}1_a$. It factors through degree $j$.

**(15D.2)**

~~~latex
\begin{equation}\label{by:valley}
 D_j^{ba}=
 \picqt[.84]{
 \draw[ext](0,0)--(0,2.65);
 \foreach \y/\a in {0/a,1.325/j,2.65/b}\node[left]at(-.16,\y){$\a$};
 \node[ip,inner sep=2pt]at(0,.64){$\scriptstyle -(a-j)/2$};
 \node[ip,inner sep=2pt]at(0,2.01){$\scriptstyle +(b-j)/2$};}
    =\byUp{(b-j)/2}\byDown{(a-j)/2}\big|_{\Lambda^a}.
\end{equation}
~~~

#### Theorem 15D.3

Evaluation is fully faithful over $\mathbb{A}$ and after specialisation to any field. For $a\equiv b\pmod2$ the maps $D_j^{ba}$ of (15D.2) form a basis of $\mathrm{Hom}(\Lambda^a,\Lambda^b)$. For $a\not\equiv b\pmod2$ this space is zero.

**Proof.**

The first relation is multiplication of divided powers. The second is the rank one commutation formula at weight $a-n$, recalled in the proof of Proposition 15D.4. Move the $L$'s to the right and combine like boxes. Each swap removes an inversion or deletes boxes, leaving the maps in (15D.2).

Over fields Theorem 15C.5 and the Hom formula give the dimension by counting common Weyl sections. For each $j$ fix $j$ singleton sites, then choose disjoint sets $I,J$ of sizes $(a-j)/2,(b-j)/2$ in the remaining sites. This is possible since

$$
j+|I|+|J|=(a+b)/2\le n .
$$

Keep the $j$ positive singletons fixed and consider the matrix entry replacing the full columns at $I$ by full columns at $J$. For $n=9$, $j=2$, $I=\{3,4\}$ and $J=\{5,6,7\}$ this is

~~~latex
\[
 \begin{aligned}\byDots9{1,2,3,4}{3,4}
 &\xrightarrow{\ -2\ }-\byDots9{1,2}{0}
 \\[2pt]&\xrightarrow{\ +3\ }v^{-6}\byDots9{1,2,5,6,7}{5,6,7}+\cdots
 \,.\end{aligned}
\]
~~~

Indeed the removal gives $v(1)(-v^{-1})=-1$, the addition gives $v^3(v^{-4})(-v^{-3})(v^{-2})=-v^{-6}$. In general all the original full sites must be emptied. Thus only $D_j^{ba}$ contributes, with unit coefficient by Lemma 15B.3. The entries prove independence and recover every coefficient integrally. Subtract the resulting combination and pass to $\mathbb{Q}(v)$ to prove spanning over $\mathbb{A}$.

∎

#### Proposition 15D.4 (Composition)

For composable basis maps $D_j^{ba},D_k^{cb}$ put

$$
s=(a-j)/2,\quad r=(b-j)/2,\quad
      w=(b-k)/2,\quad u=(c-k)/2.
$$

Their composite is

**(15D.5)**

~~~latex
\begin{equation}\label{by:prod}
 \boxed{\displaystyle
 D_k^{cb} D_j^{ba}=
 \sum_{t=0}^{\min(w,r)}
 \byBin{n-(j+k)/2}{t}
 \byBin{u+r-t}{u}\byBin{w+s-t}{s}
              D_{j+k-b+2t}^{ca}.}
\end{equation}
~~~

Here $D_i=0$ for $i<0$.

**Proof.**

The two inner boxes are the only ones out of order. Straightening them gives the following degrees, read from bottom to top.

~~~latex
\[
 \picqt[.88]{
 \foreach \col/\centredegree/\boxlow/\boxhigh in
 {0/b/{+r}/{-w},7/{j+k-b+2t}/{-w+t}/{+r-t}}{
  \begin{scope}[xshift=\col cm]
  \draw[ext](0,0)--(0,4);
  \foreach \h/\lab in {0/a,1/j,2/{\centredegree},3/k,4/c}
    \node[right]at(.25,\h){$\scriptstyle\lab$};
  \foreach \h/\lab in {.5/{-s},1.5/{\boxlow},2.5/{\boxhigh},3.5/{+u}}
    \node[ip,inner sep=2pt]at(0,\h){$\scriptstyle\lab$};
  \end{scope}}
  \node at(3.5,2){$\displaystyle =\sum_t\byBin{n-(j+k)/2}{t}$};}
\]
~~~

Indeed, on the auxiliary weight space of weight $m$ we have

~~~latex
\[
 \byDown w\byUp r\,1_m
 =\sum_{t=0}^{\min(w,r)}
       \byBin{w-r-m}{t}\byUp{r-t}\byDown{w-t}\,1_m .
\]
~~~

This follows by induction from
`$\mathsf F\byUp r\,1_m=\byUp r\mathsf F\,1_m+[1-r-m]_v\byUp{r-1}\,1_m$`.
Multiply on the left by $\mathsf F$, merge equal powers and collect consecutive terms. The scalar identity used for the induction, with $N=w-r-m$, is

~~~latex
\[
 [w+1]\byBin{N+1}{t}
  =[w-t+1]\byBin Nt+[N+w-t+2]\byBin N{t-1}.
\]
~~~

It is a Laurent identity, verified by clearing factorials. In the product at hand $m=j-n$, hence $w-r-m=n-(j+k)/2$. Merge the two outside pairs of divided powers to get the other two factors. The lowest degree visited is $a-2(w+s-t)=j+k-b+2t$.

∎

#### Corollary 15D.6

The category of Definition 15D.1 has an equivalent presentation with generators $D_j^{ba}$ and defining relations $D_a^{aa}=1_a$ and (15D.5). Indeed, every product reduces to a linear combination of these generators, whose images are independent.

#### Example 15D.7

In degree two the map $D_0^{22}$ factors through the unit. For $n=2$ we have $\mathsf F|_{\Lambda^2}=v\tau$ and $\mathsf E|_{\Lambda^0}=v^{-1}z$ in the notation of Lecture 14. The second identity below uses degree four, so in this presentation it requires $n\ge4$.

~~~latex
\[
 \left(\byBroken12\right)^2=[n]\,\byBroken12,\qquad
 \byPairWeb2{+1}{-1}
 = [n-2]\,\byStick{ext}+\byBroken12 .
\]
~~~

For $n\ge8$ insert the second identity between $-2$ below and $+3$ above to recover the opening diagram.

~~~latex
\[
 \byUp3\byDown1\byUp1\byDown2\big|_{\Lambda^6}
 =[n-2]D_2^{8,6}
 +\underbrace{\byUp3\byUp1}_{[4]\byUp4}\,
 \underbrace{\byDown1\byDown2}_{[3]\byDown3}\big|_{\Lambda^6}.
\]
~~~

This is a presentation for single exterior powers. It specifies no tensor product. Already $\mathrm{End}(\Lambda^1\otimes\Lambda^1)$ has rank three.

### 15E. Which sections split?

Write `$T_j=\byTk j$`, `$\Delta_j=\byDk j$` and $\nabla_j=\nabla_q(\omega_j)$. Thus $T_0=\mathbf{1}$. Write $[M:T_j]_\oplus$ for the direct summand multiplicity and $(M:\Delta_j)$ for the Weyl filtration multiplicity.

#### Proposition 15E.1

For $0\le j\le j+2i\le n$ one has

~~~latex
\[
 [\Lambda^{j+2i}:T_j]_\oplus
 =
 \begin{cases}
 1&\text{if }\byBin{n-j}i_q\ne0,\\
 0&\text{otherwise}.
 \end{cases}
\]
~~~

**Proof.**

Include $\Delta_j=P^j$ in $\Lambda^j$ and use the dual projection onto $\nabla_j$, normalised on the highest weight line. The composite through $\Lambda^{j+2i}$ is

~~~latex
\[
 \picqt[.9]{
 \draw[ext](0,0)--(0,3.47);
 \node[box]at(0,0){$\Delta_j$};
 \node[ip,inner sep=2pt]at(0,1.04){$\scriptstyle+i$};
 \node[ip,inner sep=2pt]at(0,2.43){$\scriptstyle-i$};
 \node[right]at(.12,1.74){$\scriptstyle j+2i$};
 \node[box]at(0,3.47){$\nabla_j$};}
 =
 \byBin{n-j}i_q\;
 \picqt[.9]{
 \draw[ext](0,0)--(0,3.47);
 \node[box]at(0,0){$\Delta_j$};\node[right]at(.12,1.74){$\scriptstyle j$};
 \node[box]at(0,3.47){$\nabla_j$};}
 \qquad
 \picqt[.9]{
 \draw[ext](0,0)--(0,1.74);\node[box]at(0,0){$\Delta_j$};
 \node[ip,inner sep=2pt]at(0,1.04){$\scriptstyle-r$};}
 =0\quad(r>0).
\]
~~~

Both Hom spaces have dimension one. On $j$ positive singletons, filling any $i$ empty sites or removing those same pairs gives unit coefficients, so both displayed maps through $\Lambda^{j+2i}$ are nonzero. Straighten `$\byDown i\byUp i\,1_{j-n}$`. All terms with a contraction on the right kill $P^j$. The surviving scalar `$\byBin{n-j}i_q$` has rank equal to the multiplicity by Theorem 4H.3.

∎

#### Theorem 15E.2

Let $\ell$ be the least positive integer $r$ with $[r]_q=0$, putting $\ell=\infty$ if there is none. For $\mathrm{Sp}_{2n}$ the following conditions are equivalent.

**(a)** The fundamental Weyl modules generate exactly the tilting modules under tensor products, finite sums and summands.

**(b)** All fundamental Weyl modules are tilting.

**(c)** $\ell>n$, equivalently $[n]_q!\ne0$.

Over every field and for every $q\ne0$, the full exterior powers $\Lambda^1,\ldots,\Lambda^n$ generate the tilting category under tensor products, finite sums and summands.

**Proof.**

For each dominant weight choose a word of that highest weight in tiltings of highest weights $\omega_1,\ldots,\omega_n$, each of multiplicity one. Its highest weight summand occurs once. This proves the first equivalence and, by Theorem 15C.5, the assertion about full powers.

If $\ell>n$ every binomial in Proposition 15E.1 survives. There are as many summands as sections, so each summand is a single Weyl module. Conversely if $\ell\le n$, put $j=n-\ell$. Then $\Lambda^{j+2}$ has section $\Delta_j$ but $T_j$ fails to split off since $[\ell]_q=0$. If every section were tilting, all extensions would split by $\mathrm{Ext}^1(\Delta,\nabla)=0$. This would give the missing summand.

∎

The fundamental Weyl modules in type $C_n$ work simultaneously over $\mathbb{A}[1/[n]_v!]$. At $v=1$ this becomes $\mathbb{Z}[1/n!]$, and every prime at most $n$ must be excluded. The full exterior powers require no localisation.

#### Example 15E.3 (Back to the opening question)

For $n=3$ the three exterior degrees have the following flags. The edges in a column connect the sections in a single indecomposable.

~~~latex
\[
 \picqt[.85]{
 \foreach \x/\field/\join in {0/1/0,7/2/1}{
 \begin{scope}[xshift=\x cm]
 \ifnum\join=1 \draw[ext](2,0)--(2,-1.28);\fi
 \foreach \i in {1,2,3}{
 \node[above]at(2*\i-2,.56){$\Lambda^\i$};
 \node[box]at(2*\i-2,0){$\Delta_\i$};}
 \node[box]at(2,-1.28){$\Delta_0$};
 \node[box]at(4,-1.28){$\Delta_1$};
 \node at(2,-2.29){$\F_7,\ q=\field$};
 \end{scope}}}
\]
~~~

At $q=2$ we have $[2]_2=6\ne0$ and $[3]_2=0$. Thus the only failure is in degree two. In both pictures the top summand in degree three has dimension $\binom63-6=14$.

### 15F. Characters without alternating sums

One way to compute the characters is the triangular recursion

**(15F.1)**

$$
\operatorname{ch} T_a=\operatorname{ch}\Lambda^a-
  \sum_{\substack{1\le i\le a/2\\
          \left[\begin{smallmatrix} n-a+2i\\i\end{smallmatrix}\right]_q\ne0}}
              \operatorname{ch} T_{a-2i}.
$$

For a single entry use $A_a=\mathrm{End}(\Lambda^a)$, $d_i=D_i^{aa}$ with $i=a,a-2,\ldots\ge0$. Thus $d_a=1$.

#### Lemma 15F.2

The algebra $A_a$ is commutative and its subspaces $J_j=\operatorname{span}\{d_i\mid i\le j\}$ are ideals. On $J_j/J_{j-2}$ the character $\xi_j$ of $A_a$ is

~~~latex
\[
 \xi_j(d_i)=
 \begin{cases}
 \displaystyle
 \byBin{(a-j)/2}{(a-i)/2}_q
 \byBin{n-(i+j)/2}{(a-i)/2}_q&i\ge j,\\[4pt]
 0&i<j .
 \end{cases}
\]
~~~

Here $J_j=0$ for negative indices. The same character is afforded by $\mathrm{Hom}(\Delta_j,\Lambda^a)$.

**Proof.**

For $a=b=c$, interchanging the indices in (15D.5) swaps the last two binomials by symmetry in complementary indices. Each resulting index is at most both input indices. The coefficient of $d_j$ in $d_i d_j$ comes from $t=(a-i)/2$. For the last assertion apply $d_i$ to the generator `$\byUp{(a-j)/2}|_{P^j}$` from Proposition 15E.1. Only the term without a contraction survives, and combining the additions gives the first binomial.

∎

#### Theorem 15F.3 (Weyl multiplicities)

Let $0\le j\le a\le n$ with $a\equiv j\pmod2$, and set $t=(a-j)/2$. Then

~~~latex
\[
 (T_a:\Delta_j)=1
 \quad\Longleftrightarrow\quad
 \byBin tr_q\,\byBin{n-a+t+r}r_q=0
       \quad\text{for every }1\le r\le t .
\]
~~~

All remaining Weyl multiplicities are zero.

**Proof.**

The Weyl flag is multiplicity free. Each $\Delta_j$ belongs to one summand. By self-duality of indecomposable tiltings, its idempotent acts as one on $\mathrm{Hom}(\Delta_j,\Lambda^a)$. Thus idempotents separate rows from distinct summands. Rows on one summand agree since its endomorphism algebra is local with residue field $k$ by the highest line.

The summand carrying the top section is $T_a$. Its character $\xi_a$ kills every $d_i$ for $i<a$. Compare with $\xi_j$ in Lemma 15F.2, writing $i=a-2r$. For $r>t$ the comparison is automatic and for $1\le r\le t$ it is exactly the displayed test.

∎

#### Example 15F.4

For $t=1$ the test says $[n-a+2]_q=0$. For $t=2$ it says

~~~latex
\[
              [2]_q[n-a+3]_q=0,\qquad
                    \byBin{n-a+4}2_q=0 .
\]
~~~

The second test still matters when $[2]_q=0$. Take $n=a=4$ and $q=1$. In characteristic two both conditions hold. In characteristic zero at $q=\mathrm i$, `$\byBin42_{\mathrm i}=2$` and the second condition fails. The integer $2$ comes from evaluating the Laurent polynomial

~~~latex
\[
                  \byBin42_v=v^4+v^2+2+v^{-2}+v^{-4}.
\]
~~~

In the two cases the quantum characteristic $\ell$ is the same.

**A calculation in rank $78$.**
As a check on (15F.1) take $n=78$, $\operatorname{char} k=7$, $\ell=3$, for instance $q=2$ in $\mathbb{F}_7$. List the Weyl indices in $T_a$ for the first ten values of $a$.

$$
\begin{array}{c|cccccccccc}
 a&0&1&2&3&4&5&6&7&8&9\\ \hline
 \text{top}&0&1&2&3&4&5&6&7&8&9\\
 \text{additional}&-&-&0&-&-&3&2&-&6&5
 \end{array}
$$

For the entry $a=6,j=2$ the two tests are $[2][75]=0$ and `$\byBin{76}2=0$`. The latter follows from $[75]=0$ and $[2]\ne0$.

### 15G. Primitive idempotents

#### Algorithm 15G.1

Form the distinct rows $\xi$ of the table in Lemma 15F.2. Put $m=\lfloor a/2\rfloor+1$. For each row $\eta\ne\xi$ choose any index $i(\eta)$ at which $\eta$ differs from $\xi$, and put

$$
y_\xi=\prod_{\eta\ne\xi}
     \frac{d_{i(\eta)}-\eta(d_{i(\eta)})1}
          {\xi(d_{i(\eta)})-\eta(d_{i(\eta)})}.
$$

Use (15D.5) to compute

$$
e_\xi=\sum_{r=m}^{2m-1}\binom{2m-1}r\,
                  y_\xi^r(1-y_\xi)^{2m-1-r}.
$$

The last binomial is an ordinary integer.

#### Proposition 15G.2

The $e_\xi$ form a complete family of pairwise orthogonal primitive idempotents in $A_a$. The image of $e_\xi$ is isomorphic to $T_j$ for the largest index $j$ with $\xi_j=\xi$.

**Proof.**

The intersection of the row kernels has $m$th power zero. Indeed each such element maps every $J_i$ into $J_{i-2}$ under multiplication. Apply a product of $m$ of them to the identity. The element $y_\xi$ has entries zero or one on all rows. Consequently $y_\xi^m(1-y_\xi)^m=0$.

By the binomial theorem the polynomial in Algorithm 15G.1 is divisible by $x^m$ and congruent to $1$ modulo $(1-x)^m$. Its square minus itself is therefore divisible by their product, proving idempotence. Products of distinct $e_\xi$ and the complement of their sum are idempotents in the nilpotent ideal, hence zero. Each $e_\xi$ is primitive since exactly one distinct character takes value one on it. The label follows from the proof of Theorem 15F.3.

∎

#### Example 15G.3 (A projector requiring divided powers)

In degree four with $n=4$ draw $x=d_2$ and $y=d_0$. Apply (15D.5).

~~~latex
\[
 \left(\underbrace{\byPairWeb4{-1}{+1}}_{x}\right)^2
 =[2]\,\byPairWeb4{-1}{+1}+[2]^2\underbrace{\byBroken24}_{y},
 \qquad
 xy=[2][3]y,\qquad y^2=\byBin42 y.
\]
~~~

At $q=\mathrm i$ over $\mathbb{C}$, $x\ne0$ but $x^2=xy=0$. Close the two divided boxes and get $2$. Thus the primitive idempotents, with the dimensions of their images underneath, are

~~~latex
\[
 \underbrace{\dfrac12\,\byBroken24}_{1}
 \qquad\text{and}\qquad
 \underbrace{\byStick{ext}-\dfrac12\,\byBroken24}_{69}.
\]
~~~

At $q=1$ in characteristic two all products of $x,y$ vanish. The algebra is local, so $\dim T_4=\binom84=70$. At $q=\mathrm i$, every polynomial in $x$ has the same residue on both summands. We would lose a projector by omitting $y$.

**Ordinary powers instead.**
The factor incurred by replacing divided powers with ordinary powers matters here.

~~~latex
\[
 \picqt[.71]{\draw[ext](0,0)--(0,1.34)(0,2.14)--(0,3.48);
 \foreach\h/\j in {.54/{-1},1.34/{-1},2.14/{+1},2.94/{+1}}
 \node[ip,inner sep=1.4pt]at(0,\h){$\scriptstyle\j$};
 \node[right,wlab]at(.14,0){$4$};\node[right,wlab]at(.14,3.48){$4$};}
 \ =\ [2]^2\ \byBroken24
 \qquad
 \picqt[.74]{\draw[ext](0,0)--(0,2.05);
 \node[ip,inner sep=2pt]at(0,0){$\scriptstyle+2$};
 \node[ip,inner sep=2pt]at(0,2.05){$\scriptstyle-2$};
 \node[right,wlab]at(0,1.025){$4$};}
 \ =\ \byBin42 .
\]
~~~

At $q=\mathrm i$ the first diagram vanishes while the last one evaluates to $2$. In particular the two half diagrams of $y$ survive.

**A fork with a divided box.**
Let $m_{1,2r}$ be multiplication in the exterior algebra. A box with no input starts at degree zero. For $1\le r$ and $1+2r\le n$ we have

~~~latex
\[
 \picqt[1]{
 \draw[usual](0,0)node[below]{$1$}..controls(0,1.2)and(.35,1.17)..(.85,1.43);
 \draw[ext](1.7,.36)..controls(1.7,1.2)and(1.37,1.17)..(.85,1.43)--(.85,2.11);
 \node[ip,inner sep=2pt]at(1.7,.36){$\scriptstyle+r$};
 \node[right]at(1.8,.93){$\scriptstyle 2r$};
 \node[above]at(.85,2.11){$\scriptstyle 1+2r$};\byJunction{.85}{1.43}}
 =(-1)^r\,
 \picqt[1]{
 \draw[usual](0,0)node[below]{$1$}--(0,.98);
 \draw[ext](0,.98)--(0,2.11)node[above]{$\scriptstyle 1+2r$};
 \node[ip,inner sep=2pt]at(0,.98){$\scriptstyle+r$};}
 \qquad
 m_{1,2r}\big(1\otimes\byUp r|_{\Lambda^0}\big)
 =(-1)^r\byUp r|_{\Lambda^1}.
\]
~~~

Test on $x_1$, which generates $\Lambda^1$. On the left every choice containing column one vanishes by $x_1^2=0$. For every remaining choice, making column one a singleton leaves all suffix weights unchanged and reverses all $r$ signs in (15B.1). The divided power factor is unchanged. This proves the formula.

**Three ends for $\mathrm{Sp}_6$.**
Take $n=3$. Write $m_{a,b}$ for multiplication, $d=m_{1,1}^\dagger$ with the *monomial* forms in the proof of Theorem 15C.5, and $\beta=\mathsf Fm_{1,1}$. Take the following maps $\Lambda^1\otimes\Lambda^2\to\Lambda^3$.

~~~latex
\[
 \underbrace{\picqt[.90]{
 \draw[usual](0,0)..controls(0,.8)and(.15,.81)..(.68,1.05);
 \draw[ext](1.36,0)..controls(1.36,.8)and(1.21,.81)..(.68,1.05)--(.68,2.52);
 \byJunction{.68}{1.05}}}_{M=m_{1,2}}
 \qquad
 \underbrace{\picqt[.90]{
 \draw[usual](0,0)--(0,1.67);\draw[ext](0,1.67)--(0,2.52)(1.36,0)--(1.36,.78);
 \node[ip,inner sep=1.5pt]at(0,1.67){$\scriptstyle+1$};
 \node[ip,inner sep=1.5pt]at(1.36,.78){$\scriptstyle-1$};}}_{N=\mathsf E(1\otimes\mathsf F)}
 \qquad
 \underbrace{\picqt[.90]{
 \draw[ext](1.36,0)--(1.36,.45)(1.95,1.67)--(1.95,2.52);
 \draw[usual](0,0)--(0,.93)arc(180:0:.42)..controls(.84,.68)and(1.11,.55)..(1.36,.45)
 ..controls(1.85,.65)and(1.95,.78)..(1.95,1.67);
 \byJunction{1.36}{.45}
 \node[ip,inner sep=1.5pt]at(1.95,1.67){$\scriptstyle+1$};}}_{P=\mathsf E(\beta\otimes1)(1\otimes d)}
\]
~~~

Read the following entries. Write $\bar i=-i$ and omit the $x$'s.

$$
\begin{array}{cc|rrr}
 \text{input}&\text{output}&M&N&P\\ \hline
 1\otimes23&123&1&0&0\\
 2\otimes1\bar1&12\bar1&-v&v^{-1}&0\\
 2\otimes1\bar2&12\bar2&-v&0&v
 \end{array}
 \qquad \det=1 .
$$

Indeed $d(1\bar2)=1\otimes\bar2-v\bar2\otimes1$, since the form on an ordered pair is the product form. Now $\beta(2,\bar2)=-v$ and the coefficient of $12\bar2$ in $\mathsf E x_1$ is $v^{-1}$. This gives the last entry. For the middle row $d(1\bar1)$ involves only $1,\bar1$, while $\mathsf F(1\bar1)=1$ in degree zero.

Write $\chi_i=\operatorname{ch}\Delta_i$. The minuscule rule gives $\chi_1\chi_2=\chi_{\omega_1+\omega_2}+\chi_3+\chi_1$. Thus $\chi_1(\chi_2+1)$ and $\chi_3+\chi_1$ give Hom rank three by Theorem 4B.3. The unit minor makes these three webs a basis integrally and in every fibre.

The same pictures work for every $n\ge3$. The only change in the three tests is that $\mathsf E$ sees another $n-3$ empty sites on the right. Thus both the $N$ and $P$ columns acquire $v^{3-n}$. The determinant is now $v^{6-2n}$ and the minuscule calculation is unchanged.

#### Problem 15G.4

Find integral web bases and minors with unit determinant for the remaining boundaries $\Lambda^a\otimes\Lambda^b\to\Lambda^c$ for $\mathrm{Sp}_6$, where $0\le a,b,c\le3$. Include $[2]_q=0$ and $[3]_q=0$.

#### Corollary 15G.5 (All boundaries over $\mathbb{A}$)

Consider the presentation of Definition 6H.2 on words in $1,\ldots,n$, using ordered monomials on each $a$-edge. Adjoin the boxes of Definition 15D.1, the forks $m_{a,b}$ for $a,b>0$, $a+b\le n$, and their adjoints. Omit $0$-edges. For each additional generator $g$ impose

$$
g=b(M_g)
$$

where $M_g$ is its matrix given by the column rules, exterior product or weighted transpose. Evaluation is fully faithful, and over fields the additive idempotent completion is equivalent to the tilting category.

**Proof.**

Eliminate the additional generators and apply Theorem 6H.3 and Theorem 15E.2.

∎

The presentation still uses boxes with arbitrarily many legs.

### 15H. The generic fundamental spider

Over $\mathbb{C}(v)$ there is a short presentation for all boundaries in fundamental Weyl modules. For $\mathrm{Sp}_4$ the $2$-edge is five-dimensional again.

#### Definition 15H.1 ($\mathbf{Web}^{\mathrm{fund}}(C_n)$)

**Objects.** Over $\mathbb{C}(v)$, use words in the self-dual letters $1,\ldots,n$ with concatenation and empty word $\mathbf{1}$.

**Generators.** Take both bends on each colour and the following forks in all rotations. At $k=1$ the two pictures are the same generator.

~~~latex
\[
 \picqt[.66]{
 \foreach \x/\j in {0/0,3/1}{
 \begin{scope}[xshift=\x cm]
 \draw[ext](0,.75)--(0,1.38)node[above]{$k+1$};
 \ifnum\j=0
 \draw[usual](-.7,0)node[below]{$1$}to[out=90,in=215](0,.75);
 \draw[ext](.7,0)node[below]{$k$}to[out=90,in=-35](0,.75);
 \else
 \draw[ext](-.7,0)node[below]{$k$}to[out=90,in=215](0,.75);
 \draw[usual](.7,0)node[below]{$1$}to[out=90,in=-35](0,.75);
 \fi
 \byJunction{0}{.75}\end{scope}}}
 \qquad(1\le k<n).
\]
~~~

**Relations.** Work up to planar isotopy. Black means $1$. A variable green label may also specialise to $1$. Erase $0$, smoothing bivalent vertices. A label outside $[0,n]$ kills the diagram. Take the tensor ideal of the following relations in all rotations.

~~~latex
\[
 \byLoop{usual}=-\frac{[n][2n+2]}{[n+1]},\qquad
 \picqt[.59]{\byTadDraw}=0,\qquad
 \picqt[.58]{
 \draw[ext](0,0)--(0,.43)..controls(1,.96)and(1,1.43)..(0,1.92)--(0,2.35)node[right]{$k$};
 \draw[usual](0,.43)..controls(-1,.96)and(-1,1.43)..(0,1.92);
 \node[right]at(.74,1.17){$k{-}1$};\byJunction{0}{.43}\byJunction{0}{1.92}}
 =[k]\,\picqt[.6]{\draw[ext](0,0)--(0,1.33)node[right]{$k$};}
 \quad(2\le k\le n).
\]
~~~

~~~latex
\[
 \picqt[.71]{\byAssocC}=\picqt[.71]{\begin{scope}[xscale=-1]\byAssocC\end{scope}}
 \quad (1\le k\le n-2).
\]
~~~

For $1\le k\le n$ the last relation takes $k,k$ to $1,1$.

~~~latex
\[
 \byHgeneric{k+1}=\picqt[.68]{
 \draw[ext](0,0)--(.43,.58)--(1.97,.58)--(2.4,0);
 \draw[usual](.43,.58)--(1.2,1.45)--(1.97,.58);
 \draw[ext](1.2,1.45)--(1.2,2.17)node[midway,right]{$\scriptstyle 2$};
 \draw[usual](.55,2.8)--(1.2,2.17)--(1.85,2.8);
 \node[below]at(1.2,.58){$\scriptstyle k{-}1$};
 \foreach\x/\y in {.43/.58,1.97/.58,1.2/1.45,1.2/2.17}{\byJunction{\x}{\y}}}
 -\frac{[n-k]}{[n-k+1]}\,\byHgeneric{k-1}
 +\frac{[n-k]}{[n]}\,
 \picqt[.68]{\draw[ext](0,0)arc(180:0:.84);\draw[usual](0,2.05)arc(180:360:.84);}
\]
~~~

The relation is imposed also for $k=n$, when its left side is zero.

**Evaluation.** Take $V_k=\Delta(\omega_k)$ and multiply the pivot of Lemma 2H.2 by $(-1)^k$ on $V_k$. Choose nonzero maps $V_1\otimes V_k\to V_{k+1}$ and a self-duality for $V_1$. Associativity fixes the opposite forks successively. Scale the remaining dualities, in increasing order, to get the displayed digon relations.

#### Theorem 15H.2

With these choices, evaluation induces a pivotal equivalence from $\mathbf{Web}^{\mathrm{fund}}(C_n)$ to the full subcategory of tensor words in the fundamental modules of $U_v(\mathfrak{sp}_{2n})$.

**Two quick checks.**
At $k=1$ the horizontal $0$ disappears. Write $h$ for $[2]$ as before.

~~~latex
\[
 \picqt[.62]{\draw[usual](0,0)--(0,1.64)(1.12,0)--(1.12,1.64);\draw[ext](0,.82)--(1.12,.82);\byJunction{0}{.82}\byJunction{1.12}{.82}}
 =\byForkPair-\frac{[n-1]}{[n]}\,\byIdPair+\frac{[n-1]}{[n]}\,\byUD{usual},
 \qquad
 \byLens=h\,\byStick{ext}.
\]
~~~

For $n=2$ multiply the trivalent vertex of Definition 14A.1 by $\mathrm i$. Both two-vertex pictures change sign. This explains the $+h$ in the digon and the two signs in the first relation.

## Lecture 16. An orientation costs one vertex

*Orthogonal webs, a determinant line and two mixed quantum examples*

Start at $q=1$ in characteristic different from two. The three pairings of four boundary points are shown below. An intersection denotes the ordinary flip.

~~~latex
\[
 \picqt[1]{
 \foreach \x in {0,4,8}{
 \begin{scope}[xshift=\x cm]
 \foreach \i in {0,...,3}\fill(.83*\i,0)circle(1.8pt);
 \end{scope}}
 \draw[ow](0,0)arc(180:360:.415)(1.66,0)arc(180:360:.415);
 \draw[ow](4,0)arc(180:360:.83);
 \draw[ow](4.83,0)arc(180:360:.83);
 \draw[ow](8,0)arc(180:360:1.245)(8.83,0)arc(180:360:.415);}
\]
~~~

In dimension four these give a basis of the $\mathrm{O}_4$-invariant four-tensors. For $\mathrm{SO}_4$ there is one more.

~~~latex
\[
 \picqt[.96]{
 \node[box]at(0,-.1){$+$};
 \draw[det](0,.25)--(0,.76);
 \draw[ow](0,.76)--node[below left]{$\scriptstyle 2$}(-.92,1.43)(0,.76)--node[below right]{$\scriptstyle 2$}(.92,1.43);
 \foreach \x in {-.92,.92}{
 \draw[ow](\x,1.43)--++(-.43,.67)(\x,1.43)--++(.43,.67);}
 \node[right]at(2.05,.89){$\displaystyle\longmapsto\quad
   \sum_{\pi\in S_4}\operatorname{sgn}(\pi)\,
             e_{\pi(1)}e_{\pi(2)}e_{\pi(3)}e_{\pi(4)}$};}
\]
~~~

After extending scalars, use an orthonormal basis and its standard volume. The coefficients at $1234$ are $0,0,0,1$. Closing the last diagram with its reflection gives $4!=24$. In characteristic three the coefficient still detects this tensor, while the closure vanishes.

Pair all four diagrams with their reflections. Each loop contributes four, and any cap on the alternating tensor gives zero. In the displayed order the Gram matrix is

~~~latex
\[
 \picqt[.6]{\draw[ow](0,0)circle(.62)(1.68,0)circle(.62);}
 =16,\qquad
 \picqt[.6]{\draw[ow](0,0)arc(180:0:.43)
 (1.72,0)arc(180:0:.43)(.86,0)arc(180:360:.43)
 (0,0)arc(180:360:1.29);}
 =4,\qquad
 G=\begin{pmatrix}
 16&4&4&0\\4&16&4&0\\4&4&16&0\\0&0&0&24
 \end{pmatrix}.
\]
~~~

Modulo three $G$ has rank one. The space still has dimension four.

Until Section 16H we work with split groups at $q=1$ in characteristic different from two. For the root data of $\mathrm{SO}_5$ and $\mathrm{SO}_6$ we then allow arbitrary $q\ne0$ over any field.

### 16A. Thick orthogonal edges

#### Definition 16A.1 (Orthogonal webs)

Fix $N\ge3$. The objects are words in $1,\ldots,N$ with tensor product given by concatenation and unit the empty word $\mathbf{1}$. Start with the free strict symmetric $\mathbb{Z}[1/2]$-linear monoidal category on the four generators below, with the symmetry $\sigma_{a,b}$ drawn on the right. Erase degree zero edges. A diagram with a degree outside $[0,N]$ is zero. Bends of degree zero and forks with a zero branch are identities.

~~~latex
\[
\picqt[.84]{
 \foreach \k/\h in {0/1,2.6/-1}{
 \begin{scope}[shift={(\k,0)},yscale=\h]
 \draw[ow](-.68,-.55)--(0,0)--(.68,-.55)(0,0)--(0,.62);
 \foreach\x/\y/\t in {-.68/-.85/a,.68/-.85/b,0/.94/{a+b}}\node at(\x,\y){$\scriptstyle \t$};\end{scope}}
 \draw[ow](4.55,-.52)--(4.55,-.14)arc(180:0:.62)--(5.79,-.52)
 (6.95,.52)--(6.95,.14)arc(180:360:.62)--(8.19,.52)
 (9.46,-.58)--(10.72,.58)(10.72,-.58)--(9.46,.58);
 \foreach\x in {4.55,5.79}\node at(\x,-.84){$\scriptstyle a$};
 \foreach\x in {6.95,8.19}\node at(\x,.84){$\scriptstyle a$};
 \foreach\x/\a/\b in {9.46/a/b,10.72/b/a}{
 \node at(\x,-.87){$\scriptstyle\a$};\node at(\x,.87){$\scriptstyle\b$};}
 \foreach\x/\t in {0/{m_{a,b}},2.6/{s_{a,b}},5.17/{b_a},7.57/{c_a},10.09/{\sigma_{a,b}}}
 \node at(\x,-1.49){$\t$};}
\]
~~~

Quotient by the following relations, also inside larger diagrams.

**(O1) Bends.**
The cap and cup are symmetric and satisfy both snake identities. The half-turn of $m_{a,b}$ is $s_{b,a}$. A circle of degree $a$ evaluates to $\binom Na$.

**(O2) Crossings.**
Keep track of the positions of erased zero edges. A straight rung splits off degree $r$ below and merges it above. A curved rung inserts a cup or cap between the forks.

~~~latex
\[
 \picqt[.85]{\foreach \j/\t in {0/E,3/F,6/e,9/f}{
 \draw[ow](\j,0)--(\j,1.66)(\j+1.5,0)--(\j+1.5,1.66);
 \node at(\j+.75,-.46){$\t^{(r)}$};}
 \draw[ow](0,1.18)--node[above]{$\scriptstyle r$}(1.5,.48)
 (3,.48)--node[above]{$\scriptstyle r$}(4.5,1.18)
 (6,1.07)to[bend right=36]node[below]{$\scriptstyle r$}(7.5,1.07)
 (9,.59)to[bend left=36]node[above]{$\scriptstyle r$}(10.5,.59);}
\]
~~~

In order, the changes of degree are $(r,-r),(-r,r),(r,r),(-r,-r)$. A zero rung is the identity. On input $(a,b)$ impose

**(16A.2)**

$$
\sigma_{a,b}=\sum_{r-s=a-b}(-1)^{a+ab+r}E^{(s)}F^{(r)} .
$$

**(O3) Rungs.**
For $K=(k_1,\ldots,k_m)$ with $m\ge4$, use $E_i,F_i$ on positions $i,i+1$ for $i<m$ and $E_m=e,F_m=f$ on positions $m-1,m$. We may insert zeroes to obtain the required number of positions. Set

$$
h_i=k_i-k_{i+1}\quad(i<m),\qquad h_m=k_{m-1}+k_m-N .
$$

The adjacency relation $\sim$ is that of the $D_m$ diagram, with $1\sim\cdots\sim m-1$ and $m\sim m-2$. For $P=E,F$ impose

~~~latex
\begin{align*}
 P_i^{(a)}P_i^{(b)}&=\binom{a+b}a P_i^{(a+b)},\\
 F_i^{(b)}E_i^{(a)}&=\sum_{t=0}^{\min(a,b)}
 \binom{-h_i+b-a}t E_i^{(a-t)} F_i^{(b-t)},\\
 E_i^{(a)}F_j^{(b)}&=F_j^{(b)}E_i^{(a)} &&(i\ne j),\\
 P_i^{(a)}P_j^{(b)}&=P_j^{(b)}P_i^{(a)} &&(i\ne j,\ i\not\sim j),\\
 \sum_{r+s=n}(-1)^rP_i^{(r)}P_j^{(b)}P_i^{(s)}&=0 &&(i\sim j,\ n>b).
\end{align*}
~~~

Here $h_i$ is evaluated at the input. All powers are nonnegative and the binomial coefficients are defined by the binomial series. Rungs of degree $>N$ are zero. The relations hold even when the left side vanishes. Denote the quotient by $\mathbf{Web}_{\mathrm{O}}$.

**How many relations?**
Rungs on disjoint positions commute. Three positions and exponents up to $2N$ suffice. For the second line, fix $d=b-a$. Sum against $z^a$ to get $A(z)=(1+z)^{d-h_i}B(z)$, where $A,B$ sum $F_i^{(a+d)}E_i^{(a)}$ and $E_i^{(a)}F_i^{(a+d)}$ respectively. Both degrees are at most $N-\max(d,0)$. On a valid boundary $h_i-d$ is the mean of the two coroot values, so $|h_i-d|\le N$. Clear denominators and compare coefficients.

**Evaluation.**
Let $R=\mathbb{Z}[1/2]$, $V=R^N$. Send $a$ to $V_a=\bigwedge^a V$ and $\sigma_{a,b}$ to the flip. Use the symmetric form $b$ with antidiagonal ones, the determinant form $\bar b_a$ on $V_a$ and $\epsilon_a=(-1)^{\binom a2}$. Write $e_I$ for the increasing wedge, $I^\vee=\{N+1-i:i\in I\}$ and $\epsilon(I,J)=(-1)^{\operatorname{inv}(I,J)}$. Set a repeated wedge in a merge to zero.

~~~latex
\begin{align*}
 m_{a,b}(e_I\otimes e_J)&=\epsilon(I,J)e_{I\cup J},\quad
 &s_{a,b}(e_K)&=\sum_{\substack{I\sqcup J=K\\ |I|=a}}\epsilon(I,J)e_I\otimes e_J,\\
 b_a(e_I\otimes e_J)&=\epsilon_a \bar b_a(e_I,e_J)=\delta_{J,I^\vee},
 &c_a(1)&=\sum_{|I|=a}e_I\otimes e_{I^\vee}.
\end{align*}
~~~

By determinant expansion the split is transpose to the merge for the determinant forms $\bar b_a$. All maps intertwine $\mathrm{O}_N$. In (O1) $\epsilon_{a+b}/(\epsilon_a\epsilon_b)=(-1)^{ab}$ accounts for reversing the blocks. For (O2) act on two columns by

$$
\begin{pmatrix}1&1\\0&1\end{pmatrix}
 \begin{pmatrix}1&0\\-1&1\end{pmatrix}=
 \begin{pmatrix}0&1\\-1&1\end{pmatrix}.
$$

Read the $(b,a)$ component. On the left we transfer right, then left. On the right only the term switching every vector contributes, with sign $(-1)^{a+ab}$. We check (O3) in Section 16D.

**Three local relations.** By Theorem 16D.1 it suffices to check these on tensors.

**(16A.3)**

~~~latex
\begin{equation}\label{by:obasic}
 \picqt[.62]{\draw[ow](0,0)circle(.7);\node[left]at(-.7,0){$a$};}
 =\binom Na,\qquad
 \olens{a}{b}{a+b}
 =\binom{a+b}a\,\overt{a+b},\qquad
 \picqt[.57]{\draw[ow](-.6,0)node[below]{$\scriptstyle a$}--(.6,1.1)--(0,1.7)--(-.6,1.1)--(.6,0)node[below]{$\scriptstyle b$}(0,1.7)--(0,2.1);}
 =(-1)^{ab}\,
 \picqt[.57]{\draw[ow](-.6,0)node[below]{$\scriptstyle a$}--(0,.6)--(.6,0)node[below]{$\scriptstyle b$}(0,.6)--(0,1.5);}.
\end{equation}
~~~

For $s_{c,d}m_{a,b}$ distribute each input over the two outputs. With $a+b=c+d$ we get

**(16A.4)**

~~~latex
\begin{equation}\label{by:bialg}
 \picqt[.9]{
 \draw[ow](-.8,0)--(0,.69)--(.8,0)(-.8,2.22)--(0,1.53)--(.8,2.22);
 \draw[ow](0,.69)--node[right]{$\scriptstyle a+b$}(0,1.53);
 \foreach \x/\a/\b in {-.8/a/c,.8/b/d}
 {\node[below]at(\x,0){$\a$};\node[above]at(\x,2.22){$\b$};}
 \node at(3.14,1.1){$\displaystyle=\ \sum_{i+j=c}(-1)^{(a-i)j}$};
 \begin{scope}[xshift=7.7cm]
 \foreach\x/\a/\b in {-1.22/a/c,1.22/b/d}{
 \draw[ow](\x,0)--(\x,2.22);
 \node[below]at(\x,0){$\a$};\node[above]at(\x,2.22){$\b$};}
 \draw[ow](-1.22,.42)--(1.22,1.8);
 \draw[ow](1.22,.42)--(-1.22,1.8);
 \node[left]at(-1.22,1.1){$i$};
 \node[right]at(1.22,1.1){$b-j$};
 \node at(-.58,.48){$\scriptstyle a-i$};
 \node at(.5,.47){$\scriptstyle j$};
 \end{scope}}
\end{equation}
~~~

Use $0\le i\le a$, $0\le j\le b$. Expand the graded coproduct $u\mapsto u\otimes1+1\otimes u$ on vectors. Only the $j$ letters passing the $a-i$ letters contribute a sign.

#### Example 16A.5

Put $a=b=c=d=1$. There are just two terms. Close their tops with a cap.

~~~latex
\[
 \picqt[.66]{\draw[ow](-.5,0)--(0,.5)--(.5,0)(-.5,1.6)--(0,1.1)--(.5,1.6)(0,.5)--node[right]{$\scriptstyle2$}(0,1.1);}
 =\picqt[.66]{\draw[ow](0,0)--(0,1.6)(1,0)--(1,1.6);}
 -\picqt[.66]{\draw[ow](0,0)--(1,1.6)(1,0)--(0,1.6);}
 \qquad\Longrightarrow\qquad
 \picqt[.66]{\draw[ow](0,0)node[below]{$\scriptstyle 2$}--(0,.5)--(-.5,1)arc(180:0:.5)--(0,.5);}
 =0 .
\]
~~~

Indeed $b_1(1-\sigma_{1,1})=0$ and the merge is surjective. More generally, split $a$ into singletons and merge back to get $a!\,\mathrm{id}_a$. In the reverse order the alternating sum survives for $p\le a\le N$ but squares to zero.

**Closing only one side.**
The partial closure of a digon reduces to one strand. Closing both strands gives the second equality.

~~~latex
\[
 \picqt[.79]{\draw[ow](-.55,0)node[below]{$k$}--(0,.55)--node[left]{$\scriptstyle k+r$}(0,1.65)--(-.55,2.2)node[above]{$k$}
 (0,.55)--(.38,.17)arc(225:360:.62)--(1.4384,1.5916)arc(0:135:.62)--(0,1.65);
 \node[right]at(1.44,1.1){$r$};}
 =\binom{N-k}r\,\overt k
 \qquad\Longrightarrow\qquad
 \picqt[.74]{\draw[ow](0,0)..controls(-1.5,.7)and(-1.5,1.7)..(0,2.4)
 (0,0)..controls(1.5,.7)and(1.5,1.7)..(0,2.4)(0,0)--(0,2.4);
 \node[left]at(-1.13,1.2){$k$};\node[right]at(1.13,1.2){$r$};}
 =\binom Nk\binom{N-k}r .
\]
~~~

In an orthonormal basis the merge keeps just the $r$-subsets $J$ disjoint from $I$. The cap demands $J$ back. Signs occur twice. At $(2,1)$ this leaves $N-2$ choices.

Close the $k$-strand too and cut instead across the middle. Digon removal gives $\binom{k+r}{k}\binom N{k+r}$. We have just proved a binomial identity, and spent considerably more ink than necessary.

### 16B. A sign in a ladder relation

Put the cup *between* the strands. Below $f^{(r)}$ undoes the change of degree of $e^{(r)}$. The labels $k,l$ refer to the smaller degrees.

~~~latex
\[
 e^{(r)}=\picqt[.74]{\foreach \i/\n in {0/k,2/l}\draw[ow](\i,0)node[below]{$\n$}--(\i,1.6)node[above]{$\n+r$};
 \draw[ow](0,1.05)..controls(.55,.48)and(1.45,.48)..node[below]{$\scriptstyle r$}(2,1.05);}
 \quad=\quad
 \picqt[.74]{\draw[ow](0,0)node[below]{$k$}--(.5,.85)--(1,.35)arc(180:360:.5)--(2.5,.85)--(3,0)node[below]{$l$}
 (.5,.85)--(.5,1.6)(2.5,.85)--(2.5,1.6);\node at(1.5,.42){$\scriptstyle r$};}
 \qquad
 f^{(r)}=\picqt[.74]{\foreach \i/\n in {0/k,2/l}\draw[ow](\i,0)node[below]{$\n+r$}--(\i,1.6)node[above]{$\n$};
 \draw[ow](0,.55)..controls(.55,1.12)and(1.45,1.12)..node[above]{$\scriptstyle r$}(2,.55);}
\]
~~~

Write $e=e^{(1)}$, $f=f^{(1)}$. The cup enters the first fork from the right.

#### Proposition 16B.1

On a word of degrees $(k,l)$ the divided powers of the curved rungs satisfy

$$
f^{(b)} e^{(a)}
  =\sum_{x=0}^{\min(a,b)}
      \binom{N-k-l+b-a}{x}\,e^{(a-x)}f^{(b-x)}.
$$

In particular, for $a=b=1$,

~~~latex
\[
 \picqt[.74]{\draw[ow](0,0)node[below]{$k$}--(0,1.9)(1.5,0)node[below]{$l$}--(1.5,1.9)
 (0,.72)to[bend right=32](1.5,.72)(0,1.18)to[bend left=32](1.5,1.18);}
 -\picqt[.74]{\draw[ow](0,0)node[below]{$k$}--(0,1.9)(1.5,0)node[below]{$l$}--(1.5,1.9)
 (0,.32)to[bend left=32](1.5,.32)(0,1.58)to[bend right=32](1.5,1.58);}
 =(N-k-l)\,\picqt[.74]{\draw[ow](0,0)node[below]{$k$}--(0,1.9)(1.5,0)node[below]{$l$}--(1.5,1.9);}.
\]
~~~

**Proof.**

Over $\mathbb{C}$ use an orthonormal basis. Let $u_i$ wedge $e_i$ on the left, $\partial_i=u_i^{\mathsf t}$ for $\bar b_a$. On degree $(k,l)$

$$
e=(-1)^k\sum_i u_i\otimes u_i,\qquad
 f=(-1)^{k-1}\sum_i\partial_i\otimes\partial_i .
$$

The signs cancel in each composite. Expand $\partial_i u_j=\delta_{ij}-u_j\partial_i$ in both factors of $fe$. The four terms give $N,-k,-l,ef$, since $\sum_i u_i\partial_i$ counts the letters. Thus $[e,f]$ acts by $k+l-N$.
For $e^r$ the commuting pairs $u_i\otimes u_i$ give $r!$ copies of each subset. The signs multiply to $(-1)^{rk}\epsilon_r$, exactly the shuffle and the cup. Transpose to get the cap formula. Apply the divided-power identity from Proposition 15D.4 at $v=1$, with binomial series for negative upper entries. The matrices in the split basis are over $R$, so the equality descends.

∎

At $k=l=0$ the first diagram is a circle and the second vanishes, giving $N$ as required.
For $a=2,b=1$ on the same input,

~~~latex
\[
 \picqt[.84]{\draw[ow](0,1.64)--(0,.74)arc(180:360:.8)--(1.6,1.64)(0,1)to[bend left=32](1.6,1);
 \node[below]at(.8,-.06){$\scriptstyle 2$};}
 =(N-1)\,\picqt[.84]{\draw[ow](0,1.64)--(0,.74)arc(180:360:.8)--(1.6,1.64);}.
\]
~~~

In an orthonormal basis fix a surviving index $i$. There are $N-1$ choices of its partner. The splits put the partner on opposite sides, giving $-1$. The thick cup supplies the other minus sign.

### 16C. The graph basis in the stable range

Bend the inputs up in reverse order using the duality defined by $b_a$. We seek invariants in $W=\bigotimes_{i=1}^m V_{a_i}$. For odd $S=\sum_i a_i$ they vanish since $-1_V$ acts by $-1$. Suppose $S=2d$.

#### Definition 16C.1

A graph for $(a_1,\ldots,a_m)$ is a symmetric matrix $r=(r_{ij})$ of nonnegative integers, with zero diagonal and row sums $a_i$. For each $i<j$ with $r_{ij}>0$ draw one edge of thickness $r_{ij}$, represented by a cup of that degree. Permute the outputs to their vertices and merge at each vertex in increasing order of the neighbouring indices. Denote the resulting tensor by $g_r\in W^{\mathrm{O}_N}$.

~~~latex
\[
 \picqt[.84]{
 \foreach \x/\y/\lab in {0/2/1,3/2/2,3/0/3,0/0/4}
    \node[box,circle](a\lab)at(\x,\y){$\lab$};
 \draw[ext](a1)--node[above]{$2$}(a2);
 \draw[usual](a2)--node[right]{$1$}(a3)--node[below]{$1$}(a4)--node[left]{$1$}(a1);
 \node at(4.77,1){$\longmapsto$};
 \begin{scope}[xshift=6cm,yshift=-.58cm]
 \foreach\x/\a in {0/3,1.8/3,3.6/2,5.4/2}{
 \draw[ow](\x,2.46)--(\x,3.04)node[above]{$\a$};}
 \draw[ow](0,2.46)--(-.25,1.84)..controls(-.25,.9)and(1.54,.9)..(1.54,1.84)--(1.8,2.46);
 \draw[usual](1.8,2.46)--(2.06,1.8)..controls(2.06,.9)and(3.34,.9)..(3.34,1.8)--(3.6,2.46);
 \draw[usual](3.6,2.46)--(3.86,1.8)..controls(3.86,.9)and(5.66,.9)..(5.66,1.8)--(5.4,2.46);
 \draw[ow](0,2.46)--(.26,1.86)..controls(.26,-.5)and(5.14,-.5)..(5.14,1.86)--(5.4,2.46);
 \node at(.74,1.73){$\scriptstyle2$};
 \end{scope}}
\]
~~~

Give the four edges $12,23,34,14$ the subsets $12,3,4,5$ in an orthonormal basis. The output is $125,123,34,54$. Reordering $54$ cancels the minus sign of the degree two cup. The coefficient of $125,123,34,45$ is $+1$.

#### Theorem 16C.2 (Distinct coordinate test)

If $d\le N$, the tensors $g_r$ form a basis of $W^{\mathrm{O}_N}$ over every field of characteristic different from two.

**Proof.**

Work in an orthonormal basis over a field extension. Invariants commute with extension since they are the kernel of the coaction minus the trivial coaction. The $g_r$ are defined over the ground field.

Index wedge coefficients by tuples $(I_1,\ldots,I_m)$ of subsets. Changing the sign of one coordinate shows that its multiplicity must be even for a nonzero coefficient. First consider coefficients in which every used coordinate occurs twice. Each such coordinate joins two different vertices, defining a graph. Coordinate permutations determine these coefficients up to the signs from reordering the wedges. Hence one coefficient per graph suffices.

Assign disjoint coordinate sets of size $r_{ij}$ to the edges, and take their union at each vertex. The corresponding coefficient of $g_r$ is $\pm1$ since each coordinate determines its two endpoints. Every other graph gives zero. There is no factorial here.

Suppose now that $i$ occurs $2s\ge4$ times. Fewer than $d$ coordinates occur, so some $j$ is unused. Replace one specified occurrence of $i$ by $j$ and read this new coefficient after applying the infinitesimal rotation

$$
e_i\longmapsto e_j,\qquad
                    e_j\longmapsto-e_i
$$

to the invariant tensor. The result is zero. The original coefficient occurs with sign $\pm1$, since the replacement is unique. All other contributions have $j$ twice and $i$ only $2s-2$ times, thus using one more coordinate. Descending induction proves the claim.

∎

Here the infinitesimal rotation is $1+\epsilon X$, $\epsilon^2=0$, for the indicated skew matrix $X$. This works even over finite fields since we use algebraic groups.

#### Example 16C.3

For four boundary labels all equal to $a$, the equations for row sums force opposite edges to have equal thicknesses.

~~~latex
\[
 \picqt[.92]{
 \foreach\x/\y/\lab in {0/2.7/1,4/2.7/2,4/0/3,0/0/4}
 \node[box,circle](b\lab)at(\x,\y){$\lab$};
 \draw[ext](b1)--node[above]{$x$}(b2)(b3)--node[below]{$x$}(b4);
 \draw[det](b1)--node[left]{$y$}(b4)(b2)--node[right]{$y$}(b3);
 \draw[usual](b1)--node[above,pos=.27]{$z$}(b3);
 \draw[ow](b4)--node[below,pos=.27]{$z$}(b2);
 \node[right]at(4.93,1.36){$x+y+z=a$};}
\]
~~~

For $2a\le N$ this gives

~~~latex
\[
           \dim\End_{\byO_N}(V_a\otimes V_a)=\binom{a+2}2 .
\]
~~~

For $a=3,N=6$ this gives ten even in characteristic three, where dividing the alternating sum by six is out of the question.

### 16D. Arbitrary boundaries

For $d>N$ there are too few coordinates for the preceding proof. On $N+1$ thin strands the alternating sum $\sum_{\pi}\operatorname{sgn}(\pi)\sigma_\pi$ already vanishes since it factors through $V_{N+1}=0$.

#### Theorem 16D.1 (The orthogonal presentation)

Evaluation gives a fully faithful symmetric monoidal functor

~~~latex
\[
          \Web_{\byO}\longrightarrow\Rep(\byO_N),\qquad
              (a_1,\ldots,a_l)\longmapsto V_{a_1}\otimes\cdots\otimes V_{a_l}
\]
~~~

over $R$ and over every field of characteristic different from two.

**Proof.**

On $\bigwedge^\bullet(V\otimes R^m)$ give multidegree $K$ the type $D_m$ weight $(k_1-N/2,\ldots,k_m-N/2)$.
For the simple roots $\varepsilon_i-\varepsilon_{i+1}$ the divided powers transfer vectors between adjacent columns. For $\varepsilon_{m-1}+\varepsilon_m$ they are the pair creation and annihilation operators of Proposition 16B.1. This proves (O3). The divided-power presentation with weight idempotents outside $0\le k_i\le N$ set to zero has exactly the relations (O3). Over an algebraically closed field of characteristic different from two the orthogonal double centraliser theorem identifies this quotient with the entire orthogonal commutant. All nondegenerate symmetric forms are equivalent there.

Descend to fields by flat extension. The quotient is finite over $R$. Move all lowering operators to the right. In either half $\sum_i(m+1-i)k_i$ changes strictly in one direction and is bounded. Its field dimension is the sum of the squared Weyl dimensions over the dominant weights in the box, independent of characteristic. Thus there is no odd torsion. The inclusion into matrices stays injective modulo every odd prime, so its image is saturated. Over $\mathbb{Q}$ the image is the commutant, hence the same holds over $R$.

Draw a web in layers and pad on the right to the width of its widest layer, using at least four positions. The dashed lines below indicate degree zero. A transfer moves an empty position or performs a merge or split.

~~~latex
\[
 \picqt[.79]{
  \foreach \shiftx/\inleft/\outleft in {0/0/1,4/1/1,8/1/0}{
  \begin{scope}[xshift=\shiftx cm]
   \ifnum\inleft=0
     \draw[gray,dashed](0,0)node[below]{$0$}--(0,1.28);
     \draw[ow](1.55,0)node[below]{$b$}--(1.55,.48)--node[above]{$\scriptstyle b$}(0,1.28)--(0,1.76)node[above]{$b$};
     \draw[gray,dashed](1.55,.48)--(1.55,1.76)node[above]{$0$};
   \else
    \ifnum\outleft=1
     \draw[ow](0,0)node[below]{$a$}--(0,1.76)node[above]{$a+b$};
     \draw[ow](1.55,0)node[below]{$b$}--(1.55,.48)--node[above]{$\scriptstyle b$}(0,1.28);
     \draw[gray,dashed](1.55,.48)--(1.55,1.76)node[above]{$0$};
    \else
     \draw[ow](0,0)node[below]{$a+b$}--(0,1.76)node[above]{$a$};
     \draw[ow](0,.48)--node[above]{$\scriptstyle b$}(1.55,1.28)--(1.55,1.76)node[above]{$b$};
     \draw[gray,dashed](1.55,0)node[below]{$0$}--(1.55,1.28);
    \fi
   \fi
  \end{scope}}}
\]
~~~

By (16A.2) each permutation is a sum of ladders. Move cups and caps to the last two positions, where they are $e^{(r)}$ and $f^{(r)}$ with the appropriate empty positions. On each block the isomorphism therefore factors as

$$
\text{truncated ladders}\ \longrightarrow\
 \text{webs}\ \longrightarrow\ \text{intertwiners}.
$$

For any proposed relation choose a common width for its diagrams. The first map reaches them all, and the composite is injective. This proves faithfulness. Surjectivity of the composite gives fullness.

∎

#### Algorithm 16D.2 (Integral orthogonal test)

Fix exterior words $U,U'$ and choose $m\ge4$ large enough to accommodate both words.

**(a)** Compute the dimension $r$ over $\mathbb{Q}$ by imposing $\rho_{U'}(s_x)Z=Z\rho_U(s_x)$ for the reflection $s_x(y)=y-2b(y,x)x/b(x,x)$. Clear denominators and compare coefficients in the indeterminate vector $x$. Use minors for the exterior powers.

**(b)** List ladders with positive rung degrees and all lowerings first. Flatten their matrices into columns. Take the Smith form over $R$. Keep the $r$ changed columns with nonzero diagonal, normalising by these units and undoing the row operations.

#### Lemma 16D.3

The linear combinations obtained in Algorithm 16D.2 form a basis of $\mathrm{Hom}_{\mathrm{O}_N}(U,U')$ after every specialisation in which $2$ is invertible.

**Proof.**

Reflections generate. For a nonisotropic $y$ and an isometry $g$, at least one of $gy\pm y$ has nonzero norm. Reflect in it, then if necessary in $y$, and induct on $y^\perp$. The ladder list is finite and spans the saturated block by the proof above. Hence precisely $r$ diagonal entries survive, all units.

∎

#### Remark 16D.4

A nonzero rational minor may vanish at some primes. For $N\ge3$ in $\mathrm{End}(V_3)$,

~~~latex
\[
 \olens{1}{2}{3}=3\,\overt3
 \qquad\text{is a basis over $\Q$ and zero over $\F_3$.}
\]
~~~

### 16E. One extra vertex

The word $D=(N)$ evaluates to the determinant line $V_N$. For $\Omega=e_1\wedge\cdots\wedge e_N$ we have $\bar b_N(\Omega,\Omega)=\epsilon_N$. Hence $\theta=b_N$ sends $\Omega\otimes\Omega$ to $1$ and $\theta^{-1}=c_N$.

#### Definition 16E.1

Adjoin to the symmetric category $\mathbf{Web}_{\mathrm{O}}$ a single morphism

~~~latex
\[
    \byVol\ =\ \nu\colon\one\longrightarrow D,\qquad
            \nu\otimes\nu=\theta^{-1}.
\]
~~~

Impose $\sigma_{a,N}(1_a\otimes\nu)=\nu\otimes1_a$ for $1\le a\le N$. Denote this category by $\mathbf{Web}^{\mathrm{vol}}_N$.

Evaluation restricts the action to $\mathrm{SO}_N$ and sends $\nu(1)$ to $\Omega$. Both rules are immediate on tensors.

~~~latex
\[
 \picqt[.88]{
 \foreach\x in {0,1}{
 \draw[det](\x,.28)--(\x,1.65);
 \node[draw=darkorchid,fill=cream,inner sep=1pt]at(\x,.24){$\scriptstyle+$};}
 \node at(1.92,.92){$=$};
 \draw[det](2.85,1.65)--(2.85,.97)arc(180:360:.5)--(3.85,1.65);
 \node[below]at(3.35,.29){$\theta^{-1}$};
 \begin{scope}[xshift=5.65cm]
 \draw[ow](0,0)--(1.36,1.65);
 \draw[det](1.36,.27)--(0,1.65);
 \node[draw=darkorchid,fill=cream,inner sep=1pt]at(1.36,.24){$\scriptstyle+$};
 \node at(2.26,.92){$=$};
 \draw[ow](3.34,0)--(4.7,1.65);
 \draw[det](2.85,.27)--(2.85,1.65);
 \node[draw=darkorchid,fill=cream,inner sep=2pt]at(2.85,.24){$\scriptstyle+$};
 \end{scope}}
\]
~~~

Put $\check\nu=\theta(\nu\otimes1_D)$. Then $\check\nu\nu=1$ and $\nu\check\nu=(1_D\otimes\theta)(\theta^{-1}\otimes1_D)=1_D$ by the snake.

#### Theorem 16E.2 (Even and odd parts)

For exterior words $U,U'$ there is an isomorphism

~~~latex
\begin{align*}
 \Hom_{\Web_{\byO}}(U,U')\ \oplus\ \Hom_{\Web_{\byO}}(D\otimes U,U')
 &\xrightarrow{\ \sim\ }\Hom_{\bySOweb_N}(U,U'),\\
 (f,g)&\longmapsto f+g(\nu\otimes1_U).
\end{align*}
~~~

The two summands are the even and odd parts, respectively.
Evaluation identifies this space with all $\mathrm{SO}_N$-intertwiners over $R$ and over every field of characteristic different from two.

**Proof.**

Slide all occurrences of $\nu$ to the bottom left and remove pairs. This proves surjectivity onto the diagram space.

For injectivity and fullness take the isometry $s$ interchanging $e_1,e_N$ and fixing the other basis vectors. It has determinant $-1$ and order two. Conjugation by $s$ acts on the $\mathrm{SO}_N$-maps $U\to U'$ by

$$
f\longmapsto s_{U'}f s_U^{-1}.
$$

The projectors $(1\pm s)/2$ split this Hom space into eigenspaces. The $+1$ eigenspace consists of $\mathrm{O}_N$-maps since $\mathrm{O}_N=\mathrm{SO}_N\rtimes\langle s\rangle$. For $f$ in the $-1$ eigenspace, $\Omega\otimes u\mapsto f(u)$ defines an $\mathrm{O}_N$-map $D\otimes U\to U'$, with inverse given by inserting $\Omega$. Apply Theorem 16D.1. The argument works over $R$ since $2$ is a unit and the same component decomposition holds.

∎

**Odd times odd.**
For $g\colon DU\to U'$ and $h\colon DU'\to U''$ the two boxes disappear.

~~~latex
\[
 \picqt[.79]{\ohg\foreach\x in {-.2,.4}\node[draw=darkorchid,fill=cream,inner sep=1.4pt]at(\x,.44){$\scriptstyle+$};}
 =\picqt[.79]{\ohg\draw[det](-.2,.56)arc(180:360:.3);}
 = h(1\otimes g)(\theta^{-1}\otimes1_U).
\]
~~~

### 16F. Complementing boundary degrees

The determinant trades degree $a$ for degree $N-a$. Put

~~~latex
\[
 H_a=\ \epsilon_a\,
 \picqt[.76]{\draw[det](0,0)node[below]{$D$}--(0,.6);
 \draw[ow](-.78,1.85)node[above]{$N-a$}--(0,.6)--(.55,1.15)arc(180:0:.55)--(1.65,0)node[below]{$a$};}
 \qquad
 H_a(d\otimes u)=(1\otimes \bar b_a)(s_{N-a,a}(d)\otimes u).
\]
~~~

For $u=e_J$ the cap selects $I=J^\vee$. The output is the complement with coefficient $\epsilon_a\epsilon(I^c,I)$ for $d=\Omega$. Thus $H_a$ is invertible and

~~~latex
\[
 \picqt[.72]{\draw[det](0,0)node[below]{$D$}--(0,.5)(1,1.75)--(1,2.2);
 \draw[ow](1,0)node[below]{$a$}--(1,.5)(2,0)node[below]{$a$}--(2,.75)--(1,1.75)--(.5,1.25)--(.5,.5);
 \node[ip,minimum width=1.3cm]at(.5,.65){$H_a$};}
 =\epsilon_a\,\picqt[.72]{\draw[det](0,0)node[below]{$D$}--(0,2.2);\draw[ow](1,0)node[below]{$a$}--(1,.45)arc(180:0:.5)--(2,0)node[below]{$a$};}
 \qquad H_a(d\otimes u)\wedge w=\bar b_a(u,w)d .
\]
~~~

#### Proposition 16F.1 (Two graph tests)

Let $W=\bigotimes_i V_{a_i}$, and let $\epsilon\in\{0,1\}$ index the even and odd parts of $W^{\mathrm{SO}_N}$, respectively. Choose $C\subseteq\{1,\ldots,m\}$ with $|C|\equiv\epsilon\pmod2$. Set $a_i'=N-a_i$ for $i\in C$ and $a_i'=a_i$ otherwise. Then the $\epsilon$-part is isomorphic to $(\bigotimes_i V_{a_i'})^{\mathrm{O}_N}$. It vanishes for odd $S'=\sum_i a_i'$ and has the graph basis for even $S'\le2N$.

**Proof.**

The even part uses no determinant line and the odd part uses one. Introduce pairs of determinant lines by $\theta^{-1}$ until there are $|C|$ of them, then apply $H_{a_i}$ to the chosen factors. These are invertible operations. Apply Theorem 16C.2.

∎

**Minimizing the total degree.**
Complement every $a_i>N/2$. To correct the parity toggle one index minimizing $|N-2a_i|$. This is optimal since all changes now have nonnegative cost. The empty boundary has just the even scalar.

#### Example 16F.2

For $N=8$ and $(7,7,4,2)$ take $C=\{1,2\}$ or $\{1,2,3\}$. Both give $(1,1,4,2)$. Every edge must meet the vertex of degree four.

~~~latex
\[
 \picqt[.78]{\foreach \x/\a in {0/1,1.4/1,2.8/4,4.2/2}
 \node[draw,circle,inner sep=2pt](u\a\x) at(\x,0){$\a$};
 \draw[ow](.27,0)to[bend right=42](2.6,-.2)(1.68,0)--(2.52,0)(3.08,0)--node[above]{$\scriptstyle2$}(3.92,0);}
 \quad\Longrightarrow\quad
 \dim W^{\SO_8}=1+1=2 .
\]
~~~

The two tensors differ by the Hodge operation on the degree four factor.

#### Example 16F.3

For $N=6$ and $(3,3,3,3)$ complementing any one factor leaves the degrees unchanged. Hence Example 16C.3 gives

$$
\dim\mathrm{End}_{\mathrm{SO}_6}(V_3\otimes V_3)=10+10=20 .
$$

This also gives the answer in characteristic three.

#### Corollary 16F.4

For $N=2n$ put $*=H_n(\Omega\otimes-)$ on $V_n$. Then

~~~latex
\[
 *^2=\picqt[.58]{\foreach\j in {0,2.35}{
 \draw[ow](0,\j)--(0,\j+.84)arc(0:180:.48)--(-1.38,\j+.42)--(-1.8,\j+.84)..controls(-2.8,\j+1.94)and(0,\j+1.35)..(0,\j+2.35);
 \draw[det](-1.38,\j+.42)--(-1.38,\j);
 \node[draw=darkorchid,fill=cream,inner sep=1pt] at(-1.38,\j){$\scriptstyle+$};}}
 =\overt n,\qquad e_\pm=\frac{1\pm *}{2}.
\]
~~~

The two idempotents split $V_n$ into summands of equal dimension.

**Proof.**

In the antidiagonal basis the form pairs $e_I$ with $e_{I^\vee}$, where $I^\vee=\{N+1-i\mid i\in I\}$. In increasing order the coefficient is $(-1)^{\binom n2}$. Thus

$$
* e_I=(-1)^{\binom n2}
           \epsilon((I^\vee)^c,I^\vee)e_{(I^\vee)^c}.
$$

On applying this twice the two shuffle signs agree. Taking complements interchanges the blocks and reversing the order reverses the comparison, cancelling the interchange. Hence $*^2=1$. The determinant $-1$ element $s$ anticommutes with $*$ by equivariance of $H_n$ and exchanges the eigenspaces.

∎

For comparison, an orthonormal basis with its standard volume gives $*^2=(-1)^{n^2}$. We absorbed the discriminant in the split form.

#### Example 16F.5

Take $N=4$. The wedge $e_{14}$ is sent to $-e_{23}$ and back with another minus sign. In the same basis the two projectors are given by

~~~latex
\[
 e_\pm=\tfrac12\left(
 \overt2\ \mp\
 \picqt[.75]{\draw[ow](0,0)node[below]{$\scriptstyle2$}--(0,.84)arc(0:180:.48)--(-1.38,.42)--(-1.8,.84)--(-1.8,1.48);
 \draw[det](-1.38,.42)--(-1.38,0);
 \node[draw=darkorchid,fill=cream,inner sep=1pt] at(-1.38,0){$\scriptstyle+$};}
 \right),
 \qquad
 \begin{array}{c|rrr}
 &e_{12}&e_{13}&e_{14}\mp e_{23}\\ \hline
 *&-e_{12}& e_{13}&\pm(e_{14}\mp e_{23})
 \end{array}
\]
~~~

The reversed $\mp$ in the web comes from $s_2=-1$.

### 16G. Tilting modules for the two orthogonal groups

Use a split torus with weights of $V$ given by $\pm\varepsilon_i$ and, for odd $N$, a single zero. For the connected group the weights in question are integral tuples. Half-integral spin weights are absent.

$$
\begin{array}{c|l}
 N&\text{dominant tuples}\\ \hline
 2n+1&\lambda_1\ge\cdots\ge\lambda_n\ge0\\
 2n&\lambda_1\ge\cdots\ge\lambda_{n-1}\ge|\lambda_n|
\end{array}
$$

Let $\gamma_a=\varepsilon_1+\cdots+\varepsilon_a$ and in even dimension put
$\gamma_n'=\varepsilon_1+\cdots+\varepsilon_{n-1}-\varepsilon_n$.

#### Lemma 16G.1

Each $V_a$ is absolutely simple for $\mathrm{O}_N$. For $a<N/2$ its restriction to $\mathrm{SO}_N$ is an absolutely simple tilting module of highest weight $\gamma_a$. For $N=2n$ the two summands of $V_n$ are absolutely simple tilting modules with highest weights $\gamma_n,\gamma_n'$ in some order.

**Proof.**

Work over the algebraic closure. In an orthonormal basis the sign changes of the coordinates have distinct characters on the different basis wedges. Their order is a power of two. Thus a nonzero submodule contains a basis wedge. Permutations give all of them. This proves the first assertion.

The restriction of a simple orthogonal module is semisimple. A simple submodule for the connected group and its translate by $s$ agree or have zero intersection, and their sum is stable under the full group. For $a<N/2$ the odd endomorphism space vanishes. Sign changes force each coordinate to occur an odd number of times in a determinant tensor, requiring at least $N$ indices. The even part has dimension one, proving simplicity. In middle degree both parts have dimension one by Proposition 16F.1, so the two nonzero summands are simple.

The highest vectors are the wedges of the first $a$ positive basis vectors, together in the middle degree with the wedge in which the last positive basis vector is replaced by its opposite. The corresponding Weyl dimensions are $\binom Na$ and $\tfrac12\binom{2n}n$ respectively. For a verification put $\rho_i=n-i+\tfrac12$ in odd dimension and $\rho_i=n-i$ in even dimension. In the Weyl product replace $\rho_i$ by $b_i=\rho_i+1$ for $i\le a$, keeping the other entries. Then

$$
\prod_{i<j}\frac{b_i^2-b_j^2}{\rho_i^2-\rho_j^2}
    \cdot
 \begin{cases}
    \prod_i b_i/\rho_i &N=2n+1,\\
    1 &N=2n
 \end{cases}
 =
 \begin{cases}
  \binom Na &a<N/2,\\
  \tfrac12\binom{2n}n&a=n,\ N=2n .
 \end{cases}
$$

Indeed only $\rho_a$ is removed from the list, and $\rho_1+1$ is inserted. Cancel the common differences of squares. Changing the sign of the last entry in the even case leaves the product unchanged. The indicated simple modules therefore exhaust their Weyl dimensions and are tilting. All objects and highest lines are defined over the split field, so these assertions descend.

∎

#### Theorem 16G.2

For the split groups at $q=1$ over every field of characteristic different from two, evaluation induces equivalences

~~~latex
\[
    \Kar(\bySOweb_N)\simeq\Tilt(\SO_N),
       \qquad \Kar(\Web_{\byO})\simeq\Tilt(\byO_N).
\]
~~~

**Proof.**

For odd $N$ successive differences express a dominant tuple as a nonnegative sum of $\gamma_a$, $a\le n$. For even $N$ first subtract $|\lambda_n|$ copies of $\gamma_n$ or $\gamma_n'$ according to the sign of $\lambda_n$. The last entry is then zero. By Lemma 16G.1 all these generators occur, including the summands cut out by $e_\pm$. Complementation handles the higher exterior degrees. This gives generation for $\mathrm{SO}_N$, and Theorem 16E.2 gives full faithfulness.

An orthogonal module $M$ with tilting restriction is a summand of $\operatorname{Ind}_{\mathrm{SO}_N}^{\mathrm{O}_N}\operatorname{Res}M\simeq M\otimes(\mathbf{1}\oplus D)$ by the two cosets and $2\in k^\times$. For an exterior word $U$ the same formula expresses the induction of its restriction in exterior words, since $D=V_N$. Induction preserves direct summands, proving generation for $\mathrm{O}_N$. Conversely every exterior word and its summands restrict to tilting modules. Apply Theorem 16D.1 for full faithfulness.

∎

#### Remark 16G.3

The Weyl modules of the disconnected group are obtained by induction from a nonfixed highest weight orbit or by the two extensions at a fixed weight. The induced Weyl module in the fixed case is the sum of these extensions, by splitting the involution on its two copies. The same holds for dual Weyl modules. Thus the restriction of a tilting has both flags, and induction of a connected tilting has both flags. The summand argument in the proof gives the converse.

### 16H. Two orthogonal quantum groups in every fibre

Return to arbitrary $q\ne0$ and the connected split root datum of $\mathrm{SO}_N$, including in characteristic two. The quantum orthogonal calculus deforms both the exterior powers and the relations. In particular the ordinary flip need not intertwine. For two root data we can work in every fibre by grouping letters.

#### Lemma 16H.1 (Grouping letters)

Suppose evaluation on a web category is fully faithful and identifies its additive idempotent completion with $\mathbf{Tilt}_q(X)$. Let $Q\subseteq X'\subseteq X$ be an intermediate weight lattice such that each letter is homogeneous for $X/X'$. Choose words of degree zero as new letters, and take the full subcategory on their concatenations. Suppose the evaluations of these words have unique highest weights of multiplicity one, generating the dominant monoid of $X'$. Then the additive idempotent completion of this subcategory is equivalent to $\mathbf{Tilt}_q(X')$.

**Proof.**

By Lemma 5C.4 the maps between degree zero words are the original maps, so evaluation is fully faithful. The new words are tilting and every allowed dominant weight is the highest weight of such a word. Split off its highest weight summand.

∎

Only the boundary is grouped. Expand the new letters and use the original relations in the interior. In $\mathbf{Web}_6$ write $1,2$ for $\mathsf{V},\mathsf{L}$ respectively. The two $1$-edges form one grouped letter.

~~~latex
\[
 \picqt[.93]{
 \foreach \x in {0,4,8}{
 \begin{scope}[xshift=\x cm]
 \draw[darkorchid,rounded corners=2pt,thick](-.27,-.16)rectangle(1.47,.26);
 \draw[darkorchid,rounded corners=2pt,thick](-.27,2.04)rectangle(1.47,2.46);
 \foreach\i in {0,1.2}\node[below]at(\i,-.19){$1$};
 \end{scope}}
 \draw[usual](0,0)--(0,2.3)(1.2,0)--(1.2,2.3);
 \draw[usual](4,0)--(4.6,.74)--(5.2,0)(4,2.3)--(4.6,1.56)--(5.2,2.3);
 \draw[ext](4.6,.74)--node[right]{$2$}(4.6,1.56);
 \draw[usual](8,0)--(8,.33)arc(180:0:.6)--(9.2,0)
          (8,2.3)--(8,1.97)arc(180:360:.6)--(9.2,2.3);}
\]
~~~

### 16I. The grouped category for $\mathrm{SO}_5$

In type $B_2$ write $\varpi_1$ for the highest weight of the five-dimensional vector Weyl module and $\varpi_2$ for the spin weight. Reversing the order of the two vertices identifies the simply connected datum with $C_2$.

~~~latex
\[
 \picqt[.9]{
 \foreach \x/\a/\b/\lab in {0/1/2/short,5/2/1/long}{
 \node[draw,circle,fill=cream,minimum size=.8cm](u\a)at(\x,1.75){$\omega_\a$};
 \node[draw,circle,fill=cream,minimum size=.8cm](d\a)at(\x,0){$\varpi_\b$};
 \draw[<->,darkorchid,thick](u\a)--(d\a);
 \node[above]at(\x,2.26){\lab};}
 \foreach \y in {0,1.75}{
 \draw[usual](.46,\y+.07)--(4.54,\y+.07)(.46,\y-.07)--(4.54,\y-.07);
 \draw[usual](2.8,\y+.32)--(2.25,\y)--(2.8,\y-.32);}
 \node[right]at(6,1.75){$C_2$};
 \node[right]at(6,0){$B_2$};}
\]
~~~

In both rows the short parameter is $v$ and the long one is $v^2$. The lattice of $\mathrm{SO}_5$ in $C_2$ coordinates consists of the weights $r\omega_1+s\omega_2$ with $r$ even. Thus keep the following two letters from Lecture 14.

~~~latex
\[
 \begin{array}{c|c|c|c}
    \text{old word}&B_2\text{ top}&\text{dimension}&\text{picture}\\ \hline
    \byL&\varpi_1&6&\byStick{ext}\\[3pt]
    \byV\byV&2\varpi_2&16&\byIdPair
 \end{array}
\]
~~~

#### Corollary 16I.1

For every field $k$ and $q\in k^\times$ the full subcategory of $\mathbf{Web}_{6,k}$ on concatenations of $\mathsf{L}$ and $\mathsf{V}\mathsf{V}$ has additive idempotent completion equivalent to $\mathbf{Tilt}_q(\mathrm{SO}_5)$.

**Proof.**

The displayed top weights freely generate the required dominant monoid. Apply Lemma 16H.1 to Theorem 14G.3.

∎

**How big are the two top summands?**
The first has dimension five or six by Corollary 14B.3. For the second work in the three-dimensional endomorphism algebra of $\mathsf{V}\mathsf{V}$. Set

$$
A=m^\dagger m,\qquad P=\beta^\dagger\beta,\qquad
          h=q+q^{-1},\quad g=q^3+q^{-3}.
$$

The paths through $2\omega_1,\omega_2,0$ give the three pictures above, in order $1,A,-P$. In particular the cup has a minus sign. Reduce the middle digon.

**(16I.2)**

~~~latex
\begin{equation}\label{by:table5}
 \picqt[.72]{\draw[usual](-.55,0)--(0,.55)--(.55,0)(-.55,3)--(0,2.45)--(.55,3)(0,.92)--(-.58,1.5)--(0,2.08)--(.58,1.5)--cycle;\draw[ext](0,.55)--(0,.92)(0,2.08)--(0,2.45);}
 = h\,\oA -q^4(q^2-1)\,\oP,\qquad
 \begin{aligned}
 A^2&=hA+q^4(q^2-1)P,\\
 AP&=PA=q^2gP,\\
 P^2&=hgP .
 \end{aligned}
\end{equation}
~~~

Insert Calculation 14C.3 and use $m^\dagger z=q^3\beta^\dagger$, $\tau m=q^{-1}\beta$. For $PA$ use $\beta m^\dagger=(1+q^6)\tau$. For $P^2$ remove the thin loop.

#### Proposition 16I.3

For $\mathrm{SO}_5$ the dimensions of the indicated indecomposable tilting modules are

$$
\begin{array}{c|ccc}
 & h g\ne0&h\ne0,\ g=0& h=0\\ \hline
 T_q(\varpi_1)&5&5&6\\
 T_q(2\varpi_2)&10&11&16
 \end{array}
$$

**Proof.**

If $h\ne0$ the projector onto the five-dimensional summand is $h^{-1}m^\dagger e m$ with $e=1-z\tau/h$ from Lecture 14, since $e m m^\dagger e=h e$. The cap and its adjoint span the two Hom spaces for the trivial module, and their composite is $hg$. Thus the trivial module splits off precisely when $hg\ne0$. If $h\ne0$ and $g=0$, its Weyl section belongs to the highest weight summand, giving dimension eleven.

If $h=0$, also $g=0$. The subspace spanned by $A,P$ is a nilpotent ideal by (16I.2). Its quotient is the ground field. The entire pair of thin strands is therefore indecomposable.

∎

#### Example 16I.4

At a primitive twelfth root over $\mathbb{C}$ use the middle column. At $q=\mathrm i$ the last column gives

~~~latex
\[
 A^2=2\,\oP,\qquad A^3=0,\qquad \End(\byV\byV)\cong\C[A]/(A^3).
\]
~~~

At $q=1$ over $\mathbb{F}_2$ the dimension is still sixteen, but *every* product of $A,P$ vanishes. The radical now has square zero.

### 16J. The grouped category for $\mathrm{SO}_6$

The simply connected datum of $D_3$ is $A_3$. Match the six-dimensional vector Weyl module with the middle fundamental representation of $\mathrm{SL}_4$. The other two fundamental weights of $A_3$ correspond to the two half-spin weights. Consequently the lattice of $\mathrm{SO}_6$ is

$$
\left\{r\omega_1+s\omega_2+t\omega_3\ \middle|\
                                    r+t\equiv0\pmod 2\right\}.
$$

Indeed the quotient of the $A_3$ weight lattice by its root lattice records $r+2s+3t$ modulo four. The intermediate index two lattice imposes the displayed parity.

Use the $\mathrm{SL}_4$ exterior web category, with thin letter $1$ and dual letter $3$. Keep the following words.

$$
\begin{array}{c|c|c}
     \text{letters}& A_3\text{ top}&\text{dimension}\\ \hline
          2&\omega_2&6\\
          11&2\omega_1&16\\
          13&\omega_1+\omega_3&16\\
          33&2\omega_3&16
  \end{array}
$$

#### Corollary 16J.1

For every field $k$ and $q\in k^\times$ the full web subcategory on concatenations of $2,11,13,33$ has additive idempotent completion equivalent to $\mathbf{Tilt}_q(\mathrm{SO}_6)$.

**Proof.**

If $r,t$ are both even use pairs $11,33$. If both are odd remove one pair $13$ first. The middle fundamental weight is unrestricted. This proves generation of the dominant monoid. Apply the type $A$ equivalence and Lemma 16H.1.

∎

**Which pairs can we shorten?**
Each pair has two Weyl sections of multiplicity one by the exterior Pieri rule. For $11$ the lower section has weight $\omega_2$, and the split followed by the merge acts on it by $[2]_q$. The same holds for $33$ by duality. For $13$ the lower section is trivial, with composite the thin $\mathrm{SL}_4$ loop up to a unit. It vanishes precisely at $[4]_q=0$. Thus

$$
\begin{array}{c|ccc}
   & [2]_q=0 &[2]_q\ne0,\ [4]_q=0 &[4]_q\ne0\\ \hline
 \dim T_q(2\omega_1)&16&10&10\\
 \dim T_q(\omega_1+\omega_3)&16&16&15\\
 \dim T_q(2\omega_3)&16&10&10
 \end{array}
$$

The six-dimensional module is always indecomposable. At $q=1$ in odd characteristic the two ten-dimensional summands of distinct highest weights are the two halves of the middle exterior power of the vector module for $\mathrm{SO}_6$.

#### Example 16J.2

At a primitive eighth root over $\mathbb{C}$, $[2]_q\ne0$ and $[4]_q=0$. Each pair of equal chirality has a six-dimensional summand. The pair of opposite chirality is indecomposable. In the $\mathrm{SL}_4$ web category the three composites are

~~~latex
\[
 \oQdigon112{usual}{usual}{ext}\ne0,\qquad
 \oQdigon134{usual}{ext}{det}=0,\qquad
 \oQdigon332{ext}{ext}{ext}\ne0 .
\]
~~~

In the middle picture $4$ is the trivialised determinant. On the right the fork is the dual of the left fork, using the same determinant identifications. The pictures show composites on the lower sections.

#### Warning 16J.3

An isomorphism of based root data transports the divided-power form, including the node parameters. The chosen integral lattices can still differ. For $[2]_q=0$ the six-dimensional generator in Corollary 16I.1 even has a different dimension from the vector Weyl module of $\mathrm{SO}_5$.

#### Exercise 16J.4

The middle digon in the example vanishes at a primitive eighth root. Interchange the order of the two maps. Does the resulting endomorphism of $13$ vanish as well? Compute the whole endomorphism algebra.

**Answer.** Put $e=s_{1,3}m_{1,3}$. The middle digon is $m_{1,3}s_{1,3}=[4]_q\,1_4$. Hence

~~~latex
\[
 \picqt[.78]{\draw[det](0,.56)--(0,.9)(0,2.14)--(0,2.48);
 \draw[usual](0,.9)..controls(-.82,1.28)and(-.82,1.76)..(0,2.14);
 \draw[ext](0,.9)..controls(.82,1.28)and(.82,1.76)..(0,2.14);
 \fill(0,.9)circle(2.1pt)(0,2.14)circle(2.1pt);\oQpair{2.48}}
 \qquad =\qquad [4]_q\,
 \picqt[.78]{\draw[det](0,.56)--(0,2.48);\oQpair{2.48}}
 \qquad\text{or}\qquad e^2=[4]_q e.
\]
~~~

The merge is onto and the split is injective. Indeed the term indexed by $\{1\}$ and $\{2,3,4\}$ has a unit coefficient in each map. So $e$ has rank one even when its square vanishes. The two Weyl sections give endomorphism dimension two. Since the identity has rank sixteen we have found a basis, and

$$
\mathrm{End}(13)\simeq k[X]/(X^2-[4]_qX).
$$

At the eighth root this is the algebra of dual numbers. The vanished digon leaves us with a nonzero nilpotent.
**All four coefficients.**
For arbitrary $q$, try the input $x_1\otimes x_{234}$. Write $u_j=x_j\otimes x_{\{1,2,3,4\}\setminus\{j\}}$ for $j=1,2,3,4$. The two vertices of (10B.4) and (10B.5) give

~~~latex
\[
 \picqt[1.02]{\draw[det](0,.56)--node[right]{$\scriptstyle4$}(0,1.49);
 \oQpair{1.49}\node[fill=white,below]at(.58,0){$234$};\node[above]at(-.58,2.05){$j$};\node[above]at(.58,2.05){$\widehat j$};}
 \quad\longmapsto\quad
 \begin{aligned}
 e(u_1)&=q^{-3}u_1-q^{-2}u_2+q^{-1}u_3-u_4,\\
 e(u_j)&=(-q)^{j-1}e(u_1),\\
 e^2(u_1)&=(q^{-3}+q^{-1}+q+q^3)e(u_1).
 \end{aligned}
\]
~~~

Here $\widehat j$ means delete $j$ from $1234$. At the eighth root every term on the first line survives and the four contributions on the last line cancel.

For comparison, take $11$ at the same root. The two idempotents are

~~~latex
\[
 \frac{1}{[2]_q}\,
 \picqt[.89]{\draw[ext](0,.56)--(0,1.49);\foreach\x/\a/\b in {-.58/210/150,.58/-30/30}{
 \draw[usual](\x,0)to[out=90,in=\a](0,.56)(\x,2.05)to[out=-90,in=\b](0,1.49);}
 \fill(0,.56)circle(2.1pt)(0,1.49)circle(2.1pt);}
 \qquad\text{and}\qquad
 \picqt[.89]{\draw[usual](0,0)--(0,2.05)(1.16,0)--(1.16,2.05);}
 -\frac{1}{[2]_q}\,
 \picqt[.89]{\draw[ext](0,.56)--(0,1.49);\foreach\x/\a/\b in {-.58/210/150,.58/-30/30}{
 \draw[usual](\x,0)to[out=90,in=\a](0,.56)(\x,2.05)to[out=-90,in=\b](0,1.49);}
 \fill(0,.56)circle(2.1pt)(0,1.49)circle(2.1pt);}.
\]
~~~

The first projector has six-dimensional image. The second annihilates the fork and has rank ten.

**Two crossings detect the nilpotent.**
Return to $13$, still in the exterior calculus of $\mathrm{SL}_4$. Apply $R^-_{1,3}$ and then $R^-_{3,1}$.

~~~latex
\[
 \picqt[.78]{\wCross13-\begin{scope}[yshift=1.72cm]\wCross31-\end{scope}
 \node[below]at(0,0){$1$};\node[below]at(1.23,0){$3$};}
 =q^{-2}\,\picqt[.81]{\draw[wo](0,0)--(0,2.4);\draw[we](1.23,0)--(1.23,2.4);}
 +q^2(q-q^{-1})\,\picqt[.81]{\draw[wd](0,.56)--(0,1.84);\oQpair{1.84}}\,.
\]
~~~

On the highest tensor the two crossings act by $q^{-2}$. After a full merge each of the six thin crossings acts by $-q$ by (10C.1). Hence over $\mathbb{Q}(v)$ the coefficient of $e$ is $(v^6-v^{-2})/[4]=v^2(v-v^{-1})$. The identity is integral. At a primitive eighth root the difference from the scalar part has rank one and square zero.

## Lecture 17. Seven, eight, fourteen and twenty-two

*Two integral letters for the exceptional group of rank two*

In type $G_2$ we replace the two fundamental Weyl modules of dimensions seven and fourteen by tilting modules $H,X$ of dimensions eight and twenty-two. On $\mathbf{1},H,X$ the generators and relations are

$$
\mathbf{1}\ \underset{p}{\overset{i}{\rightleftarrows}}\ H\
 \underset{\pi}{\overset{j}{\rightleftarrows}}\ X,
 \qquad pi=[2]\,1_{\mathbf{1}},\qquad
 \pi j=[3]\,1_H-[2]_{v^3}ip.
$$

These relations present the full linear category on the three objects over every commutative $\mathbb{A}$-algebra. We also give bases for invariant functionals on up to six copies of $H$. A finite local presentation for both colours remains open.

### 17A. The weights and four polynomials

Take the short simple root $\alpha$ first and the long one $\beta$ second. Thus

~~~latex
\[
 A=\begin{pmatrix}2&-3\\-1&2\end{pmatrix},\qquad
 \theta=\omega_1=2\alpha+\beta,\qquad
 \gamma=\omega_2=3\alpha+2\beta.
\]
~~~

The highest short and long roots are $\theta$ and $\gamma$, respectively. Write $\chi_\lambda$ for the Weyl character of highest weight $\lambda$. Over $\mathbb{A}$ put

**(17A.1)**

$$
x=[2],\qquad d=[3]=x^2-1,\qquad z=[2]_{v^3}=x^3-3x,\qquad
 y=xz-d=v^4+v^{-4}-1 .
$$

Here $d$ denotes a Laurent polynomial. The symmetrising integers are $1,3$.

~~~latex
\[
\picqt[1.04]{\begin{scope}[x={(1.42cm,0cm)},y={(-2.13cm,1.22976cm)}]
 \draw[darkspinach!45,thick](1,0)--(2,1)--(1,1)--(-1,0)--(-2,-1)--(-1,-1)--cycle;
 \draw[gray,thick](3,1)--(3,2)--(0,1)--(-3,-1)--(-3,-2)--(0,-1)--cycle;
 \foreach \a/\b in {1/0,2/1,1/1,-1/0,-2/-1,-1/-1}
 \fill[darkspinach](\a,\b)circle(2.65pt);
 \foreach \a/\b in {3/1,3/2,0/1,-3/-1,-3/-2,0/-1}
 \fill[black](\a,\b)circle(2.65pt);
 \draw[darkorchid,thick](0,0)circle(4.5pt);\fill[darkorchid](0,0)circle(2pt);
 \node[right]at(1.14,0){$\alpha$};
 \node[left]at(0,1){$\beta$};
 \node[above right]at(2,1){$\theta$};
 \node[above]at(3,2){$\gamma$};
 \node[right]at(3,1){$3\alpha+\beta$};
 \node[below right]at(1,1){$\alpha+\beta$};
 \end{scope}
 \node[right]at(4.45,.78){\textcolor{darkspinach}{short roots}};
 \node[right]at(4.45,0){long roots};
 \node[right]at(4.45,-.78){\textcolor{darkorchid}{zero twice}};}
\]
~~~

The weights of $V=\Delta_\mathbb{A}(\theta)$ are the six short roots and zero, each once. The adjoint module $U=\Delta_\mathbb{A}(\gamma)$ has all twelve roots and zero twice, as drawn. The saturated interval of dominant weights below $\gamma$ is

~~~latex
\[
                   0<\theta<\gamma .
\]
~~~

Indeed $a\theta+b\gamma\le\gamma$ implies $2a+3b\le3$ and $a+2b\le2$ for $a,b\ge0$.

### 17B. The eight-dimensional module $H$

By Theorem 5E.1 the short-root form on $V$ has entry $x$ at weight zero. The lowering operators are shown below, with coefficient one unless indicated.

~~~latex
\[
 \picqt[.95]{\foreach \j/\a in {0/\theta,1/{\alpha+\beta},2/\alpha,3/0,4/{-\alpha},5/{-\alpha-\beta},6/{-\theta}}
 {\node[circle,fill=darkspinach,inner sep=2.1pt](g\j)at(1.86*\j,0){};
 \node[below]at(1.86*\j,-.2){$\scriptstyle\a$};}
 \foreach \j/\k/\a in {0/1/1,1/2/2,2/3/1,3/4/1,4/5/2,5/6/1}
 \draw[usual,->](g\j)--node[above]{$\scriptstyle F_\a$}(g\k);
 \draw[very thick,->,darkorchid](g2)to[bend left=40]node[above]{$\scriptstyle F_1^{(2)}$}(g4);
 \node[below,black]at(6.51,-.05){$\scriptstyle x$};}
\]
~~~

Let $u_\delta$ denote the vector at the short root $\delta$, and put $t=F_1u_\alpha$. The reverse $E_1$ arrow leaving zero has coefficient $x$ and the reverse divided-power arrow has coefficient one. To obtain $H$ adjoin a vector $h$ at weight zero with

$$
E_1 h=u_\alpha,\quad F_1 h=u_{-\alpha}.
$$

All other positive degree divided powers on $h$ vanish. By Theorem 5F.3, $H$ is an integral tilting module. Define

**(17B.1)**

$$
i(1)=xh-t,\qquad p(h)=1,\qquad p(V)=0.
$$

A dot starting a strand denotes $i$ and a dot ending it denotes $p$. The two orders of composition give the following matrices at weight zero in the basis $t,h$.

~~~latex
\[
 \picqt[.72]{\draw[ext](0,0)--(0,1.64);\foreach \y in {0,1.64}\fill[darkorchid](0,\y)circle(.12);}
 =\begin{pmatrix}0&1\end{pmatrix}\binom{-1}{x}=x,\qquad
 \picqt[.72]{\draw[ext](0,0)--(0,.5)(0,1.14)--(0,1.64);\foreach\y in {.5,1.14}\fill[darkorchid](0,\y)circle(.12);}
 =\binom{-1}{x}\begin{pmatrix}0&1\end{pmatrix}
 =\begin{pmatrix}0&-1\\0&x\end{pmatrix}.
\]
~~~

At $x=0$ the second web takes $h$ to $-t$ and squares to zero.

### 17C. The adjoint form

Write $u'_\delta$ for root vectors of $U$, normalised as below. Starting at $u'_\gamma$ put

~~~latex
\[
 u'_{3\alpha+\beta}=F_2u'_\gamma,\qquad
 u'_{(3-j)\alpha+\beta}=F_1^{(j)}u'_{3\alpha+\beta}\quad(0\le j\le3),
 \qquad u'_\alpha=F_2u'_{\alpha+\beta}.
\]
~~~

We will need the two vectors at zero,

$$
t_1=F_1u'_\alpha,\qquad t_2=F_2u'_\beta .
$$

#### Lemma 17C.1

There are integral bases in which the Gram matrices of the normalised forms $c_\theta,c_\gamma$ of Section 3D on the indicated weight spaces are

$$
\begin{array}{c|c|c|c}
 &\text{long roots}&\text{short roots}&0\\ \hline
 V&\text{absent}&1&x\\[1mm]
 U&1&d&\begin{pmatrix}xd&d\\d&z\end{pmatrix}.
 \end{array}
$$

On the zero weight space of $U$ the basis is $t_1,t_2$ and the determinant is $dy$.

**Proof.**

The relevant part of the positive weight diagram is

~~~latex
\[
 \picqt[.93]{
 \node[box](a)at(0,2){$\gamma$};
 \node[box](b)at(2.55,2){$3\alpha+\beta$};
 \node[box](c)at(5.26,2){$\theta$};
 \node[box](f)at(7.9,2){$\alpha+\beta$};
 \node[box](g)at(10.55,2){$\beta$};
 \node[box](h)at(7.9,.35){$\alpha$};
 \node[ip,minimum width=1.1cm](j)at(10.55,.35){$0$};
 \foreach \s/\t/\a in {a/b/2,b/c/1,c/f/1,f/g/1,h/j/1}
 \draw[usual,->](\s)--node[above]{$\scriptstyle\a$}(\t);
 \draw[usual,->](f)--node[left]{$\scriptstyle2$}(h);
 \draw[usual,->](g)--node[right]{$\scriptstyle2$}(j);
 \draw[darkorchid,thick,->](b.north)..controls(3.7,3.45)and(9.5,3.45)..node[above]{$F_1^{(3)}$}(g.north);}
\]
~~~

An arrow labelled $i$ denotes $F_i$. Every path in the top row from $\gamma$ begins with $F_2$ and continues with short divided powers. Their products are integral multiples of the corresponding single divided power. This gives integral spanning vectors. The only final step to $\alpha$ is $F_2$ from $\alpha+\beta$.

The rank one formula gives norms $1,d,d,1$ on the four consecutive weights from $3\alpha+\beta$ to $\beta$. The further step to $\alpha$ preserves norm. For the negative weights start at the lowest long root, reached from the top by reversible extremal divided powers. Thus the lowest vector also generates the lattice, and straightening in the opposite direction gives the same proof for the negative lines.

At weight zero, generation by the negative half leaves only $t_1,t_2$. The diagonal entries are $xd,z$. For the off-diagonal entry use

$$
(t_1,t_2)=(E_2 u'_\alpha,E_1 u'_\beta)
                =(u'_{\alpha+\beta},u'_{\alpha+\beta})=d.
$$

The determinant is nonzero generically, so the two spanning vectors are a basis.

∎

#### Corollary 17C.2

Over a field $k$ the two fundamental Weyl modules are both tilting if and only if

$$
x d y\ne0.
$$

Individually the conditions are $x\ne0$ for $V$ and $dy\ne0$ for $U$. At $q=1$ the scalars $x,d,y$ are $2,3,1$, respectively.

**Proof.**

Apply Corollary 4E.4 to the displayed matrices.

∎

### 17D. The cokernel of the adjoint form

The factor $d$ occurs on each of the six short root lines. To construct the second tilting module we need the action on the cokernel.

#### Proposition 17D.1

Write $c=c_\gamma\colon U\to\mathsf{D} U$ and $C=\operatorname{coker} c$. There is an isomorphism of integral weight modules

**(17D.2)**

$$
C\cong (V/dV)\oplus(\mathbb{A}/(y))_{\rm triv}.
$$

**Proof.**

At a long root the cokernel vanishes. At a short root it is a copy of $\mathbb{A}/(d)$. Denote by $a,b$ the images of the duals of $t_1,t_2$ at weight zero. The relations are

$$
d(xa+b)=0,\qquad da+zb=0 .
$$

Make the unimodular change of variables

$$
s=xa+b,\qquad r=a-xs,\qquad
 a=r+xs,\quad b=-xr-ds.
$$

The relations become $ds=0$ and $-yr+d(x-z)s=0$. Thus $C_0=(\mathbb{A}/(d))s\oplus(\mathbb{A}/(y))r$.

Since $F_1u'_\alpha=t_1$, the vector $E_1a$ is the short dual vector in the quotient and $E_1b=0$. Normalise $u'_{-\alpha}=F_1^{(2)}u'_\alpha$, which is possible since $E_1^{(2)}F_1^{(2)}u'_\alpha=u'_\alpha$ and both weight spaces have rank one. Then $E_1u'_{-\alpha}=t_1$, giving the corresponding formulas for $F_1$. Both operators kill $r$ since $1-x^2=-d$. Long operators land in zero cokernel, and higher divided powers out of zero have no target. Thus $r$ generates the trivial summand.

The dual root vector at $\theta$ modulo $cU$ is highest since every higher possible root is long. By Proposition 3B.3 it defines a map $V/dV\to C$. The next three vectors in the string for $V$ map to

$$
x(u'_{\alpha+\beta})^*,\qquad
 x(u'_\alpha)^*,\qquad xs .
$$

For the last formula use $E_1t_1=xu'_\alpha$ and $E_1t_2=u'_\alpha$, commuting $E_1$ past $F_2$ in the second identity. The image lies in the six short root lines and the $s$-line. In each residue field of $\mathbb{A}/(d)$ we have $x^2=1$, so the seven-dimensional source is simple. Its highest vector has nonzero image in a free rank one summand. The map to the seven lines is therefore an isomorphism in each residue field, hence over $\mathbb{A}/(d)$ by Lemma 6A.4. This proves (17D.2) even at primes containing both $d$ and $y$.

∎

#### Remark 17D.3

At $d=0$ we have $y=-2$. Thus $(d),(y)$ meet in characteristic two. The splitting used a change of basis and the action, with no appeal to coprimality.

### 17E. The pullback defining $X$

For the first summand of (17D.2) use the map

$$
H\longrightarrow V/dV,\qquad u\longmapsto u\bmod d\quad(u\in V),
                       \qquad h\longmapsto xt\bmod d .
$$

This map is equivariant since $x^2=1$ modulo $d$. For the second summand use $p$ modulo $y$. Together they give a surjection $\rho\colon H\to C$ since $V$ maps onto the first summand and the image of $h$ generates the second modulo the first. Define $X$ by the pullback

**(17E.1)**

~~~latex
\begin{equation}\label{gt:pull}
 \begin{tikzcd}[row sep=large,column sep=large]
 X\arrow[d,two heads,"\pi"']\arrow[r,two heads]&\bkD U\arrow[d,two heads]\\
 H\arrow[r,two heads,"\rho"']& C
 \end{tikzcd}
 \qquad
 X=\{(f,u)\mid f\bmod cU=\rho(u)\}.
\end{equation}
~~~

The kernel of $\pi$ is $U$ via $c$. Since $U$ and $H$ have free weight spaces, so does $X$.

#### Lemma 17E.2

The kernel of $\rho$ is the image of the embedding $l\colon H\to H$ given by

**(17E.3)**

$$
l=d\,1_H-z\,ip.
$$

**Proof.**

On $V$ the map is multiplication by $d$. On the new generator it is

$$
l(h)=(d-xz)h+zt=-yh+zt.
$$

This maps to zero in the second piece, and its image in the first is $(z-yx)t=0$ modulo $d$ since $yx-z=d(z-x)$. Conversely if $w+ah$, $w\in V$, belongs to the kernel then $a$ is a multiple of $y$. Subtract a multiple of $l(h)$ to leave a vector in $V$ which vanishes modulo $d$. It lies in $dV$. Injectivity follows on $V$ and its quotient from the nonzero factors $d,-y$ over $\mathbb{A}$.

∎

#### Theorem 17E.4 (Integral tilting generators)

The following two sequences are exact over $\mathbb{A}$ and remain exact over every commutative $\mathbb{A}$-algebra.

**(17E.5)**

$$
\begin{gathered}
 0\longrightarrow U\longrightarrow X\xrightarrow{\pi} H\longrightarrow0,\\
 0\longrightarrow H\xrightarrow{j} X\longrightarrow \mathsf{D} U\longrightarrow0,
                \qquad j(u)=(0,l(u)).
 \end{gathered}
$$

In particular $X$ is an integral tilting module with

~~~latex
\[
             \ch X=\chi_\gamma+\chi_\theta+\chi_0.
\]
~~~

The two letters $H,X$ generate the tilting category of type $G_2$ under tensor products, finite sums and summands over every such base.

**Proof.**

The left and top projections in (17E.1) give the two sequences, using Lemma 17E.2 for the second kernel. Both sequences split over the ground ring since the quotients have free weight spaces. The first gives a Weyl filtration, the second a dual Weyl filtration. Apply Theorem 6C.1.

∎

#### Warning 17E.6

Form the pullback over $\mathbb{A}$ before specialising $X$. The pullback itself need not commute with base change. For instance $l$ can lose injectivity, whereas $j$ remains injective by (17E.5).

#### Algorithm 17E.7 (Action matrices on $X$)

Choose a weight-preserving linear lift $S\colon H\to\mathsf{D} U$ of $\rho$. To obtain one, lift the image of the highest vector of $V$ to $(u'_\theta)^*$ and apply to it the same negative divided power monomials as in the string for $V$. At zero use $S(t)=x(xa+b)$ and $S(h)=x^2(xa+b)+a-x(xa+b)$, now reading $a,b$ as the two dual basis vectors before passage to the quotient. Indeed $\rho(h)=x^2s+r$ in $C$, since $t$ maps to $xs$, with the normalisation of the map in Proposition 17D.1. In coordinates

$$
U\oplus H\longrightarrow X,\qquad (u,w)\longmapsto(cu+Sw,w),
$$

the action of a divided power $A$ is

$$
\begin{pmatrix}
        A_U&c^{-1}(A_{\mathsf{D} U}S-SA_H)\\
        0&A_H
       \end{pmatrix}.
$$

**Proof.**

The difference in parentheses maps to zero in $C$ since $\rho$ intertwines. Thus $c^{-1}$ means taking the unique preimage in $U$ over $\mathbb{A}$, before any specialisation. Apply $A$ to the pair and subtract $S$ of the new second coordinate.

∎

### 17F. Two bubbles suffice on three objects

Take the free $\mathbb{A}$-linear category on the three objects $\mathbf{1},H,X$ with arrows $i\colon\mathbf{1}\to H$, $p\colon H\to\mathbf{1}$, $j\colon H\to X$, $\pi\colon X\to H$. A green strand denotes $H$ and a double black strand denotes $X$.

~~~latex
\[
 i=\gdotin,\qquad p=\gdotout,\qquad j=\gup,\qquad \pi=\gdown .
\]
~~~

Quotient by the following two relations.

~~~latex
\[
 \picqt{ \draw[ext](0,.22)--(0,1.7);\foreach \y in {.22,1.7}\fill[darkorchid](0,\y)circle(.11);}
 =x\,1_\one,\qquad
 \picqt{\draw[ext](0,0)--(0,.46)(0,1.54)--(0,2);
 \draw[usual](-.105,.46)--(-.105,1.54)(.105,.46)--(.105,1.54);
 \foreach \y in {.46,1.54}\fill[darkorchid](0,\y)circle(.145);}
 =d\,\picqt{\draw[ext](0,0)--(0,2);}
 -z\,\picqt{\draw[ext](0,0)--(0,.64)(0,1.36)--(0,2);
 \foreach \y in {.64,1.36}\fill[darkorchid](0,\y)circle(.11);}.
\]
~~~

#### Theorem 17F.1

Evaluation is fully faithful after any base change. The entries of the following table are bases of the Hom spaces, with rows indexed by source and columns by target.

~~~latex
\begin{center}
\begin{tabular}{@{}c|ccc@{}}
 & $\one$&$H$&$X$\\\hline
 $\one$&$1$&$i$&$ji$\\
 $H$&$p$&$1_H,\ ip$&$j,\ jip$\\
 $X$&$p\pi$&$\pi,\ ip\pi$&$1_X,\ j\pi,\ jip\pi$
\end{tabular}
\end{center}
~~~

**Proof.**

Order the objects by $\mathbf{1}<H<X$. The two relations, from (17B.1) and (17E.3), replace $pi$ and $\pi j$ by paths with fewer visits to $X$ or, for the same number of visits, shorter length. The remaining paths first descend and then ascend in this order. For instance the three basis elements of $\mathrm{End}(X)$ are represented by

~~~latex
\[
 \underbrace{\picqt[.68]{\foreach\x in {-.105,.105}\draw[usual](\x,0)--(\x,2.9);}}_{1_X}
 \qquad
 \underbrace{\picqt[.68]{\foreach\x in {-.105,.105}
   \draw[usual](\x,0)--(\x,.61)(\x,2.29)--(\x,2.9);
   \draw[ext](0,.61)--(0,2.29);
   \foreach\y in {.61,2.29}\fill[darkorchid](0,\y)circle(.145);}}_{j\pi}
 \qquad
 \underbrace{\picqt[.68]{\foreach\x in {-.105,.105}
   \draw[usual](\x,0)--(\x,.61)(\x,2.29)--(\x,2.9);
   \draw[ext](0,.61)--(0,1.15)(0,1.75)--(0,2.29);
   \foreach\y in {.61,2.29}\fill[darkorchid](0,\y)circle(.145);
   \foreach\y in {1.15,1.75}\fill[darkorchid](0,\y)circle(.11);}}_{jip\pi}.
\]
~~~

Apply Proposition 5G.1 to $\mathbf{1},H$. Maps $H\to X$ factor uniquely through $j$ since $\mathrm{Hom}(H,\mathsf{D} U)=0$ by Theorem 6B.2. For $X\to H$ use $\pi$ and $\mathrm{Hom}(U,H)=0$. The argument also applies with $\mathbf{1}$ in place of $H$. For an endomorphism of $X$ subtract the scalar on the highest weight line. The remainder kills $U$, so factors through $\pi$ and then $j$. These arguments survive specialisation by (17E.5).

∎

#### Corollary 17F.2 (Two exceptional characters)

For a condition $P$ write $[P]=1$ if $P$ holds and $[P]=0$ otherwise. Over any field the characters of the two indecomposable tilting modules are

~~~latex
\[
 \boxed{\begin{aligned}
 \ch T(\theta)&=\chi_\theta+[x=0]\chi_0,\\
 \ch T(\gamma)&=\chi_\gamma+[d=0]\chi_\theta+[y=0]\chi_0 .
 \end{aligned}}
\]
~~~

The modules $H$ and $X$ have minimal rank among integral tilting lattices with the respective highest weight of multiplicity one and all other weights strictly smaller.

**Proof.**

The first formula is Theorem 5F.3. For the second, the composition pairing at the unit is

~~~latex
\[
\picqt[.58]{\draw[ext](0,0)--(0,.83)(0,1.85)--(0,2.68);
 \draw[usual](-.105,.83)--(-.105,1.85)(.105,.83)--(.105,1.85);
 \foreach\y in {0,.83,1.85,2.68}\fill[darkorchid](0,\y)circle(.14);}
 =d\,\picqt[.58]{\draw[ext](0,0)--(0,2.68);\foreach\y in {0,2.68}\fill[darkorchid](0,\y)circle(.14);}
 -z\,\picqt[.58]{\draw[ext](0,0)--(0,1)(0,1.68)--(0,2.68);\foreach\y in {0,1,1.68,2.68}\fill[darkorchid](0,\y)circle(.14);}
 =dx-zx^2=-xy .
\]
~~~

At $\theta$ use the inclusion $\Delta(\theta)\to H$ and projection $H\to\nabla(\theta)$ normalised on the top line of $H$. Composing them with $j,\pi$ gives the two generators on $X$ by (17E.5) and the Hom formula. Their composite is $d$ times the normalised form because $ip$ kills $V$. Thus

~~~latex
\[
 X_k\simeq T(\gamma)\oplus
         T(\theta)^{\oplus[d\ne0]}\oplus \one^{\oplus[xy\ne0]} .
\]
~~~

Subtract characters. If $x=0$ then $d=-1$ and $y=1$. Otherwise $T(\theta)$ has no trivial section. This gives the two formulas.

For minimality of $H$ use $x=0$. For $X$ take $k=\mathbb{F}_4$ and $q$ of order three. Then $x=1$, $d=y=0$. At this point $T(\gamma)$ alone has dimension $14+7+1=22$. Any integral tilting lattice with this highest weight must contain that summand in this fibre.

∎

~~~latex
\begin{center}
\begin{tabular}{@{}lcccl@{}}
\toprule
Specialisation&$\dim T(\theta)$&$\dim T(\gamma)$&$\dim X$&Summands of $X$\\\midrule
generic&7&14&22&$T(\gamma),T(\theta),\one$\\
$q=1$, characteristic two&8&14&22&$T(\gamma),T(\theta)$\\
$q=1$, characteristic three&7&21&22&$T(\gamma),\one$\\
$\C$, order $24$&7&15&22&$T(\gamma),T(\theta)$\\
$\F_4$, order $3$&7&22&22&$T(\gamma)$\\
\bottomrule
\end{tabular}
\end{center}
~~~

For the fourth row use $v^4y=\Phi_{24}(v)$. The last needs both $\operatorname{char}k=2$ and $\ell=3$.

### 17G. When does $H$ suffice?

#### Theorem 17G.1

Over a field, $H$ generates the tilting category under tensor products, finite direct sums and summands if and only if $[2]_q\ne0$. In that case $V$ alone also generates it.

**Proof.**

Suppose $x\ne0$. Then $H=V\oplus\mathbf{1}$ and $V$ is simple tilting. Put $a=u_\theta$, $b=F_1a$. The weight $\gamma=2\theta-\alpha$ in $V\otimes V$ has basis $ab,ba$, suppressing tensor signs. The space of highest vectors there is spanned by

$$
w=ab-qba .
$$

Indeed the two $E_1$ values are $q aa,aa$ and all other positive arrows out of this weight vanish. The Hom space into the tensor square from $\Delta(\gamma)$ is therefore a line.

Use the $\sigma$-contravariant form of Lemma 2H.4, normalised at $a$. Then $(b,b)=q$ since $\sigma(F_1)=E_1K_1^{-1}$. This form is nondegenerate by simplicity. Its product on $V\otimes V$ is again contravariant. Thus the pairing at the indicated highest vector is, up to the normalisation unit of the duality,

$$
(w,w)=q(1+q^2)=q^2x .
$$

By Theorem 4H.3, $T(\gamma)$ splits off. The two fundamental tiltings generate by Theorem 5A.2.

Suppose $x=0$. Use $E=E_1$ as a differential, since $E^2=xE_1^{(2)}=0$. On $H$ the arrows of coefficient one form four pairs

~~~latex
\[
 \picqt[.87]{\foreach \y/\a/\b in {1.4/{u_{\alpha+\beta}}/{u_\theta},0/{u_{-\theta}}/{u_{-\alpha-\beta}}}{
   \node[box](a)at(0,\y){$\a$};\node[box](b)at(3,\y){$\b$};
   \draw[usual,->](a)--node[above]{$E$}(b);}
 \foreach \y/\a/\b in {1.4/h/{u_\alpha},0/{u_{-\alpha}}/t}{
   \node[box](a)at(6,\y){$\a$};\node[box](b)at(9,\y){$\b$};
   \draw[ext,->](a)--node[above]{$E$}(b);}}
\]
~~~

and all the other arrows are zero. Reverse the four arrows and use zero on their new targets to define $s$. Then $Es+sE=1$ and $K_1s=-sK_1$ since $s$ lowers weight by $\alpha$ and $q^2=-1$. Thus

$$
(E\otimes1+K_1\otimes E)(s\otimes1)
 +(s\otimes1)(E\otimes1+K_1\otimes E)=1 .
$$

Every positive power of $H$ is contractible, hence has $\ker E=\operatorname{im} E$. The equality passes to summands. But $T(\gamma)=U_k$ here, and its highest vector is killed by $E$ and cannot be in the image, since $\gamma-\alpha$ is not a weight. The empty word contributes only the unit by Proposition 1E.1.

∎

### 17H. A trivalent vertex over $\mathbb{A}$

To define a cap and a trivalent vertex on $H$, first restrict to $V$.
Write $e_0,\ldots,e_6$ for the basis of $V$ in the order of the string diagram and $e_7=h$. We abbreviate $e_j$ to $j$ in inputs. Thus $306$ denotes $e_3\otimes e_0\otimes e_6=t\otimes u_\theta\otimes u_{-\theta}$. Define the functionals $\mathbf b,\mathbf t$ by the following tables. Unlisted entries vanish.

$$
\begin{array}{c|rrrrrrr}
 &06&15&24&33&42&51&60\\ \hline
 \mathbf b&1&-v&v^4&-v^4 x&v^6&-v^9&v^{10}
\end{array}
$$

~~~latex
\begin{center}
\begin{tabular}{@{}rr@{\qquad}rr@{\qquad}rr@{\qquad}rr@{}}
\toprule
 & $\mathbf t$&&$\mathbf t$&&$\mathbf t$&&$\mathbf t$\\\midrule
$036$&$-1$&$216$&$-v^5$&$342$&$v^8$&$504$&$v^{10}$\\
$045$&$v^2$&$234$&$v^6$&$351$&$-v^{11}$&$513$&$-v^{11}$\\
$054$&$-v^5$&$243$&$-v^8$&$360$&$-v^{10}$&$531$&$v^{13}$\\
$063$&$v^6$&$261$&$v^{10}$&$405$&$-v^7$&$540$&$-v^{15}$\\
$126$&$v^2$&$306$&$v^6$&$423$&$v^8$&$603$&$-v^{10}$\\
$135$&$-v^3$&$315$&$v^5$&$432$&$-v^{10}$&$612$&$v^{12}$\\
$153$&$v^5$&$324$&$-v^8$&$450$&$v^{12}$&$621$&$-v^{15}$\\
$162$&$-v^7$&$333$&$v^9-v^5$&&&$630$&$v^{16}$\\
\bottomrule
\end{tabular}
\end{center}
~~~

#### Lemma 17H.1

The functionals $\mathbf b$ and $\mathbf t$ form bases of the invariant functional spaces on $V^{\otimes2}$ and $V^{\otimes3}$, respectively, over $\mathbb{A}$ and after any base change.

**Proof.**

Write $\epsilon_i(a),\phi_i(a)$ for the coefficients of the arrows $E_i,F_i$ from $a$ to $a-1,a+1$, respectively, using zero for a missing arrow. Put $h_i(a)=\langle h_i,\mathrm{wt}(a)\rangle$. For each $i$ and each input string $A$ of weight $-\alpha_i$, substituting either array $\Phi\in\{\mathbf b,\mathbf t\}$ gives

$$
\sum_j v_i^{\sum_{l<j}h_i(A_l)}\epsilon_i(A_j)
       \Phi(A_1,\ldots,A_j-1,\ldots,A_n)=0.
$$

For inputs of weight $\alpha_i$ use $\phi_i$, increase the entry and put $-\sum_{l>j}h_i(A_l)$ in the exponent. For example, the $F_1$ equation at $026$ is $v^{-1}\mathbf t(126)+v\mathbf t(036)=0$ since the last two weights pair to $2-1=1$. Running through these tuples for both simple roots checks every equation allowed by weight. Higher divided powers follow generically, hence integrally.

For the rank calculation, the Weyl formula gives

**(17H.2)**

~~~latex
\begin{equation}\label{gt:sevenprod}
 \chi_\theta^2=\chi_{2\theta}+\chi_\gamma+\chi_\theta+\chi_0 .
\end{equation}
~~~

For example, in multiplying by the seven weights of $V$, the shifted tuples $\theta+\rho+\nu$ in fundamental coordinates are $(3,1),(1,2),(4,0),(2,1),(0,2),(3,0),(1,1)$. Discard those on walls and subtract $\rho$. Thus the invariant ranks are one in both cases by Theorem 6B.2, or by bending one input and using $\theta^*=\theta$. Source tensor products have Weyl filtrations. A coefficient which is a unit in each table gives a left inverse. Rank one and Theorem 6B.2 finish the proof.

∎

#### Theorem 17H.3

The functionals $\mathbf b,\mathbf t$ extend uniquely to integral invariant functionals $B,T$ on $H^{\otimes2},H^{\otimes3}$, respectively, subject to

$$
B(77)=0,\qquad T(706)=T(076)=T(067)=T(777)=0.
$$

A basis for the invariant functionals on $H^{\otimes3}$ is

~~~latex
\[
 \picqt[.69]{\foreach \x in {0,1,2}{\draw[ext](\x,0)--(\x,1);\fill[darkorchid](\x,1)circle(.13);}}
 \quad
 \picqt[.69]{\draw[ext](0,0)--(0,.67)arc(180:0:.5)--(1,0)(2,0)--(2,1);\fill[darkorchid](2,1)circle(.13);}
 \quad
 \picqt[.69]{\draw[ext](0,0)--(0,.56)arc(180:0:1)--(2,0)(1,0)--(1,.81);\fill[darkorchid](1,.81)circle(.13);}
 \quad
 \picqt[.69]{\draw[ext](1,0)--(1,.67)arc(180:0:.5)--(2,0)(0,0)--(0,1);\fill[darkorchid](0,1)circle(.13);}
 \quad
 \picqt[.69]{\draw[ext](0,0)--(1,1.27)--(2,0)(1,0)--(1,1.27);\fill[black](1,1.27)circle(.12);}.
\]
~~~

Here each purple dot denotes $p$, a cap denotes $B$ and the last diagram denotes $T$. Both assertions hold after any base change.

**Proof.**

Filter each tensor factor by $V\subset H$. By the tensor filtration theorem the quotient of $H^{\otimes n}$ by $V^{\otimes n}$ has a Weyl filtration, so integral orthogonality gives surjectivity of restriction on invariant functionals. For $n=2$ subtract the value at $77$ times $p\otimes p$. For $n=3$ use the three cap and dot diagrams to remove the values at $706,076,067$. In matching order the test matrix is the identity since $B(06)=1$ and $p(V)=0$. Finally subtract the value at $777$ times $p^{\otimes3}$. The tests $06,77$ and $036,706,076,067,777$ now give invertible matrices. The Hom ranks are two and five by (17H.2) and $\operatorname{ch} H=1+\chi_\theta$. The matrix test proves the basis assertion and uniqueness.

∎

#### Calculation 17H.4

Over $\mathbb K$ let $R\colon H\to V$ be the projection along the trivial summand, given by $R|_V=1$ and $R(h)=t/x$. For a multilinear form $A$ on $V$ write $A_R$ for its pullback by $R$ on every input. Then

$$
B=\mathbf b_R-\frac{\mathbf b(33)}{x^2}p^{\otimes2}
$$

and

~~~latex
\begin{align*}
 T(a,b,c)={}&\mathbf t_R(a,b,c)-
 \frac{v^6p(a)B(b,c)-p(b)B(a,c)+v^6p(c)B(a,b)}{x}\\
 &-\frac{\mathbf t(333)}{x^3}p(a)p(b)p(c).
\end{align*}
~~~

These equivariant formulas satisfy the normalisation conditions. Thus Theorem 17H.3 shows that the denominators cancel entry by entry. In particular $B(37)=B(73)=-v^4$ and $B(77)=0$. Both the zero weight block and the opposite weight blocks are invertible over $\mathbb{A}$. Thus $B$ identifies $H$ with its dual and we can bend a leg even at $x=0$.

**Inserting a dot.**
The first and last slots give the same coefficients. The middle slot is different.

~~~latex
\[
 \picqt[.85]{\draw[ext](0,.64)--(.85,1.48)--(1.7,0)(.85,0)--(.85,1.48);
 \fill[darkorchid](0,.64)circle(.115);\fill(.85,1.48)circle(.098);}
 =-v^6\,\picqt[.85]{\draw[ext](0,0)--(0,.49)arc(180:0:.5)--(1,0);}
 +(v^5-v^9)\,\picqt[.85]{\foreach\j in {0,1}{\draw[ext](\j,0)--(\j,1);\fill[darkorchid](\j,1)circle(.115);}} .
\]
~~~

The two coefficients are the values at $06$ and $77$, namely $-T(306)$ and $-T(377)$ since $i(1)=xh-t$. The other two insertions give

~~~latex
\[
  \picqt[.85]{\draw[ext](0,0)--(.85,1.48)--(1.7,0)(.85,.48)--(.85,1.48);
   \fill[darkorchid](.85,.48)circle(.115);\fill(.85,1.48)circle(.098);}
  =\picqt[.85]{\draw[ext](0,0)--(0,.49)arc(180:0:.5)--(1,0);}
  +(v^7-2v^9)\,\picqt[.85]{\foreach\j in {0,1}{\draw[ext](\j,0)--(\j,1);\fill[darkorchid](\j,1)circle(.115);}},
  \qquad
  \picqt[.85]{\draw[ext](0,0)--(.85,1.48)--(1.7,.64)(.85,0)--(.85,1.48);
   \fill[darkorchid](1.7,.64)circle(.115);\fill(.85,1.48)circle(.098);}
  =\picqt[.85]{\draw[ext](0,.64)--(.85,1.48)--(1.7,0)(.85,0)--(.85,1.48);
   \fill[darkorchid](0,.64)circle(.115);\fill(.85,1.48)circle(.098);}.
\]
~~~

### 17I. Four and five ends

Fix the bend of $T$ by $B(m(a,b),c)=T(a,b,c)$. Thus

**(17I.1)**

~~~latex
\begin{equation}\label{gt:product}
 \picqt[.69]{\draw[ext](0,0)node[below]{$a$}--(.6,.68)--(1.2,0)node[below]{$b$}(.6,.68)--(.6,1.74);\fill(.6,.68)circle(.1);}
 =\picqt[.69]{\draw[ext](0,0)node[below]{$a$}--(1,1.57)--(2,.57)arc(180:360:.45)--(2.9,1.74)(1,0)node[below]{$b$}--(1,1.57);\fill(1,1.57)circle(.1);}
 \qquad m(a,b)=\sum_{i,j}T(a,b,e_i)(B^{-1})_{ij}e_j .
\end{equation}
~~~

The cup $c_H$ has coefficient matrix $B^{-1}$ for the cap $b_H=B$. Keep the order of its indices. The cap need not be symmetric.

#### Definition 17I.2

For $0\le n\le5$ define an ordered list $\mathcal L_n$ of diagrams without external dots. Let $\mathcal L_0$ consist of the empty diagram, $\mathcal L_1$ be empty, $\mathcal L_2=(B)$ and $\mathcal L_3=(T)$. For $n=4$ take, in order,

~~~latex
\begin{align*}
 &B(a,b)B(c,d),\qquad B(a,d)B(b,c),\\
 &T(m(a,b),c,d),\qquad T(a,m(b,c),d).
\end{align*}
~~~

In the following picture an internal edge carries the prescribed bend.

~~~latex
\[
 \picqt[.68]{\draw[ext](0,0)--(0,.42)arc(180:0:.5)--(1,0)(2,0)--(2,.42)arc(180:0:.5)--(3,0);}
 \quad
 \picqt[.68]{\draw[ext](0,0)--(0,.3)arc(180:0:1.5)--(3,0)(1,0)--(1,.3)arc(180:0:.5)--(2,0);}
 \quad
 \picqt[.68]{\draw[ext](0,0)--(.5,.79)--(1,0)(.5,.79)--(1.75,1.67)--(3,0)(2,0)--(1.75,1.67);
 \fill(.5,.79)circle(.11)(1.75,1.67)circle(.11);}
 \quad
 \picqt[.68]{\draw[ext](0,0)--(1.5,1.67)--(3,0)(1,0)--(1.5,.79)--(2,0)(1.5,.79)--(1.5,1.67);
 \fill(1.5,.79)circle(.11)(1.5,1.67)circle(.11);}
\]
~~~

For $n=5$ take $B$ on $ab,bc,cd,de,ae$, respectively, and $T$ on the remaining inputs in their original order.

~~~latex
\[
 \gtFivePair01234\qquad \gtFivePair12034\qquad
 \gtFivePair23014\qquad \gtFivePair34012\qquad \gtFivePair04123
\]
~~~

Append the following five trees. Each lower fork denotes $m$ and the uppermost vertex denotes $T$.

~~~latex
\[
 \picqt[.59]{
 \gbranch{(0,0)}{(.5,.7)}{(1,0)}\gbranch{(3,0)}{(3.5,.7)}{(4,0)}
 \gbranch{(.5,.7)}{(2,1.85)}{(3.5,.7)}\draw[ext](2,0)--(2,1.85);}
 \quad
 \picqt[.59]{
 \gbranch{(0,0)}{(.5,.7)}{(1,0)}\gbranch{(2,0)}{(2.5,.7)}{(3,0)}
 \gbranch{(.5,.7)}{(2.5,1.85)}{(4,0)}\draw[ext](2.5,.7)--(2.5,1.85);}
 \quad
 \picqt[.59]{
 \gbranch{(1,0)}{(1.5,.7)}{(2,0)}\gbranch{(3,0)}{(3.5,.7)}{(4,0)}
 \gbranch{(0,0)}{(1.5,1.85)}{(3.5,.7)}\draw[ext](1.5,.7)--(1.5,1.85);}
 \quad
 \picqt[.59]{
 \gbranch{(1,0)}{(1.5,.68)}{(2,0)}\gbranch{(1.5,.68)}{(2,1.35)}{(3,0)}
 \gbranch{(0,0)}{(2,2.54)}{(4,0)}\draw[ext](2,1.35)--(2,2.54);}
 \quad
 \picqt[.59]{
 \gbranch{(2,0)}{(2.5,.68)}{(3,0)}\gbranch{(2.5,.68)}{(2,1.35)}{(1,0)}
 \gbranch{(0,0)}{(2,2.54)}{(4,0)}\draw[ext](2,1.35)--(2,2.54);}
\]
~~~

#### Theorem 17I.3

For $0\le n\le5$ and $0\le r\le n$, place each diagram in $\mathcal L_r$ on any $r$ inputs in their original order and apply $p$ to the others. The resulting family is a basis of the invariant functionals on $H^{\otimes n}$ after every base change. The respective ranks are

$$
1,\quad 1,\quad 2,\quad 5,\quad 15,\quad 51 .
$$

**Proof.**

It remains to consider $n=4,5$. Test the lists without dots on tensors in $V$. For four inputs use
$0615,0156,2145,5214$. Equations (17I.1) and the arrays above give

**(17I.4)**

$$
\begin{pmatrix}
 -v&0&-v^8&v^8\\
 0&-v&0&v^2\\
 0&0&-v^7&0\\
 0&0&0&-v^{15}
 \end{pmatrix}.
$$

On $2145$ the first fork gives $m(2,1)=-v^5e_0$. Thus the third entry is $-v^5T(045)=-v^7$. In the fourth column $m(1,4)=0$ by weight $\beta$. On $5214$ the first pair has weight $-\beta$, also absent. For five inputs take

$$
\begin{array}{ccccc}
 06432&00645&30066&03642&00366\\
 04650&04452&01662&00465&01455 .
\end{array}
$$

The test is again upper triangular, with diagonal

$$
-v^{10},\ v^2,\ v^6,\ -v^6,\ -1,\ v^{14},\ v^{10},\ -v^9,\ v^4,\ -v^5.
$$

Apply (17I.1) at the lower forks and extend $T$ trilinearly. For disconnected diagrams multiply the values of the components.

Insert $7$ at each external dot into the shorter tests ($06$ for $B$, $036$ for $T$, empty for the unit). Order by increasing number of dots. Since $p$ kills $V$, each dot requires a $7$. This gives a block triangular matrix with our smaller tests on the diagonal.

It remains to count. Let $m_n$ be the coefficient of $\chi_0$ in $\chi_\theta^n$. From (17H.2) we get $m_0,\ldots,m_4=1,0,1,1,4$. For the next case take the constituents of $\chi_\theta^2$ in order $0,\theta,\gamma,2\theta$. The matrix of multiplication by $\chi_\theta$ restricted to these rows and columns is

$$
\begin{pmatrix}
 0&1&0&0\\
 1&1&1&1\\
 0&1&0&1\\
 0&1&1&1
 \end{pmatrix}.
$$

For the third column use $\chi_\gamma\chi_\theta=\chi_{\gamma+\theta}+\chi_{2\theta}+\chi_\theta$ and for the last column use
$\chi_{2\theta}\chi_\theta=\chi_{3\theta}+\chi_{\theta+\gamma}+\chi_{2\theta}+\chi_\gamma+\chi_\theta$, both by the shifted-weight sum for (17H.2). All labels are self-dual, so $m_5$ is the sum of the entries, namely ten. Since $\operatorname{ch} H=1+\chi_\theta$, the invariant rank is $\sum_r\binom nr m_r$ by Theorem 6B.2. This counts the diagrams. Apply the matrix and rank argument of Proposition 6G.1.

∎

#### Corollary 17I.5

Bending the last two inputs of the fifteen diagrams for $n=4$ gives a basis of $\mathrm{End}(H\otimes H)$ after every base change, including $x=0$ and $d=y=0$.

**Proof.**

The two bends are isomorphisms since the cap matrix is invertible over $\mathbb{A}$.

∎

### 17J. One hexagon

The first $34$ diagrams are forests. One more diagram is needed on six inputs, and there is just enough room for a hexagon.

~~~latex
\[
 \picqt[.92]{\foreach \j in {0,...,5}{
  \draw[ext](60*\j:1.04)--(60*\j+60:1.04)(60*\j:1.04)--(60*\j:1.92);
  \fill(60*\j:1.04)circle(.103);}
 \foreach \j/\a in {0/a,1/b,2/c,3/d,4/e,5/f}
 \node at(60*\j:2.22){$\a$};}
 \qquad
 \picqt[.69]{\foreach \j in {0,...,5}{
 \draw[ext](\j,0)--(\j,3.35-.45*\j);
 \fill(\j,3.35-.45*\j)circle(.108);}
 \draw[ext](0,3.35)--(5,1.1)--(5.7,.64)arc(180:360:.6);
 \draw[ext](0,3.35)..controls(-.27,3.83)and(.05,4.25)..(1,4.25)--(6.3,4.25)arc(90:0:.6)--(6.9,.64);
 \foreach \j/\a in {0/a,1/b,2/c,3/d,4/e,5/f}\node[below]at(\j,0){$\a$};}
\]
~~~

For a precise prescription on ordered inputs $(a,b,c,d,e,f)$, use left multiplication $L_a(u)=m(a,u)$ and put

**(17J.1)**

$$
\mathcal H(a,b,c,d,e,f)=
    \sum_{i,j}(B^{-1})_{ij}\, B\big((L_aL_bL_cL_dL_eL_f)e_i,e_j\big).
$$

Start at the cup on the right, multiply into its first factor starting with $f$, then close with $B$. This fixes the seam and the order. The contraction need not equal the ordinary matrix trace.

#### Theorem 17J.2

Over every commutative $\mathbb{A}$-algebra a basis of the invariant functionals on $H^{\otimes6}$ consists of the $156$ diagrams obtained from Theorem 17I.3 by placing at least one external dot, together with the following $35$ diagrams.

**(a)** [0–4.] The five pairings $ab\,cd\,ef$, $ab\,cf\,de$, $ad\,bc\,ef$, $af\,bc\,de$, $af\,be\,cd$. Evaluate a pair by $B$, in the indicated order.

**(b)** [5–16.] Pair $ab,bc,cd,de,ef,af$ in this order. On the complementary four inputs $(u,w,r,s)$ use first $T(u,m(w,r),s)$ and then $T(m(u,w),r,s)$.

**(c)** [17–19.] The three pairs of triples $abc\mid def$, $bcd\mid aef$, $cde\mid abf$, each evaluated by $T$ on the two indicated triples.

**(d)** [20–33.] The fourteen trees $B(P(a,b,c,d,e),f)$ for all binary bracketings $P$ using $m$. Order recursively by increasing size of the left subtree, then by left subtree and then by right subtree.

**(e)** [34.] The hexagon (17J.1).

**Proof.**

The character calculation in the proof of Theorem 17I.3 gives

~~~latex
\[
 \chi_\theta^3=1+4\chi_\theta+2\chi_\gamma+3\chi_{2\theta}
                        +2\chi_{\theta+\gamma}+\chi_{3\theta}.
\]
~~~

Thus $m_6=1+16+4+9+4+1=35$. The desired full rank is

$$
\sum_{j=0}^6\binom6j m_j=1+15+20+60+60+35=191.
$$

The columns with dots have invertible test matrices by the same argument as in Theorem 17I.3. For the remaining columns read each block of the table downwards, from left to right. Each triple gives an input $A$, a column $j$ in the theorem and a pivot $v^b$.

~~~latex
\begin{center}
\small\renewcommand{\arraystretch}{1.06}
\begin{tabular}{@{}crr@{\qquad\quad}crr@{\qquad\quad}crr@{}}
\toprule
$A$&$j$&$b$&$A$&$j$&$b$&$A$&$j$&$b$\\\midrule
$000666$&4&0&$010566$&21&4&$031266$&25&3\\
$001566$&15&2&$010656$&9&2&$031536$&31&2\\
$001656$&23&4&$012366$&20&3&$033066$&12&0\\
$003366$&16&0&$012456$&34&6&$033156$&28&2\\
$003456$&24&3&$012636$&29&3&$033336$&33&0\\
$003636$&18&0&$015066$&11&2&$033606$&14&0\\
$004266$&22&4&$015156$&27&4&$036036$&17&0\\
$004536$&30&3&$015336$&32&2&$060066$&1&0\\
$006066$&3&0&$015606$&13&2&$060156$&5&2\\
$006156$&7&2&$030366$&19&0&$060336$&6&0\\
$006336$&8&0&$030456$&26&3&$060606$&0&0\\
$006606$&2&0&$030636$&10&0&&&\\
\bottomrule
\end{tabular}
\end{center}
~~~

On $A$ column $j$ gives $v^b$ and all later columns in table order give zero. Use

$$
\begin{aligned}
 P(e_a)&=e_a,\\
 P(IJ)_k&=\sum_{r,s,t}P_{\rm left}(I)_r\,P_{\rm right}(J)_s\,
                             T(rst)(B^{-1})_{tk}.
 \end{aligned}
$$

Split $IJ$ as in the tree and cap with the last vector. Here are columns $0$ to $4$ on $000666$.

~~~latex
\[
 \begin{array}{ccccc}
 \gPairing{0/1,2/3,4/5}&
 \gPairing{0/1,2/5,3/4}&
 \gPairing{0/3,1/2,4/5}&
 \gPairing{0/5,1/2,3/4}&
 \gPairing{0/5,1/4,2/3}\\[2pt]
 0&0&0&0&B(06)^3=1
 \end{array}
\]
~~~

The first four contain $B(00)$ or $B(66)$. The computer-assisted part of the proof checks $35\cdot36/2=630$ entries, using this recursion for the trees and summing over the cup after six multiplications for the hexagon.

The lower triangular matrix has determinant $v^{58}$. Restoring the dots gives determinant $\pm v^{58}(v^{66})^6(v^{24})^{15}=\pm v^{814}$, a unit. The rank calculation proves the basis assertion.

∎

**The hexagon by hand.**
Cut column $34$ at the cup. On input $012456$ only $v^{-10}e_0\otimes e_6$ contributes.

~~~latex
\[
 \picqt[.82]{
 \foreach \j/\a in {0/0,1/1,2/2,3/4,4/5,5/6}{
 \draw[ext](\j,0)node[below]{$\a$}--(\j,3.38-.46*\j);
 \fill(\j,3.38-.46*\j)circle(.109);}
 \draw[ext](0,3.38)--(5,1.08)--(5.65,.49)arc(180:360:.58);
 \draw[ext](0,3.38)..controls(-.26,3.79)and(.05,4.31)..(1,4.31)--(6.23,4.31)arc(90:0:.58)--(6.81,.49);
 \node[right]at(6.81,2.21){$\scriptstyle e_6$};
 \node at(6.17,.72){$\scriptstyle e_0$};
 \node[above right]at(2.47,2.27){$\scriptstyle -v^{13}e_6$};
 \node[above right]at(.4,3.37){$\scriptstyle v^{16}e_0$};}
 \ =\ v^{-10}v^{16} B(06)=v^6 .
\]
~~~

Writing $L_i=L_{e_i}$, we see that $L_4L_5L_6$ kills $e_1,\ldots,e_7$ by weight. On $e_0$ we obtain successively, starting at the right,

$$
\begin{aligned}
 &(v^{11}-v^9+v^7)e_3-v^{12}e_7,\quad -v^{11}e_5,\quad -v^{13}e_6,\\
 &v^{14}e_5,\quad -v^{16}e_3+v^{17}e_7,\quad v^{16}e_0 .
 \end{aligned}
$$

### 17K. A presentation for arbitrary boundaries

**Two more local reductions.**
Capping $i$ on either side gives $v^4p$ since $B(37)=B(73)=-v^4$ and $B(77)=0$. Bend the last input of the calculation in Section 17H using (17I.1).

~~~latex
\[
 \ogmult1=-v^6\,\ogunit+(v-v^5)\,\ogdots,
 \qquad
 \ogmult{-1}=\ogunit+(v^3-2v^5)\,\ogdots .
\]
~~~

At $q=1$ we get $-1_H$ and $1_H-ip$. Even in characteristic two they differ on $h$.

#### Definition 17K.1 (Two-colour webs)

Over $\mathbb{A}$, let $\mathbf{Web}_{G_2}$ have words in $H,X$ as objects, with tensor product given by concatenation. Its first generators are

~~~latex
\[
 i=\gdotin,\quad p=\gdotout,\quad j=\gup,\quad \pi=\gdown,\qquad
 b_H=B=\picqt[.68]{\draw[ext](0,0)arc(180:0:.58);},\quad
 c_H=\picqt[.68]{\draw[ext](0,0)arc(180:360:.58);},\quad
 T=\picqt[.68]{\draw[ext](0,0)--(.8,1.1)--(1.6,0)(.8,0)--(.8,1.1);\fill(.8,1.1)circle(.105);}.
\]
~~~

Write $\bar D$ for the prescribed matrix of $D$, using $B^{-1}$ for the cup. Choose a list for each boundary.

- On the three objects $\mathbf{1},H,X$ take the paths of Theorem 17F.1. Between green words with at most six ends in total take the lists of Theorem 17I.3 and Theorem 17J.2, bending outputs with $c_H$. Use the paths on overlaps.

- Elsewhere form the commutation matrix $C$ of Definition 6H.2, using Algorithm 17E.7. Write $Y$ for the matrix called $B$ there. Solve $CYC=C$ over $\mathbb{A}$ and put $P=1-YC$. The list consists of one new generator $b_{ij}$ per weight-preserving matrix unit $e_{ij}$, with $\bar b_{ij}=Pe_{ij}$.

For an intertwining matrix $M$, let $[M]$ denote its expansion in the chosen basis in the first case. In the second case set $[M]=b(M)=\sum M_{ij} b_{ij}$. Impose the relations

$$
1_W=[I_W],\quad g=[\bar g],\quad
 DE=[\bar D\bar E],\quad D\otimes E=[\bar D\otimes\bar E]
$$

for each word $W$, each generator $g$ and all list members $D,E$ with matching boundaries where needed.

**Evaluation.**
Send $H,X$ to the two tiltings and $g$ to $\bar g$. For instance, on $H\to H$ we have

$$
[M]=M_{00}\,1_H-M_{37}\,ip .
$$

Rows index outputs. Indeed $ip$ kills $e_0$ and sends $e_7$ to $xe_7-e_3$. For $M=\bar\pi\bar j$ the entries $d,z$ recover the second relation of Section 17F.

Evaluation is fully faithful. The last two relations reduce every web to a linear combination of the chosen diagrams. In the first case these form a basis. In the second, $\sum M_{ij} b_{ij}=[PM]$ by the generator relation and hence vanishes if its matrix is zero. This works after any base change by Theorem 6H.3. By Theorem 17E.4 and Theorem 6C.1 we obtain

$$
\operatorname{Kar}^{\oplus}(\mathbf{Web}_{G_2})\simeq\mathbf{Tilt}(G_2).
$$

The number of legs on a box is unbounded.

#### Problem 17K.2

Find a bounded collection of local vertices and relations on $H,X$ presenting the same category. Do the cap, the trivalent vertex, the dot, the two changes of colour and the duality maps generate all invariant tensors after adjoining finitely many further vertices? Consider the fibres $x=0$ and $d=y=0$ separately.

## Which theorem applies?

The middle column takes you to the generators and relations. The last column tells you what you get for your trouble. In each row, a word is a tensor product of the indicated letters. Complete by taking finite sums and splitting idempotents.

~~~latex
\begin{center}
\small\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.16}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.20\linewidth}>{\raggedright\arraybackslash}p{.33\linewidth}>{\raggedright\arraybackslash}p{.418\linewidth}@{}}
\toprule
Setting & Presentation & Scope and comparison\\\midrule
All finite types & Boxes at each boundary, \linkp{bk:generalweb} &
Integral tilting letters with free weight spaces. All word maps, \linkp{bk:always}. No bound on the number of legs.\\[4pt]
$\SL_2$ & Cup $c$ and cap $b$, two snakes and a circle, \linkp{ro:grel} &
All parameters. Equivalence on \linkp{ro:equiv}, mixed characters on \linkp{ro:digitthm}.\\[4pt]
Polynomial $\GL_N$ & Forks, crossing, trees, digon and Schur relation, \linkp{ta:genrel}. Labels $>N$ vanish. &
Exterior powers. Double ladders on \linkp{ta:doublethm}, equivalence on \linkp{ta:polytheorem}. For a smaller alphabet see \linkp{bk:optimal}.\\[4pt]
Rational $\GL_N$ & Adjoin an inverse to $D$, \linkp{ta:inversepres}. &
Clear negative columns on \linkp{ta:rational}. The normal form is proved on \linkp{ta:inverseproof}.\\[4pt]
$\SL_N$ & Trivialise $D$ by tags and slide a tag, \linkp{ta:SLpres}. &
All parameters, \linkp{ta:SLthm}. For the oriented $\SL_3$ presentation see \linkp{ta:onepen}.\\[4pt]
$\Sp_4$, five & Two self-dual colours, one fork, \linkp{by:small}. &
Natural module and the five-dimensional letter. Requires $[2]_q$ invertible, \linkp{by:sp4known}.\\[4pt]
$\Sp_4$, six & Dots, bends, forks and recursive reductions, \linkp{by:w6}. &
Full exterior square. Integral basis on \linkp{by:sixbasis} and equivalence on \linkp{by:sp4}.\\[4pt]
$\Sp_{2n}$, integral & Divided boxes, \linkp{by:onegen}. For arbitrary words see \linkp{by:allC}. &
Full exterior powers, \linkp{by:flag}. The small presentation on \linkp{by:hom} concerns single powers.\\[4pt]
$\Sp_{2n}$, generic & Fundamental spider, \linkp{by:genericC}. &
All words in fundamental simples over $\C(v)$. A $2$-edge has changed its meaning.\\[4pt]
$\mathrm O_N,\SO_N$ & Forks and bends, \linkp{by:orthev}. Add a volume vertex on \linkp{by:orientweb}. &
Classical, $2$ invertible. See \linkp{by:ofull} and \linkp{by:orientationtheorem}. For the form and lattice see \linkp{by:ogen}.\\[4pt]
Quantum $\SO_5,\SO_6$ & Group letters as on \linkp{by:q5} and \linkp{by:q6}. &
The prescribed words in the two exceptional isomorphisms, over every field.\\[4pt]
$G_2$ & Two colours, \linkp{gt:web}. Two bubbles on three objects, \linkp{gt:smallcat}. &
Integral letters of dimensions eight and twenty-two, \linkp{gt:two}. For six green ends see \linkp{gt:sixbasis}.\\
\bottomrule
\end{tabular}
\end{center}
~~~

**Do the letters suffice?**
Use Theorem 5A.2 and Proposition 5C.1 for generation, Theorem 6C.1 over rings. Test Weyl letters by Theorem 5D.2. For uniform replacements use Theorem 6D.3.

**Which test?**
For a flag use Theorem 4C.1, for a multiplicity use Theorem 4H.3, for a generic top projector over a local ring use Theorem 6E.2.

**Checking the arithmetic.**
The companion archive contains the ten original programs and their outputs on [https://github.com/dtubbenhauer/webs-tilting](https://github.com/dtubbenhauer/webs-tilting). In particular you can check all $48^2$ entries of the last crossing test in Lecture 11, the Gram matrices in Lecture 13, the orthogonal signs in Lecture 16 and the six-ended calculation in Lecture 17.

## Sources

Here is my biased list of sources. I have surely missed some, and
these are the references I found useful, and I haven't tried to trace each
result back to its original source. Blue numbers link to the lectures.
Where the numbering differs I use the arXiv version.

**1. Words and summands.**
For the philosophy of doing representation theory by drawing pictures I
would start with Kuperberg [Ku96]. For Calculation 1B.3 see
Cautis–Kamnitzer–Morrison [CKM14]. The cover is an oriented $\mathrm{SL}_3$
web. All edges carry the same representation, whatever the colour of the
ink.

**2. Quantum groups.**
My conventions are closest to Lusztig's. For the Hopf algebra calculations
use [Lu93, Chapters 1–3], and for integral bases and the modified
form use [Lu93, Chapters 23–25]. See also Andersen–Polo–Wen
[APW91, including the addendum]. To recover the group at $q=1$ compare
Lusztig [Lu93, Chapter 33] with Jantzen
[Ja03, I.7–8 and II.1]. Keep the torus grading.

**3. Highest weights.**
The input to Theorem 3A.2, including the string description of the
kernel, is in [Lu93, Chapters 14, 16 and 19]. For cellular bases
after removing weights as in Theorem 3G.1 see Doty–Giaquinto
[DG17, Sections 8–9]. For Theorem 3H.1 see
[Ja03, II.6] and Andersen [An03]. Check the order of the
parameter before drawing any walls.

**4. Tiltings.**
For highest weight categories and tilting objects see
Cline–Parshall–Scott [CPS88] and Ringel [Ri91]. For
algebraic groups I would read Donkin [Do93] and Mathieu
[Ma90], for quantum groups Andersen [An92]. For fusion
and characters see respectively [AP95] and [RW18].
For the integral proof of Theorem 4F.4 use
[Lu93, Sections 24.3 and 27.1–27.3, especially Proposition 27.1.7 for
the top layer]. Compare also [BT25a, Section 5A]. For maps
between tiltings my starting point was
[Sections 2–3 of the additional notes](https://www.dtubbenhauer.com/cell-tilt-proofs.pdf) to the paper with Andersen
and Stroppel [AST18]. See the
[corrections](https://github.com/dtubbenhauer/errata/blob/main/papers/1503.00224.md), Andersen [An20] and also, for cellularity,
[GL96, ALZ15]. Mind the involution on p. 36.

**5. Which letters?**
For Theorem 5B.3 compare
[BEEO20, Lemma 3.4, with the corrected proof in version 2].
We want the summands before semisimplification. The classification at
$q=1$ is taken from Garibaldi, Guralnick and Nakano
[GGN17, Theorem 1.1]. For the short root calculation see their
quantum paper [GGN18, Section 5].
There is a small trap with a rather large root system. Compare
Calculation 5E.5 with Garibaldi, Guralnick and Nakano's calculation
[GGN18, Theorem 5.1(i) and its proof, arXiv version]. The
determinants agree. Our factorisation gives $f_{16}=\Phi_{60}$ and indeed
$\varphi(60)=16$. Thus the claim of irreducibility at every complex root
of unity fails at order $60$. The algebraic group result is unaffected.

**6. Changing rings.**
For split highest weight categories over rings see Rouquier
[Ro08, Section 4]. Fiebig [Fi23] treats quantum tiltings
over local rings with hypotheses on the ring and quantum characteristic.
For the precise base change used here see Theorem 6B.2.

**7–9. Rank one.**
See Rumer–Teller–Weyl [RTW32] for the classical noncrossing basis,
Temperley–Lieb [TL71] for $q$, and Wenzl [We87] for the
projectors. For roots of unity see [GW93, AT17], for modular tensor
products [DH05], for centralisers [An19, Sp23] and for quivers
the paper with Wedrich [TW21]. Compare the projectors in
[BLS19, MS22] and the binomial tests in [Sp23, Ha24].
For paths, digits and projectors see Sutton,
no one, Wedrich and Zhu [STWZ23, Sections 2–4, (3-8)]. Its $v$ is our $m=n+1$.
Compare (9G.5) and (9I.1) with
[STWZ23, Proposition 4.4 and Theorem 4.8]. Here we find the up
and down maps by the pairing in Algorithm 9I.2. See the
[corrections](https://github.com/dtubbenhauer/errata/blob/main/papers/2105.07724.md) for $q=-1$, zero digits and the nilpotent term in
[STWZ23, Definition 4.7], drawn on five strings in Section 9J.

## Sources

**10. The Schur relation and the square switch.**
For exterior webs and skew Howe duality see [CKM14]. The rest is mostlye [LT26]
and [Br25]. Our $R$ is
the exterior crossing of the paper with Latifi
[LT26, Remark 2.45], with the special linear scalar removed. The
sign $(-1)^{ab}$ goes in $C$.
For the presentation with a crossing in Definition 10A.1 see [LT26] but also
[Br25, Theorems 1 and 6.1, especially (1.2)].
Brundan's $q$ is our $v^{-1}$ and Brundan's positive crossing is our $C^-$.
This gives the factor $v^{-ij}$ in (Sch). For the presentation
by merges and splits see [Br25, Theorems 2 and 6.3] and [LT26].
Use the first square switch in [Br25, (1.3)], erasing zero strands.
The lower bound $\max(0,c-b)$ omits precisely the negative labels.

**11. Light ladders.**
Read Elias [El15, Section 2] alongside Brundan
[Br25, Sections 5–8]. For Section 11E see
[El15, (2.17)], and for neutral ladders see
[El15, Sections 2.3–2.4, especially Lemma 2.23]. For the braid on the top line see
[El15, Remark 1.5], and for spanning and bases see
[El15, Theorems 2.39, 2.57 and 2.58]. A constant crossing in
(11D.5) gives [Br25, Theorem 7.5], up to signs and
transposition.
For independent choices see Corollary 11F.8. The intermediate
shapes matter in (11G.1).
For the count in Theorem 11I.2 see Kuperberg
[Ku96, Theorem 6.1] with single-letter clasps. For geometry see
[Fo12, FKK13]. Before trying to prove that reduced webs form the
dual canonical basis, read Khovanov–Kuperberg [KK99].

**12. General linear groups.**
For truncation and polynomial tiltings use
[Br25, Theorems 8.1 and 8.3], for the commuting actions
[CKM14], for symmetric webs and Jones–Wenzl recursion [RT16].

**13. Clasps.**
The product in Theorem 13F.5 was conjectured by Elias
[El15, Claim 3.14 and Conjecture 3.16] and proved by Martin–Spencer
[MS26, Conjecture 1 and Theorem 5.11]. For the normalisation
compare [El15, (2.2d), (2.2g) and (2.2h)]. For triple clasps in
$C_2$ and $G_2$ see [Bo22a, BW26].

**14. Four, five or six?**
For Kuperberg's $C_2$ spider [Ku96] I use Bodish
[Bo22b, Definitions 2.1 and 2.4 and Theorems 1.1 and 1.4].
For the dimension bound and independence see
[Bo22b, Section 2.6 and Theorem 4.16], and for the matrices see
[Bo22b, (3.23)–(3.30)]. Bodish [Bo22b, Remark 3.1] suggests
using the full exterior square at $[2]=0$. This is the starting point
for the two zero weights and the recursive relations on p. 158.

**15. Higher symplectic rank.**
For the exterior algebra see the paper with Bodish
[BT25a, Definition 2A.3, Sections 2A–2B and Example 2C.5].
For the signed action see [BT25a, Section 2E], for filtrations
[BT25a, Propositions 4F.7–4F.8], and for multiplicities
[BT25a, Proposition 7.4]. See also the
[corrections](https://github.com/dtubbenhauer/errata/blob/main/papers/2303.04264.md). For Definition 15H.1 see
[BERT21, Definition 1.1, Remark 1.2, Theorem 1.4 and Section 5.1].
In [ST19] the action is by a coideal subalgebra.

**16. Orthogonal groups.**
The presentation in Definition 16A.1 keeps all the rung relations.
In the paper with Bodish compare
[BT25b, Definitions 2.13 and 3.1 and Proposition 3.13].
For the two inputs to Theorem 16D.1 use
[BT25b, Lemma 2.9 and Propositions 2.10 and 5.14–5.15]. See
[BT25b, Theorems 1.3 and 5.16] and, for the disconnected group,
[BT25b, Section 7.2]. See the
[corrections](https://github.com/dtubbenhauer/errata/blob/main/papers/2401.00704.md) for the ladder order and signs. Compare the orientation
vertex with Lehrer–Zhang [LZ17]. For generic quantum orthogonal
groups see [BW25, Definition 1.4 and Theorem 1.8]. For spin and
type $D$ state sums see [BER26, BRW25].

**17. Eight and twenty-two.**
For the generic $G_2$ spider and clasps see [Ku96, BW26]. The dot
on our green strand accounts for the difference between seven and eight.
The presentation in Definition 17K.1 uses the larger letters and the
boxes of Definition 6H.2.

## References
**[ALZ15]**
H. H. Andersen, G. I. Lehrer and R. B. Zhang.
Cellularity of certain quantum endomorphism algebras.
*Pacific J. Math.*, 279:11–35, 2015.
[arXiv:1303.0984](https://arxiv.org/abs/1303.0984),
[doi:10.2140/pjm.2015.279.11](https://doi.org/10.2140/pjm.2015.279.11).

**[An03]**
H. H. Andersen.
The strong linkage principle for quantum groups at roots of $1$.
*J. Algebra*, 260:2–15, 2003.
[doi:10.1016/S0021-8693(02)00618-X](https://doi.org/10.1016/S0021-8693%2802%2900618-X).

**[An19]**
H. H. Andersen.
Simple modules for Temperley–Lieb algebras and related algebras.
*J. Algebra*, 520:276–308, 2019.
[arXiv:1709.00248](https://arxiv.org/abs/1709.00248),
[doi:10.1016/j.jalgebra.2018.10.035](https://doi.org/10.1016/j.jalgebra.2018.10.035).

**[An20]**
H. H. Andersen.
Tilting modules and cellular categories.
*J. Pure Appl. Algebra*, 224:106366, 2020.
[arXiv:1912.00817](https://arxiv.org/abs/1912.00817),
[doi:10.1016/j.jpaa.2020.106366](https://doi.org/10.1016/j.jpaa.2020.106366).

**[An92]**
H. H. Andersen.
Tensor products of quantized tilting modules.
*Comm. Math. Phys.*, 149:149–159, 1992.
[doi:10.1007/BF02096627](https://doi.org/10.1007/BF02096627).

**[AP95]**
H. H. Andersen and J. Paradowski.
Fusion categories arising from semisimple Lie algebras.
*Comm. Math. Phys.*, 169:563–588, 1995.
[doi:10.1007/BF02099312](https://doi.org/10.1007/BF02099312).

**[APW91]**
H. H. Andersen, P. Polo and K. X. Wen.
Representations of quantum algebras.
*Invent. Math.*, 104:1–59, 1991.
[doi:10.1007/BF01245066](https://doi.org/10.1007/BF01245066).
Addendum, *Invent. Math.*, 120:409–410, 1995,
[doi:10.1007/BF01241135](https://doi.org/10.1007/BF01241135).

**[AST18]**
H. H. Andersen, C. Stroppel and D. Tubbenhauer.
Cellular structures using $U_q$-tilting modules.
*Pacific J. Math.*, 292:21–59, 2018.
[arXiv:1503.00224](https://arxiv.org/abs/1503.00224),
[doi:10.2140/pjm.2018.292.21](https://doi.org/10.2140/pjm.2018.292.21).

**[AT17]**
H. H. Andersen and D. Tubbenhauer.
Diagram categories for $U_q$-tilting modules at roots of unity.
*Transform. Groups*, 22:29–89, 2017.
[arXiv:1409.2799](https://arxiv.org/abs/1409.2799),
[doi:10.1007/s00031-016-9363-z](https://doi.org/10.1007/s00031-016-9363-z).

**[BEEO20]**
J. Brundan, I. Entova-Aizenbud, P. Etingof and V. Ostrik.
Semisimplification of the category of tilting modules for $\mathrm{GL}_n$.
*Adv. Math.*, 375:107331, 2020.
[arXiv:2002.01900v2](https://arxiv.org/abs/2002.01900v2),
[doi:10.1016/j.aim.2020.107331](https://doi.org/10.1016/j.aim.2020.107331).

**[BER26]**
E. Bodish, B. Elias and D. E. V. Rose.
Type $B$ webs.
Preprint, 2026.
[arXiv:2607.13252](https://arxiv.org/abs/2607.13252).

**[BERT21]**
E. Bodish, B. Elias, D. E. V. Rose and L. Tatham.
Type $C$ webs.
Preprint, 2021. To appear in *Commun. Amer. Math. Soc.*
[arXiv:2103.14997](https://arxiv.org/abs/2103.14997).

**[BLS19]**
G. Burrull, N. Libedinsky and P. Sentinelli.
$p$-Jones–Wenzl idempotents.
*Adv. Math.*, 352:246–264, 2019.
[arXiv:1902.00305](https://arxiv.org/abs/1902.00305),
[doi:10.1016/j.aim.2019.06.005](https://doi.org/10.1016/j.aim.2019.06.005).

**[Bo22a]**
E. Bodish.
Triple clasp formulas for $C_2$ webs.
*J. Algebra*, 604:324–361, 2022.
[arXiv:2102.05186](https://arxiv.org/abs/2102.05186),
[doi:10.1016/j.jalgebra.2022.04.010](https://doi.org/10.1016/j.jalgebra.2022.04.010).

**[Bo22b]**
E. Bodish.
Web calculus and tilting modules in type $C_2$.
*Quantum Topol.*, 13:407–458, 2022.
[arXiv:2009.13786v2](https://arxiv.org/abs/2009.13786v2),
[doi:10.4171/QT/166](https://doi.org/10.4171/QT/166).

**[Br25]**
J. Brundan.
The $q$-Schur category and polynomial tilting modules for quantum $\mathrm{GL}_n$.
*Pacific J. Math.*, 336:63–112, 2025.
[arXiv:2407.07228v4](https://arxiv.org/abs/2407.07228v4),
[doi:10.2140/pjm.2025.336.63](https://doi.org/10.2140/pjm.2025.336.63).

**[BRW25]**
E. Bodish, L.-H. Robert and E. Wagner.
MOY calculus in type $D$.
Preprint, 2025.
[arXiv:2501.04332](https://arxiv.org/abs/2501.04332).

**[BT25a]**
E. Bodish and D. Tubbenhauer.
On a symplectic quantum Howe duality.
*Math. Z.*, 309:68, 2025.
[arXiv:2303.04264v2](https://arxiv.org/abs/2303.04264v2),
[doi:10.1007/s00209-025-03680-3](https://doi.org/10.1007/s00209-025-03680-3).

**[BT25b]**
E. Bodish and D. Tubbenhauer.
Orthogonal webs and semisimplification.
*Comb. Theory*, 5(3):12, 2025.
[arXiv:2401.00704v2](https://arxiv.org/abs/2401.00704v2),
[doi:10.5070/C65365560](https://doi.org/10.5070/C65365560).

**[BW25]**
E. Bodish and H. Wu.
Webs for the quantum orthogonal group.
*Adv. Math.*, 480:110514, 2025.
[arXiv:2309.03623v2](https://arxiv.org/abs/2309.03623v2),
[doi:10.1016/j.aim.2025.110514](https://doi.org/10.1016/j.aim.2025.110514).

**[BW26]**
E. Bodish and H. Wu.
Triple clasp formulas for $G_2$.
*Quantum Topol.*, 17:189–237, 2026.
[arXiv:2112.01007](https://arxiv.org/abs/2112.01007),
[doi:10.4171/QT/203](https://doi.org/10.4171/QT/203).

**[CKM14]**
S. Cautis, J. Kamnitzer and K. Morrison.
Webs and quantum skew Howe duality.
*Math. Ann.*, 360:351–390, 2014.
[arXiv:1210.6437](https://arxiv.org/abs/1210.6437),
[doi:10.1007/s00208-013-0984-4](https://doi.org/10.1007/s00208-013-0984-4).

**[CPS88]**
E. Cline, B. Parshall and L. Scott.
Finite dimensional algebras and highest weight categories.
*J. Reine Angew. Math.*, 391:85–99, 1988.
[doi:10.1515/crll.1988.391.85](https://doi.org/10.1515/crll.1988.391.85).

**[DG17]**
S. Doty and A. Giaquinto.
Cellular bases of generalised $q$-Schur algebras.
*Math. Proc. Cambridge Philos. Soc.*, 162:533–560, 2017.
[arXiv:1012.5983](https://arxiv.org/abs/1012.5983),
[doi:10.1017/S0305004116000621](https://doi.org/10.1017/S0305004116000621).

**[DH05]**
S. Doty and A. Henke.
Decomposition of tensor products of modular irreducibles for $\mathrm{SL}_2$.
*Q. J. Math.*, 56:189–207, 2005.
[arXiv:math/0205186](https://arxiv.org/abs/math/0205186),
[doi:10.1093/qmath/hah027](https://doi.org/10.1093/qmath/hah027).

**[Do93]**
S. Donkin.
On tilting modules for algebraic groups.
*Math. Z.*, 212:39–60, 1993.
[doi:10.1007/BF02571640](https://doi.org/10.1007/BF02571640).

**[El15]**
B. Elias.
Light ladders and clasp conjectures.
Preprint, 2015.
[arXiv:1510.06840](https://arxiv.org/abs/1510.06840).

**[Fi23]**
P. Fiebig.
Quantum tilting modules over local rings.
*J. Lond. Math. Soc.* (2), 107:1373–1408, 2023.
[arXiv:2207.14516](https://arxiv.org/abs/2207.14516),
[doi:10.1112/jlms.12714](https://doi.org/10.1112/jlms.12714).

**[FKK13]**
B. Fontaine, J. Kamnitzer and G. Kuperberg.
Buildings, spiders, and geometric Satake.
*Compos. Math.*, 149:1871–1912, 2013.
[arXiv:1103.3519](https://arxiv.org/abs/1103.3519),
[doi:10.1112/S0010437X13007136](https://doi.org/10.1112/S0010437X13007136).

**[Fo12]**
B. Fontaine.
Generating basis webs for $\mathrm{SL}_n$.
*Adv. Math.*, 229:2792–2817, 2012.
[arXiv:1108.4616](https://arxiv.org/abs/1108.4616),
[doi:10.1016/j.aim.2012.01.016](https://doi.org/10.1016/j.aim.2012.01.016).

**[GGN17]**
S. Garibaldi, R. M. Guralnick and D. K. Nakano.
Globally irreducible Weyl modules.
*J. Algebra*, 477:69–87, 2017.
[arXiv:1604.08911](https://arxiv.org/abs/1604.08911),
[doi:10.1016/j.jalgebra.2016.11.038](https://doi.org/10.1016/j.jalgebra.2016.11.038).

**[GGN18]**
S. Garibaldi, R. M. Guralnick and D. K. Nakano.
Globally irreducible Weyl modules for quantum groups.
In *Geometric and topological aspects of the representation theory of finite groups*,
Springer Proc. Math. Stat., 242:313–326, 2018.
[arXiv:1612.03118](https://arxiv.org/abs/1612.03118),
[doi:10.1007/978-3-319-94033-5_12](https://doi.org/10.1007/978-3-319-94033-5_12).

**[GL96]**
J. J. Graham and G. I. Lehrer.
Cellular algebras.
*Invent. Math.*, 123:1–34, 1996.
[doi:10.1007/BF01232365](https://doi.org/10.1007/BF01232365).

**[GW93]**
F. M. Goodman and H. Wenzl.
The Temperley–Lieb algebra at roots of unity.
*Pacific J. Math.*, 161:307–334, 1993.
[doi:10.2140/pjm.1993.161.307](https://doi.org/10.2140/pjm.1993.161.307).

**[Ha24]**
A. Hazi.
Existence and rotatability of the two-colored Jones–Wenzl projector.
*Bull. Lond. Math. Soc.*, 56:1095–1113, 2024.
[arXiv:2302.14476](https://arxiv.org/abs/2302.14476),
[doi:10.1112/blms.12983](https://doi.org/10.1112/blms.12983).

**[Ja03]**
J. C. Jantzen.
*Representations of algebraic groups*, second edition.
Math. Surveys Monogr., 107. American Mathematical Society, 2003.
[doi:10.1090/surv/107](https://doi.org/10.1090/surv/107).

**[KK99]**
M. Khovanov and G. Kuperberg.
Web bases for $\mathfrak{sl}(3)$ are not dual canonical.
*Pacific J. Math.*, 188:129–153, 1999.
[arXiv:q-alg/9712046](https://arxiv.org/abs/q-alg/9712046),
[doi:10.2140/pjm.1999.188.129](https://doi.org/10.2140/pjm.1999.188.129).

**[Ku96]**
G. Kuperberg.
Spiders for rank $2$ Lie algebras.
*Comm. Math. Phys.*, 180:109–151, 1996.
[arXiv:q-alg/9712003](https://arxiv.org/abs/q-alg/9712003),
[doi:10.1007/BF02101184](https://doi.org/10.1007/BF02101184).

**[LT26]**
G. Latifi and D. Tubbenhauer.
Minimal presentations of $\mathfrak{gl}_n$-web categories.
*J. Knot Theory Ramifications*, 35:2650028, 2026.
[arXiv:2112.12688](https://arxiv.org/abs/2112.12688),
[doi:10.1142/S0218216526500288](https://doi.org/10.1142/S0218216526500288).

**[Lu93]**
G. Lusztig.
*Introduction to quantum groups*.
Progr. Math., 110. Birkh\"auser, 1993. Reprinted with corrections, 2010.
[doi:10.1007/978-0-8176-4717-9](https://doi.org/10.1007/978-0-8176-4717-9).

**[LZ17]**
G. I. Lehrer and R. Zhang.
Invariants of the special orthogonal group and an enhanced Brauer category.
*Enseign. Math.*, 63:181–200, 2017.
[arXiv:1612.03998](https://arxiv.org/abs/1612.03998),
[doi:10.4171/LEM/63-1/2-6](https://doi.org/10.4171/LEM/63-1/2-6).

**[Ma90]**
O. Mathieu.
Filtrations of $G$-modules.
*Ann. Sci. \'Ecole Norm. Sup.* (4), 23:625–644, 1990.
[doi:10.24033/asens.1615](https://doi.org/10.24033/asens.1615).

**[MS22]**
S. Martin and R. A. Spencer.
$(\ell,p)$-Jones–Wenzl idempotents.
*J. Algebra*, 603:41–60, 2022.
[arXiv:2102.08205](https://arxiv.org/abs/2102.08205),
[doi:10.1016/j.jalgebra.2022.03.022](https://doi.org/10.1016/j.jalgebra.2022.03.022).

**[MS26]**
S. Martin and R. A. Spencer.
Cell modules for type $A$ webs.
*Math. Z.*, 312:119, 2026.
[arXiv:2210.09639v4](https://arxiv.org/abs/2210.09639v4),
[doi:10.1007/s00209-026-03990-0](https://doi.org/10.1007/s00209-026-03990-0).

**[Ri91]**
C. M. Ringel.
The category of modules with good filtrations over a quasi-hereditary algebra has almost split sequences.
*Math. Z.*, 208:209–223, 1991.
[doi:10.1007/BF02571521](https://doi.org/10.1007/BF02571521).

**[Ro08]**
R. Rouquier.
$q$-Schur algebras and complex reflection groups.
*Mosc. Math. J.*, 8:119–158, 2008.
[arXiv:math/0509252](https://arxiv.org/abs/math/0509252),
[doi:10.17323/1609-4514-2008-8-1-119-158](https://doi.org/10.17323/1609-4514-2008-8-1-119-158).

**[RT16]**
D. E. V. Rose and D. Tubbenhauer.
Symmetric webs, Jones–Wenzl recursions, and $q$-Howe duality.
*Int. Math. Res. Not. IMRN*, 2016:5249–5290, 2016.
[arXiv:1501.00915](https://arxiv.org/abs/1501.00915),
[doi:10.1093/imrn/rnv302](https://doi.org/10.1093/imrn/rnv302).

**[RW18]**
S. Riche and G. Williamson.
Tilting modules and the $p$-canonical basis.
*Ast\'erisque*, 397:ix+184 pp., 2018.
[arXiv:1512.08296](https://arxiv.org/abs/1512.08296),
[doi:10.24033/ast.1043](https://doi.org/10.24033/ast.1043).

**[RTW32]**
G. Rumer, E. Teller and H. Weyl.
Eine f\"ur die Valenztheorie geeignete Basis der bin\"aren
Vektorinvarianten.
*Nachrichten von der Gesellschaft der Wissenschaften
zu G\"ottingen, Mathematisch-Physikalische Klasse*, 1932:499–504, 1932.
[G\"ottingen Digital Archive](https://gdz.sub.uni-goettingen.de/id/PPN252457811_1932).

**[Sp23]**
R. A. Spencer.
The modular Temperley–Lieb algebra.
*Rocky Mountain J. Math.*, 53:177–208, 2023.
[arXiv:2011.01328](https://arxiv.org/abs/2011.01328),
[doi:10.1216/rmj.2023.53.177](https://doi.org/10.1216/rmj.2023.53.177).

**[ST19]**
A. Sartori and D. Tubbenhauer.
Webs and $q$-Howe dualities in types $BCD$.
*Trans. Amer. Math. Soc.*, 371:7387–7431, 2019.
[arXiv:1701.02932](https://arxiv.org/abs/1701.02932),
[doi:10.1090/tran/7583](https://doi.org/10.1090/tran/7583).

**[STWZ23]**
L. Sutton, D. Tubbenhauer, P. Wedrich and J. Zhu.
$\mathrm{SL}_2$ tilting modules in the mixed case.
*Selecta Math. (N.S.)*, 29:39, 2023.
[arXiv:2105.07724v2](https://arxiv.org/abs/2105.07724v2),
[doi:10.1007/s00029-023-00835-0](https://doi.org/10.1007/s00029-023-00835-0).

**[TL71]**
H. N. V. Temperley and E. H. Lieb.
Relations between the ‘percolation’ and ‘colouring’ problem and other graph-theoretical problems associated with regular planar lattices: some exact results for the ‘percolation’ problem.
*Proc. Roy. Soc. London Ser. A*, 322:251–280, 1971.
[doi:10.1098/rspa.1971.0067](https://doi.org/10.1098/rspa.1971.0067).

**[TW21]**
D. Tubbenhauer and P. Wedrich.
Quivers for $\mathrm{SL}_2$ tilting modules.
*Represent. Theory*, 25:440–480, 2021.
[arXiv:1907.11560](https://arxiv.org/abs/1907.11560),
[doi:10.1090/ert/569](https://doi.org/10.1090/ert/569).

**[We87]**
H. Wenzl.
On sequences of projections.
*C. R. Math. Rep. Acad. Sci. Canada*, 9:5–9, 1987.
[*Math. Reports* archive](https://mathreports.ca/article/on-sequences-of-projections/).

## Notation and normalisations

~~~latex
\begin{center}
\small\renewcommand{\arraystretch}{1.13}
\begin{tabular}{@{}l>{\raggedright\arraybackslash}p{.61\linewidth}r@{}}
\toprule
Symbol&Meaning&Page\\\midrule
$\A,\mathbb K$&$\Z[v,v^{-1}]$ and $\Q(v)$&\pageref{bk:quant}\\
$k,q$&Field and image $q\in k^\times$ of $v$&\pageref{bk:mixed}\\
$p,\ell$&Additive order of $1$ and first $r>0$ with $[r]_q=0$. A missing order is $\infty$.&\pageref{bk:mixed}\\
$v_i,q_i,\ell_i$&Use $v^{d_i}$, $q^{d_i}$ and the first vanishing index for $q_i$.&\pageref{bk:order}\\
$X,Y$&Weight and coweight lattices&\pageref{bk:datum}\\
$\alpha_i,h_i,\omega_i$&Simple root, simple coroot, fundamental weight when present&\pageref{bk:datum}\\
$X^+,Q,W$&Dominant weights, root lattice, Weyl group&\pageref{bk:datum}\\
$1_\lambda$&Weight idempotent in the modified quantum group&\pageref{bk:dot}\\
$\Delta,\nabla,L,T$&Weyl, dual Weyl, simple and indecomposable tilting modules with the specified highest weight&\pageref{bk:class}\\
$\bkD,(-)^*$&Weight-preserving contravariant dual and left dual reversing weights&\pageref{bk:dual}\\
$c_\lambda$&Weyl form normalised on the highest weight line&\pageref{bk:simples}\\
$(M:\Delta(\lambda))$&Weyl section multiplicity&\pageref{bk:tilt}\\
$[T:T(\lambda)]_\oplus$&Direct summand multiplicity&\pageref{bk:rank}\\
$\Kar$&Add finite sums and split idempotents&\pageref{bk:corners}\\
$\Web,\Fund,\Tilt$&Presented category, tensor words with all intertwiners, tilting modules&\pageref{bk:completion}\\
\bottomrule
\end{tabular}
\end{center}
~~~

**Reading the pictures.** Read up and tensor from left to right. Stack $g$ on $f$ to get $gf$. In type $A$ the left strand passes over in $R^+$ and under in $R^-$. The signed switch is $C^\pm_{a,b}=(-1)^{ab}R^\pm_{a,b}$. Compare (10C.1) and (10A.4).

~~~latex
\[
 \picqt[.62]{\wCross11+}=v\,\picqt[.6]{\wTwo{wo}}-\picqt[.6]{\wDB11{we}2}
 \qquad
 \picqt[.62]{\wCross11-}=v^{-1}\,\picqt[.6]{\wTwo{wo}}-\picqt[.6]{\wDB11{we}2}
 \qquad
 \picqt[.62]{\draw[wo](0,0)--(1.23,1.72)(1.23,0)--(0,1.72);}
 =\text{classical flip}.
\]
~~~

**Tensor products.** For raising and lowering operators use

$$
\Delta E_i=E_i\otimes1+K_i\otimes E_i,\qquad
 \Delta F_i=F_i\otimes K_i^{-1}+1\otimes F_i.
$$

For divided powers see (2G.3) and (2G.4). The $\mathrm{SL}_2$ circle is $-[2]_v$ by (7B.4). The exterior merge on disjoint subsets has coefficient $(-v)^{\operatorname{inv}(A,B)}$ and the reverse split has the additional factor $v^{-|A||B|}$. Compare p. 109 before bending an edge of colour $N-1$ into colour $1$.

**Duality.** In Lecture 7 the cup $c$ and cap $b$ evaluate to $C$ and $B$. The star denotes the left dual on modules and reflection in a horizontal line on diagrams. We write $A^{\mathsf t}$ for transpose and $f^\dagger$ for the adjoint in Lecture 14. In Lecture 17 the letters $x,d,z,y$ denote the scalars in (17A.1).

## Detailed contents

The left column gives the section number. Use the links to jump to a section. The running numbers of equations and statements are shared within each section.

### Lecture 1

- 1A. Words — [p. 7](../Webs_tilting.pdf#page=7)
- 1B. Webs — [p. 8](../Webs_tilting.pdf#page=8)
- 1C. Bending strings — [p. 9](../Webs_tilting.pdf#page=9)
- 1D. The additive Karoubi envelope — [p. 9](../Webs_tilting.pdf#page=9)
- 1E. Indecomposables — [p. 10](../Webs_tilting.pdf#page=10)
- 1F. The two theorems we need — [p. 11](../Webs_tilting.pdf#page=11)

### Lecture 2

- 2A. The root datum — [p. 12](../Webs_tilting.pdf#page=12)
- 2B. The two characteristics — [p. 13](../Webs_tilting.pdf#page=13)
- 2C. Lucas with the signs left in — [p. 14](../Webs_tilting.pdf#page=14)
- 2D. Generators and relations — [p. 15](../Webs_tilting.pdf#page=15)
- 2E. Straightening divided powers — [p. 16](../Webs_tilting.pdf#page=16)
- 2F. How many divided powers does one check? — [p. 17](../Webs_tilting.pdf#page=17)
- 2G. Tensor products — [p. 17](../Webs_tilting.pdf#page=17)
- 2H. Two duals and a choice of signs — [p. 18](../Webs_tilting.pdf#page=18)
- 2I. What happens at one? — [p. 20](../Webs_tilting.pdf#page=20)

### Lecture 3

- 3A. Highest weights before specialisation — [p. 21](../Webs_tilting.pdf#page=21)
- 3B. Why a highest weight is dominant — [p. 22](../Webs_tilting.pdf#page=22)
- 3C. Simple heads and simple socles — [p. 23](../Webs_tilting.pdf#page=23)
- 3D. The contravariant form — [p. 24](../Webs_tilting.pdf#page=24)
- 3E. Dualising in the other sense — [p. 25](../Webs_tilting.pdf#page=25)
- 3F. Minuscule weights — [p. 26](../Webs_tilting.pdf#page=26)
- 3G. Finite truncations — [p. 26](../Webs_tilting.pdf#page=26)
- 3H. A wall picture — [p. 27](../Webs_tilting.pdf#page=27)

### Lecture 4

- 4A. Three full subcategories — [p. 29](../Webs_tilting.pdf#page=29)
- 4B. Deleting maximal weights in Ext — [p. 30](../Webs_tilting.pdf#page=30)
- 4C. The Ext test — [p. 31](../Webs_tilting.pdf#page=31)
- 4D. Building a tilting module — [p. 32](../Webs_tilting.pdf#page=32)
- 4E. Uniqueness and absolute indecomposability — [p. 33](../Webs_tilting.pdf#page=33)
- 4F. Tensor products of Weyl modules — [p. 34](../Webs_tilting.pdf#page=34)
- 4G. Maps through one indecomposable — [p. 35](../Webs_tilting.pdf#page=35)
- 4H. A rank is a multiplicity — [p. 36](../Webs_tilting.pdf#page=36)
- 4I. Filling the box from Lecture 1 — [p. 37](../Webs_tilting.pdf#page=37)

### Lecture 5

- 5A. The generation theorem — [p. 39](../Webs_tilting.pdf#page=39)
- 5B. A smaller alphabet in type A — [p. 41](../Webs_tilting.pdf#page=41)
- 5C. Other lattices and central characters — [p. 43](../Webs_tilting.pdf#page=43)
- 5D. Which coefficients have to be inverted? — [p. 44](../Webs_tilting.pdf#page=44)
- 5E. A calculation in every type — [p. 45](../Webs_tilting.pdf#page=45)
- 5F. Repairing a letter by adding zero weights — [p. 47](../Webs_tilting.pdf#page=47)
- 5G. A small category of diagrams — [p. 49](../Webs_tilting.pdf#page=49)

### Lecture 6

- 6A. Integral flags — [p. 51](../Webs_tilting.pdf#page=51)
- 6B. Integral orthogonality — [p. 52](../Webs_tilting.pdf#page=52)
- 6C. From fibres to tensor words — [p. 53](../Webs_tilting.pdf#page=53)
- 6D. A supply of integral letters in every type — [p. 54](../Webs_tilting.pdf#page=54)
- 6E. One projector, exactly as many denominators as needed — [p. 56](../Webs_tilting.pdf#page=56)
- 6F. Lifting and specialisation of other idempotents — [p. 57](../Webs_tilting.pdf#page=57)
- 6G. How to certify an integral web basis — [p. 58](../Webs_tilting.pdf#page=58)
- 6H. A presentation one can always find — [p. 58](../Webs_tilting.pdf#page=58)

### Lecture 7

- 7A. Generators and relations — [p. 60](../Webs_tilting.pdf#page=60)
- 7B. Evaluation on the natural module — [p. 61](../Webs_tilting.pdf#page=61)
- 7C. Three strings — [p. 62](../Webs_tilting.pdf#page=62)
- 7D. Matrix entries of a matching — [p. 63](../Webs_tilting.pdf#page=63)
- 7E. Crossings and braidings — [p. 65](../Webs_tilting.pdf#page=65)
- 7F. Closing a picture — [p. 66](../Webs_tilting.pdf#page=66)
- 7G. Exercises and a few answers — [p. 67](../Webs_tilting.pdf#page=67)

### Lecture 8

- 8A. Bending the inputs — [p. 69](../Webs_tilting.pdf#page=69)
- 8B. Dyck words and triangularity — [p. 69](../Webs_tilting.pdf#page=69)
- 8C. Counting with filtrations — [p. 70](../Webs_tilting.pdf#page=70)
- 8D. Matchings with crossings — [p. 72](../Webs_tilting.pdf#page=72)
- 8E. Half diagrams and direct summands — [p. 74](../Webs_tilting.pdf#page=74)
- 8F. The Gram determinant — [p. 76](../Webs_tilting.pdf#page=76)
- 8G. How sparse can we make the answer? — [p. 77](../Webs_tilting.pdf#page=77)
- 8H. Exercises and a few answers — [p. 78](../Webs_tilting.pdf#page=78)

### Lecture 9

- 9A. Two specialisations on three strings — [p. 79](../Webs_tilting.pdf#page=79)
- 9B. Ordinary Jones–Wenzl projectors — [p. 80](../Webs_tilting.pdf#page=80)
- 9C. Mixed digits and ordinary projectors — [p. 81](../Webs_tilting.pdf#page=81)
- 9D. The Frobenius twist and its parameter — [p. 83](../Webs_tilting.pdf#page=83)
- 9E. The rank-one tensor product theorem — [p. 84](../Webs_tilting.pdf#page=84)
- 9F. Signed digits and tilting characters — [p. 86](../Webs_tilting.pdf#page=86)
- 9G. Tensor products and carries — [p. 88](../Webs_tilting.pdf#page=88)
- 9H. Endomorphisms of an indecomposable tilting module — [p. 90](../Webs_tilting.pdf#page=90)
- 9I. The mixed Jones–Wenzl recursion — [p. 91](../Webs_tilting.pdf#page=91)
- 9J. Four and five strings — [p. 94](../Webs_tilting.pdf#page=94)
- 9K. Exercises and a few answers — [p. 96](../Webs_tilting.pdf#page=96)

### Lecture 10

- 10A. Generators and relations — [p. 98](../Webs_tilting.pdf#page=98)
- 10B. Columns and the two vertices — [p. 100](../Webs_tilting.pdf#page=100)
- 10C. Crossings and signs — [p. 102](../Webs_tilting.pdf#page=102)
- 10D. Multiplying matrix diagrams — [p. 104](../Webs_tilting.pdf#page=104)
- 10E. Evaluation of the square switch — [p. 106](../Webs_tilting.pdf#page=106)
- 10F. The second quantum group — [p. 108](../Webs_tilting.pdf#page=108)
- 10G. The volume form and duality — [p. 109](../Webs_tilting.pdf#page=109)

### Lecture 11

- 11A. Three ways of writing a path — [p. 111](../Webs_tilting.pdf#page=111)
- 11B. How to draw the next step — [p. 113](../Webs_tilting.pdf#page=113)
- 11C. Local choices at a crossing — [p. 114](../Webs_tilting.pdf#page=114)
- 11D. Cutting a ladder — [p. 115](../Webs_tilting.pdf#page=115)
- 11E. Elementary ladders — [p. 116](../Webs_tilting.pdf#page=116)
- 11F. Two ladders make a basis — [p. 117](../Webs_tilting.pdf#page=117)
- 11G. The first nontrivial transition matrix — [p. 119](../Webs_tilting.pdf#page=119)
- 11H. Restoring the tags — [p. 120](../Webs_tilting.pdf#page=120)
- 11I. Oriented webs for $\mathrm{SL}_3$ — [p. 121](../Webs_tilting.pdf#page=121)

### Lecture 12

- 12A. Polynomial weights — [p. 125](../Webs_tilting.pdf#page=125)
- 12B. Matrices and the $q$-Schur algebra — [p. 126](../Webs_tilting.pdf#page=126)
- 12C. Skew Howe duality without a genericity assumption — [p. 127](../Webs_tilting.pdf#page=127)
- 12D. Inverting the determinant — [p. 129](../Webs_tilting.pdf#page=129)
- 12E. Restriction and the missing degree — [p. 131](../Webs_tilting.pdf#page=131)
- 12F. Braiding and a root of the parameter — [p. 131](../Webs_tilting.pdf#page=131)

### Lecture 13

- 13A. The lower terms — [p. 133](../Webs_tilting.pdf#page=133)
- 13B. The lifts and the pairing — [p. 134](../Webs_tilting.pdf#page=134)
- 13C. The tensor cube — [p. 135](../Webs_tilting.pdf#page=135)
- 13D. Primitive idempotents and nilpotents — [p. 136](../Webs_tilting.pdf#page=136)
- 13E. Two kinds of top projector — [p. 138](../Webs_tilting.pdf#page=138)
- 13F. The generic recursion — [p. 139](../Webs_tilting.pdf#page=139)
- 13G. Gram determinants and specialisation — [p. 141](../Webs_tilting.pdf#page=141)
- 13H. Four paths, thirty-four tensors — [p. 141](../Webs_tilting.pdf#page=141)
- 13I. A small character table with a mixed entry — [p. 144](../Webs_tilting.pdf#page=144)

### Lecture 14

- 14A. The fundamental spider for $\mathrm{Sp}_4$ — [p. 148](../Webs_tilting.pdf#page=148)
- 14B. The actions on the natural module and its exterior square — [p. 149](../Webs_tilting.pdf#page=149)
- 14C. The tensors at a vertex — [p. 150](../Webs_tilting.pdf#page=150)
- 14D. Mixed crossings — [p. 152](../Webs_tilting.pdf#page=152)
- 14E. Paths for $\mathsf{V}$ and $\mathsf{L}$ — [p. 154](../Webs_tilting.pdf#page=154)
- 14F. A minor with unit determinant — [p. 156](../Webs_tilting.pdf#page=156)
- 14G. A presentation of $\mathbf{Web}_6$ — [p. 158](../Webs_tilting.pdf#page=158)

### Lecture 15

- 15A. The algebra and the diagrams — [p. 161](../Webs_tilting.pdf#page=161)
- 15B. The commuting rank one action — [p. 162](../Webs_tilting.pdf#page=162)
- 15C. Why the full exterior power is tilting — [p. 163](../Webs_tilting.pdf#page=163)
- 15D. Maps between two exterior powers — [p. 165](../Webs_tilting.pdf#page=165)
- 15E. Which sections split? — [p. 167](../Webs_tilting.pdf#page=167)
- 15F. Characters without alternating sums — [p. 169](../Webs_tilting.pdf#page=169)
- 15G. Primitive idempotents — [p. 170](../Webs_tilting.pdf#page=170)
- 15H. The generic fundamental spider — [p. 173](../Webs_tilting.pdf#page=173)

### Lecture 16

- 16A. Thick orthogonal edges — [p. 174](../Webs_tilting.pdf#page=174)
- 16B. A sign in a ladder relation — [p. 177](../Webs_tilting.pdf#page=177)
- 16C. The graph basis in the stable range — [p. 177](../Webs_tilting.pdf#page=177)
- 16D. Arbitrary boundaries — [p. 179](../Webs_tilting.pdf#page=179)
- 16E. One extra vertex — [p. 180](../Webs_tilting.pdf#page=180)
- 16F. Complementing boundary degrees — [p. 181](../Webs_tilting.pdf#page=181)
- 16G. Tilting modules for the two orthogonal groups — [p. 183](../Webs_tilting.pdf#page=183)
- 16H. Two orthogonal quantum groups in every fibre — [p. 184](../Webs_tilting.pdf#page=184)
- 16I. The grouped category for $\mathrm{SO}_5$ — [p. 184](../Webs_tilting.pdf#page=184)
- 16J. The grouped category for $\mathrm{SO}_6$ — [p. 186](../Webs_tilting.pdf#page=186)

### Lecture 17

- 17A. The weights and four polynomials — [p. 189](../Webs_tilting.pdf#page=189)
- 17B. The eight-dimensional module $H$ — [p. 190](../Webs_tilting.pdf#page=190)
- 17C. The adjoint form — [p. 190](../Webs_tilting.pdf#page=190)
- 17D. The cokernel of the adjoint form — [p. 191](../Webs_tilting.pdf#page=191)
- 17E. The pullback defining $X$ — [p. 192](../Webs_tilting.pdf#page=192)
- 17F. Two bubbles suffice on three objects — [p. 193](../Webs_tilting.pdf#page=193)
- 17G. When does $H$ suffice? — [p. 195](../Webs_tilting.pdf#page=195)
- 17H. A trivalent vertex over $\mathbb{A}$ — [p. 195](../Webs_tilting.pdf#page=195)
- 17I. Four and five ends — [p. 197](../Webs_tilting.pdf#page=197)
- 17J. One hexagon — [p. 199](../Webs_tilting.pdf#page=199)
- 17K. A presentation for arbitrary boundaries — [p. 201](../Webs_tilting.pdf#page=201)

## Subject index

Numbers refer to pages. When the same construction occurs several times the first reference generally gives the definition and later references give calculations.

### A

- absolute indecomposability — 33
- adjoint representation — 25, 47, 190
- admissible paths — 111, 154
- affine walls — 27
- alphabet, minimal — 42, 43, 195
- antipode — 17, 18
- antisymmetriser — 8, 40
- arbitrary fields — 14, 23, 33

### B

- base change — 52, 53, 54
- based modules — 21, 35
- bend — 9, 69, 109, 197
- binomial coefficients — 13, 14, 81
- braid relations — 65, 102, 131, 153
- Brauer diagrams — 174, 177

### C

- canonical basis — 21, 35
- cap and cup — 60, 62, 150, 196
- Cartan matrix — 12, 45
- cell pairing — 36, 135
- cellularity — 36, 133
- central character — 13, 43, 131
- character, mixed — 86, 145, 194
- characteristic, quantum — 14
- clasp — 138, 139, 140
- complementary degrees — 181
- completion, additive — 9, 10
- complete local rings — 57
- contravariant form — 24, 190
- contraction — 165, 197
- coproduct — 12, 18

- coset of root lattice — 44, 184
- costandard module — 22, 23
- crossing, allowed choices — 73, 113, 119, 122
- crossing, normalisation — 65, 102, 131, 152

### D

- degree, polynomial — 42, 125
- denominator ideal — 56, 57
- determinant, as a column — 13, 109, 129
- determinant, Gram matrix — 44, 76, 141
- digits, mixed — 14, 81
- dimension, quantum — 41, 66
- direct summand — 10, 36, 39
- divided powers — 15, 16, 17
- dominance — 12, 22
- double ladders — 118, 157
- duality, contravariant — 19
- duality, ordinary — 9, 25
- Dyck words — 69, 72, 77

### E

- elementary ladders — 116
- endomorphism algebra — 37, 90, 136
- eve — 81, 82
- exceptional type $E_8$ — 47
- exceptional type $G_2$ — 189, 192, 195, 199
- extension groups — 30, 31
- exterior power, symplectic — 161, 164
- exterior web — 98, 100, 121, 123

### F

- Frobenius, quantum — 83, 84
- full faithfulness — 10, 58
- fundamental representations — 39
- fusion rule, rank one — 89, 91

### G

- generation, integral — 53, 55
- generators and relations — 8, 60, 98, 203
- good filtration — 29, 31
- Gram matrix — 24, 76, 141, 190

### H

- head — 23
- hexagon, type $G_2$ — 199
- highest short root — 45, 48
- highest weight vector — 22
- Hom dimension — 30, 53
- Howe duality — 127, 162

### I

- idempotent lifting — 57, 91
- idempotent truncation — 9, 90, 136
- invariant, finite group — 20
- intersection form — 36, 135
- involution, cellular — 36, 133

### J

- Jones–Wenzl projector — 80, 92, 94

### K

- Karoubi envelope — 9
- Krull–Schmidt theorem — 10

### L

- lattice, integral — 16, 21
- left alignment — 91
- light ladders — 113, 119, 156
- linkage — 27
- local intersection form — 36, 134
- Lucas rule — 14, 81

### M

- minuscule weights — 26, 34
- mixed digits — 81, 86
- mixed projector — 79, 91, 94
- multiplicity, summand — 36, 168
- multiplicity, Weyl — 29, 30

### N

- neutral ladders — 119
- nilpotent correction — 93, 94, 136
- nonreduced rings — 51, 52

### O

- orientation vertex — 180
- orthogonal web — 174, 179, 181

### P

- path basis — 73, 118, 157
- Pieri rule — 34, 112
- pivotal element — 19
- primitive idempotent — 10, 57, 170
- projection, generic top — 56, 138
- projective multiplicities — 51
- pullback, type $G_2$ — 192

### Q

- quantum integer — 13
- quantum Schur algebra — 26, 126
- quasi-minuscule weight — 45

### R

- radical, algebra — 37, 90
- radical, Weyl module — 23, 45
- rank one, signed digits — 86
- rank of a pairing — 36, 135
- residue fields — 52, 53
- root datum — 12, 13

### S

- saturated subset — 13, 26
- Schur category — 105, 126
- Schur relation — 98, 104, 126
- Serre relations — 15
- simple module — 23
- skew Howe duality — 108, 127
- snake relations — 9, 60, 62
- socle — 23
- specialisation — 51, 53, 57
- square switch — 99, 106
- standard module — 22
- straightening — 16, 158
- symplectic exterior powers — 164, 165
- symplectic webs — 148, 158, 165, 173

### T

- tag — 100, 120
- tail length — 89
- Temperley–Lieb algebra — 60, 62
- tensor closure — 35, 52
- tensor products, rank one — 85, 88
- tilting, classification — 33
- tilting, definition — 29, 51
- tilting, generation — 39, 53
- trace obstruction — 40, 41
- triple clasp — 139
- trivalent vertex — 100, 150, 195

### U

- unit minor — 58, 156, 197, 199
- universal extension — 32, 55

### V

- volume form — 109, 180

### W

- web category — 8, 59, 203
- weight idempotent — 15
- Weyl character — 21, 34
- Weyl filtration — 29, 31
- Weyl module — 22

### Z

- zero weight — 25, 45, 190
