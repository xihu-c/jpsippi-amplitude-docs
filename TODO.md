# 台账

本仓的待办单一入口。格式固定（解析器按此读取，改格式会导致条目静默丢失）：
`##` 分组、组标题内声明 `（N 条）`、每条以 `- [ ] ` 开头、技术条目带 `触发=`。

## 技术待办（12 条）

- [ ] **cpdelta 是否需要强顶点公共复因子 A·e^{iφ}** —— 用户 2026-11-26 提及的物理情形（L̄0,1,2 = L0,1,2·A·e^{iφ}），**未定、未设计**，本仓现有写法没有任何对应实现。触发=认账不排期

- [ ] **味道成块断言缺持久用例** —— `Smear::ContiguousSmearRegions` 的“同区间内味道最多一次切换”现在是硬抛异常，但唯一执行过它的证据是批次属单元测试（按规矩随批档一起删除）。造一个能触发它的输入需要重排 `mjpsip` 并保持区间连续，样机尚未构造。触发=下次需要长期保留这条断言的可重跑证据时

- [ ] **cpdelta 的诊断面缺双味道** —— `cpdelta` 只有一套列表，δ 表是振幅对象的成员状态，而发布的诊断工具（`dump_couplings`、`check_ls_helicity`）走静态 `CollectHelicityCouplings`，只报 Lb 侧。成员 `HelicityCouplings(include_bk = true)` 与 `include_bk = false` 在全仓都没有任何调用者，`cpdelta` 下它拿不到 Λ̄b 侧数据。触发=下次需要在 cpdelta 下导出两侧耦合，或决定删掉这条成员诊断时

- [ ] **bk 构件没有 as_delta 开关，绝对 CP 靠 main 显式设值** —— `create_lambda_component_bk` 与 `create_Tccs_component_bk` 的耦合初值按 δ 词汇建在 0，而只有 `create_Pc_component_bk` / `create_Pc_scatter_bk` 带 `as_delta` 参数。`RCModel_cp` 装的是绝对耦合，只能在 `main/legacy/RCModel_cp.cpp` 里把 `N<id>_bk_p1p1_re` 置 1.0 补回来；同一模式对 Tccs 的 `Bp_re`（原 0.01、现 0.0）没有补。触发=下次改动绝对 CP 或 bk 构件时

- [ ] **CP 耦合膨胀** —— CP 约束下参数随共振子数量线性膨胀，一直未找到可靠解法。cpcor 把每个耦合拆成 central 与 delta（Lb 侧 central+delta、bk 侧 central−delta）；cpextend 让 Lb 与 bk 两侧各自独立取参。两者都使 bk 侧多出约 280 个实参数，拟合不稳定、难收敛。候选方向：每共振子只引入一个公共复系数（cpuni 思路），使 bk 侧额外参数降到 44 量级。触发=cpuni 实现并跑通后复盘该问题是否仍存在

- [ ] **docs/physics 文档归并与纠错** —— `docs/physics/` 下 18 个 md 内容驳杂：部分针对旧版拟合工具、部分物理描述有误、部分措辞与当前版本不符，另有重复稿（`amplitude-parameters copy.md` 与 `amplitude-parameters.md` 内容相同，k-matrix 系列有 4 个版本共存）。需去重归并、改正错误、按当前版本改写措辞。触发=cpuni 批次收口后。**2026-11-01 进展**：`amplitude-parameters.md` 已按旧版代码（`/nishome/huxf/disk402/Lb2JpsiPPi-pc/lb2jpsipk_run12_aman`）纠错完成（BW 归一化因子、PDG $n_a$ 相似变换、删去两条不成立的断言、补“数据准备”节）；重复稿 `amplitude-parameters copy.md` 已删除；适配当前版本的 `amplitude-parameters-june2026.md` 已写出（以旧稿为底改名 + K-matrix 代码实现小节按新文档重写）。改写时**删掉了当前版本已无对应物的四处机制**，此处留档：① `NStar_flatteFloating.h` 变体（Flatté 两道比例浮动，靠 `FLOAT_FLATTE` 宏）—— 现为编译期常数 `Constant::Default::Nst1535_flatte_gammasq = 0.5128`；② `cuda_configure_Pc_KMatrix` 的 `ik` 编号 + “`listZ` 先共振后非共振”手工顺序警告 —— 现为 `KMatrix::get_spin_parity_index` + 初始化时上传的 `Pc_pole_offsets`；③ `filldlz` 的 6 项硬编码 $d$ 函数循环 —— 现为 `FillAngleAmplitudes` + 通用 `Wigner::dfun`；④ `host_store_fx` / `h_paraList` / `Jpsihh_dlz` / `d_float_pp*` 的事例传输通道 —— 现为 `JpsipKView` + `__constant__ char parameter_data`

- [ ] **3/2⁻ 非共振态 $J/\psi p$ 的 LS 取值待核实** —— 旧稿曾断言“3/2⁻ 的 $J/\psi p$ 非共振态 LS 只能取 $S=3/2$, $L=0$，现有的拟合结果肯定是错的”。该断言当时未获证实，已从文档删去。待确认：该非共振态的 LS 组合是否确实唯一，以及代码与现有拟合结果对它的处理是否正确。触发=下次动非共振态（PcScat）拟合时

- [ ] **画图脚本缺失** —— `Fit_cpuni/Snakefile` 与 `Fit_Jpsippi/Snakefile` 的 `draw` 规则都调用 `python resonanceplot_cp.py`，但 `Fit_cpuni/` 下没有任何 `resonanceplot*`，`Fit_Jpsippi/` 下只有 `resonanceplot.py`。从这两个目录直接跑 `snakemake draw` 会找不到脚本。触发=下次需要从这两个目录出图时

- [ ] **参数块无长度校验** —— `__constant__ char parameter_data[8192]`（`include/device/constant_memory.cuh:10`）与 `AmplitudeParameters::get_size(...)`（`include/amplitude/parameters.h:55-76`）之间没有 $\le 8192$ 的检查；`set_paraList` 按主机侧 buffer 长度直接 `cudaMemcpyToSymbolAsync`（`src/device/functions.cu:78-91`）。参数多到超限时不会报错，只会越界写。触发=下一次给模型加共振子/耦合时

- [ ] **cpcor 的 PcScat 变体缺 overall** —— `create_Pc_scatter_bk_cpcor` 用 `central ± delta` 参数化，没有 per-channel 的 overall 因子；`create_Jpsip_nonresonant`（Lb 侧）与 `create_Pc_scatter_bk`（cp 的 bk 侧）都已加上，唯独 cpcor 这条没加。加之前要先决定它与 delta 机制怎么共存——overall 与 delta 都在描述“相对 Lb 的偏离”，直接叠加会重复计数。触发=下次维护 cpcor 模型时

- [ ] **cp_uni 缺少收敛拟合的基线结果** —— 结构与零假设已验证（`RCModel_cpuni` 与 `RCModel` 的 nll 逐位相等），但从 U=1 起跑收敛后 U 全部停在 1 附近、误差仅 1.5e-4；从 U=1.2 起跑可收敛到 1.0121±0.033。尚未跑一条带 `--randomLs --randomPc --randomZcs --largeRandom` 的完整拟合，因此“数据对 CP 破坏的约束有多强”还没有答案。另需确认 U 与 Lb 耦合之间是否存在简并。触发=需要给出 CP 破坏的统计结论时

- [ ] **docs/ai/design/cp_uni.md §5 验证表与当前基线脱节** —— §5.1–§5.4 记录的 −3959.28 等数字来自 2026-10-22 的旧 `new_default_initial.func`；当前 func（PcScat 取外部测量值且全固定）的基线是 −3333.81。§5.5/§5.6 已注明这一区别，§5.1–§5.4 尚未补注，读者容易混用。触发=下次更新该文档时
