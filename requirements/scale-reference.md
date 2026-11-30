# 标度与相位参考：N1535_p1p1 固定在 1+0i

> 状态：生效中。实现分散在三处，本文是它们共同的依据。

## R1 约定

`N1535_p1p1` 的中心值固定为 `re = 1`、`im = 0`，且设为常数、不参与拟合。
它是模型的标度与相位参考：其余所有复耦合的值都是相对它读出的。

## R2 作用域

| 入口 | 锚点基 |
|---|---|
| `RCModel`（基座拟合） | 1+0i |
| `RCModel_cpdelta` | 1+0i |
| legacy：`RCModel_cp`、`RCModel_cpcor`、`RCModel_cpextend`、`RCModel_cpuni` | 25+0i |

两套基下的耦合量级与 δ 界不可直接比较。
