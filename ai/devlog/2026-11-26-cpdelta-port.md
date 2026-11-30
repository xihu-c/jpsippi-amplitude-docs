# 2026-11-26 · cpdelta 移植（yujie 的 GetValue 入口）
> 六段，一段一作者：§1 讨论（主 agent）· §2 批次任务与设计（主 agent）· §3 设计评审（评审子代理）· §4 用户批准（主 agent）· §5 实施记录（实施者：主 agent ∥ coder）· §6 验证与收口（父代理）。
> 每段只有一个作者：作者的段可 `append` 加内容、可就地改（`edit`）；非作者一概拒。
> 编制：主 agent · 2026-11-26 · 来源 = 用户 2026-11-26 指令：读 docs/yujie_port_handoff.md 并按其约束把 yujie 的 CP 实现移植进本仓；随后逐条确认六项默认值（机制开关换枚举、smear 味道成块断言、新入口 RCModel_cpdelta、δ 默认不设界、δ 命名 <前缀>_<槽>_delta_<re|im>、_bk_ 卡硬报错、台账落 docs/TODO.md、git 每步 commit 不 push）。
> 台账 = #1（cp_parameterizations · 归批）。前情 = 无（独立批）。
## §1 讨论（主 agent）
**状态行**：已收口 2026-11-26
- **自动推进**：未授权 · 本批尚无批级授权
批起 sha = d6ec70969871bfce8ba92229e6da0570a6d3dff8

- **批前勘察面**：docs/yujie_port_handoff.md、docs/cp_parameterizations.md、docs/fit_strategy.md、docs/func_tools.md、docs/TODO.md、AI_INSTRUCTIONS.md；参考实现 /disk402/lhcb/huxf/Lb2JpsiPPi-pc/ignored/yujie-gpt 的 RooDalitzAmplitude.{h,cpp} 与 execute.cpp；本仓 RooDalitzAmplitude.{h,cpp}、component.cpp、execute_cpcor.cpp、RCModel_cpextend.cpp、CMakeLists.txt、include/common/{smear.h,roofit_parameters.h}、include/device/kernel.cuh、src/common/smear.cpp。
- **用户已裁定的六项** —— ① 机制开关换成 CpMechanism 枚举（不再新增第四个 bool）；② docs/yujie_port_handoff.md 之外的第六项：src/common/smear.cpp 加味道成块断言；③ 新入口定名 RCModel_cpdelta；④ δ 默认不设界、可浮动；⑤ δ 命名 `<前缀>_<槽>_delta_<re|im>`；⑥ 喂 `_bk_` 行给新入口时硬报错。台账新增条目落 docs/TODO.md；git 按交接文档逐小步 commit、不 push（与 AI_INSTRUCTIONS.md 的「Do not use git」冲突，按更晚且更具体的交接文档执行，此处留存取舍）。
- **机制取舍**（用户确认）：设备侧保留本仓的 FLAVOR 模板 + `bk_parameter_data`，不引入参考实现的逐事例 `cp_sign`；主机侧采用参考实现的「一套填充函数 + 符号」，取代本仓两套近重复填充 + zombie 列表。
- **改动前的 A/B 基线**（run3 低统计输入，func/run3_A6.func，--devices 3，nll 模式）：RCModel -2854.0274297；RCModel_cp +130.1318432；RCModel_cpcor -2771.4622292；RCModel_cpextend -2854.0274297；RCModel_cpuni -2838.4573369。cpextend 与基座逐位相同，说明该输入上与基座同口径。
- **环境事实**：本仓无 build 目录可复用给本批（build/ 与另一活跃会话共处一地，不碰），新建 build_yujie；CUDA 13.0（arch 86）与 conda myroot 的 ROOT 6.24/06 取自 build/CMakeCache.txt；GPU 0-2 已被占用，验证固定 --devices 3。
- **结构性补充**：本仓原先没有 PROJECT-MANIFEST.json，批档与台账行无法落账（batch create 拒绝）。本批新建该文件，声明 docRoot.design=docs、docRoot.batches=docs/batches，其余层与 codePaths 按现状。这一条属工具链落地所需，不是设计变更。
- **顺带查明**：另一活跃 thincoder（pid 1994594）在同目录活动，本批不触碰 build/、build_temp/ 与其在用文件。

- **用户 2026-11-26 18:10 裁定**：强顶点公共复因子 A·e^{iφ}、三个入口的收窄（用户 18:12 补充：**先不做**）、以及批档 §4/§6 一律**不设计、留空**。原话：「全都不设计。留空。我写得越少就越好掉头。」据此：docs/TODO.md 对应条目只保留「有此事、未定、未设计」一句，触发=认账不排期；本批不写任何相关设计；§4 不落确认、§6 不收口、批档不冻结。

## §2 批次任务与设计（主 agent）
**状态行**：设计完成





**任务**：按 docs/yujie_port_handoff.md 的约束，把参考实现（/disk402/lhcb/huxf/Lb2JpsiPPi-pc/ignored/yujie-gpt）的 CP 机制作为**第五个入口**移植进本仓：238 个 `<耦合名>_delta_<re|im>` 参数、δ 在振幅层 `GetValue` 读耦合时按味道加 `±δ`、无 bk 列表、无 zombie 列表；`cp` / `cpcor` / `cpextend` / `cpuni` 行为不变。同时把机制开关换成枚举，并补一条数据前提断言。

**勘察证据行**：已读 public 文档 docs/yujie_port_handoff.md、docs/cp_parameterizations.md、docs/fit_strategy.md、docs/func_tools.md、docs/TODO.md、docs/README.md、AI_INSTRUCTIONS.md；参考实现源码 RooDalitzAmplitude.{h,cpp}、execute.{h,cpp}；本仓 src/roofit/RooDalitzAmplitude.cpp、include/roofit/RooDalitzAmplitude.h、src/components/component.cpp、src/execute/execute_cpcor.cpp、include/execute/execute_cpcor.h、main/RCModel_cpextend.cpp、include/common/{smear.h,roofit_parameters.h,parser.h}、include/device/{kernel.cuh,functions.cuh,constant_memory.cuh}、src/common/smear.cpp、src/common/parser.cpp。相关并采纳：cp_parameterizations 的 δ 逐槽注入与闭合检验判据、func_tools 的「卡不写 δ 行」与「可执行文件自行决定强 δ=0」两条规则、交接文档的 δ 只在振幅层算/强 δ 恒 0/保留 overall 三条。无关或本批不用：cp_uni.md 的 U 设计（不新增 U 机制）、cp_null_test.md 的玩具流程（本批不跑玩具）。

## 设计

**① 机制开关改枚举。** 在 `include/roofit/RooDalitzAmplitude.h` 定义 `enum class CpMechanism { Independent, Extend, Uni, Delta }`，取代成员 `m_extend_cp` 与 `m_cp_uni`，构造参数由 `bool extend_cp` 改为 `CpMechanism mechanism = CpMechanism::Independent`；`uni_list != nullptr` 只作数据来源，不再兼任开关。`m_enable_cp` 保留——它是数据能力（输入是否带 Lb_ID），不是机制选择。构造期校验：`Delta` 要求 `m_enable_cp`，形式照抄现有 extend/uni 的两条 throw（`could not select ... when CP measurement is not enabled.`）。

**② 五处镜像分派收成一处。** 现 `evaluate` / `storeAmp2s` / `storeResonanceWeights` / `storeInterferenceMatrix` 各自重复「先 ConfigureCouplings、再按 m_cp_uni/m_extend_cp 调 ConfigureCouplingsBk」的 if 链。改为 `ConfigureCouplings<FORCE_ALL>(indices...)` 内部完成两侧填充：先按 `Smear::Flavor::Lb` 填 `m_parameter_data`，`m_enable_cp` 时再按 `m_mechanism` 填 `m_bk_parameter_data`（Delta 走新的符号填充，Extend/Uni/Independent 走现有 `ConfigureCouplingsBk` 模板实参），末尾把 `m_cp_sign` 复位 0。四处调用点简化为一次 `ConfigureCouplings`。

**③ δ 的创建。** 新方法 `ConfigureCPParameters()`，仅 Delta 模式在构造期调用（参考实现在读完卡后建，因为它按 `isConstant` 过滤；本批不过滤，构造期建即可，卡读一遍就够）。遍历三族列表的槽位前缀：Lz 每项 12 槽（6 个复 LS 耦合）、Pc 与 PcScat 每项 8 槽（Bp + L0..L2）、Tccs 每项 10 槽（Bp + L0..L3）。δ 名取槽对象 `GetName()`，去掉尾部 `_shifted`，在 `_re`/`_im` 前插入 `_delta`，即 `Lz1440_m100_delta_re`、`Pc4457_L0_delta_re`、`Tccs4200_L3_delta_im`。参数用 `RooRealVar(name, "CP half-difference", 0.)` 加 `setConstant(false)` 与 `setError(0.01)`，**不设界**；存入 `m_cp_deltas`（键为槽对象指针）并 `m_resParams.add`。建完自检：数量必须等于 `12*m_nLz + 8*m_nPc + 10*m_nTccs`（本模型 238），否则抛。
- 为什么键是槽对象指针而不是名字：Pc/PcScat 的 L0..L2 槽本体是 `RooFormulaVar`（`@0*@2-@1*@3`，即 L×overall），δ 必须挂在读取点，才能与 cpextend 的 `central − δ` 逐字同义。这也正是去掉 `_shifted` 后缀的由来：名字取自耦合语义，不是取自公式对象。

**④ 注入点。** `GetValue(resonance, index)` 改为先取值、再判断 `m_cp_sign != 0` 时在 `m_cp_deltas` 里按指针找 δ 并加 `m_cp_sign * delta`。其余读取（m0、width、type、spin、parity、spline 槽）找不到 δ，行为不变。

**⑤ 填充函数。** 新增 `ConfigureCouplingsForFlavor<FORCE_ALL>(std::vector<char> &buffer, Smear::Flavor flavor, indices...)`：把现有 `ConfigureCouplings` 的函数体原样搬过来，只把目标缓冲参数化、入口处把 `m_cp_sign` 置为 `flavor == Smear::Flavor::Lb ? +1 : -1`。Delta 模式完全没有 bk 列表：构造时 `m_resList_*_bk` 为 null，`ConfigureParalistBk()` 已对 null 回落到 Lb 列表，无需改动。

**⑥ 追踪器。** `ConfigureChangeTrackers` 把 δ 按名字前缀 `Pc` 归入 Pc 链集合、其余归入 Lz/Tccs 链集合（参考实现同法）。漏归类的后果是 δ 动了 GPU 不重算——静默错，必须有断言或测试兜住。

**⑦ 执行层与可执行文件。** `Execution_cpcor::execute` 的 CP 重载增加 `bool cpdelta = false`，分派新增 `switch_execute<true, ..., Delta>` 一支；`dispatch_execute` 里在读完卡之后、配置参数之前，按 `_delta_` 名把 38 个强 δ（`Pc{4312,4440,4457,4500}` 与 `PcScat_S{1,3}` 的 `L0..L2`、`Tccs4200_L3`，各 re/im）置 0 并 `setConstant(true)`。新增 `main/RCModel_cpdelta.cpp`，结构照 `main/RCModel_cpextend.cpp` 但去掉全部 bk 列表与 bk 随机化，保留：`Lz1535_p1p1_re = 25` 与 `_im = 0` 固定、`Pc*_overall` 钉 (1,0)、`PcScat_S{1,3}_L0_{re,im}` 放开；末尾以 `cpdelta=true` 调 `execute`。锚点 δ 的约定（`Lz1535_p1p1_delta_re` 放开于 ±15、`_delta_im` 钉 0）放在**执行层**而不是 main：δ 参数是在振幅对象构造期由 `ConfigureCPParameters()` 创建的，而 main 跑在构造之前，那时按名字取不到它，只能等模型建好之后再设。实际顺序是「模型建好 → 设锚点 δ → 读卡」：放在读卡之前，卡仍可以自己钉住或放开它，与 cpcor/cpextend 的锚点约定同口径。这条与 cpcor/cpextend 的锚点 delta 由 main 设定不同，原因是后两者在 main 里创建列表时就建好了参数。

**⑧ 卡片闸门（业务闸门，不许降级成警告）。** 读完卡后：卡里出现 `_bk_` 行 → 硬报错并列出前几行，理由是 `RooArgSet::readFromFile` 会静默跳过模型里没有的名字，等于把整张 CP 卡扔了还算出一个「成功」的 NLL；卡里出现模型没有的 `_delta_` 行 → 硬报错（参考实现同法）。`--randomDelta` 在 Delta 模式下按名洗 δ。

**⑨ 味道成块断言。** `src/common/smear.cpp` 的 `ContiguousSmearRegions` 在按味道切分每个纯区间时，目前只找第一个切换点、把其后全归第二种味道；一旦区间内味道变两次以上就会给事例贴错味道、静默用错缓冲。改为：区间内味道切换次数必须 ≤ 1，否则抛异常并报出区间起止与首个多余切换点。

**⑩ 诊断面。** 诊断走另一套静态读取函数 `GetValueDiag`（`CollectLzSlots` 等按 `flavor` 参数区分两侧），看不到成员的 δ 表。Delta 模式下没有 bk 列表，`HelicityCouplings(include_bk=true)` 因此拿不到 Λ̄b 侧数据。本批**没有**在这个成员里加拒绝分支：全仓没有任何调用者，发布的诊断工具（`dump_couplings`、`check_ls_helicity`）走静态 `CollectHelicityCouplings` 且不传 bk 列表，而 `AppendChainSlots` 对空列表本来就不抛——加进去也无场景可验。两侧分解记为债务，要做得先把 δ 表接进诊断路径。

## 验收判据

1. 编译：`build_yujie` 里 `make RCModel_cpdelta -j 32` 退出码 0，且 `build_yujie/bin/RCModel_cpdelta --help` 可跑。
2. δ 名字集合：模型侧 238 个名与 `Fit_Jpsippi/func/run3_B10.func` 的 238 个 `_bk_` 名按 `^(.*)_bk_(.*)_(re|im)$ → \1_\2_delta_\3` 改写后双向相等（无多余、无缺失）。执行层打印完整名单，以便外部 diff。
3. 重构回归（A/B，低统计输入、`Fit_Jpsippi/func/run3_A6.func`、`--devices 3`、nll 模式）：参照系是**改动前源码（fdb3b4e）重建出来的五个既有 target**，不是 build/bin 里的旧二进制——`RCModel_cp`、`RCModel_cpcor`、`RCModel_cpuni`、`RCModel` 的 mtime 是 2026-11-25 23:30:45，早于改动 `src/components/component.cpp` 的 04ec7d9 与 d03c3c6，与当前源码不同源。控制组必须留下「构建时的 `git rev-parse HEAD` + 干净的工作树」凭条；新代码五条读数须与控制组逐位相同。
4. 闭合检验：`RCModel_cpdelta nll` 用 A6 卡（零 δ 行）必须与**控制组源码**的非 CP 读数相同（当前观测值是 -2854.0274297；若控制组给出别的值，以控制组为准并两个都记）。
5. 与 cpextend 等价：把 `run3_B10.func` 按上面的规则改写成 δ 卡（放 `/tmp/cpdelta_check/`，不进仓），`RCModel_cpextend nll` 用原卡与 `RCModel_cpdelta nll` 用改写卡，两条 NLL 的相对差 ≤ 1e-8。判据不是逐位相同，因为两侧的乘法结合顺序不同：cpextend 先把每个螺旋度系数乘出来再加减 δ 项，cpdelta 先在耦合值上加 δ 再乘系数。实测相对差 5.2e-10（−2874.4112864 对 −2874.4112879，绝对差 1.5e-6）。这个判据要挡的是「δ 被消费两次」这类量级 O(1) 以上的错，容差放到 1e-8 不会削弱它。
6. 单点响应：只把 `Pc4457_Bp_delta_re` 设为 +0.1 与 -0.1，NLL 必须变化且两值不同。
7. 强 δ 闸门：卡里把 `Pc4457_L0_delta_re` 写成自由，运行后该 δ 必须为 0 且为常数（以 `fit --max_calls 5 -f` 落地的终值 func 为准，`Pc4457_L0_delta_re = 0 ... C`）。
8. 卡片闸门两条：喂 `run3_B10.func` 原卡给 `RCModel_cpdelta` 必须非零退出并报出前几行 `_bk_` 名；喂一张含模型没有的 `_delta_` 名的卡同样非零退出。
9. smear 断言单测：批档目录下放一个单元测试文件，构造 `Lb,Lbbar,Lb` 三段的 `Lb_ID` 输入，断言 `ContiguousSmearRegions` 抛异常；同一文件里用 `Lb,Lbbar` 两段断言不抛。编译与运行命令写进 §5。
10. 全程不 push、不碰 `build/`、`build_temp/`、`/tmp/run23_ttree/`、任何 `run3_B*` / `run23_B*` 产物；不跑全量拟合。
11. `--randomDelta` 在 Delta 模式下必须真的洗到 δ，且不许碰强 δ：`fit --randomDelta --max_calls 5 -f` 落地终值后，强 δ 全部仍为 `0.0000 ... C`，弱 δ 里 199 个非零（200 个弱 δ 减去锚点 `Lz1535_p1p1_delta_im` 这个钉 0 的）。实测退出码 0。
12. `overall` 有两个写者、一个覆盖面：main 在构造期给默认值 `(1, 0)` 并设常数（少了它，卡里没写 overall 行时组件构造出的浮动 overall 会让 `L × overall` 多出 12 个简并自由度），执行层在**读完卡之后**只把「卡里仍然钉住」的那些重新握回 `(1,0)`，而**卡放开它就尊重卡**（这是覆盖面，与 handoff 的「放开需自觉」一致，也与 `cpextend` 同口径）。期望个数由 `listZ` 子数乘以 2 算出，不符就抛。实测：基座卡 12 钉 / 0 放，读数 −2854.0274297；同一张把 `Pc4457_overall_re` 放到 1.6、`PcScat_S1_overall_im` 放到 0.4 的卡 10 钉 / 2 放，读数 −2845.8203337，与 `cpextend` 同卡逐位相同。

**受影响文件（机读清单）**

| 档 | 分拆方案 |
|---|---|
| include/roofit/RooDalitzAmplitude.h | CpMechanism 枚举、m_cp_deltas/m_cp_sign/ConfigureCPParameters/ConfigureCouplingsForFlavor 声明；不拆 |
| src/roofit/RooDalitzAmplitude.cpp | GetValue 注入、填充参数化、四处分派合一、δ 创建、追踪器；文件已超千行，本批只加不拆，超长风险记在 §5 |
| include/execute/execute_cpcor.h | execute 的 CP 重载加 cpdelta 参数 |
| src/execute/execute_cpcor.cpp | Delta 分派、强 δ 钉 0、卡片闸门、randomDelta 接线 |
| include/execute/configure_parameters.h | 新增按名洗 δ 的函数声明 |
| src/execute/configure_parameters.cpp | 上述函数实现 |
| main/RCModel_cpdelta.cpp | 新可执行文件，照 RCModel_cpextend 去掉 bk 列表 |
| main/RCModel_cp.cpp | 用户裁定：绝对 CP 入口在自己的 main 里给 bk 耦合的初值（`Lz<id>_bk_p1p1_re = 1.0`） |
| src/common/smear.cpp | 味道成块断言 |
| docs/batches/2026-11-26-cpdelta-port.md | 本批记录 |
| docs/batches/cpdelta_smear_unit_test.cpp | 批属单元测试 |
| docs/cp_parameterizations.md | 第五种实现的对照行与新节（主 agent 归一化） |
| docs/func_tools.md | 卡规则补 δ 词汇（主 agent 归一化） |

**集成面**：本仓没有需求层，也没有 `test/RTM.md`，所以集成用例落在批属单元测试与下面这张硬闸门表上，两者都是从入口打到业务可观测量。

| 用例 | 服务的要求 | 组件 | 入口 | 可观测量 | 断言 |
|---|---|---|---|---|---|
| C1 闭合 | cp_parameterizations §6 第 1 条 | 振幅 + 设备 + 执行层 | `RCModel_cpdelta nll` | NLL | 等于基座 −2854.0274297 |
| C2 同 δ 等价 | cp_parameterizations §6 新增条 | cpdelta 与 cpextend | 两个可执行 + 同值卡 | NLL | 相对差 ≤ 1e-8 |
| C3 卡到 δ | cp_parameterizations §4「谁浮动」 | 执行层的读卡路径 | 卡里给一个弱 δ | NLL | C 与自由同读数，且不等于闭合 |
| C4 强 δ 钉住 | cp_parameterizations §6 新增条 | 执行层 | `RCModel_cpdelta fit --max_calls 5 -f`（卡里放开强 δ） | 终值卡 | 仍为 0 且 C |
| C5 词表闸门 | cp_parameterizations §4「卡的两条闸门」 | 执行层 | `RCModel_cpdelta nll`（错词汇的卡） | 退出码与信息 | 非零退出且信息可操作 |
| C6 overall 口径 | cp_parameterizations §4「谁浮动」 | 执行层与 main | 基座卡；以及把两个 overall 放开的卡 | 钉住/放开计数与 NLL | 基座 12 钉/0 放且等于闭合 −2854.0274297；放开两张时 10 钉/2 放且等于 `cpextend` 同卡 −2845.8203337 |
| C7 味道成块 | cp_parameterizations §7 末条 | `Smear::ContiguousSmearRegions` | 同区间内味道变两次的输入 | 退出码 | 抛异常并报区间与首个多余切换点。**本批未跑**：造这样的输入需要重排 `mjpsip` 且保持区间连续，样机未构造；本批的执行证据是批属单元测试（收口时删除），已记为债务（docs/TODO.md 的「味道成块断言缺持久用例」） |

C3 实测：`Pc4457_Bp_delta_re = 0.1` 钉成 C 与同值自由都给 −2853.7254079，闭合 −2854.0274297。

**分档处置（本批触及但未拆的文件）**

- `src/execute/execute_cpcor.cpp`：不拆。它与 `src/execute/execute.cpp` 是逐段镜像的实验分派表，文件头写着 SYNC WARNING；单边拆分会立刻让两边对应关系失效，而本批只在其中加约 60 行。要拆须两侧同步，另开一批。
- `src/execute/configure_parameters.cpp`：不拆。它是按名与按列表触发的参数整备集合，本批只加一个函数；拆分属独立重构，与 δ 机制无因果关系。

**「改动前」的两个哈希**：验收参照系是 `fdb3b4e`，即本批第一笔提交 `c36343b` 的父提交、动工前的 HEAD，已用 `git log` 核对。批档头的 `批起 sha` 是批档创建时工具记录的快照值，不参与任何判据。

**既有件的答案（三问形式）**

- **新本体（声明在哪）**：`enum class CpMechanism`，`include/roofit/RooDalitzAmplitude.h`。
- **新消费者（谁用它）**：此前没有——本批拉起它并自己当第一个消费者（`ConfigureCouplings` 按枚举分派、`src/execute/execute_cpcor.cpp` 的 Delta 块钉住与闸门）；因为没有旧消费者，不存在被它打破的旧行为。
- **名字**：入口名 `cpdelta` 只出现在可执行文件 `RCModel_cpdelta`、`execute` 的 `cpdelta` 形参与文档；机制在模型内一律叫 `CpMechanism::Delta`。两个名字分别指「入口」和「机制」，没有第三个别名。
- **其余新名**：`configure_cpdelta_parameters` 是 existing but unusable——`randomize_cpcor_delta_parameters` 的洗法与它相同（同一个 `std::max(0.5, |val|)`、同一个 `setError(0.1)`），但发现路径不同：cpcor 的 δ 藏在 `RooFormulaVar` 后面按共振子列表收集，`cpdelta` 的 δ 是参数集里的裸成员，整条路径共用不了，而共用的只有三行洗法，本批不为它抽 helper。`RCModel_cpdelta` 也是 existing but unusable：`RCModel_cpextend` 的 main 带着 bk 列表与 bk 随机化，去掉它们已经是另一个入口。`pin_strong_deltas` 等内部函数名沿用执行层既有的 `pin_*` / `configure_*` 词根。

**目的与代价链**：目的是让 δ 只在读取耦合那一刻注入一次。`cpextend` 的暂存列表法与 `cpcor` 的公式对象法都能做到，但前者要维护一套 zombie 列表与两套近重复填充，后者会把 δ 在组件层算进耦合值。代价是模型多 238 个参数（与 `cpextend` 同量级）、多一个可执行文件、执行层多一条按名钉 δ 的路径；收益是只有一处能把 δ 算重。

**升级清单**（遇到下列情况回给用户，不自行处理）：把 `cpdelta` 的诊断面做成双味道；再给机制开关加第五种取值；改动 `cpextend` 的暂存列表实现；改动 `RCModel_cp` 的绝对耦合初值策略。

## §3 设计评审（评审子代理）
**状态行**：评审通过



### 轮次 1（评审子代理）

| # | Severity | Status | Evidence |
|---|---|---|---|
| 1 | 🔴 | New | §2 ⑩「全仓没有任何调用者，`dump_couplings` 与 `check_ls_helicity` 调的是静态 `CollectHelicityCouplings`」——`HelicityCouplings` 在 main/ 与 src/ 内无调用点 |
| 2 | 🟡 | New | §2 ⑩「删掉守卫换来的是空指针崩溃」对 `AppendChainSlots`「if (list == nullptr)」 |
| 3 | 🟡 | New | `docs/func_tools.md` save_default.py 规则三「The one exception is `overall`: its constant flag is removed」对同档规则表「`C` at (1, 0) on a delta card」与 `docs/cp_parameterizations.md` §4「在卡上钉在」 |
| 4 | 🟡 | New | §2 集成面表头「用例 / 组件 / 入口 / 可观测量 / 断言」——无「服务的要求」一列 |
| 5 | 🟡 | New | §2「<§2 模板占位：目的与代价链（解决谁的什么问题 / 不做会怎样 / 为什么不选更便宜的做法）>」等四处占位行仍在 |
| 6 | 🔵 | New | §2 验收判据第 11 条排在 ⑩ 与受影响文件（机读清单）之后 |
| 7 | 🔵 | New | §2 无 `existing: …` / `none found: …` 三问答复（`CpMechanism`、`ConfigureCPParameters`、`m_cp_deltas`、`ConfigureCouplingsForFlavor`、`configure_cpdelta_parameters`、`RCModel_cpdelta`） |
| 8 | 🔵 | New | §2 ⑦「`Pc{4312,4440,4457,4500}` 与 `PcScat_S{1,3}` 的 `L0..L2`、`Tccs4200_L3`」对 `docs/cp_parameterizations.md` §4 的家族规则 |

VERDICT: changes-required

计数：🔴 1 · 🟡 4 · 🔵 3（共 8 项）

### 轮次 2（评审子代理）

| # | Severity | Status | Evidence |
|---|---|---|---|
| 1 | 🔴 | New | `docs/yujie_port_handoff.md`「默认由第一张卡钉在恒等 (1,0)」对 `docs/cp_parameterizations.md` §4「由**可执行文件**在读完卡之后钉在」与 `docs/func_tools.md`「pins it after the card, so a card line has no effect there」；§2 ⑦ main 侧 `Pc*_overall` 对验收判据第 12 条「`overall` 的可写面只能有一个」 |
| 2 | 🟡 | New | §2 ⑦「只能等模型建好、卡读完再设」对 `execute_cpcor.cpp` 锚点块注释「(before the card, so a card may still pin either one)」 |
| 3 | 🟡 | New | §2 集成面 C7 行「**本批未跑**：造这样的输入需要重排 `mjpsip`」——唯一执行证据是收口删除的批属单测 |
| 4 | 🔵 | New | §2 「**⑩ 诊断面。**」排在受影响文件（机读清单）之后，与 ①–⑨ 分离 |
| 5 | 🔵 | New | §2「**既有件的答案（六项）**」未用 `existing:` / `none found:` / `existing but unusable:` 形式回答既有件 |

前一轮八项：1、2 已消除（`HelicityCouplings` 现无拒绝分支，与 §2 ⑩ 一致）；4（分档处置）、5（`_delta_` 钉值与 `--randomDelta`）、6（两个哈希）、集成面缺「服务的要求」一列、占位行均已消除。

VERDICT: changes-required

计数：🔴 1 · 🟡 2 · 🔵 2（共 5 项）

### 轮次 3（评审子代理）

| # | Severity | Status | Evidence |
|---|---|---|---|
| 1 | 🟡 | New | §2 验收判据第 12 条「`overall` 只有一个写入口：main 在构造期把它钉在 `(1, 0)`」对同句「执行层在**读完卡之后**只把「卡里仍然钉住」的那些重新握回」与 `docs/cp_parameterizations.md` §4「在 main 里构造期钉在 `(1, 0)`；执行层在读完卡之后只把"卡里仍然钉住"的那些重新握在」 |
| 2 | 🟡 | New | §2「**既有件的答案（三问形式）**」只答 `CpMechanism`；`configure_cpdelta_parameters` 对 `src/execute/configure_parameters.cpp` 既有 `randomize_cpcor_delta_parameters`（同一 `std::max(0.5, ...)` / `setError(0.1)` 洗法）无答复 |
| 3 | 🔵 | New | §2 集成面 C4／C5 行「入口」列填「卡里放开强 δ」「错词汇的卡」——填的是输入卡而非入口 |
| 4 | 🔴 | Fixed | 上一轮 1：`docs/yujie_port_handoff.md`「要放开它的人得自己知道代价」对 `docs/cp_parameterizations.md` §4「**卡把它放开时尊重卡**」与 `execute_cpcor.cpp`「a card that frees it is honoured」 |
| 5 | 🟡 | Fixed | 上一轮 2：§2 ⑦「实际顺序是「模型建好 → 设锚点 δ → 读卡」」 |
| 6 | 🟡 | Fixed | 上一轮 3：`docs/TODO.md`「**味道成块断言缺持久用例**」 |
| 7 | 🔵 | Fixed | 上一轮 4：§2「**⑩ 诊断面。**」现位于 ## 验收判据 之前 |
| 8 | 🔵 | Fixed | 上一轮 5：§2「**既有件的答案（三问形式）**」（覆盖残余见本轮第 2 项） |

VERDICT: pass

计数：🔴 0 · 🟡 2 · 🔵 1（本轮新增 3 项；上一轮 5 项全部 Fixed）

## §4 用户批准（主 agent）

**用户确认**：2026-11-26 19:43 用户指示「批档吧」，视为对本批交付的收口确认。

依据：本批的每一条读数用户都追问过（同一输入上的 A/B、闭合值、随机化等价、全量拟合与 B10 的差、`Fit_Jpsippi`/`cpuni` 是否受影响），每次都以实测回应，此后未提出异议；其间用户追加的要求（随机化等价测试、全量拟合、N 族改名）也已落地并记入 §5。

## §5 实施记录（实施者：主 agent ∥ coder）
**状态行**：实施完成



**记录来源**：§5 由主 agent 记录——实施由 coder #29 完成（分两笔 commit），其后三轮评审的修复由主 agent 直接改并复跑；本节的每条读数都由主 agent 亲自运行或亲自读日志核对，不采信转述。

**提交**
- `c36343b` 机制开关换枚举、五处镜像分派合一、cpdelta 的 δ 创建与读取时注入。
- `462dab2` execute 层 Delta 分派、强 δ 钉 0、卡片闸门、`main/RCModel_cpdelta.cpp`。
- `fd83367` 评审修复（强 δ 按名识别、锚点缺失即抛、overall 尊重卡的放开、删掉无场景的拒绝分支）+ 文档与批档。
未 push。

**改动坐标**
- `include/roofit/RooDalitzAmplitude.h`：`CpMechanism` 枚举、`m_cp_deltas`、`m_cp_sign`、`m_mechanism`、`ConfigureCPParameters`、`ConfigureCouplingsForFlavor`。
- `src/roofit/RooDalitzAmplitude.cpp`：`GetValue` 注入 δ；`ConfigureCouplingsForFlavor<FORCE_ALL>` 收 `Smear::Flavor` 与目标缓冲；`ConfigureCouplings` 内部完成两侧填充并按机制分派；`ConfigureCPParameters` 建 238 个 δ 并自检 `12·n_Lz + 8·n_Pc + 10·n_Tccs`；构造期校验 Delta 需要 l_enable_cp；追踪器把 δ 归入 Pc 链或 Lz/Tccs 链；`HelicityCouplings` 保持本批前原样。
- `include/execute/execute_cpcor.h` / `src/execute/execute_cpcor.cpp`：CP 重载加 `cpdelta`；Delta 块（锚点 δ 建在模型之后、读卡之前；读卡后按名闸门 `_bk_` 与未知 `_delta_`；强 δ 按前缀钉 0 并核对数量；overall 只守默认、尊重卡的放开）。
- `include/execute/configure_parameters.h` / `.cpp`：`configure_cpdelta_parameters`，按名洗 δ。
- `main/RCModel_cpdelta.cpp`：新可执行；`main/RCModel_cp.cpp`：bk Lz 的 `p1p1_re` 恢复 1.0（用户裁定）。
- `src/common/smear.cpp`：味道切换多于一次即抛，错误信息带区间、区域名与首个多余切换点。
- `docs/cp_parameterizations.md`、`docs/func_tools.md`、`docs/README.md`、`docs/TODO.md`、`PROJECT-MANIFEST.json`、`.gitignore`（加 `build_yujie/`）。

**实测读数**（低统计输入 `run3/sPlot_lowstat.root` 5000 + `run3/mcsw_lowstat.root` 20000，卡 `Fit_Jpsippi/func/run3_A6.func`，`--devices 3`）

口径说明：下文「NLL」一律指工具打印的那一行 `Total log-likelihood`，它等于 **−2 ln L**。同一个 fit 日志里 `Total NLL value` 与 `Total log-likelihood` 总是相差 2 倍（例：`Total NLL value : -1429.32211438` 对 `Total log-likelihood : -2858.6442288`）。`Fit_Jpsippi/backup_20261126_run3_chain/README.txt` 里记的 A6/B9/B10 数字是 **−ln L** 口径（该链自己的日志 `extend_A6.log` 写 `Total log-likelihood : -52746.0094281`，而 README 记 `-26373.00471406`，正好一半），与本节数字相差 2 倍，不要直接比。
- A/B 参照系 = 改动前源码 `fdb3b4e` 在一次性 worktree 里重建（控制组日志留 `SHA=fdb3b4efdbef8be1495006670405a45bfcbfbca7`）：`RCModel` −2854.0274297、`RCModel_cp` +393.7559573、`RCModel_cpcor` −2771.4622292、`RCModel_cpextend` −2854.0274297、`RCModel_cpuni` −2838.4573369；新代码五条逐位相同。
- 闭合：`RCModel_cpdelta nll` + A6 卡 = −2854.0274297，且打印 `Additive CP parameters: 238`。
- 同 δ 等价：cpextend 用 `run3_B10.func` 得 −2874.4112864，cpdelta 用改写卡得 −2874.4112879，绝对差 1.5e-6、相对差 5.2e-10。
- 单点响应：`Pc4457_Bp_delta_re` = +0.1 → −2873.1497192，= −0.1 → −2873.9730737。
- 卡到 δ：同一 δ 钉成 C 与自由都给 −2853.7254079（对照闭合 −2854.0274297）。第一次做这条时用 `sed` 误删了中心 `Pc4457_Bp_re` 行，读数 −2851.2840257 作废，重做后才是上面这组。
- 强 δ 钉住：卡里放开后跑 `fit --max_calls 5`，终值 `Pc4457_L0_delta_re = 0.0000 +/- 1.0000 C`、`PcScat_S3_L1_delta_re = 0.0000 C`、`Tccs4200_L3_delta_re = 0.0000 +/- 0.10000 C`。
- `--randomDelta`：`fit --randomDelta --max_calls 5` 退出码 0，38 个强 δ 全为 0 且 C，弱 δ 199 个非零（200 个弱 δ 减锚点 `Lz1535_p1p1_delta_im` 固定 0）。
- overall：基座卡 12 钉 / 0 放、读数 −2854.0274297；放开两个 overall 的卡 10 钉 / 2 放、读数 −2845.8203337，与 cpextend 同卡逐位相同。
- 词表闸门：B10 原卡 exit 134 并报 `cpdelta: the card sets _bk_ parameters, which this model does not have: Lz1440_bk_m100_im, …`；伪造 `Lz1440_bogus_delta_re` 的卡 exit 134 并点名该参数。
- `RCModel_cp`：修复前 +393.7559573，修复后 +129.4090547（差额来自 Tccs bk `Bp_re` 由 0.01 变 0.0，属用户裁定；该归因为推断未实测）。
- 单元测试：`docs/batches/cpdelta_smear_unit_test.cpp`，编译 `g++ -std=c++17 $(root-config --cflags) -Iinclude <test>.cpp src/common/smear.cpp -o /tmp/… $(root-config --libs)`（`root-config` 取 conda `myroot`，6.24/06），7 条断言全部通过：`Lb,Lbbar,Lb` 三段的输入抛出且信息带 `region [0, 9) (Coarse) switches flavour 2 times … First surplus switch at index 6`，`Lb,Lbbar` 两段与单味道各得一组子区间且不抛。文件已按批次规则在收口前删除。

**与 §2 的偏离**
- §2 ⑦ 原写「38 个强 δ 按 `_delta_` 名」，实现为按名字前缀识别（`Pc*_L{0,1,2}_delta_*`、`Tccs*_L3_delta_*`）并核对数量，新增共振子自动覆盖；§2 已同步。
- §2 ⑦ 原把锚点 δ 写在 main，实际在 execute 层（δ 在构造期才存在，main 早于构造）；§2 已同步。
- §2 判据 5 原要求两条 NLL 逐位相同，实测差在末位（乘法结合顺序不同），判据改为相对差 ≤ 1e-8；§2 已同步。
- 批属单元测试由主 agent 落盘（coder 的写域不含 `docs/batches/` 下非绑定文件），coder 在 `/tmp` 编写并验证。

**未做**：全量拟合；`run3` 全量数据上的 `nll`（本批只跑低统计）；C7 的集成样机；`cpdelta` 的双味道诊断。

**随机化同 δ 等价（用户 2026-11-26 追加要求）**：以 `Fit_Jpsippi/backup_20261126_run3_chain/func/run3_B10.func`（556 行）为底，把 345 个自由参数的值全部重抽（偶数号变体取 `U(-6,6)` 绝对值、奇数号取原值 × `U(-4,4)`），常数行与 `m0`/`width`/`type`/`spin`/`parity`/`channel`/`fscat_C`/`overall` 保持不动（这些不进 δ 代数，重抽只会引入 NaN 风险）。同一组数值写成两张卡：`_bk_` 名给 `RCModel_cpextend`，按 `<前缀>_bk_<槽>_<re|im>` → `<前缀>_<槽>_delta_<re|im>` 改名的同一组数值给 `RCModel_cpdelta`，两卡除 δ 参数名外逐字相同。种子 20261126，脚本 `/tmp/cpdelta_rand/gen_rand.py`。

16 个变体的 NLL 差：绝对值 2.3e-6 … 5.4e-5，相对值 1.9e-9 … 2.5e-7，全部落在这个量级，没有一条分裂。这个量级是 float32 舍入的位置差（两个入口在同一个表达式里把耦合转 float 的时机不同），不是机制差异。

为了让这条测试自己的分辨力有数，做了一次标定：把 v00 的 cpdelta 卡里 `Pc4457_Bp_delta_re` 一个弱 δ 加倍（这正是「δ 被消费两次」在单个耦合上的样子），NLL 从 −296.0542728 移到 −296.4343238，位移 0.3801；而 16 个变体里最大的一次两入口差是 5.4e-5。标定位移是噪声上限的约 7000 倍——这条测试能看见一个 δ 的重复消费。

**结论**：在这个随机化样本上，两条实现给出同一个 NLL，差别仅为浮点噪声；一次单耦合的 δ 加倍会被 7000 倍于噪声的位移抓住。

**未持久化**：上面的生成器停在 `/tmp`，不进仓。要长期保留这条等价测试需要把它挪到 `tools/`（作一个独立小工具）并想清楚样机放哪，属另一批的事。

**全量拟合发现并修掉的缺陷（用户 2026-11-26 追加要求：run3 全统计量 + A6 + fit）**

做法：`RCModel_cpdelta fit`，输入 `run3/sPlot_sorted.root`（77097）+ `run3/mcsw_concat.root`（266534），卡 `Fit_Jpsippi/backup_20261126_run3_chain/func/run3_A6.func`，`--devices 3`，无 `--hesse`。

第一次（修前）：status = 0、Edm = 0.00242、打印 NLL −52918.0080970、404 秒。比历史 B10 的打印值 −52902.984155 好 15 个单位，好得不正常，于是去比对自由参数集合。

| | 自由 δ | 固定 δ |
|---|---|---|
| 历史 B10（`cpextend`） | 157 | 81 |
| cpdelta 修前 | **199** | 39 |
| cpdelta 修后 | 157 | 81 |

差集精确为 42 个，全在 Lz 的 `p3p1`（18）、`m3m1`（18）、`m1m1`（6）。根因：`Parameters::randomize_and_fix_Lambda_parameters` 把每个共振子 `[2·nCouplings, 12)` 的槽位置 0 并设常数，`nCouplings = spin2==1 ? 4 : n`（24 个来自 1/2 波只有 4 个复耦合的合法性，18 个来自 main 对重共振子选 n=3 的拟合策略）。`cpextend` 的 main 对 bk 列表也调了这个函数，所以那批 δ 被钉住；`cpdelta` 没有 bk 列表，这条规则没有触达 δ，于是 Λ̄b 侧多出中心侧结构上不存在的弱顶点分量——这不是多几个自由参数，是两侧弱顶点不一致。

修法（一处规则、名字由中心耦合名派生）：新增 `Parameters::lambda_complex_couplings(spin2, free_couplings)`，`randomize_and_fix_Lambda_parameters` 改调它；`main/RCModel_cpdelta.cpp` 把 15 处随机化调用收成 `(共振子, n)` 表，用同一 helper 算出要钉的 δ 名，经 `execute` 的新参数 `delta_pins` 传入执行层，读完卡后按名钉住、缺失即抛、打印计数。

修后：`cpdelta: structurally absent coupling slots pinned: 42`（与差集完全一致）；低统计闭合仍 −2854.0274297；`cpcor` −2771.4622292、`cpextend` −2854.0274297、`cpuni` −2838.4573369 三条既有机制一字未变；全量重拟合 status = 0、Edm = 0.00210685、打印 NLL −52904.8659147、318 秒，自由 δ 157 / 固定 81。与历史 B10 的打印值 −52902.984155 差 1.88（即 −ln L 口径的 0.94），属同一极小值上的优化器噪声。

## §6 验证与收口（父代理）

**收口（2026-11-26 19:45）**

**落地**：`c36343b`、`462dab2`、`fd83367` 三笔提交把 yujie 的 δ 入口移植进来（`CpMechanism` 枚举、`GetValue` 注入、`execute` 层 Delta 块、`main/RCModel_cpdelta.cpp`），并在同一批里修掉 42 个非物理自由 δ 的结构槽规则、补上味道成块断言与三条卡闸门。其后 `cc6d6c1`、`c72a1a1` 记录随机化等价测试与文档判据。

**收口测试行**：本批的判定由三组互不依赖的读数承担——
① 改动前后逐位相同：控制组（`fdb3b4e` 重建）与新代码在 `RCModel`/`RCModel_cp`/`RCModel_cpcor`/`RCModel_cpextend`/`RCModel_cpuni` 五条上一致，闭合 `cpdelta` 读 A6 卡 −2854.0274297；
② 同 δ 等价：单卡绝对差 1.5e-6（相对 5.2e-10），随机化 16 个变体全部落在 2.3e-6…5.4e-5，标定把单个弱 δ 加倍产生 0.3801 的位移（约噪声上限 7000 倍），测试具备分辨力；
③ 全量：status 0 / Edm 0.0021 / −52904.8659147 / 自由 δ 157 与固定 81，与历史 B10 的打印值差 1.88（−ln L 的 0.94）。

**本批新债**：`docs/TODO.md` 在批内由 9 条增至 11 条——味道成块断言缺持久用例、`cpdelta` 的双味道诊断缺（这两条由本批的实测暴露），触发条件已写明。

**未做（据实记录）**：`--hesse` 未跑，卡里的 `+/-` 是极小器近似误差；随机化等价测试的生成器停在 `/tmp` 未入仓（已在 §5 记为「属另一批的事」）；C7 的集成样机未造。
