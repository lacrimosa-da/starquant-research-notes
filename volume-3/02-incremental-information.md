# 增量信息与预测准确度分离
3,000条独立合成AR路径，AR系数0.65，80点训练、240点测试；基准为截距和一阶滞后的OLS。固定候选特征、无寻优，独立候选强度0.12；扩展模型分别加入21个纯噪声特征（含被测试的那个候选）、完全复制已有滞后、1真+20噪、仅1真特征。预测路径独立，四种条件配对共用随机驱动。候选在训练集对基准残差化，测试期计算与基准预测误差的平均乘积；每30条独立路径作一组，100组近似t检验。非原论文的Stein校正检验；组内独立路径是这里的特殊合成设计，不能直接移植到相关市场股票。

| 情形 | 基准MSE | 扩展MSE | 相对变化 | 增量残差分数95%区间 | 100组拒绝率 |
|---|---:|---:|---:|---:|---:|
| 纯噪声 | 1.031871 | 1.419217 | +37.5382% | [-0.000623,0.004579] | 5% |
| 完全复制旧滞后 | 1.031871 | 1.031871 | 0% | 0（不可独立识别） | 不适用 |
| 1个真信号+20噪声 | 1.047247 | 1.419395 | +35.5358% | [0.123188,0.128474] | 100% |
| 只保留真信号 | 1.047247 | 1.044979 | -0.2165% | [0.123188,0.128474] | 100% |

最后两组是相同真特征和标签，残差分数自然相同；100组拒绝率不代表实盘胜率。干净信号存在与多变量预测净误差、真实交易净收益是不同问题。建议研究验收分为：新增信息是否存在、干净模型是否改善样本外预测、成本与实际执行后是否增益。仅第一关通过不得晋升。


## 资料与边界
Hasan Fallahgoul (2026), *Testing High-Dimensional Forecasts against Autoregressive Benchmarks*, arXiv:2612.38230, https://arxiv.org/abs/2612.38230 . This is an independent synthetic example, not the paper's corrected forecast-encompassing test. The residual-score confidence interval measures a moment, not conditional mutual information. Statistical association does not establish causal identification. Code `examples/run_experiment.py`, output `examples/result.json`.
