# StarQuant Research Notes — Volume 5 (v0.1.0)

**Falsifying Market Anomalies and Executable Excess Returns / 市场异象的证伪与真实可成交性**

星辰研究所 / Lacrimosa Jin · 2027-01-02 · ORCID 0009-0004-8247-1072

本卷记录独立研究中未达到预先设定验收标准的市场异象。包含三篇研究方法笔记、历史模拟的脱敏汇总，以及可离线复现的独立合成反例。**不是同行评审论文、完整历史复现包、投资建议或真实交易收益证明。** 历史结果来自研究团队的回测报告；第三篇数字为数学构造。第一篇没有全量独立复算，第二篇仅独立复算交付的日净值/收益序列及文件摘要，未独立重建底层行情、逐股选池或真实可成交交易。

1. [Event studies and negative results / 事件研究：没有超额的异象](01-event-study-negative-results.md)
2. [Extreme momentum and matched controls / 极端动量、行业筛选与配对对照](02-extreme-momentum-and-controls.md)
3. [Capital occupancy and execution attribution / 资金占用、成交约束与收益归因](03-capital-occupancy.md)

## Evidence grades / 证据等级

- **Reported**: 课题原报告的模拟统计，非独立重跑。
- **Ledger-recomputed**: 从交付的日度账本独立复算统计量，不核准底层行情/撮合。
- **Synthetic**: 由本卷源码构造，已知真值，读者可复现，不代表市场频率或市场收益。

原始市场数据、交易明细、证券代码、账户、生产策略和私有系统均不随本卷发布。历史研究以聚合形式呈现，不提供用于重新执行实盘策略的参数档案。全部结论限定于各自样本与设计，不外推至任意动量、回购、分红或行业策略。

## Reproduce synthetic examples / 复算

Python 3.10+，仅标准库。从本目录执行：

    python -B examples/reproduce.py --test
    python -B examples/reproduce.py --out recheck.json

输出与 examples/result.json 比较。SHA256SUMS.txt 冻结本卷文件（不包括清单自身和新生成的 recheck.json）。

## Citation / 引用

Jin, L. (2027, January 2). *StarQuant Research Notes — Volume 5: Falsifying Market Anomalies and Executable Excess Returns* (v0.1.0) [Independent research notes]. See CITATION.bib. 此卷暂无独立归档 DOI，不得引用前卷 DOI 充当本卷标识。

文字和原创汇总采用 CC BY 4.0；示例程序 MIT。许可不涵盖第三方行情及公告原件。研究分工：星辰研究所（大小姐负责资料与实证初研，白子负责数学复核与公开边界）；AI 辅助研究，由 Lacrimosa Jin 署名。
