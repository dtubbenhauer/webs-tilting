[Previous](17.md) · [Contents](README.md) · [PDF, p. 203](../../Webs_tilting.pdf#page=203) · [Source](../../paper/main.tex)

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

- 1A. Words — [p. 7](../../Webs_tilting.pdf#page=7)
- 1B. Webs — [p. 8](../../Webs_tilting.pdf#page=8)
- 1C. Bending strings — [p. 9](../../Webs_tilting.pdf#page=9)
- 1D. The additive Karoubi envelope — [p. 9](../../Webs_tilting.pdf#page=9)
- 1E. Indecomposables — [p. 10](../../Webs_tilting.pdf#page=10)
- 1F. The two theorems we need — [p. 11](../../Webs_tilting.pdf#page=11)

### Lecture 2

- 2A. The root datum — [p. 12](../../Webs_tilting.pdf#page=12)
- 2B. The two characteristics — [p. 13](../../Webs_tilting.pdf#page=13)
- 2C. Lucas with the signs left in — [p. 14](../../Webs_tilting.pdf#page=14)
- 2D. Generators and relations — [p. 15](../../Webs_tilting.pdf#page=15)
- 2E. Straightening divided powers — [p. 16](../../Webs_tilting.pdf#page=16)
- 2F. How many divided powers does one check? — [p. 17](../../Webs_tilting.pdf#page=17)
- 2G. Tensor products — [p. 17](../../Webs_tilting.pdf#page=17)
- 2H. Two duals and a choice of signs — [p. 18](../../Webs_tilting.pdf#page=18)
- 2I. What happens at one? — [p. 20](../../Webs_tilting.pdf#page=20)

### Lecture 3

- 3A. Highest weights before specialisation — [p. 21](../../Webs_tilting.pdf#page=21)
- 3B. Why a highest weight is dominant — [p. 22](../../Webs_tilting.pdf#page=22)
- 3C. Simple heads and simple socles — [p. 23](../../Webs_tilting.pdf#page=23)
- 3D. The contravariant form — [p. 24](../../Webs_tilting.pdf#page=24)
- 3E. Dualising in the other sense — [p. 25](../../Webs_tilting.pdf#page=25)
- 3F. Minuscule weights — [p. 26](../../Webs_tilting.pdf#page=26)
- 3G. Finite truncations — [p. 26](../../Webs_tilting.pdf#page=26)
- 3H. A wall picture — [p. 27](../../Webs_tilting.pdf#page=27)

### Lecture 4

- 4A. Three full subcategories — [p. 29](../../Webs_tilting.pdf#page=29)
- 4B. Deleting maximal weights in Ext — [p. 30](../../Webs_tilting.pdf#page=30)
- 4C. The Ext test — [p. 31](../../Webs_tilting.pdf#page=31)
- 4D. Building a tilting module — [p. 32](../../Webs_tilting.pdf#page=32)
- 4E. Uniqueness and absolute indecomposability — [p. 33](../../Webs_tilting.pdf#page=33)
- 4F. Tensor products of Weyl modules — [p. 34](../../Webs_tilting.pdf#page=34)
- 4G. Maps through one indecomposable — [p. 35](../../Webs_tilting.pdf#page=35)
- 4H. A rank is a multiplicity — [p. 36](../../Webs_tilting.pdf#page=36)
- 4I. Filling the box from Lecture 1 — [p. 37](../../Webs_tilting.pdf#page=37)

### Lecture 5

- 5A. The generation theorem — [p. 39](../../Webs_tilting.pdf#page=39)
- 5B. A smaller alphabet in type A — [p. 41](../../Webs_tilting.pdf#page=41)
- 5C. Other lattices and central characters — [p. 43](../../Webs_tilting.pdf#page=43)
- 5D. Which coefficients have to be inverted? — [p. 44](../../Webs_tilting.pdf#page=44)
- 5E. A calculation in every type — [p. 45](../../Webs_tilting.pdf#page=45)
- 5F. Repairing a letter by adding zero weights — [p. 47](../../Webs_tilting.pdf#page=47)
- 5G. A small category of diagrams — [p. 49](../../Webs_tilting.pdf#page=49)

### Lecture 6

- 6A. Integral flags — [p. 51](../../Webs_tilting.pdf#page=51)
- 6B. Integral orthogonality — [p. 52](../../Webs_tilting.pdf#page=52)
- 6C. From fibres to tensor words — [p. 53](../../Webs_tilting.pdf#page=53)
- 6D. A supply of integral letters in every type — [p. 54](../../Webs_tilting.pdf#page=54)
- 6E. One projector, exactly as many denominators as needed — [p. 56](../../Webs_tilting.pdf#page=56)
- 6F. Lifting and specialisation of other idempotents — [p. 57](../../Webs_tilting.pdf#page=57)
- 6G. How to certify an integral web basis — [p. 58](../../Webs_tilting.pdf#page=58)
- 6H. A presentation one can always find — [p. 58](../../Webs_tilting.pdf#page=58)

### Lecture 7

- 7A. Generators and relations — [p. 60](../../Webs_tilting.pdf#page=60)
- 7B. Evaluation on the natural module — [p. 61](../../Webs_tilting.pdf#page=61)
- 7C. Three strings — [p. 62](../../Webs_tilting.pdf#page=62)
- 7D. Matrix entries of a matching — [p. 63](../../Webs_tilting.pdf#page=63)
- 7E. Crossings and braidings — [p. 65](../../Webs_tilting.pdf#page=65)
- 7F. Closing a picture — [p. 66](../../Webs_tilting.pdf#page=66)
- 7G. Exercises and a few answers — [p. 67](../../Webs_tilting.pdf#page=67)

### Lecture 8

- 8A. Bending the inputs — [p. 69](../../Webs_tilting.pdf#page=69)
- 8B. Dyck words and triangularity — [p. 69](../../Webs_tilting.pdf#page=69)
- 8C. Counting with filtrations — [p. 70](../../Webs_tilting.pdf#page=70)
- 8D. Matchings with crossings — [p. 72](../../Webs_tilting.pdf#page=72)
- 8E. Half diagrams and direct summands — [p. 74](../../Webs_tilting.pdf#page=74)
- 8F. The Gram determinant — [p. 76](../../Webs_tilting.pdf#page=76)
- 8G. How sparse can we make the answer? — [p. 77](../../Webs_tilting.pdf#page=77)
- 8H. Exercises and a few answers — [p. 78](../../Webs_tilting.pdf#page=78)

### Lecture 9

- 9A. Two specialisations on three strings — [p. 79](../../Webs_tilting.pdf#page=79)
- 9B. Ordinary Jones–Wenzl projectors — [p. 80](../../Webs_tilting.pdf#page=80)
- 9C. Mixed digits and ordinary projectors — [p. 81](../../Webs_tilting.pdf#page=81)
- 9D. The Frobenius twist and its parameter — [p. 83](../../Webs_tilting.pdf#page=83)
- 9E. The rank-one tensor product theorem — [p. 84](../../Webs_tilting.pdf#page=84)
- 9F. Signed digits and tilting characters — [p. 86](../../Webs_tilting.pdf#page=86)
- 9G. Tensor products and carries — [p. 88](../../Webs_tilting.pdf#page=88)
- 9H. Endomorphisms of an indecomposable tilting module — [p. 90](../../Webs_tilting.pdf#page=90)
- 9I. The mixed Jones–Wenzl recursion — [p. 91](../../Webs_tilting.pdf#page=91)
- 9J. Four and five strings — [p. 94](../../Webs_tilting.pdf#page=94)
- 9K. Exercises and a few answers — [p. 96](../../Webs_tilting.pdf#page=96)

### Lecture 10

- 10A. Generators and relations — [p. 98](../../Webs_tilting.pdf#page=98)
- 10B. Columns and the two vertices — [p. 100](../../Webs_tilting.pdf#page=100)
- 10C. Crossings and signs — [p. 102](../../Webs_tilting.pdf#page=102)
- 10D. Multiplying matrix diagrams — [p. 104](../../Webs_tilting.pdf#page=104)
- 10E. Evaluation of the square switch — [p. 106](../../Webs_tilting.pdf#page=106)
- 10F. The second quantum group — [p. 108](../../Webs_tilting.pdf#page=108)
- 10G. The volume form and duality — [p. 109](../../Webs_tilting.pdf#page=109)

### Lecture 11

- 11A. Three ways of writing a path — [p. 111](../../Webs_tilting.pdf#page=111)
- 11B. How to draw the next step — [p. 113](../../Webs_tilting.pdf#page=113)
- 11C. Local choices at a crossing — [p. 114](../../Webs_tilting.pdf#page=114)
- 11D. Cutting a ladder — [p. 115](../../Webs_tilting.pdf#page=115)
- 11E. Elementary ladders — [p. 116](../../Webs_tilting.pdf#page=116)
- 11F. Two ladders make a basis — [p. 117](../../Webs_tilting.pdf#page=117)
- 11G. The first nontrivial transition matrix — [p. 119](../../Webs_tilting.pdf#page=119)
- 11H. Restoring the tags — [p. 120](../../Webs_tilting.pdf#page=120)
- 11I. Oriented webs for $\mathrm{SL}_3$ — [p. 121](../../Webs_tilting.pdf#page=121)

### Lecture 12

- 12A. Polynomial weights — [p. 125](../../Webs_tilting.pdf#page=125)
- 12B. Matrices and the $q$-Schur algebra — [p. 126](../../Webs_tilting.pdf#page=126)
- 12C. Skew Howe duality without a genericity assumption — [p. 127](../../Webs_tilting.pdf#page=127)
- 12D. Inverting the determinant — [p. 129](../../Webs_tilting.pdf#page=129)
- 12E. Restriction and the missing degree — [p. 131](../../Webs_tilting.pdf#page=131)
- 12F. Braiding and a root of the parameter — [p. 131](../../Webs_tilting.pdf#page=131)

### Lecture 13

- 13A. The lower terms — [p. 133](../../Webs_tilting.pdf#page=133)
- 13B. The lifts and the pairing — [p. 134](../../Webs_tilting.pdf#page=134)
- 13C. The tensor cube — [p. 135](../../Webs_tilting.pdf#page=135)
- 13D. Primitive idempotents and nilpotents — [p. 136](../../Webs_tilting.pdf#page=136)
- 13E. Two kinds of top projector — [p. 138](../../Webs_tilting.pdf#page=138)
- 13F. The generic recursion — [p. 139](../../Webs_tilting.pdf#page=139)
- 13G. Gram determinants and specialisation — [p. 141](../../Webs_tilting.pdf#page=141)
- 13H. Four paths, thirty-four tensors — [p. 141](../../Webs_tilting.pdf#page=141)
- 13I. A small character table with a mixed entry — [p. 144](../../Webs_tilting.pdf#page=144)

### Lecture 14

- 14A. The fundamental spider for $\mathrm{Sp}_4$ — [p. 148](../../Webs_tilting.pdf#page=148)
- 14B. The actions on the natural module and its exterior square — [p. 149](../../Webs_tilting.pdf#page=149)
- 14C. The tensors at a vertex — [p. 150](../../Webs_tilting.pdf#page=150)
- 14D. Mixed crossings — [p. 152](../../Webs_tilting.pdf#page=152)
- 14E. Paths for $\mathsf{V}$ and $\mathsf{L}$ — [p. 154](../../Webs_tilting.pdf#page=154)
- 14F. A minor with unit determinant — [p. 156](../../Webs_tilting.pdf#page=156)
- 14G. A presentation of $\mathbf{Web}_6$ — [p. 158](../../Webs_tilting.pdf#page=158)

### Lecture 15

- 15A. The algebra and the diagrams — [p. 161](../../Webs_tilting.pdf#page=161)
- 15B. The commuting rank one action — [p. 162](../../Webs_tilting.pdf#page=162)
- 15C. Why the full exterior power is tilting — [p. 163](../../Webs_tilting.pdf#page=163)
- 15D. Maps between two exterior powers — [p. 165](../../Webs_tilting.pdf#page=165)
- 15E. Which sections split? — [p. 167](../../Webs_tilting.pdf#page=167)
- 15F. Characters without alternating sums — [p. 169](../../Webs_tilting.pdf#page=169)
- 15G. Primitive idempotents — [p. 170](../../Webs_tilting.pdf#page=170)
- 15H. The generic fundamental spider — [p. 173](../../Webs_tilting.pdf#page=173)

### Lecture 16

- 16A. Thick orthogonal edges — [p. 174](../../Webs_tilting.pdf#page=174)
- 16B. A sign in a ladder relation — [p. 177](../../Webs_tilting.pdf#page=177)
- 16C. The graph basis in the stable range — [p. 177](../../Webs_tilting.pdf#page=177)
- 16D. Arbitrary boundaries — [p. 179](../../Webs_tilting.pdf#page=179)
- 16E. One extra vertex — [p. 180](../../Webs_tilting.pdf#page=180)
- 16F. Complementing boundary degrees — [p. 181](../../Webs_tilting.pdf#page=181)
- 16G. Tilting modules for the two orthogonal groups — [p. 183](../../Webs_tilting.pdf#page=183)
- 16H. Two orthogonal quantum groups in every fibre — [p. 184](../../Webs_tilting.pdf#page=184)
- 16I. The grouped category for $\mathrm{SO}_5$ — [p. 184](../../Webs_tilting.pdf#page=184)
- 16J. The grouped category for $\mathrm{SO}_6$ — [p. 186](../../Webs_tilting.pdf#page=186)

### Lecture 17

- 17A. The weights and four polynomials — [p. 189](../../Webs_tilting.pdf#page=189)
- 17B. The eight-dimensional module $H$ — [p. 190](../../Webs_tilting.pdf#page=190)
- 17C. The adjoint form — [p. 190](../../Webs_tilting.pdf#page=190)
- 17D. The cokernel of the adjoint form — [p. 191](../../Webs_tilting.pdf#page=191)
- 17E. The pullback defining $X$ — [p. 192](../../Webs_tilting.pdf#page=192)
- 17F. Two bubbles suffice on three objects — [p. 193](../../Webs_tilting.pdf#page=193)
- 17G. When does $H$ suffice? — [p. 195](../../Webs_tilting.pdf#page=195)
- 17H. A trivalent vertex over $\mathbb{A}$ — [p. 195](../../Webs_tilting.pdf#page=195)
- 17I. Four and five ends — [p. 197](../../Webs_tilting.pdf#page=197)
- 17J. One hexagon — [p. 199](../../Webs_tilting.pdf#page=199)
- 17K. A presentation for arbitrary boundaries — [p. 201](../../Webs_tilting.pdf#page=201)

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
