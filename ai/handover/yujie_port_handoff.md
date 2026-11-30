# yujie 的 CP 实现移植：交接

这份文件是给接手这次移植的会话读的。先读完它，再动代码。

## 目标

把 yujie 的 CP 实现移植进本仓，作为新的 GetValue 入口：无 `RooFormulaVar` 包装、无 zombie
列表，δ 参数用 `_delta` 后缀命名。

## 参考实现

用云端干净版，不要用 `/disk402/lhcb/yujie/` 下那份施工中的：

```text
/disk402/lhcb/huxf/Lb2JpsiPPi-pc/ignored/yujie-gpt
```

它是唯一一次提交的完整快照（`50e75d4 Implement the J/psi p pi amplitude analysis and joint CP
fit`），没有未完成的改动。入口在 `src/roofit/RooDalitzAmplitude.cpp` 的
`ConfigureCPParameters()` 与 `GetValue()`，映射表是成员 `m_cp_deltas`。

他的 δ 用 `RooRealVar(<central>_delta, "CP half-difference", 0., -5., 5.)` 创建：初值 0、
界 ±5。他那边 `overall` 出现 0 次——但**本仓的新实现要保留 Pc 的 `overall`**，不要跟着删：
它携带一个共振子的强度与相位，是个有用的旋钮，删了可惜。默认由第一张卡钉在恒等 (1,0)；
要放开它的人得自己知道代价——当 `L0..L2` 全浮动时，`overall` 与它们只以乘积进入振幅，
二者简并。

## 先读这三份文档，规则都在里面

| 文档 | 读什么 |
|---|---|
| `docs/ai/design/cp_parameterizations.md` | 四种参数化、槽位契约、审查清单 |
| `docs/tools/func_tools.md` | 「Fixed-vs-floating rules for an initial card」与「What the CP executable decides by itself」|
| `docs/tools/fit_strategy.md` | 随机起点扫描、EDM 判据、调试用小批量输入 |

## 已定规则，不要重开

**δ 只在振幅层算。** `RooDalitzAmplitude` 读耦合时加 `±δ`。不许把 `cen − δ` 预先写进耦合
列表：δ 会被消费两次，实测 Λb 侧翻倍、Λ̄b 侧归零。

**槽位契约两边不同，禁止按名字映射。** 本仓 Tccs 的弱顶点是槽 0–7（`Bp`,`L0..L2`）、强顶点
是槽 8–9（`L3`）；yujie 的弱顶点是 4 个 `B*`、强顶点是 `L0`。同名不同义，按名字搬会加错顶点。

**强衰变 δ 恒为 0，弱产生 δ 初值 0 且自由。** 这条已由可执行文件强制，写在
`src/execute/execute_cpcor.cpp` 读完初始 func 之后、`if constexpr (CPEXTEND)` 分支里，任何卡
都覆盖不了。弱 δ 的初值 0 由组件构造器给出。

**保留 Pc 的 `overall`，中心钉 1+0i、δ 钉 0+0i。** 新入口不删它，也不把它写成公式常量。
它携带一个共振子的强度与相位，是个有用的旋钮。

`cpextend` 的 delta 形态里没有 `overall` 的 δ——两侧共用同一个中心 overall，所以「δ = 0」
是构造上成立的，不需要额外参数。`cpcor` 那套（`RooFormulaVar`）里另有一对自由的
`Pc<id>_bk_overall`，按本规格应当钉成 1+0i；`cpcor` 即将不再维护，不要为它改代码。

想放开 `overall` 时注意它与 `L0..L2` 的简并——两者只以乘积进入振幅。yujie 那边没有
`overall`，这一点**不要**跟着他。

**强衰变耦合不等于不可调。** Pc 的 `L0..L2` 是强衰变耦合，中心值在基座与 CP 拟合里都参与拟
合，只有它的 δ 固定为 0（两种味共用一个强顶点）。这与 Pc 线型（`m0`/`g`/`rg`、PcScat 的
`fscat`，外部输入、固定）是两回事。Tccs 的 `L3` 同理：中心自由，δ 归零。

**基座输出直接就是 CP 输入。** 不需要转换步骤，也不需要任何 `_bk_` 行。实测把基座卡原样喂给
`RCModel_cpextend`，起点 NLL 与基座的相对差是 2.4e-9。卡里写 `_bk_` 行只为一件事：把某条弱
δ 钉在非 0 的值上。

**判据。** 收敛要求 `status = 0` 且 `Edm ≤ 0.03`，不以 NLL 唯一起判。`2ΔNLL` 不能拿 χ² 当
参照：本模型的零点分布实测约为 χ² 的 0.43 倍，必须跑同配置玩具。

## 现状与对照数字

最近一条跑次链在 run3 数据上（`datasets/forfit/run3/`，77097 数据 + 266534 MC）：

| 跑次 | 配置 | NLL | 状态 |
|---|---|---|---|
| A6 | 基座，Pc 线型全固定 | −26373.00471406 | 0 |
| B10 | CP，基座卡原样输入 | −26451.49207739 | 0 |

B10 的 δ 自由 157，`2ΔNLL = 157.0`。逐共振 fit fraction：Pc4312 2.85、Pc4440 0.46、Pc4457
0.92、Pc4500 1.94，Tccs4200 2.96。

完整链条、卡、日志、图与 CP 不对称表在 `Fit_Jpsippi/backup_20261126_run3_chain/`，目录里的
`README.txt` 有全部数字。

一个已经量到的教训：单条耦合值不可信。同数据换起点，318 个参数里有 168 个差超过 1%，而
fit fraction 差不到 0.1 个百分点——存在扁平方向，可报的物理量是 fit fraction。

## 环境与避让

另建 build 目录（如 `build_yujie`），不碰 `build/`、不碰 `/tmp/run23_ttree/*.root`、不覆盖任何
`run23_B*` 或 `run3_B*` 产物。

本目录另有活跃会话在跑 yujie 的代码（`build_jpsippi_cp/bin/RCModel_CP`），开工前确认它是否
已交回，不要动它的文件。

每完成一小步就 `git commit`，不要 push。调试一律用 `datasets/forfit/sPlot_lowstat.root` 与
`mcsw_lowstat.root`，只验证机制、不读物理结论。

## 第一步交付

1. 按上面约束建 build 目录并编译通过；
2. 写出新入口的命名映射表（本仓 10 槽 → 238 个 δ，`_delta` 后缀），验证名字集合与现有 238
   个 `_bk_` 参数一一对应；
3. 再动 `GetValue` 的读取逻辑。
