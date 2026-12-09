# Article

English Variant B article using IEEEtran v1.8b in conference A4 mode. The upstream class was obtained from CTAN and retains its original license notices. The instructor supplied the IEEE conference template page at https://www.ieee.org/conferences/publishing/templates.

The final evaluation contains 40 associations, 39 distinct recordings and 35 issues from 13 repositories. Of the 41 accessible, scope-checked recordings, two exceeded the 300-second limit and their issues had no eligible recording. Two OpenCMR2 reports share the same recording.

The [duration audit, rankings, and metrics](../results/maximum-300s/) are available with the study. Local run manifests, frame timestamps and token counts are under `data/experiments/maximum-300s/`.

Build from this directory with:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The published three-page PDF is [article.pdf](article.pdf). A fresh build produces `build/main.pdf`. The local `.latexmkrc` selects that output directory. Generated build files remain ignored by Git. The source, bibliography, class, and bibliography style belong in Git.

The study is exploratory. Its small, uneven sample, one human reviewer, inferred symptom categories and correlated reports restrict generalization. The article reports methods, measured results for RQ1–RQ3, and threats to validity. The five-minute limit applies to each original file. Frame counts still vary among eligible recordings.
