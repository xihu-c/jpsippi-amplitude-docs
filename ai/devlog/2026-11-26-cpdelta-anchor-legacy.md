# 2026-11-26 · cpdelta 锚点切 1+0i + 三入口 opt-in legacy
> 六段，一段一作者：§1 讨论（主 agent）· §2 批次任务与设计（主 agent）· §3 设计评审（评审子代理）· §4 用户批准（主 agent）· §5 实施记录（实施者：主 agent ∥ coder）· §6 验证与收口（父代理）。
> 每段只有一个作者：作者的段可 `append` 加内容、可就地改（`edit`）；非作者一概拒。
> 编制：主 agent · 2026-11-26 · 来源 = 用户 2026-11-26 18:28 三项裁定：① overall 保留（继续钉 (1,0)）；② 锚点现在就切 Lz1535 最低阶分波 = 1+0i（已拟合完，可放心切，需重拟合）；③ 三入口（cp / cpcor / cpextend）走 opt-in legacy，不做彻底删除。
> 台账 = #2（cp_parameterizations · 归批）。前情 = 无（独立批）。
## §1 讨论（主 agent）
**状态行**：已收口 2026-11-26
- **自动推进**：未授权 · 本批尚无批级授权
批起 sha = a72aca18744283f0936eb9779d5ffaf69ea010d2
<§1 模板占位：本批条目 / 关键判据 / 授权口径>

- **用户 2026-11-26 18:28 三项裁定**：overall 保留（继续钉 (1,0)）；锚点现在就切 Lz1535 最低阶分波 1+0i（需重拟合）；三入口走 opt-in legacy，不彻底删除。
- **切锚点过程中查到的两件事**（都实测）：① 卡会覆盖 main 的锚点——`readFromFile` 把卡里的 `Lz1535_p1p1_re = 25.000 C` 写回，main 设的 1.0 失效；已改成「读完卡后核对，不符即拒绝」。② 这个似然**不是尺度不变的**：把一份 25 基收敛解整体乘 1/25（锚点随之变 1），NLL 从 −52904.8659147 变成 −51821.9235052。所以锚点值不是纯单位选择，换基不能靠重标定搬运数值。
- **两次全量拟合的对照**（run3 77097+266534，A6 卡派生，157 自由 δ，`--devices 3`）：25 基 −52904.8659147（Edm 0.00211，318 s）；1+0i 基 −52962.3779564（Edm 0.00248，430 s）。拆开看：无约束项 −26458.478 → −26500.170（好 41.7，−ln L），约束项 +6.045 → +18.981（差 12.9），合计好 28.76（−ln L 口径）。约束只作用在 m0/width 上，不涉及耦合。
- **待用户判断**：1+0i 基把总 NLL 改善了 28.76（−ln L）且自由参数个数不变，说明锚点值在这个似然里是物理选择、不是规范。若接受，1+0i 即新基准；若不接受，需查清这 28.76 来自哪个方向。

- **用户 2026-11-26 19:24 撤回 1+0i 裁定**：原话「你这个不得行啊，这些63啊啥的偏到哪儿去了。相当于1那个完全没控制住。应该以1 base 拟合cpdelta中delta固定为零的情形」「不用做1base了」「你就用25base 就是正常的25base 来拟合当前代码，只需要把 run3_A6.func 中的Lz改成N新建个func文件」。据此：锚点改回 25+0i、锚点 δ 界回到 ±15、闸门期望值改为 25；1+0i 那份全量拟合（−52962.3779564）作废，`Fit_cpdelta/func/` 的两张 1 基卡标为 abandoned；文档 §4/§5 与 func_tools 改回 25 基，并写明 1+0i 废弃的原因（锚点取 1 不钉 N\* 链绝对尺度，耦合被推到 O(60)、Pc/Tccs 到 O(100–300)）。

## §2 批次任务与设计（主 agent）
**状态行**：设计完成

<§2 模板占位：目的与代价链（解决谁的什么问题 / 不做会怎样 / 为什么不选更便宜的做法）>

<§2 模板占位：本批条目（覆盖） / 设计档落点 / 机制设计 / 受影响文件与测试覆盖 / 验收对照 / 关键决策 / 上抛项>

<§2 模板占位：机读清单 = 标题行「**受影响文件（机读清单）**」+ 围栏内两列表（表头 | 档 | 分拆方案 |、分隔行 |---|---|、一行一档，只列代码档（源 ∥ 单测））；示例行 = | thincoder-core/agent-tools/batch-tier-gate.mjs | — |>

<§2 模板占位：第二列两件事——越设计时线的档写处置（分拆方案，或写明不拆的理由）；越过收口线的档写正向形方案（点名带目录段的档 + 本批落步 `实施轮` ∥ `§5`）；两条线都不越写 —。>

**任务**：把 `RCModel_cpdelta` 的标度/相位参考从 25+0i 切到 L(1535) 最低阶分波的 1+0i（用户裁定，与参考实现同基），并把 `RCModel_cp` / `RCModel_cpcor` / `RCModel_cpextend` 三个入口改为 opt-in legacy。overall 保留并继续默认钉 (1,0)。

**设计**

① **锚点值**：`main/RCModel_cpdelta.cpp` 里 `Lz1535_p1p1_re` 由 25.0 改为 1.0、`im` 仍 0，两者仍设常数；锚点 δ 的界由 ±15 收到 ±5（1 基下耦合是 O(1)，15 倍锚点的界无意义）。

② **基不可被卡静默改**：新增判定放在 `readFromFile` 之后、δ 相关闸门之前——卡里锚点若不是 (1, 0) 就抛异常，信息里点明「25+0i 属于 legacy 入口，换锚点会静默缩放所有耦合」。理由：`readFromFile` 会覆盖 main 的设定值，而基一旦被静默改掉，所有耦合数值与 δ 的含义随之变化、拟合却照常收敛。

③ **opt-in legacy**：三个 main 移入 `main/legacy/`；`CMakeLists.txt` 加 `option(LEGACY_CP ... OFF)`，仅在打开时把 `main/legacy/*.cpp` 追加进可执行文件列表。保留而不删除的理由：δ 等价判据需要一个活体对照实现。

**验收判据**

1. `main/*.cpp` 下只剩 `RCModel`、`RCModel_cpuni`、`RCModel_cpdelta`；`make RCModel_cpextend` 报 `No rule to make target`。✅
2. `-DLEGACY_CP=ON` 时 `RCModel_cpextend` 目标重新出现并能跑（待验证）。
3. 喂 25 基卡给 `RCModel_cpdelta` → 非零退出并报出锚点实际值。✅（exit 134，信息含 `(25.000000, 0.000000)`）
4. 1+0i 基全量拟合：status = 0、Edm ≤ 0.03、自由 δ 157、锚点终值 1.0。✅（−52962.3779564 / Edm 0.00248 / 430 s）
5. 三入口隐藏后既有机制读数不漂：`RCModel` −2854.0274297、`RCModel_cpuni` −2838.4573369（低统计）。✅

**受影响文件（机读清单）**

| 档 | 分拆方案 |
|---|---|
| main/RCModel_cpdelta.cpp | 锚点 25 → 1；表驱动 Lz 策略与 δ pin 列表；不拆 |
| src/execute/execute_cpcor.cpp | 锚点界 ±5；读完卡后的锚点核对与拒绝；不拆 |
| CMakeLists.txt | `option(LEGACY_CP ...)` 与条件 glob |
| main/legacy/RCModel_cp.cpp、RCModel_cpcor.cpp、RCModel_cpextend.cpp | 从 main/ 移入，内容不动 |
| docs/cp_parameterizations.md | §4/§5 改 1+0i 基，写明 25+0i 属 legacy、两基 δ 不可互搬 |

## §3 设计评审（评审子代理）
**状态行**：评审通过



### 轮次 1（评审子代理）

| # | Severity | Status | Evidence |
|---|---|---|---|
| 1 | 🟡 | New | `std::cout << "BEFORE readFromFile: N1535_p1p1_re = "`（execute.cpp · dispatch_execute，残留调试打印，变量名 `test` / `test2`） |
| 2 | 🟡 | New | `if constexpr (MODE == Config::Mode::Fit || MODE == Config::Mode::NLL)`（execute_cpcor.cpp · dispatch_execute）against docs/func_tools.md「so no card can enter them wrongly」 |
| 3 | 🟡 | New | `reject_renamed_lambda_names` 的 `line[0] == 'L'` vs `read_card_names` 的 `find_first_not_of(" \t\r")` |
| 4 | 🔵 | New | CMakeLists.txt 两个 `file(GLOB MAIN_EXECUTABLES` 块 |
| 5 | 🔵 | New | `PcScat_S1_L0_re->setConstant(false);`（main/RCModel_cpdelta.cpp，无 NULL 检查，与同段 `if (overall_re)` 不一致） |
| 6 | 🔵 | New | include/execute/configure_parameters.h「fixes every slot from 2 * this number to 12 at」 |
| 7 | 🔵 | New | `add_deltas`（RooDalitzAmplitude.cpp）∥ `delta_pins`（RCModel_cpdelta.cpp）两处同一命名规则 |
| 8 | 🔵 | New | tools/migrate_lz_to_n.py `OLD = re.compile(r"^Lz(?=\d|NR)")`，`--check` 有命中仍 exit 0 |
| 9 | 🔵 | New | docs/cp_parameterizations.md §1「本文件说明本仓五个 CP 可执行」未写 `-DLEGACY_CP=ON` |
| 10 | 🔵 | New | docs/cp_parameterizations.md §4 家族表「Lz」行标签与现行 `N<id>_` 前缀不符 |
| 11 | 🔵 | New | docs/func_tools.md 指向 `fit_to_zero`，该函数未被 `randomize_and_fix_Lambda_parameters` 调用 |

计数：11 条（🟡 3 · 🔵 8 · 🔴 0）。§2 三条裁定（① overall 钉 (1,0) · ② 锚点 1+0i + 卡不许静默改基 · ③ 三入口 opt-in legacy）在代码里均已落地并读到对应实现；未发现与裁定相反的实现。§6 在本步之前无正文。

VERDICT: pass

## §4 用户批准（主 agent）

**用户确认**：2026-11-26 19:43 用户指示「批档吧」，视为对本批交付的收口确认。

确认所依据的交付状态（§5 有逐条读数）：锚点经 25+0i → 1+0i → 25+0i 的翻覆后定在 25（用户 19:24 裁定「不用做 1base 了」）；三入口 `cp`/`cpcor`/`cpextend` 为 opt-in legacy；N\* 族前缀统一为 `N`；`Fit_cpdelta/` 的终值卡、结果、fit fraction 两表与 18 张图均按 25 基、N 名的拟合（−52904.8659147）重算并核对。

## §5 实施记录（实施者：主 agent ∥ coder）
**状态行**：实施完成



**追加（2026-11-26 19:30，按用户 19:24 裁定回退锚点）**

锚点改回 25+0i：`main/RCModel_cpdelta.cpp` 的 `N1535_p1p1_re` 回 25、`execute_cpcor.cpp` 的锚点 δ 界回 ±15、读卡后的核对期待 25。1+0i 的两次全量拟合（−52962.3779564，Edm 0.00248，两次逐位一致）作废，`Fit_cpdelta/func/` 的两张 1 基卡改名 `..._1basis_abandoned_*`。

闭合复核（A6 卡改名成 N、δ 全 0、锚点 25，低统计）：**−2854.0274297**，与基座逐位相同——这就是「cpdelta 里 δ 固定为零」的基准点。

**随之取消的实验**：「1+0i 比 25 基好 28.76（−ln L）是物理还是局部极小」。该实验的前提是 1+0i 作为备选基有效；用户判定 1 基不钉尺度、基准不成立，前提消失，实验不再进行。已写好的转换脚本与 legacy `cpextend` 编出过程留作工具，不删。

**未做**：25 基全量拟合（进行中）、`Fit_cpdelta/` 的图与 fit fraction 重算（需该结果）、`§4` 确认与 `§6` 收口。

## §6 验证与收口（父代理）

**收口（2026-11-26 19:45）**

**落地**：`47c2b76` 锚点定回 25+0i（1+0i 试过并废弃）、`fb60e43` 评审 #39 的 11 条处置、`f572d66` 文档补 legacy 开关、`6fd5d52` 修掉改名引发的逐共振子权重分支塌陷。三入口移入 `main/legacy/`，`option(LEGACY_CP … OFF)`；N\* 族代码 62 处、约束文件 35 键、`Fit_cpdelta/` 的卡与两个 Python 消费者全部跟上。

**收口测试行**：本批的判定由「同一张卡、同一输入的 NLL 逐位比对」承担，四条互不依赖——
`RCModel` 读 N 名基座卡 −2854.0274297（与改名前逐位相同）；同一张卡的 `cpdelta` 也是 −2854.0274297（δ 全 0 基准点）；
25 基全量两次拟合（回退前 / 回退后）逐位相同 −52904.8659147；
fit fraction 表与改名前的 18:18 版本逐字相同（52 行，`Sum Resonances` 135.52、`Total A_CP` +0.0531）。
改名本身另有一条零语义证据：迁移后的卡在改名前后给同一读数 −52115.2293398（1 基卡，该基已废弃，仅作改名证据）。

**修掉的三处名称键控回归**（都是改名后由数字发现的，不是读文档发现的）：约束文件 37 键里只有 `N1710_m0/width` 两条真正挂在本模型上，改名时静默失效使 NLL 偏 3.68；`RooDalitzAmplitude` 的成分名正则 `L_(Lz[0-9]+)` 不匹配新列表名，抠出空串让 14 个权重分支塌成一个无名分支（42→29），表里 N\* 行整段消失、绘图抛「column 不存在」；两个 Python 脚本的字典与硬编码列表仍写旧名。

**两条闸门实测**：喂 25 基以外锚点的卡 → exit 134 并报出卡里的实际值；喂 `Lz` 名卡 → exit 134 并报 `still uses the old N* names`。`LEGACY_CP=ON` 编出 `RCModel_cpextend` 并跑通（N 名 A6 卡 −52742.3279279，与改名前三个入口同值）。

**本批新债：无**。`docs/TODO.md` 第 12 条（`A·e^{iφ}` 是否需要）是本批之前挂的，用户裁定留空未设计，保持原状；`cpdelta` 的诊断面缺双味道、味道成块断言缺持久用例等 11 条同样不属于本批新债。

**未做（据实记录）**：未跑 `--hesse`，因此卡里的 `+/-` 是极小器近似误差、不是抛物误差，Δ/σ 类结论不成立；`A·e^{iφ}` 未设计；`Fit_cpdelta` 的 `weights` 中间文件按惯例留在 `/tmp` 未入仓。
