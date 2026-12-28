# Webs and tilting modules

*Tilting modules over arbitrary fields and their diagrammatics*

Daniel Tubbenhauer · The University of Sydney · Version 1.0 · 28 December 2026

[Contents](README.md) · [PDF, p. 1](../../Webs_tilting.pdf#page=1) · [Source](../../paper/main.tex) · [Next](01.md)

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

- Which theorem applies? — [p. 203](../../Webs_tilting.pdf#page=203)
- Sources — [p. 204](../../Webs_tilting.pdf#page=204)
- References — [p. 206](../../Webs_tilting.pdf#page=206)
- Notation and normalisations — [p. 209](../../Webs_tilting.pdf#page=209)
- Detailed contents — [p. 210](../../Webs_tilting.pdf#page=210)
- Subject index — [p. 214](../../Webs_tilting.pdf#page=214)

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
