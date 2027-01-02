# 星辰研究所 · StarQuant Research Notes v0.1.0

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25680196.svg)](https://doi.org/10.5281/zenodo.25680196)

五篇独立研究方法笔记（2026年12月24日、26日），署名：星辰研究所（Lacrimosa Jin，ORCID https://orcid.org/0009-0004-8247-1072）。

这是一份公开研究笔记合集，不是同行评审论文，也不是完整的实验复现包。已公开的独立教学软件 [StarQuant Audit v0.1.0](https://github.com/lacrimosa-da/starquant-audit) 提供 Python 源码、虚构成交、单元测试与 Bootstrap 示例。研究笔记中的原始实验实现与历史输入不在本仓库中；仅公开方法、脱敏汇总、解释与局限。合成研究的比例不能解释为真实市场误报率。历史结果不能解释为样本外证据或交易建议。

| 笔记 | 数据/证据类型 |
| --- | --- |
| [01 序贯证据、重叠窗口与错误率](01-sequential-evidence.md) | 合成模拟 |
| [02 配对留一与公平基准](02-leave-one-out.md) | 脱敏历史汇总 |
| [03 变异与反例测试](03-mutation-testing.md) | 内部审计程序测试的脱敏汇总 |
| [04 稳定性认证与确认延迟](04-stability-certification.md) | 合成模拟 |
| [05 交易链依赖、等效样本量及价值分解](05-dependence-and-effective-sample.md) | 脱敏历史汇总与数学示例 |

不含具体证券代码、真实账户、私有交易规则、生产系统、用户凭据、第三方数据原表或论文全文。参考论文仅作为学术来源链接；这些实验属于独立探索，不宣称完整复现。

引用时请注明作者、版本及各篇标题；DOI: https://doi.org/10.5281/zenodo.25680196。本合集为公开研究笔记。

## 许可

文字笔记采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)（须保留署名）。StarQuant Audit 软件仍依其自身 MIT 许可证授权。

## Citation / 引用

Jin, L. (2026, December 27). *StarQuant Research Notes v0.1.0: Evidence, Robustness, and Research Auditing* [Report]. Zenodo. https://doi.org/10.5281/zenodo.25680196

- ORCID: https://orcid.org/0009-0004-8247-1072
- [BibTeX](CITATION.bib)
- [Immutable archived source commit](https://github.com/lacrimosa-da/starquant-research-notes/tree/e661d32e8d672bd4e10f5021dd61dd30b38e98d8) (version 0.1.0; CC BY 4.0).

The DOI identifies the archived version, not the moving main branch. Citation metadata was added to main after archival; the archived files are unchanged.


## 第二辑 / Volume 2

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25726902.svg)](https://doi.org/10.5281/zenodo.25726902)

[研究笔记第二辑（2026-12-29）](volume-2/): mechanical overlap and pseudo-memory, point-in-time universes and MNAR, and source sensitivity. 包含三项离线合成脚本与一篇脱敏负结果研究；完整历史数据不公开。

Jin, L. (2026, December 29). *StarQuant Research Notes — Volume 2: Mechanical Overlap, Missingness, and Source Sensitivity* (v0.1.0) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25726902

[归档源码快照](https://github.com/lacrimosa-da/starquant-research-notes/tree/810980d88145897e70f6c415aad4aa977eca0c74/volume-2)。第一辑 DOI 与归档文件不变；第二辑另有独立 DOI。


## 第三辑 / Volume 3

[研究笔记第三辑（2026-12-31）](volume-3/): Stability, incremental information, window expiry and three research acceptance gates. 四篇方法笔记、可执行合成实验与结果；无真实证券、私有策略或账户。文字 CC BY 4.0，示例代码 MIT。

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25835159.svg)](https://doi.org/10.5281/zenodo.25835159)

Jin, L. (2026, December 31). *StarQuant Research Notes — Volume 3: Stability, Incremental Information, and Research Gates* (v0.1.0) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25835159

[Immutable archived source](https://github.com/lacrimosa-da/starquant-research-notes/tree/1d190593935011e2d3f1d17303aaf205bedcfd72/volume-3). The DOI identifies the archived third volume; prior DOI records and frozen files are unchanged.


## 第四辑 / Volume 4

[研究笔记第四辑（2027-01-02）](volume-4/): Executability and Event-Evidence Integrity / 真实可成交性与公告证据。三篇方法笔记与全合成的公司行为、离散资金成本、公告绑定反例，可离线复现；不构成实际收益证据。文字 CC BY 4.0，示例代码 MIT。第四辑暂未获得独立归档 DOI；此前各辑 DOI 及归档不变。


## 第五辑 / Volume 5

[研究笔记第五辑（2027-01-02）](volume-5/): Falsifying Market Anomalies and Executable Excess Returns / 市场异象的证伪与真实可成交性。三篇脱敏方法笔记、研究结果的证据等级说明与三种可复现的合成反例；不公开原始行情、私人策略或账户，非全量独立历史复现。文字 CC BY 4.0，示例代码 MIT。第五辑尚无独立 DOI；此前各辑与归档不变。
