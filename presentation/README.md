# Prezentácia – variant B

Hlavný súbor pre PowerPoint: **`game-bug-video-retrieval.pptx`**. Má 12 snímok s editovateľným textom, tabuľkami a natívnym grafom. Nejde o obrázky vložené do PowerPointu.

Na opätovné vytvorenie PPTX nainštalujte `python-pptx==1.0.2` do svojho prostredia a spustite:

```bash
python presentation/build_pptx.py
```

Farby, rozmiestnenie a obsah PPTX sú definované v `build_pptx.py`. LaTeX verzia nižšie slúži ako alternatívny export PDF.

Slovenská prezentácia pokrýva motiváciu, výskumné otázky, metódu, výsledky, ohrozenia validity a záver. Rozšírený experiment obsahuje 42 asociácií, 41 rôznych videí a 37 hlásení z 13 repozitárov. Metriky vychádzajú z dokončených behov v `data/experiments/expanded-truncate/` a `expanded-chunks/`.

```bash
cd presentation
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

Výsledný súbor je `presentation/build/main.pdf`. Tabuľku kategórií obsahuje `categories.tex`. Kategórie sú opisné a neboli nezávisle ľudsky overené.

## Vizuálny štýl

Vlastný šablónový súbor `theme.tex`: formát 16:9, svetlé pozadie, grafitový text, tyrkysové zvýraznenia a číslovanie snímok. Obsah a výsledky zostávajú v `main.tex`; kategórie v `categories.tex`.

Farby sa upravujú pomocou `\definecolor` v `theme.tex`. Príkazy `\stat`, `\takeaway` a `\resultbar` zabezpečujú jednotný vzhľad čísel, záverov a percentuálnych grafov. Grafy používajú spoločnú škálu 0–100 %. Šablóna využíva Beamer a TikZ z existujúcej inštalácie TeXu.
