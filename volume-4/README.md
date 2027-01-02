# StarQuant Research Notes — Volume 4 (v0.1.0)

**Executability and Event-Evidence Integrity / 真实可成交性与公告证据**

星辰研究所 / Lacrimosa Jin · 2027-01-02 · ORCID https://orcid.org/0009-0004-8247-1072

独立研究方法笔记与可复现合成反例。未经同行评审，不构成投资建议。全部数值均为合成模型或数学推导，不含证券实际行情、私人交易规则、账户数据、真实公告原件、内部软件或实际收益。研究重点是**评价的有效性**，而不是寻找收益率最高的策略。

1. [Corporate actions, prices and conservation / 公司行为：价格与份额现金守恒](01-corporate-action-conservation.md)
2. [Discrete capital, transaction costs and fair benchmarks / 离散资金、交易摩擦与公平基准](02-capital-and-costs.md)
3. [Authentic bytes are not authentic events / 公告证据字段绑定与前瞻纪律](03-event-evidence-binding.md)

## Reproduce (offline)

Python 3.10+; standard library only. From this directory:

```sh
python -B examples/run_experiment.py --test
python -B examples/run_experiment.py --out result_recheck.json
```

The script contains 11 unit tests, 4 corporate-action accounting scenarios, 6 capital/cost scenarios and 18 event-evidence fixtures (2 PASS, 7 BLOCKED, 9 UNKNOWN). The event fixtures are intentionally designed boundary examples, not statistically representative cases. PASS means consistency with a trusted synthetic reference under the toy contract, not market validity, legal compliance, security certification, or permission to execute a trade.

Compare `result_recheck.json` with [examples/result.json](examples/result.json); the numerical calculations use exact rational or decimal arithmetic. An independent invocation in a clean directory is useful for detecting reproducibility problems, but two executions of one implementation cannot establish independent correctness. See [SHA256SUMS.txt](SHA256SUMS.txt) for the frozen snapshot (the manifest excludes itself). The generated recheck file is not part of that snapshot.

## Citation / 引用

Jin, L. (2027, January 2). *StarQuant Research Notes — Volume 4: Executability and Event-Evidence Integrity* (v0.1.0) [Independent research notes]. See [CITATION.bib](CITATION.bib). This volume has not yet received a version-specific archival DOI. Do not cite the DOI of an earlier volume as the identifier of this volume.

Research notes and original synthetic result summaries: CC BY 4.0. Example code: MIT. See [LICENSE.md](LICENSE.md) and [LICENSE-CODE.txt](LICENSE-CODE.txt).
