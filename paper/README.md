# Article

English Variant B article using IEEEtran v1.8b in conference A4 mode. The upstream class was obtained from CTAN and retains its original license notices. The instructor supplied the IEEE conference template page at https://www.ieee.org/conferences/publishing/templates.

The expanded evaluation contains 42 issue–video associations, 41 distinct recordings, and 37 issues across 13 repositories. One human reviewer marked 47 of 52 inspected pairs yes. A source-context audit then excluded four comparison, feature, or fixed-behavior clips. Another accepted attachment was unavailable. Five uncertain decisions remain outside the experiment. Two OpenCMR2 reports share the same recording, counted once in the pool and relevant to both queries.

The evaluated data and separate exclusion ledger are in `data/expanded/`. Metrics, complete rankings, frame timestamps and token counts are in `data/experiments/expanded-truncate/` and `data/experiments/expanded-chunks/`. These generated files are local and ignored by Git. The original 27-video evaluation remains preserved as an earlier pilot.

Build from this directory with:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The published three-page PDF is [article.pdf](article.pdf). A fresh build produces `build/main.pdf`. The local `.latexmkrc` selects that output directory. Generated build files remain ignored by Git. The source, bibliography, class, and bibliography style belong in Git.

The study is exploratory. Its small, uneven sample, one human reviewer, inferred symptom categories and correlated reports restrict generalization. The article reports methods, measured results for RQ1–RQ3, and threats to validity. The 58-minute NetHack recording follows the same sampling policy as short attachments and is explicitly discussed as a source of length bias.
