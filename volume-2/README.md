# StarQuant Research Notes — Volume 2 (v0.1.0)

星辰研究所 / Lacrimosa Jin · 2026-12-29 · ORCID https://orcid.org/0009-0004-8247-1072

独立研究笔记与教学反例；未经过同行评审。不是投资建议，不含实盘策略、账户、具体证券及第三方原始数据。

- [01 Mechanical overlap is not predictive memory](01-overlap-pseudo-memory.md) — analytic counterexample + new synthetic executable illustration.
- [02 Point-in-time universes and MNAR](02-pit-mnar.md) — original fully synthetic generator, exact fixtures and output JSON.
- [03 Source sensitivity and negative evidence](03-source-sensitivity-negative-results.md) — anonymized historical summary; data and full replay intentionally not provided.

Run with Python 3.10+ (standard library, no network) from this directory:

```sh
python -B examples/overlap_memory.py
python -B examples/experiment.py
python -B examples/exact_fixtures.py
```

All three scripts run offline and assert their own analytic or exact controls. The PIT/MNAR scripts and result JSON matched the original synthetic archive; the overlap script is a new illustration, not a full reimplementation of the internal uncertainty-interval study. `SHA256SUMS.txt` lists the public snapshot files. Cite volume and individual note title. Previous volume: https://doi.org/10.5281/zenodo.25680196 .

Text and original result summaries: CC BY 4.0; example code: MIT. See license files. No external papers, private records or vendor data are relicensed.
