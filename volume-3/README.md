# StarQuant Research Notes — Volume 3 (v0.1.0)

星辰研究所 / Lacrimosa Jin · 2026-12-31 · ORCID https://orcid.org/0009-0004-8247-1072

Independent research notes and reproducible synthetic counterexamples. 未经同行评审，不构成投资建议；不公开实盘策略、个股、账户、私有数据或交易代码。全部数字来自明确的合成模型或数学推导，不代表市场表现。

1. [Stability is a property of the estimand / 稳定区间与估计目标](01-stability-estimand.md)
2. [Incremental information versus out-of-sample accuracy / 新增信息与预测精度](02-incremental-information.md)
3. [Window expiry and rank changes / 窗口移出与排名](03-window-expiry-rank.md)
4. [Three gates and executable evidence / 三项验收与成交证据](04-research-gates.md)

## Reproduce (offline)
Python 3.10+ with NumPy and SciPy; verified with the versions in `requirements.txt` and `examples/result.json`. The full simulation uses only synthetic data; 64 stability summary rows and four forecast summary rows. Five built-in self-tests plus deterministic analytic fixtures. Run from this directory:

```sh
python -B examples/run_experiment.py --test
python -B examples/run_experiment.py --out result_recheck.json
python -B examples/expiry_fixtures.py
```

The full simulation was independently rerun in the same environment with byte-identical output. Floating-point/library versions can change last digits; exact SHA-256 equality is not guaranteed across environments. `SHA256SUMS.txt` covers this snapshot. The original preprints are cited for inspiration; their procedures are not reproduced and their conclusions are not refuted by these examples.

Text and original result summaries: CC BY 4.0; example code: MIT. Cite the author, volume and note title. No third-party material is relicensed.
