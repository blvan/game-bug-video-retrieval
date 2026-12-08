# Expanded evaluation

Frozen results used by the article and presentation: 42 issue/video associations, 41 distinct recordings, 37 issues and 13 repositories.

- `expanded/pairs.csv`: public issue/video references and video hashes; category assignments have not been independently human-verified.
- `expanded/scope_review.json`: inclusion/exclusion audit for the additional review queue, preserving human decisions separately from the source-context audit.
- `expanded/truncate/` and `expanded/chunks/`: aggregate metrics, per-query metrics and complete rankings. The baseline uses truncated text; chunking is an exploratory follow-up.
- `expanded/length-sensitivity/`: reranking after removing NetHack issue 1747 and its recording. Both the query set and video pool change.

One reviewer accepted 47 of 52 inspected pairs. Four demonstrations of expected/fixed behavior or proposed features were excluded after checking source context; one recording was unavailable. Five uncertain decisions remain outside the experiment. Shared recordings and related issues limit independence. These are exploratory results, not estimates of performance across all open-source games.

Downloaded videos, model weights, caches, raw API responses and working review spreadsheets remain local under `data/` and are excluded from Git. Public video links may become unavailable. Source-code licensing does not establish redistribution rights for recordings.
