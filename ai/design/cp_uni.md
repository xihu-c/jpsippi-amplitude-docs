# cp_uni：每共振态一个公共复因子的 CP 破坏实现

> 状态：Lz / Pc / Tcc 三条链均已实现并验证。
> 对应可执行文件：`bin/RCModel_cpuni`

## 1. 物理定义

对每个中间共振态 $r$，假定 $\Lambda_b$ 与 $\overline{\Lambda}_b$ 衰变到该态的耦合相差一个**公共复因子**：

$$
\overline{\mathcal H}^{(r)}_{\lambda} \;=\; U_r \,\mathcal H^{(r)}_{\lambda},
\qquad U_r = U^{\text{re}}_r + i\,U^{\text{im}}_r
$$

$U_r$ **因共振态而异**，同一共振态的所有螺旋度振幅共享同一个 $U_r$。

### 为什么"乘整体系数"等于"乘弱顶点的全部 LS 耦合"

一个共振态的振幅因子化为（弱顶点）$\times$（强顶点）：

$$
\mathcal H^{(r)}_\lambda(i,j) = \Big[\sum_{LS}\mathcal G^{LS}_\lambda(i,j)\,B^{(r)}_{LS}\Big]\cdot\kappa(i,j),
\qquad
\kappa \equiv p_f(i)\cdot(-1)^{1-h_\psi(j)}\cdot sc
$$

乘上 $U_r$ 后：

$$
U_r\,\mathcal H_\lambda
= \sum_{LS}\mathcal G^{LS}_\lambda\,\big(U_r B^{(r)}_{LS}\big)\cdot\kappa
$$

因为 $U_r$ 与 $\mathcal G^{LS}_\lambda$、$\kappa$ 都可交换，**乘整体系数严格等价于把该共振态弱顶点的全部 LS 耦合统一乘 $U_r$**，而强顶点、线型、宇称因子、Misha 因子全部不受影响。

这正是 cp_uni 相对于 cp_cor / cp_extend 的意义：后两者让 Lb 与 Lbbar 两侧各自持有独立的耦合参数（bk 侧多出约 180 个实参数），cp_uni 每共振态只需 2 个。

## 2. 与现有两种实现的对比

| | 实现位置 | Lbbar 侧参数 | 参数数量 |
|---|---|---|---|
| **cp_cor** | `RooFormulaVar`（组件层） | `central ± delta` | 每共振态 +12 |
| **cp_extend** | `RooDalitzAmplitude` 硬编码 | 完全独立的一套耦合 | 每共振态 +12 |
| **cp_uni** | `RooDalitzAmplitude` 新分支 | $U_r \times$ (Lb 耦合) | 每共振态 **+2** |

三者都建立在 $\mathcal H_{\lambda} = \overline{\mathcal H}_{-\lambda}$ 这一 CP 对称假定的基础上，只让两侧偏移一个小量。

各实现把 $\delta$ 注入到哪一层、bk 列表的槽位契约、以及审查一套 CP 实现的最小清单，
见 `docs/ai/design/cp_parameterizations.md`。

## 3. 代码结构

### 3.1 参数创建

`include/components/component.h:34` 声明、`src/components/component.cpp:104` 实现：

```cpp
RooArgList *create_uni_factor(TString identifier, bool fix_imaginary = false);
```

返回一个**与共振态列表同构的 17 项列表**，其中只有两个位置有意义：

| 槽 | 内容 | 说明 |
|---|---|---|
| 0–9 | `RooRealConstant::value(0.0)` | 占位。CPUNI 分支不读，`load_list` 的 `dynamic_cast<RooRealVar*>` 也会跳过 |
| **10** | `U<id>_re` | 有意义的自由度，初值 1.0，误差 0.1 |
| **11** | `U<id>_im` | 同上，初值 0.0；`fix_imaginary` 时设为常数 0 |
| 12–16 | `RooRealConstant` | m0 / threshold / type / spin / parity 占位 |

槽 10/11 就是原列表 `scRe/scIm` 的位置，与 Lz 的 `sc` 读取偏移（`size-7` / `size-6`）完全一致。

**为什么保持 17 项**：这样 U 列表可以直接充当 bk 列表。`load_list` 与 `ConfigureChangeTrackers` 都会按普通共振态列表遍历它，参数注册与脏标记全部自动——不需要任何补丁代码。C++ 侧不提供“只存一对 U 的短列表”：那需要同时改两处偏移假设（`end()-3` 与 `size-5/-4`），是 bug 温床。

### 3.2 分派

`src/roofit/RooDalitzAmplitude.cpp:88`：

```cpp
ConfigureCouplings<true>();
if (m_cp_uni) {
    ConfigureCouplingsBk<true, false, true>();   // CPUNI 分支
} else if (m_enable_cp) {
    if (m_extend_cp) { ConfigureCouplingsBk<true, true>(); }
    else             { ConfigureCouplingsBk<true>(); }
}
```

模板签名 `ConfigureCouplingsBk<FORCE_ALL, DELTA = false, CPUNI = false>`（`RooDalitzAmplitude.cpp:1289`）。

**两个默认参数保证既有四条路径的机器码路径不变**：`m_cp_uni` 默认 `false`，`CPUNI` 默认 `false`。

### 3.3 CPUNI 分支（`RooDalitzAmplitude.cpp:1310`）

Lz 段从 **Lb 列表**（`m_resList_Lz`）读取全部耦合与 `sc`，算出 Lb 侧系数后乘 $U_r$ 写入 bk 数组。$U_r$ 从 **bk 列表**（`m_resList_Lz_bk`）的槽 10/11 读取：

```cpp
RooArgList *resonance = static_cast<RooArgList *>(*iter);          // Lb 侧
RooArgList *bk        = static_cast<RooArgList *>(bkList->At(iLz));
const double U_re = GetValue(bk, bk->getSize() - 7);               // 槽 10
const double U_im = GetValue(bk, bk->getSize() - 6);               // 槽 11

coefficient = PartWaveCoff(resonance, S2, lambda_hel2, 2*jpsi_hel) * parity_factor;
coefficient = coefficient * pow(-1, (1 - jpsi_hel));               // Misha
coefficient = coefficient * Complex(GetValue(resonance, size-7),
                                    GetValue(resonance, size-6));   // sc

const double real = U_re*coefficient.real - U_im*coefficient.imag;
const double imag = U_re*coefficient.imag + U_im*coefficient.real;
```

Bk 列表的槽 0–9（占位常量）不参与计算——系数完全来自 Lb 列表。这与 `m_resList_Lz_bk == nullptr` 时走 fallback（直接复用 Lb 系数、$U=1$）在数学上是两回事：后者没有任何 $U$ 自由度。

后半段（`parameters.Lz_*_coupling(iLz,i,j) = ...`）与 `if constexpr (!DELTA)` 分支逐一对应，**spline 参数的写入也照原样保留**（`MODELINDEPENDENT` 线型的共振态必需）。

### 3.4 Pc / Zcs 的 bk 列表来源

`ConfigureCouplingsBk` 的 Pc 与 Zcs 段各有独立的 fallback：

- **Pc**：`m_resList_Pc_bk ? m_resList_Pc_bk : m_resList_Pc`
- **Zcs**：原本没有 fallback，已补（`RooDalitzAmplitude.cpp:1840`）

传 `nullptr` 即自动复用 Lb 列表（$U=1$）。cp_uni 的 Pc 链则传入 cp_uni 组件列表，见 §6.1。

### 3.5 U 参数的注册

**不需要专门代码。** U 与占位项一起构成 17 项列表，作为 bk 列表传进 `RooDalitzAmplitude`，`load_list` 会逐槽遍历：

- 槽 0–9 / 12–16 是 `RooRealConstant`，`dynamic_cast<RooRealVar*>` 返回 `nullptr`，被跳过
- 槽 10/11 是 `RooRealVar`，正常加入 `m_resParams`

同理，`ConfigureChangeTrackers` 遍历 bk 列表时自动把 U 收进 `Lz_Tccs_variables` / `Pc_variables`，`hasChanged()` 因而能正确触发设备端重算。

**不要用独立 TList 维护 U**：独立列表既不进 `m_resParams`、也不进 change tracker，参数在拟合中会表现为零梯度。本设计早期版本正是这么做的，U 全冻结在 1。

### 3.6 执行入口

`main/RCModel_cpuni.cpp` 构造三个列表并交给 `Execution_cpcor::execute`：

| 参数 | 内容 |
|---|---|
| `listL_bk` | 15 个占位列表（`create_uni_factor`，按 `listL` 同序） |
| `listZ_bk` | 6 个 cp_uni 组件（4 个 Pc + 2 个 PcScat），见 §6.1 |
| `listX_bk` | 1 个占位列表（Tcc） |

`uni_list` 参数退化为 **cp_uni 模式标志**（非空即启用 CPUNI 分支）；bk 列表本身按真实内容传入，不再转 `nullptr`。

U 列表的顺序**必须与 `listL` 严格一致**：

```
1440, 1520, 1535, 1650, 1675, 1680, 1700, 1710, 1720, 1875, 1900, 2190, 2300, 2570, NR
```

## 4. 参数与约定

| 项 | 数量 | 说明 |
|---|---|---|
| $U^{\rm re}_r$ | 15 | 初值 1.0，自由（含 1535） |
| $U^{\rm im}_r$ | 15 | 初值 0.0；**$U^{\rm im}_{1535} \equiv 0$ 固定** |
| **自由参数合计** | **29** | |

三条约定：

1. **Misha 因子照常乘**——两侧同一个 $(-1)^{1-h_\psi(j)}$。
2. **`sc` 共享且当前固定为 $(1,0)$**——因此"乘在含 `sc` 的整体系数上"与"乘在裸 LS 耦合上"数值等价；将来若放开 `sc` 为自由参数，$U_r$ 的语义不变。
3. **$U^{\rm im}_{1535} = 0$**——1535 承担相位参考，其相位不能再自由，否则出现整体相位简并。$U^{\rm re}_{1535}$ 仍自由（允许幅度差异）。

## 5. 验证

### 5.1 零假设：$U_r = (1,0)$ 全体

模型退化为 CP 守恒，NLL 必须与非 CP 结果逐位相同：

| exe | NLL |
|---|---|
| `RCModel`（非 CP） | **−3959.2769338** |
| `RCModel_cpuni`（$U_r=(1,0)$） | **−3959.2769338** |
| `RCModel_cp`（bk 独立） | −3220.7868682 |

数据集 `sPlot_sorted.root` 中 `Lb_ID = -5122` 占 **48.96%**（16893 / 34503），即约一半事件真正走了 CPUNI 的 bk 路径。该等式因此同时验证：12 个槽位的索引对齐、`sc` 读取位置、复数乘的符号。

### 5.2 扰动：$U$ 必须响应

把 `U1440_re` / `U1440_im` 写进初值文件（`readFromFile` 会覆盖）：

| 设置 | NLL |
|---|---|
| $U_{1440} = (1, 0)$ | −3959.2769338 |
| $U_{1440} = (2, 0)$ | −4169.6103618 |
| $U_{1440} = (1, 0.5)$ | −3951.5936763 |

幅度与相位都正确进入计算。

### 5.3 Pc 链

Pc 接入后（每个 Pc 一个 `Pc<id>_uni_overall_*`）：

| 设置 | NLL |
|---|---|
| 全部 overall = $(1,0)$ | **−3959.2769338**（与非 CP 逐位相同） |
| $U^{\rm re}_{Pc4457} = 2$ | −4105.8766692 |
| $U^{\rm im}_{Pc4457} = 0.5$ | −3974.2807533 |

零假设仍然精确成立，说明 Pc 侧共享的 `Bp`/`L0-L2` 与独立 overall 的组合正确；幅度与相位扰动均有响应。

### 5.4 回归

| exe | 改动前 | 改动后 |
|---|---|---|
| `RCModel` | −3959.2769338 | −3959.2769338 |
| `RCModel_cp` | −3220.7868682 | −3220.7868682 |

`RCModel_cpcor`（−3264.5433362）、`RCModel_cpextend`（−3751.8039507）改动前未记录基线，改动后正常跑通。

`check_ls_helicity --check` 全通过。

2026-10-26（当前 func，Tcc 与 PcScat 接入后）五条链逐位不变：

| exe | NLL |
|---|---|
| `RCModel` | −3333.8075729 |
| `RCModel_cp` | −2903.6828788 |
| `RCModel_cpcor` | −2958.4827571 |
| `RCModel_cpextend` | −2969.9155051 |
| `RCModel_cpuni` | −3333.8075729（= `RCModel`） |

### 5.5 Tcc 链

| 设置 | NLL |
|---|---|
| $U_{\rm Tcc\_4200} = (1,0)$ | **−3333.8075729**（与 `RCModel` 逐位相同） |
| $U^{\rm re}_{\rm Tcc\_4200} = 2$ | −3332.2899603 |
| $U^{\rm im}_{\rm Tcc\_4200} = 1$ | −3334.7516239 |

### 5.6 PcScat 链

两个非共振散射项与 Pc 共振子同构（`PcScat_S1_uni_overall_*`、`PcScat_S3_uni_overall_*`）：

| 设置 | NLL |
|---|---|
| 全部 overall = $(1,0)$ | −3333.8075729 |
| `PcScat_S1_uni_overall_re = 2` | −3108.9860007 |
| `Pc4457_uni_overall_re = 2` | −3423.2637214 |

§5.5 / §5.6 的基线是 −3333.81 而非 §5.1 的 −3959.28：它们跑在 2026-10-26 的 `new_default_initial.func` 上，其 PcScat 耦合取外部测量值且全部固定。

**一个物理注记**：PcScat 只有一个非零 L 耦合时，`overall` 与它只以乘积进入振幅，二者简并——`overall` 这时不是独立自由度。要让它独立，`L1`/`L2` 必须非零且浮动。

## 6. 扩展到 Pc / Tcc

三条链的物理公式相同——`bk系数 = U_r × Lb系数`——但**可乘的位置不同**，因此实现路径不同。

### 6.1 Pc：复用已有的 overall

`create_Pc_component`（`component.cpp:253-300`）已经为每个 Pc 建了一对 `overall_re/im`，并用 RooFormulaVar 把 `L0-L2` 换成 shifted 值（`component.cpp:284-296`）：

$$
L^{\text{shifted}}_k = L_k \cdot \text{overall}
$$

而 `PartWaveCoffZ`（`RooDalitzAmplitude.cpp:2061-2190`）返回 `Lb_to_PcK × Pc_to_Jpsip`：

- 强顶点段 `Pc_to_Jpsip`（`:2089-2186`）：**全部**读 slot 1-3，**无固定归一化项**
- 弱顶点段 `Lb_to_PcK`（`:2067-2085`）：`L = J-1` 项固定为 1，`L = J+1` 项用 `Bp`

所以强顶点段是 overall 的一个公因子：

$$
\text{decay} = \sum_k G_k\,L_k\cdot\text{overall} = \text{overall}\times\text{decay}_{\text{裸}}
$$

**结论：Pc 不需要 roofit 新分支**。overall 乘在强顶点上，但因强顶点段无固定项，它等价于乘在整个共振子的全部螺旋度耦合上。

实现：组件层新建 `create_Pc_component_cpuni`，**从 Lb 列表里取已经 shifted 的 `L0-L2`**（即已含 `overall_Lb`），再乘自己的 `uni_overall`，放进 bk 列表。于是

$$
\text{bk 系数} = \texttt{uni\_overall}\times(\text{Lb 有效系数}),\qquad U_r \equiv \texttt{uni\_overall}
$$

即 $U_r$ 直接乘在 Λb 有效耦合上，与 Lz 链（`RooDalitzAmplitude.cpp:1351`）和 Tcc 链（`:1880`）的 `U × Λb 系数` 完全是同一条规则。由此 `overall_Lb = 0` 时 Λb 与 b̄ 两侧同时归零——这才符合"$U_r$ 乘在 Λb 振幅上"的定义。

**不能直接复用 `create_Pc_component_bk`**（`component.cpp:702-767`）：它的 `Bp`、`L0-L2` 是独立新建的（`:711-720`），那是 cp_extend 的语义。

#### `Bp` 为什么必须共享——以及放开它意味着什么

`PartWaveCoffZ` 的弱顶点段 `Lb_to_PcK` 是两项之和（`L` 从 `J2-1` 到 `J2+1`，步长 2）：

$$
\text{Lb\_to\_PcK} = c_1 + B_p\,c_3
$$

`c_1`、`c_3` 都是实常数（CG 系数乘 $\sqrt{(L+1)/2}$，`c_3` 在 `Pc_hel2 < 0` 时变号）。
低波项（`L = J2-1`）的耦合固定为 1，只带常数因子；高波项（`L > J2`）乘槽位 0/1 的 `Bp`，
且当 $|B_p|^2 < 10^{-10}$ 时整项被跳过。$c_1 \ne 0$。

这个固定的 1 决定了两件事：

1. **公共因子不能乘在弱顶点上。** 若把 $U$ 乘到 $B_p$ 上，得 $c_1 + U B_p c_3$，
   而 $U(c_1 + B_p c_3) = Uc_1 + UB_pc_3$，两者相差 $(U-1)c_1$——除非 $U = 1$，否则不等。
2. **公共因子可以乘在强顶点上。** `Pc_to_Jpsip` 是对 `L0-L2` 的纯求和、没有固定归一化项，
   所以 `decay = U × decay_裸` 成立。

因此把 $U_r$ 放在 `L0-L2`、`Bp` 两侧共享，是"两侧振幅相差一个公共复因子"的**唯一实现**，
不是额外假设：$A_{bk} = U_r A_{\Lambda_b}$ 成立时，$B_p$ 自然不含独立的 $U_r$。

反过来，给 bk 侧建独立的 `Bp`（`create_Pc_component_bk` 的语义）意味着**弱顶点的两个分波各自带独立的 CP 因子**——
那不再是"每共振态一个公共复因子"，而是放弃 $U_r$。

物理上的分界：单一弱相位 $\varphi_r$ 让弱顶点的两个分波同时乘 $e^{-2i\varphi_r}$，此时 $B_p$ 共享；
只有当两个分波由不同弱相位图主导时，才需要对 $B_p$ 独立。哪一种成立是数据问题，
cp 已经把后者的参数空间建好，两者可直接用似然比比较。

### 6.2 Tcc：roofit 层，bk 列表占位 + 槽 10/11 存 U

`PartWaveCoffX`（`RooDalitzAmplitude.cpp:2193-2310`）分两段：

| 段 | 顶点 | 读取槽位 | 固定归一化项 |
|---|---|---|---|
| `Zcs_to_JpsiK`（`:2203-2253`） | **强** | slot 4 = `L3` | **有**（首项取 1，`:2239`） |
| `Lb_to_Zcsp`（`:2255-2308`） | **弱** | slot 0-3 = `Bp, L0, L1, L2` | **无** |

弱顶点段四个耦合全自由，乘一个 overall 可从求和号外提出，且不影响强顶点（`L3` 在另一段）：

$$
\text{总系数} = \Big(\text{overall}\times\sum_{LS}G\cdot B^{\text{弱}}_{LS}\Big)\times(\text{强顶点})
= \text{overall}\times(\text{总系数})_{\text{裸}}
$$

Tcc 的 bk 系数由 `ConfigureCouplingsBk<..., CPUNI=true>` 的 Zcs 段直接从 Lb 列表算出，再乘一个复因子 $U_r$——与 Lz 链完全同构：

```
bk系数 = PartWaveCoffX(m_resList_Tccs) × U_r
```

实现要点：

1. `create_uni_factor("Tcc_4200")` 返回 17 项占位列表（见 §3.1），作为 `listX_bk` 传入
2. Zcs 段加 `if constexpr (CPUNI)` 分支：从 `m_resList_Tccs`（Lb 列表）算系数，再乘 `U_re`/`U_im`（复数乘）——U 从 **bk 列表**的槽 10/11 读取（`getSize()-7` / `getSize()-6`）
3. 参数注册与脏标记全部自动：bk 列表被 `load_list` 与 `ConfigureChangeTrackers` 按普通共振态列表遍历，槽 10/11 的 `RooRealVar` 会被收进去，槽 0–9 / 12–16 的 `RooRealConstant` 被跳过
4. `RCModel_cpuni.cpp` 建 `listUniTcc`（一个 `create_uni_factor("Tcc_4200")`），作为 `listX_bk` 传入

参数名是 `UTcc_4200_re` / `UTcc_4200_im`。

**为什么在 roofit 层**：改动全部关在 `if constexpr (CPUNI)` 里，只有 cp_uni 执行到，其余模型连编译产物都不变。

#### 备选方案（拟定，未采用）

最初拟定的做法是复用 Tcc 的死槽位：

1. `PartWaveCoffX` 的弱顶点段读 `size-7` / `size-6`（与 Lz 的 `sc` 同偏移）并乘上去。现有模型该槽恒为 (1,0)，数值不变，但必须靠回归确认
2. 新组件共享 Lb 的 slot 0-9（`Bp`、`L0-L3`），slot 10/11 建**独立**的 overall
3. `L3` 必须继续共享，否则退化成 cp_extend

**布局约束**：`create_Tccs_component`（`component.cpp:385-403`）是 17 项，而 `ConfigureCouplings` 用 `resonance_size - 5` / `- 4` 读 m0/width。任何插入新槽位的做法都会让这个偏移错位，所有链的线型都会坏——所以只能用 slot 10/11（`scRe/scIm`，指向全局共享的 sc 单例，初值 (1,0)，而 `PartWaveCoffX` 不读它们）。

**未采用的原因**：它要求修改 `PartWaveCoffX`——该函数被所有模型共走（非 CP、cp、cpcor、cpextend、cp_uni 都经过）。虽然 `sc` 当前恒为 (1,0)，数值应不变，但每次改动都要靠全回归兜底，且给后续维护留了一个易错点。

### 6.3 三条链的实现路径对比

| 链 | 可乘位置 | 实现层 | 状态 |
|---|---|---|---|
| **Lz** | bk 列表槽 10/11 | roofit 新分支 | 已实现 |
| **Pc** | `overall`（已有、per-resonance） | 组件层新组件 | 已实现 |
| **Tcc** | bk 列表槽 10/11 | roofit 新分支 | 已实现 |

三条链现在结构一致：都通过 **bk 列表**提供 U，而且都是 17 项。区别只在“U 乘在哪里”：Lz/Tcc 在 `ConfigureCouplingsBk` 里乘到系数上，Pc 在组件层乘到 shifted 耦合上。

### 6.4 `get_amplitude` 的 bk 列表传递

`get_amplitude`（`execute_cpcor.cpp`）在 cp_uni 下把三个 bk 列表按真实内容传入，不再转 `nullptr`：

```cpp
const bool cp_uni = (uni_list != nullptr);   // 仅作模式标志
// listL_bk / listZ_bk / listX_bk 原样传给构造函数
```

| 链 | 传入的 bk 列表 | 内容 |
|---|---|---|
| Lz | 15 个占位列表 | 槽 10/11 是 U，CPUNI 分支从这里读 |
| Pc | 6 个 cpuni 组件 | 组件的 shifted 耦合就是 bk 系数 |
| Tcc | 1 个占位列表 | 槽 10/11 是 U |

### 6.5 硬性约束

- **不得改动本会话之前已有的 `main/*.cpp`**（`RCModel.cpp`、`RCModel_cp.cpp`、`RCModel_cpcor.cpp`、`RCModel_cpextend.cpp` 等）
- **不得改变现有四个 exe 的数值结果**——每步改动后都要跑 `nll` 回归比对

## 7. 未决

- Pc 不需要额外的相位参考：`uni_overall` 就是该共振子的 $U_r$，它乘在 Λb 有效耦合上；整体相位已由 Lz 链的 $U^{\rm im}_{1535}=0$ 锚定
- `docs/TODO.md` 记录的「CP 耦合膨胀」问题：cp_uni 是否真正缓解，需要实际拟合收敛性来回答
- **$|U_r| = 1$ 的变体未实现**：入选择一弱相位的推导给出 $|U_r| = 1$，当前实现让模自由，超出推导。
  零检验中 21 个分量的模全部与 1 相容（最大偏离 1.99σ），支持把 $|U_r|=1$ 作为主结果、自由模作对照
- **$B_p$ 是否应独立的靶向检验尚未做**：cp_uni 已能为 Pc/PcScat 建独立的 `bk_Bp`
  （`create_Pc_component_cpuni` 新建设为常数、默认取 Lb 侧 $B_p$ 的值，固定或放开由 func 的 `C` 决定）。
  零检验上把两侧 24 个参数全部放开得 `2ΔNLL = 22.28`（`χ²₂₄ = 24 ± 6.93`），未发现问题；
  但这些分量沿 $B_p$ 方向近乎平坦，尚无排除力。只放开 `bk_Bp`、固定 Lb 侧（Δp = 12）是下一步。
  数据见 `docs/ai/design/cp_null_test.md` 5.1
