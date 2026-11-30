# CP 参数化：五种实现与 δ 语义

本文件说明本仓五个 CP 可执行各自用什么参数化、`central ± delta` 的算术发生在哪一层、
δ 参数怎么命名、以及审查一套 CP 实现所需的最小判据。

零检验与分辨能力的结果见 `docs/ai/design/cp_null_test.md`；cp_uni 的设计推导见 `docs/ai/design/cp_uni.md`。

出货的 CP 入口只有 `RCModel_cpuni` 与 `RCModel_cpdelta`。`cp`、`cpcor`、`cpextend` 三个是 opt-in legacy：源码在 `main/legacy/`，默认不编，`-DLEGACY_CP=ON` 才出现在构建里。保留它们是为了给 δ 等价判据留一个活体对照实现。

## 1. 五种实现的分工

| 可执行 | Λ̄b 侧参数化 | ±δ 的算术在哪 | 承载 δ 的东西 |
|---|---|---|---|
| `RCModel_cp` | 独立的一套绝对耦合 | 无（两侧各自拟合） | bk 列表的绝对耦合 |
| `RCModel_cpcor` | `central ± delta` | **组件层**：`RooFormulaVar("@0 + @1")` | bk 列表里已算好的 `cen ∓ δ` 公式对象 |
| `RCModel_cpextend` | `central ± delta` | **振幅层**：DELTA 分支写进暂存列表再重展开顶点 | bk 列表里的裸 δ |
| `RCModel_cpuni` | `U_r × (Lb 耦合)` | 振幅层 CPUNI 分支 | 占位列表，U 存在槽 10/11 |
| `RCModel_cpdelta` | `central ± delta` | **振幅层**：取耦合值时 `GetValue` 加 `sign · δ` | 没有 bk 列表；δ 是同名派生的独立参数 |

`cpcor`、`cpextend`、`cpdelta` 共享 `Execution_cpcor::execute`。机制由 `RooDalitzAmplitude`
的 `CpMechanism` 枚举（`Independent` / `Extend` / `Uni` / `Delta`）选择，`cp` 与 `cpcor`
都落在 `Independent`——它们对振幅层的区别只在 bk 列表里放的是绝对量还是公式对象。

「CP 是否启用」不是机制开关，而是数据能力：输入带 `Lb_ID` 才启用，方向由
`Smear::Flavor` 表达，设备内核按编译期 FLAVOR 读 `parameter_data` 或 `bk_parameter_data`。

bk 构件（`create_lambda_component_bk`、`create_Tccs_component_bk`）按 δ 词汇把耦合初值建在 0，
因为 δ = 0 才是 δ 实现的无 CP 起点。`RCModel_cp` 借同一批构件装**绝对**耦合，所以它在
`main/legacy/RCModel_cp.cpp` 里自己把 `N<id>_bk_p1p1_re` 置为 1.0（锚点 `N1535` 随后被单独置 25）。
把这段赋值当成冗余清理掉，`cp` 的 Λ̄b 弱顶点就会从 0 起跑。

前四种的共同前提是 $\mathcal H_\lambda = \overline{\mathcal H}_{-\lambda}$：只让两侧偏移一个小量。
`cp_uni` 的机制细节见 `docs/ai/design/cp_uni.md`。

## 2. δ 必须注入到单个耦合上：顶点是乘积

Pc 的弱顶点是一个和式，但**总振幅是弱顶点与强顶点的乘积**：

```
弱顶点 (Lb → Pc K):  1 + Bp · c3           ← Bp 只乘其中一个分波，另一项是固定的 1
强顶点 (Pc → J/ψ p): Σ_i L_i · c_i
总振幅 ∝ (1 + Bp · c3) × (Σ_i L_i · c_i)
```

因此 `Bp` 与 `L_i` 上的偏移**必须逐个注入、再让乘积重新展开**。预先算出一个
"Λ̄b 耦合值"塞进列表是错的：振幅会把它再当一次 δ 使用。

实测反例：这样写在 δ = 0 时得到 Λb 侧 = `cen + (cen − 0)` = 2·cen、Λ̄b 侧 = `cen − (cen − 0)` = 0，
即 Λb 侧翻倍、Λ̄b 侧归零，而拟合仍会收敛、仍会出数。

注入位置有两种，数学上相同：

- **暂存列表法（`cpextend`）**：`m_zombie_Pc` 与 `m_zombie_Tccs` 把 `cen ∓ δ` 写进裸
  `RooRealVar` 槽位，再调 `PartWaveCoffZ` / `PartWaveCoffX` 重新展开顶点。同一段循环跑两遍，
  一遍填 `cen − δ` 写 Λ̄b 缓冲，一遍填 `cen + δ` 写 Λb 缓冲。
- **读取时注入法（`cpdelta`）**：`GetValue(resonance, index)` 在取出槽值之后，按符号变量
  `m_cp_sign`（Λb 侧 +1、Λ̄b 侧 −1、不注入 0）加上对应的 δ。两侧共用同一套列表，
  填充函数被调用两次，第二次只把符号翻成 −1。没有暂存列表，也没有 bk 列表。

两种方法都必须在**单个耦合**上生效；区别只在算术发生的时刻，以及一处代码里是否需要
第二套列表。

## 3. bk 列表的槽位契约（`cp` / `cpcor` / `cpextend`）

Pc 与 PcScat 的 bk 列表都是 17 槽。`DELTA` 分支按槽位取数，布局因此是硬契约：

| 槽位 | 内容（Pc） | 内容（PcScat） |
|---|---|---|
| 0–1 | `Bp_re`、`Bp_im` | 同左 |
| 2–7 | `L0_re/im`、`L1_re/im`、`L2_re/im` | 同左 |
| 8–11 | `g1`–`g4`（K 矩阵耦合，共用） | `fscat_C1`–`C4`（共用） |
| 12 | `m0`（`size − 5`） | 常量 |
| 13 | threshold channel（`size − 4`） | 常量 |
| 14 / 15 / 16 | `type` / `spin2` / `parity`（`size − 1`） | 同左 |

在 `cpextend` 下槽 0–7 承载 δ；在 `cp` 与 `cpcor` 下它们承载绝对量。同一个名字
`Pc4312_bk_Bp_re` 因此在两种模式下含义不同，这是最容易读错的一处。

`cpdelta` 没有 bk 列表，本节的槽位契约对它不适用；它自己的契约见 §4。

## 4. `cpdelta` 的 δ 契约

**命名**：δ 名由中心耦合名派生——取槽对象的 `GetName()`，去掉尾部 `_shifted`，在
`_re` / `_im` 之前插入 `_delta`。于是 `N1440_m100_re` → `N1440_m100_delta_re`、
`Pc4457_L0_re` → `Pc4457_L0_delta_re`、`Tccs4200_L3_im` → `Tccs4200_L3_delta_im`。

去 `_shifted` 那一步是必须的：Pc 与 PcScat 的 L 槽本体是 `L × overall` 的
`RooFormulaVar`，δ 挂在读取点，语义是耦合空间（已含 overall）的半差，与 `cpextend` 的
`central − δ` 逐字同义。

**每个共振子带几个 δ**：由槽位前缀决定，与 `cpextend` 的 bk 列表一一对应。

| 家族 | δ 槽位 | 每个共振子 |
|---|---|---|
| N\*（`N<id>_`） | 6 个复 LS 耦合（`p1p1`、`p100`、`m100`、`m1m1`、`p3p1`、`m3m1`）的 re/im | 12 |
| Pc | `Bp` 与 `L0`、`L1`、`L2` 的 re/im | 8 |
| PcScat | 同 Pc（`Bp` 与 `L0`、`L1`、`L2`） | 8 |
| Tccs | `Bp`、`L0`、`L1`、`L2`、`L3` 的 re/im | 10 |

总数是 `12·n_Lz + 8·n_Pc + 10·n_Tccs`，由模型里的共振子数决定，不是常数。

**生命周期**：δ 在振幅对象构造期创建，初值 0、可浮动、默认不设界（`L(-INF, +INF)` 口径，
与 `cpextend` 卡上 δ 行的实际写法一致），并登记进 `m_resParams`，因此会出现在
`getParameters()` 里、会被初始卡读到。构造完自检 δ 数量是否等于上式，不等就抛。

**谁浮动**：

- 弱产生 δ（Lz 全部 LS 耦合、Pc 与 PcScat 的 `Bp`、Tccs 的 `Bp` 与 `L0`–`L2`）：从 0 起自由。
- 强衰变 δ（Pc 与 PcScat 的 `L0`–`L2`、Tccs 的 `L3`）：由可执行文件在读完卡之后置 0 并
  设为常数，任何卡都覆盖不了。
- 标度锚点 `N1535_p1p1`：中心固定为 `re = 1`、`im = 0`（1+0i 基）；它的 δ 沿用锚点约定，
  `re` 放开于 `[-5, 5]`、`im` 钉 0。卡里若把锚点写成别的值，可执行文件直接报错——基不能被卡静默改掉。
- `overall`：两侧共用同一中心值，没有 δ。`Pc*_overall` 与 `PcScat_*_overall` 在 main 里构造期钉在 `(1, 0)`；执行层在读完卡之后只把"卡里仍然钉住"的那些重新握在 `(1, 0)`，而**卡把它放开时尊重卡**——放开 overall 是需要自觉的动作，代价是它乘 `L0`–`L2`、与那些耦合简并。`cpdelta` 与 `cpextend` 在这一点上同口径：实测同一张把 `Pc4457_overall_re` 放开到 1.6、`PcScat_S1_overall_im` 放开到 0.4 的卡，两个入口都给 −2845.8203337。

**卡的两条闸门**：喂一张带 `_bk_` 行的卡给 `cpdelta` 直接报错——`RooArgSet::readFromFile`
会静默跳过模型里没有的名字，一张 CP 卡会被整张丢掉却仍算出一个"成功"的 NLL；卡里出现模型
没有的 `_delta_` 名同样报错。基座卡的输出原样就是 `cpdelta` 的合法输入，不需要任何转换。

**诊断面**：`cpdelta` 只有一套列表，两侧耦合的分解不可用。发布的诊断工具（`dump_couplings`、
`check_ls_helicity`）走静态 `CollectHelicityCouplings`，只报 Lb 侧——它对所有机制都只报这一侧。
成员 `HelicityCouplings(include_bk = true)` 在全仓没有调用者，`cpdelta` 下它拿不到 Λ̄b 侧数据；
要让两侧分解可用，得先把 δ 表接进诊断路径。

## 5. δ 的界与可比的量

δ 的界是**基相关的**。`RCModel_cpdelta` 与它的基座拟合（`RCModel`）把 `N1535_p1p1` 的最低阶分波固定在 1+0i 作为标度与相位参考；legacy 的 `cp`、`cpcor`、`cpextend` 与 `cpuni` 仍是 25+0i，两套基下的耦合量级与 δ 界不能直接比。

1+0i 基下拟合会把若干 N\* 耦合推到 O(10–60)、把 Pc/Tccs 推到 O(100–300) 去凑产额，而锚点自身只钉住一个耦合——读卡与比较时要知道这件事，否则会误以为耦合算错了。
同一物理范围在两种基下的 δ 界可以相差一个锚点比值。

因此：

- **绝对 δ 不可跨基比较**；
- `δ/g`（半差除以中心耦合）只是近似可比，因为弱顶点里有固定的 1 项，耦合本身的尺度不是物理量；
- 真正可比的量在顶点层面，例如 `|A(cen + δ)| / |A(cen − δ)|`，或该共振 A_CP 的输入值。

把 δ 报成"接近 0"而不给界和基，等于没有信息。给 δ 设界之前先看实测值落在哪里：
过窄的界不是约束，是没人声明的先验。

## 6. 审查一套 CP 实现的最小清单

1. **闭合检验**：δ = 0 时必须逐位复现无 CP 的结果（数值级，不是"差不多"）。
   这是唯一能挡住"能收敛但物理错"的检验。
2. **`Δ/σ(Δ)`**：中心值接近 0 而 σ 大，等于没测到。
3. **边界饱和率**：有多少 δ 贴着界。贴界的 δ 是被夹住的，不是测到的。
4. **注入测试**：造一个 δ 已知非零的玩具，看实现能否把它恢复。
5. **矩阵自洽**：需要用到误差时，检查 `hessian · covariance = I`。

其中 1 与 5 本仓已有复算入口，见 `docs/ai/design/cp_null_test.md` §8。
新增一类实现时，除上面五条外还要多两条：新旧两侧的**同 δ 等价**（同一组 δ 值下，
两种实现的 NLL 必须相等，这查的是 δ 有没有被消费两次），以及**强 δ 是否真的被钉住**
（卡里把它写成自由，运行后它仍必须是 0 且为常数）。

同 δ 等价这条不要在单张卡上判：一张卡只能证明一次巧合。做法是把基准卡的自由参数值成批重抽，
同一组数值分别写成两套参数名的卡，逐张对拍；判据用「两入口差 ≤ 实测噪声上限」，而噪声上限
要先用一次标定量出来——把某个弱 δ 单独加倍，看 NLL 位移多大，再与变体里的最大差比。
标定位移若不是噪声上限的几十倍以上，这条测试就没有分辨力，不能用来下结论。

## 7. 运行这些模型时的实现约束

- **Hessian 的读取代价**：`Minuit3Minimizer::GetHessianMatrix` 把
  `MnUserParameterState::Hessian()` 提到循环外，只求一次逆。该函数按值返回并在每次调用时
  重建逆矩阵，留在双重循环内是 `n²` 次求逆；349 个自由参数下表现为长时间空转。
- **run23 输入是 RNTuple**：`myaman/datasets/forfit/run23/` 的两个文件是 `ROOT::RNTuple`，
  而拟合二进制链接 ROOT 6.24，读不了。使用前需转成 TTree 副本（`DTree` / `h1` 两个名字不变）。
- **Snakefile 的 `init_dirs`**：输出必须是目录内的哨兵文件，不能声明 `directory(...)`。
  Snakemake 在运行规则前会删除该规则声明的输出，声明目录等于清空已有结果。
- **味道必须成块**：CP 模式下 `ContiguousSmearRegions` 按 `Lb_ID` 把每个纯区间切成
  Λb 与 Λ̄b 两段，设备内核对每段用编译期固定的缓冲。区间内味道切换多于一次时事例会被
  贴上错的味道标签、静默用错缓冲，因此该函数在切换多于一次时直接抛异常。
