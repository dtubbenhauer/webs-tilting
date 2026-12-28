# Compiling the lecture notes

[main.tex](main.tex) contains the notes, the TikZ pictures, the bibliography and both indices. Use pdfLaTeX with a full TeX Live installation. From the repository root run

~~~sh
cd paper
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
~~~

This writes `paper/main.pdf`. The extra passes resolve the internal links, contents and page references. You can also upload `main.tex` alone to Overleaf and select pdfLaTeX. No separate bibliography or indexing command is needed.

The [distributed PDF](../Webs_tilting.pdf) is version 1.0, dated 28 December 2026. The cover uses `\today`, so a fresh build will show the build date. The [reading copies](../ai/lectures/README.md), [result index](../ai/theorem-index.md) and picture excerpts refer to the distributed version.
