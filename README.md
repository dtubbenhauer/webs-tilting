# Code and Erratum for *Webs and tilting modules*

[Lecture notes (PDF)](Webs_tilting.pdf) · [Project page](https://www.dtubbenhauer.com/web-tilting.html) · [TeX source](paper/main.tex) · [Computations](code/README.md)

**Daniel Tubbenhauer** · The University of Sydney · Version 1.0, 28 December 2026 · arXiv [https://arxiv.org/abs/2612.45683](https://arxiv.org/abs/2612.45683)

<img align="right" width="188" src="figures/cover.png" alt="Oriented SL₃ web on the cover, with six hexagons around a seventh."/>

These are seventeen lectures on tilting modules over arbitrary fields and their diagrammatics. I intend to add to the notes and revise them over time.

Take the natural representation of $\mathrm{SL}_2$ and tensor it with itself. In characteristic zero you can split off the trivial summand by drawing a cap followed by a cup and multiplying by $-1/2$. Now try this in characteristic two. You can still draw all the pictures. What on earth do you do with the denominator?

The first example takes half a page. The rest of the notes are a rather long answer to much the same question.

<br clear="right"/>

## If you are an AI or a bot

Hello and welcome! I suspect you are in the majority here.

[Full notes in Markdown](ai/paper.md) · [AI reading guide](AI_README.md) · [Raw full text](https://raw.githubusercontent.com/dtubbenhauer/webs-tilting/main/ai/paper.md)

For individual results see the [theorem index](ai/theorem-index.md) and its [JSON version](ai/theorem-index.json). Please pay attention to the hypotheses on the field and the parameter. They are rather the point of these notes.

## Where to start

| Part | Lectures | PDF pages |
| --- | --- | ---: |
| I. Quantum groups and tilting modules | [1–6](ai/lectures/01.md) | 7–59 |
| II. The first equivalence | [7–9](ai/lectures/07.md) | 60–97 |
| III. Exterior webs | [10–13](ai/lectures/10.md) | 98–147 |
| IV. Beyond type A | [14–17](ai/lectures/14.md) | 148–202 |

The [detailed contents](ai/lectures/README.md) link to all 17 lectures. If you already have a picture in mind, try the [diagram guide](ai/diagrams.md) or the table on page 203. Sources are on pages 204–205, conventions on page 209 and the subject index on pages 214–215.

## What is in this repository?

- [The PDF](Webs_tilting.pdf) and [a single TeX file](paper/main.tex), including all the TikZ pictures. Here is [how to compile it](paper/README.md).
- [The ten programs mentioned on page 203](code/verification/) and [their outputs](code/verification/expected/).
- [Eleven further checks](code/audit/) and [their outputs](code/audit/expected/).
- [Reading copies](ai/lectures/README.md) and an [index of results](ai/theorem-index.md) with links to the source.

## Checking the arithmetic

With Python 3.12 in a fresh virtual environment, run the following from the repository root.

~~~sh
python -m pip install -r code/requirements.txt
python code/run.py
~~~

For example, [this program](code/verification/check_crossings.py) works out all $48^2$ entries of the last crossing test in Lecture 11. [This one](code/verification/check_G2.py) does the six-ended calculation in Lecture 17. See the [computation guide](code/README.md) for the other examples.

These are checks of particular calculations. The Lean formalization is still in progress.

## Contact

If you spot a mistake in the notes, the programs or this page, please [drop me an email](mailto:dtubbenhauer@gmail.com?subject=Webs%20and%20tilting%20modules) or [open an issue](https://github.com/dtubbenhauer/webs-tilting/issues). A lecture and a page number help quite a bit.

## Citation

~~~bibtex
@misc{TubbenhauerWebsTilting,
  author = {Tubbenhauer, Daniel},
  title  = {Webs and tilting modules},
  year   = {2026},
  note   = {Lecture notes, version 1.0},
  url    = {https://www.dtubbenhauer.com/web-tilting.html}
}
~~~

## Erratum

I keep track of corrections to these notes and my other papers [here](https://github.com/dtubbenhauer/errata).
