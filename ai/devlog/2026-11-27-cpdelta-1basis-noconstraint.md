# 2026-11-27 · cpdelta 改 1+0i 基 + 约束文件口径纠正
> 六段，一段一作者：§1 讨论（主 agent）· §2 批次任务与设计（主 agent）· §3 设计评审（评审子代理）· §4 用户批准（主 agent）· §5 实施记录（实施者：主 agent ∥ coder）· §6 验证与收口（父代理）。
> 每段只有一个作者：作者的段可 `append` 加内容、可就地改（`edit`）；非作者一概拒。
> 编制：主 agent · 2026-11-27 · 来源 = 用户 2026-11-27 10:35 两条：①「constrain 文件应该用 err/default_nocontrain.json」（经核对为 `Fit_Jpsippi/err/default_noconstraints.json`，链条日志 `0 constraints added.`）；②「不要 25 基了，直接 1 基吧」。
> 台账 = #3（cp_parameterizations · 归批）。前情 = 无（独立批）。
## §1 讨论（主 agent）
**状态行**：已收口 2026-11-27
- **自动推进**：未授权 · 本批尚无批级授权
批起 sha = 090c88de236ea579dd23044e56928370eda56a12
<§1 模板占位：本批条目 / 关键判据 / 授权口径>

- **用户 2026-11-27 10:35 纠正约束文件口径**：原话「我发现你执行时有点不对！constrain 文件应该用 err/default_nocontrain.json」。核对结果：正解是 `Fit_Jpsippi/err/default_noconstraints.json`（内容 `{}`），链条自己的日志写着 `Reading constraint : err/default_noconstraints.json` / `0 constraints added.`。我此前一路用 `configs/default_constraints.json`，其中 `N1710_m0`、`N1710_width` 两条**真挂在本模型上**。
- **代价**：低统计闭合从 −2854.0274297 变到 **−2857.7088020**，差 **3.681373**。这个 3.68 正是先前一直没解释的「我的 nll 读数比链条日志差 3.68」，当时误归因于改名（并顺手把约束键 `Lz`→`N` 改名，等于把错误配置的行为恢复回来）。两批已收口的数与 B10 的比较因此都建立在错误口径上。
- **用户 2026-11-27 10:35 同时改口**：原话「不要 25 基了，直接 1 基吧」。锚点从 25+0i 改回 1+0i，锚点 δ 界回到 `[-5, 5]`，闸门改期待 1.0。
- 已掐掉按正确口径起跑的 25 基全量拟合（pid 3861249），改跑 1 基。

- **1 基全量实测（0 约束口径）**：status 0 / Edm 0.001593 / **−52886.2187023** / 441 s / 自由 δ 157；终值卡 `nll` 复现 −52886.2186342（差 6.8e-5）。低统计闭合 −2857.7088020，`RCModel` 与 `cpdelta` 逐位相同。25 基卡喂 `cpdelta` 被拒（exit 134，报出锚点 25.000000）。
- **与 B10 的比较**：B10 = −52902.984155（0 约束、25 基、cpextend），本次 1 基 cpdelta 差 **16.77**（更差）。归属未定：可能是基，也可能是优化路径/局部极小。要领属需一次 25 基全量作对照，而这与「不要 25 基了」相左，等用户发话。
- **锚点 δ 饱和**：`N1535_p1p1_delta_re = 4.9327`，界 `[-5, 5]`，用到 98.7%——界是活的。25 基同一个量是 2.24（界 ±15，15%）。±5 是我在切 1 基时按「1 基下耦合 O(1)」推的，实测不成立：该基下 N\* 耦合 O(10–60)、δ 到 O(9)。是否放宽到 ±15 待用户裁定。

- **用户 2026-11-27 12:05 指正链条顺序**：原话「你用1基先拟合Jpsippi，再用Jpsippi结果拟合cpdelta」。据此，我先前那次 1 基全量（−52886.2187023）**作废**——它的起点是 25 基的 A6 卡改名成锚点 1，属于错基起点，不是 1 基的结果。`main/RCModel.cpp` 的锚点随之由 25 改为 1.0，让基座拟合也跑在 1+0i 基上。
- **权威链条已存在**：`Fit_Jpsippi/backup_20261127_chain_E1/`。基座 `--seed 3461` + `--randomLs --randomPc --randomZcs --largeRandom`，输出 `func/run3_S3461.func`（318 行，锚点 1，零 δ），NLL −26371.74479414（−ln L，status 0，457 s）。CP 用该卡原样作输入，输出 `func/run3_E1.func`（556 行，238 δ / 157 自由），打印 NLL −52896.8615401（−ln L −26448.43077005，328 s，0 约束）。
- **锚点 δ 的饱和问题因此消失**：`run3_E1.func` 里 `N1535_p1p1_delta_re = 0.17625`，界 ±5 远未触及。先前 4.9327 那种 98.7% 的读数是错基起点造成的假象，±5 的界不需要放宽。
- 与 B10（−52902.984155，0 约束、25 基、cpextend）相比，1 基链条的 −52896.8615401 差 6.12（打印口径）。两者用了不同的基座拟合（B10 起自 A6，本次起自 seed 3461 的随机起手），所以这 6.12 不宜直接读成「机制差异」。

## §2 批次任务与设计（主 agent）
**状态行**：设计完成

<§2 模板占位：目的与代价链（解决谁的什么问题 / 不做会怎样 / 为什么不选更便宜的做法）>

<§2 模板占位：本批条目（覆盖） / 设计档落点 / 机制设计 / 受影响文件与测试覆盖 / 验收对照 / 关键决策 / 上抛项>

<§2 模板占位：机读清单 = 标题行「**受影响文件（机读清单）**」+ 围栏内两列表（表头 | 档 | 分拆方案 |、分隔行 |---|---|、一行一档，只列代码档（源 ∥ 单测））；示例行 = | thincoder-core/agent-tools/batch-tier-gate.mjs | — |>

<§2 模板占位：第二列两件事——越设计时线的档写处置（分拆方案，或写明不拆的理由）；越过收口线的档写正向形方案（点名带目录段的档 + 本批落步 `实施轮` ∥ `§5`）；两条线都不越写 —。>

**任务**：两件。① 约束文件口径改成 `Fit_Jpsippi/err/default_noconstraints.json`（0 条约束），这一项只改调用方式、不改代码——但它是**度量口径**的纠正，先前所有拟合读数都要按它复测。② 标度锚点从 25+0i 改回 1+0i（用户 2026-11-27 裁定），随之锚点 δ 界回到 `[-5, 5]`、读卡闸门期待 1.0。

**设计**

① **约束文件**：不写进代码、不设默认值。拟合命令显式给 `-c Fit_Jpsippi/err/default_noconstraints.json`；该文件内容为 `{}`，日志会打印 `0 constraints added.`，这是可核对的指纹。理由：约束文件是运行期输入，链条与历史 A6/B10 都用这份，混用会让数字不可比——本次的 3.681373 就是这么来的。

② **锚点**：`main/RCModel_cpdelta.cpp` 的 `N1535_p1p1_re` = 1.0、`im` = 0，两者设常数；`execute_cpcor.cpp` 的锚点 δ 界 `[-5, 5]`、虚部钉 0；读卡后核对锚点，不是 (1,0) 一律拒绝。

**验收判据**

1. `RCModel` 与 `RCModel_cpdelta` 读同一张 1 基基座卡（δ 全 0）给出**逐位相同**的低统计读数。✅ −2857.7088020（两者）
2. 日志必须打印 `0 constraints added.`。待全量拟合核对
3. 喂 25 基卡给 `cpdelta` → 非零退出并报出卡里的实际锚点值。待验
4. 1 基全量拟合：status = 0、Edm ≤ 0.03、锚点终值为 1.0、自由 δ 157。进行中
5. 全量读数与历史 B10（−52902.984155，同 0 约束口径）可比，差值需解释。待全量结果

**受影响文件（机读清单）**

| 档 | 分拆方案 |
|---|---|
| main/RCModel.cpp | 锚点由 25 改 1.0；15 行 randomize 调用换成共享表；不拆 |
| main/RCModel_cpdelta.cpp | 锚点 1.0；策略表改调共享函数；不拆 |
| src/execute/execute_cpcor.cpp | 锚点 δ 界 ±5、锚点复核走共享函数、未知名与被覆盖 overall 打日志；不拆 |
| src/execute/execute.cpp | 基座读卡后同样复核锚点；不拆 |
| include/execute/configure_parameters.h、src/execute/configure_parameters.cpp | 新增 randomize_lambda_couplings / apply_scale_reference；不可读卡即抛 |
| Fit_cp/calculate_fit_fraction_cp_latex.py、Fit_cp/resonanceplot_cp.py | N 名兼容与退化情形处理 |
| tools/migrate_lz_to_n.py | 用法提示 |
| docs/cp_parameterizations.md、docs/func_tools.md | 锚点段落改回 1+0i；并补「约束文件必须用无约束那份」 |
| /tmp/huxf/cpdelta_howto.md | 命令模板改 `-c Fit_Jpsippi/err/default_noconstraints.json` |

## §3 设计评审（评审子代理）
**状态行**：评审通过



### 轮次 1（评审子代理）

| # | Severity | Status | Evidence |
|---|----------|--------|----------|
| 1 | 🔴 | New | docs/cp_parameterizations.md §5「本仓的 CP 入口都把 `N1535_p1p1` 的最低阶分波固定在 1+0i」vs 同文件 §1「（锚点 `N1535` 随后被单独置 25）」；代码 `Nst1535_p1p1_re->setVal(25.0);`（cpuni 与 legacy cp/cpcor/cpextend） |
| 2 | 🔴 | New | resonanceplot_cp.py：`settings.append(("mjpsik"` 无条件、`weights_keys = WEIGHT_GROUP[var_name]`、`WEIGHT_GROUP["mjpsik"]` 仅在 `if args.Zcs:` 内 → 默认调用 KeyError |
| 3 | 🟡 | New（must fix） | execute_cpcor.cpp `read_card_names`：`if (!input.is_open())` → `return names;`；`fit_variables->readFromFile(arguments.initial_func_path);` 返回值未检 → 卡打不开时三道闸门全放行 |
| 4 | 🟡 | New | RCModel.cpp 注释「The base fit has to be done in this basis too」但无锚点复核；cpdelta 独有「cpdelta: the card sets the scale reference N1535_p1p1 at (」 |
| 5 | 🟡 | New | `lz_strategy[]`（RCModel_cpdelta.cpp）与 `main/RCModel.cpp` 15 行 `randomize_and_fix_Lambda_parameters` 两份耦合数策略，无一致性机制 |
| 6 | 🟡 | New（coordination） | §2「受影响文件（机读清单）」两行 vs §1「`main/RCModel.cpp` 的锚点随之由 25 改为 1.0」；另三个脚本亦未列 |
| 7 | 🔵 | New | `var->setVal(is_re ? 1.0 : 0.0);` 静默覆盖卡里钉住的 overall 值 |
| 8 | 🔵 | New | `} else if (name.Contains("_delta_") &&` — 未知名只判 `_delta_`，其它拼错名仍被 readFromFile 静默跳过 |
| 9 | 🔵 | New | `return (N_Lb, N_Lbbar, 0.0, 0.0)` → 退化情形打成 `+0.0000` |
| 10 | 🔵 | New | `os.makedirs(os.path.dirname(args.outfile), exist_ok=True)` 对裸文件名抛 FileNotFoundError |
| 11 | 🔵 | New | `print(__doc__.strip().splitlines()[-1], file=sys.stderr)` 打印的不是用法行 |
| 12 | 🔵 | New | `amp2_Lb = np.sum(mc_weights["amp2"][mc_Lb_mask])`：掩码与权重异源、无长度/序校验 |

Counts: 🔴 2 · 🟡 4（含 1 must-fix、1 coordination）· 🔵 6 · 合计 12

VERDICT: changes-required

### 轮次 2（评审子代理）

| # | Severity | Status | Evidence |
|---|---|---|---|
| 1 | 🔴 | Fixed | cp_parameterizations.md §5「legacy 的 `cp`、`cpcor`、`cpextend` 与 `cpuni` 仍是 25+0i」 |
| 2 | 🔴 | Unfixed | resonanceplot_cp.py：`colors = COLOR_GROUP[var_name]` / `"cosTheta_L": ["red"]` — COLOR_GROUP 字面量仍无 mjpsik，仅 `if args.Zcs:` 内补；崩溃由 WEIGHT_GROUP 移到 COLOR_GROUP |
| 3 | 🟡 | Fixed | configure_parameters.cpp `reject_renamed_lambda_names`：「cannot open the initial card: 」 |
| 4 | 🟡 | Fixed | execute.cpp：`Parameters::apply_scale_reference(*fit_variables);` |
| 5 | 🟡 | Fixed | include/execute/lambda_strategy.h：`randomize_lambda_couplings()` |
| 6 | 🟡 | Fixed | 批档 §2 机读清单已列 `main/RCModel.cpp`、`src/execute/execute.cpp`（残余：新建的 lambda_strategy.h 未列） |
| 7 | 🔵 | Fixed | execute_cpcor.cpp：「pinned by the card at 」 |
| 8 | 🔵 | Accepted | execute_cpcor.cpp：`ignored_names`「row(s) of the card name parameters this model does not have」（建议中「至少打印」被采纳，理由成立） |
| 9 | 🔵 | Fixed | calculate_fit_fraction_cp_latex.py：`return (N_Lb, N_Lbbar, float("nan"), float("nan"))` |
| 10 | 🔵 | Fixed | calculate_fit_fraction_cp_latex.py：`if out_dir:` |
| 11 | 🔵 | Fixed | migrate_lz_to_n.py：`usage: migrate_lz_to_n.py [--check] <card.func>` |
| 12 | 🔵 | Fixed | calculate_fit_fraction_cp_latex.py：`if len(mc_Lb_mask) != len(mc_weights["amp2"]):` |
| 13 | 🔴 | New | execute.cpp `apply_scale_reference` 落在 `if constexpr (ENABLE_CP)` 之外 vs main/legacy/RCModel_cp.cpp：`Nst1535_p1p1_re->setVal(25.0);` → legacy `cp` 每次运行必抛「this model's reference is 1+0i」 |

Counts: 🔴 4（Fixed 1 · Unfixed 1 · New 1）· 🟡 4（全 Fixed）· 🔵 6（5 Fixed · 1 Accepted）。上轮 12 项：Fixed 10 · Accepted 1 · Unfixed 1；新增 1 项（#13）。

VERDICT: changes-required

### 轮次 3（评审子代理）

| # | Severity | Status | Evidence |
|---|----------|--------|----------|
| 1 | 🔴 | Fixed | docs/cp_parameterizations.md §5：1+0i 与 25+0i 两套基已分写清楚 |
| 2 | 🔴 | Fixed | resonanceplot_cp.py `COLOR_GROUP` 增 `"mjpsik": ["red"]`，与 `WEIGHT_GROUP` 的 mjpsik 键成对 |
| 3 | 🟡 | Fixed | configure_parameters.cpp `reject_renamed_lambda_names`：`cannot open the initial card: ` |
| 4 | 🟡 | Fixed | execute.cpp：`Parameters::apply_scale_reference(*fit_variables);`（基座读卡后） |
| 5 | 🟡 | Fixed | include/execute/lambda_strategy.h：`randomize_lambda_couplings()` |
| 6 | 🟡 | Fixed | 批档 §2 机读清单列 `main/RCModel.cpp`、`src/execute/execute.cpp` |
| 7 | 🔵 | Fixed | execute_cpcor.cpp：`pinned by the card at ` |
| 8 | 🔵 | Accepted | execute_cpcor.cpp：`row(s) of the card name parameters this model does not have ` |
| 9 | 🔵 | Fixed | calculate_fit_fraction_cp_latex.py：`return (N_Lb, N_Lbbar, float("nan"), float("nan"))` |
| 10 | 🔵 | Fixed | calculate_fit_fraction_cp_latex.py：`if out_dir:` |
| 11 | 🔵 | Fixed | migrate_lz_to_n.py：`usage: migrate_lz_to_n.py [--check] <card.func> [more cards ...]` |
| 12 | 🔵 | Fixed | calculate_fit_fraction_cp_latex.py：`if len(mc_Lb_mask) != len(mc_weights["amp2"]):` |
| 13 | 🔴 | Fixed | execute.cpp `dispatch_execute`：`if constexpr (!ENABLE_CP) {` 包住锚点复核，注释写明 legacy cp 的 25+0i 基按设计保留 |

计数：13 项 —— Fixed 12、Accepted 1（#8）、Unfixed 0、New 0。无未解决 🔴。

VERDICT: pass

## §4 用户批准（主 agent）

**用户确认**：2026-11-27 15:11 用户指示「可以了账了」，视为对本批交付的收口确认。

依据：本批两条要求（约束文件用无约束那份、锚点改回 1+0i）由用户当面对我提出，其间又两次纠正链条做法（「不是的，你用1基先拟合Jpsippi，再用Jpsippi结果拟合cpdelta」）、一次要求只给命令不跑；每次都照办并复述结果，此后未再提异议。三轮评审的 13 项处置也都已落地并复验。

## §5 实施记录（实施者：主 agent ∥ coder）
**状态行**：实施完成



**实施（2026-11-27 10:45–14:05，含三轮评审的修复）**

**约束文件**：只改调用方式。拟合命令显式给 `-c Fit_Jpsippi/err/default_noconstraints.json`（内容 `{}`），日志打印 `0 constraints added.` 作为指纹。先前用 `configs/default_constraints.json` 的读数全部作废，低统计闭合由 −2854.0274297 变为 −2857.7088020，差 3.681373。

**锚点改 1+0i**：`main/RCModel_cpdelta.cpp` 与 `main/RCModel.cpp` 的 `N1535_p1p1_re` 由 25 改 1.0；`execute_cpcor.cpp` 的锚点 δ 界由 ±15 收回 ±5。

**三项结构改动**（评审后）：`Parameters::apply_scale_reference` 一份实现，基座与 cpdelta 共用，读卡后核对锚点；`include/execute/lambda_strategy.h` 用 inline header-only 承载策略表（`components/NStar.h` 定义全局对象，库的 TU 再包含会多重定义）；`reject_renamed_lambda_names` 在卡打不开时直接抛，不再让下游 `readFromFile` 静默放行。

**读数（全部 0 约束口径）**

| 检验 | 结果 |
|---|---|
| 低统计闭合（A6 改 N、锚点 1 的基座卡，δ 全 0） | `RCModel` 与 `cpdelta` 均 −2842.5079345 |
| E1 链基座卡 `run3_S3461.func` | −52743.4895378（链日志 −52743.4895883，差 5e-5） |
| E1 链 CP 卡 `run3_E1.func` | −52896.8613226（链日志 −52896.8615401） |
| 25 基卡喂基座 / cpdelta | 均 exit 134，报出锚点 25.000000 |
| 卡路径打错 | 立即报 `cannot open the initial card` |
| legacy `cp`（`-DLEGACY_CP=ON` 编出） | 低统计 nll 跑通 −955.5693495（该卡无锚点行，main 的 25 保留） |

**权威链条**：`Fit_Jpsippi/backup_20261127_chain_E1/`——基座 `--seed 3461`、−26371.74479414（−ln L，457 s）；CP −26448.43077005（328 s，238 δ / 157 自由）。锚点 δ `N1535_p1p1_delta_re = 0.17625`，界 ±5 远未触及。

**与 §2 的偏离**：§2 原计划把 `randomize_lambda_couplings` 放进 `configure_parameters.h`，实际放在新头 `include/execute/lambda_strategy.h`——因为该表要引用 `components/NStar.h` 里的全局对象，放进库的 TU 会链接期多重定义。§2 的机读清单已按实际补入主要文件，唯该新头未列。

**未做**：未跑 `--hesse`，卡里的 `+/-` 仍是极小器近似误差；`Fit_cpdelta/` 下的卡、结果、分数表与 18 张图仍是 25 基那一套，尚未按 `run3_E1` 重算。

## §6 验证与收口（父代理）

**收口（2026-11-27 15:20）**

**落地**：`6819acc` 基座拟合改到 1+0i 基；`3525881` 评审第 1 轮 12 项处置（闸门补硬拦、策略表合一、文档基口径收敛、两个 Python 脚本与迁移工具的退化与用法问题）；`f309dc8` 修掉第 1 轮修复自己引入的两条（legacy `cp` 被新闸门拦死、`mjpsik` 的 KeyError 换了字典）。

**收口测试行**：本批的判定由三组读数承担，都是「同卡同输入、两个入口逐位比对」——① 低统计闭合 `RCModel` 与 `cpdelta` 均 −2842.5079345；② E1 链 −52743.4895378 / −52896.8613226，与链自记日志差 5e-5（卡 8 位有效数字的舍入）；③ 两条闸门实测拒绝（25 基卡报 25.000000、错路径报 cannot open the initial card），以及 legacy `cp` 在 `-DLEGACY_CP=ON` 下跑通 −955.5693495。

**核心修正的性质**：本批的主要产出不是新功能，而是一次**度量口径的纠正**——`configs/default_constraints.json` 里 `N1710_m0/width` 两条真挂在本模型上，用它做的每个读数都多背 3.681373。这个数正是上一批一直没解释的「我的 nll 与链条日志差 3.68」，当时被误归因于改名。两批已冻结的读数与「与 B10 差 1.88」的比较都因此作废，此处据实记录，不回改历史档。

**本批新债：无**。`docs/TODO.md` 第 12 条（`A·e^{iφ}`）与其余条目都不是本批新增。

**未做（据实记录）**：未跑 `--hesse`；`Fit_cpdelta/` 的卡、结果、分数表与 18 张图仍是 25 基那一套，尚未按 `run3_E1` 重算——这一步会把 `Fit_cpdelta/` 从 25 基迁到 1 基，属下一轮。
