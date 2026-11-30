# 拟合流水线规范化（草案）

> 状态：**草案，讨论中**。toy 统计误差一节已有独立落地实现（`statistical/`），其余子命令仍是设计。
> 定稿后实现落在 `tools/pipeline/` 与 `config/*.yaml`。

## 1. 目标

把以下四件事从"手工操作 + 靠记忆"变成"一条命令 + 自解释的产物目录"：

| 流程 | 现在 | 痛点 |
|---|---|---|
| ① 实际数据多次拟合，取 NLL 最深 | `Fit_*/Snakefile` 的 `multi` / `multi2`；`scramble/run_fits_rolls.sh` + `pick_best.py` | 种子 `random.randint(1000,9999)` 不可复现；产物名带时间戳；无汇总表 |
| ② null test（显著度测量） | 手工复制 func、手动加 `C` 改成固定 | 半年后无法还原"这条拟合对应哪个假设" |
| ③ 生成 toy | `scramble/scramble_flavor.py`、`scramble_toy/make_lbcopy.py`、`scramble_toy/accept_reject.py` | 参数写在脚本、路径写死 |
| ④ 拟合 toy、算统计误差 | `scramble_toy/run_fits*.sh` + `scramble/run_fraction_cp.py` | 无汇总、无失败记账 |

## 2. 现状依据（已核实的代码位置）

- 多轮拟合：`Fit_Jpsippi/Snakefile:129-450`（`multi`，round0 → 每轮 4 个并行 → 从最优重播种 → 取链上最优）；`Fit_Jpsippi/Snakefile:453-500`（`multi2`，`N_INITS = 8` 个独立初值按 NLL 取最优）。
- 收敛判据：`Fit_Jpsippi/scripts/check_converge.py`，从日志抽 `converged / reason / nll / edm / ncalls / status / n_attempts`；判据是 `Valid minimum` / `Edm is above max` / `Invalid Minimum`。
- 选优：`scramble/pick_best.py` 用正则 `Total NLL value` + `Valid minimum - status=` 逐日志解析。
- 批量调度：`scramble/run_fits_rolls.sh`（20 数据集 × 5 roll，`--devices` 按 `i % N_GPUS` 轮转）。
- 收敛/随机化开关写在各 `Fit_*/Snakefile` 顶部，五个模型目录各一份拷贝。
- 集群提交脚本（`syracuse/submit_*.sh`）里的路径已过期（`/home/dtou01/...`、`cuda-11.6`、`root_24`），与当前环境不符。

## 3. 目录与配置

```
config/pipeline.yaml          # 唯一参数来源
config/hypotheses.yaml        # null test 的假设表
tools/pipeline/
    run.py                    # CLI
    fit_worker.py             # 单次拟合：拼命令 → 跑 → 解析日志
    select.py                 # 按 NLL 选优（判据同 check_converge.py）
    make_hypothesis.py        # 由 base func 生成派生 func
    toys.py                   # 包装三种 toy 生成
    report.py                 # 汇总表
runs/<日期>-<tag>/
    manifest.json             # 配置快照 + git 提交 + exe sha256 + 全部种子
    fits/{logs,func,fitresults,history}/
    fits/summary.csv  fits/best.func
    hypotheses/<name>/{hypothesis.json,input.func,fits/,result.json}
    toys/{toydata,weights}/  toys/summary.csv
    toyfits/{logs,func,fitresults}/  toyfits/summary.csv
    report.md                 # 自动生成的总表
```

`manifest.json` 至少含：exe 路径与 sha256、git 提交、数据集路径与 mtime、配置全文、种子列表、起止时间、主机名。

## 4. 子命令

```bash
./tools/pipeline/run.py fits    -c config/pipeline.yaml --tries 10
./tools/pipeline/run.py hypo    -c config/pipeline.yaml -n no_Pc4457
./tools/pipeline/run.py toys    -c config/pipeline.yaml --from best
./tools/pipeline/run.py toyfits -c config/pipeline.yaml
./tools/pipeline/run.py report  runs/<tag>
```

**默认链路**：`fits` 收尾把"NLL 最深且收敛"的卡写成 `fits/best.func`；`toys` 不带 `--from` 就读它，`hypo` 的 `base: best` 也读它。于是**生成点、null 起点、toy 生成点三者自动一致**，不需要手传路径。

### 4.1 `fits`（对应 `multi2` / `multi`）

- 两种策略：`--tries N`（N 个独立随机初值，取 NLL 最深）与 `--rounds R --per-round K`（每轮从上一轮最优重播种，连续一轮无改善即停）。
- 种子 = `base_seed + index`，写进 manifest，**同一条命令重跑得到同一批初值**。
- 产物名 `attempt_03.func`，不再用时间戳。
- 汇总行：`attempt, seed, nll, edm, status, ncalls, wall_time, exit_code, converged`。

### 4.2 `hypo`（null test，显著度）

假设写在 `config/hypotheses.yaml`：

```yaml
hypotheses:
  no_Pc4457:
    base: best
    zero: ["Pc4457_*"]
  no_PcScat:
    base: best
    zero: ["PcScat_S1_*", "PcScat_S3_*"]
```

产出目录自解释：

- `input.func`：由 base 派生的卡，首行固定写 `# derived from <base> (sha256=...) by hypothesis "<name>": zero + const <patterns>`；**派生卡永不手改，改了就是新假设**。
- `hypothesis.json`：假设原文、解析出的参数清单、base 的 sha256、时间、git 提交。
- `result.json`：`nll_free`、`nll_null`、`delta_nll`、`dof`、`z`、所用统计约定（见 §5.3）。

现有可复用的实现：`python/convert_func_for_fixed_Pcc.py`（按正则把 Pc 参数改成固定）、`python/unset_constants.py`（用参考卡解冻）。新工具只做"按假设解析 + 记账"，拼接这些已有逻辑。

### 4.3 `toys` / `toyfits`（统计误差的主来源）

- 三种 toy 生成模式（对应 `scramble/` 与 `scramble_toy/` 现成脚本）：
  1. 打乱电荷：`scramble/scramble_flavor.py`（数据 20 种子 + `scramble_mc_flavor.py` 打乱 MC 归一化样本）
  2. Lb 事例赋假电荷：`scramble_toy/make_lbcopy.py`（`LB_ID ±5122`，事例数 ×2）
  3. 拒绝采样生成：`RCModel_* weights` 产 amp2 → `scramble_toy/accept_reject.py`（按 mjpsip 组 + flavor 排序输出 DTree）
- 每条 toy 用**与数据拟合相同的配置**重拟合（含多起点策略），失败率必须记账。
- 统计量：fit fraction 与 $A_{CP}$ 的 toy 分布 → 报 rms 与 68% 区间，两者差别大说明分布偏。
- 现成实现：`scramble/run_fraction_cp.py`（现算权重、算完即删，峰值 ~200 MB）、`Fit_cp/calculate_fit_fraction_cp_latex.py`。
- 已落地的独立实例：`statistical/`（生成点、每 toy 多起点选优、fit fraction 与 $A_{CP}$ 汇总、协方差与偏差检查）。
  它按本节的口径实现，但不依赖本节规划的 `tools/pipeline/`；用法与已知近似见 `statistical/README.md`。

## 5. 统计方法决策（记录理由，避免以后重炒）

### 5.1 为什么不用协方差矩阵抽样来定 fit fraction / A_CP 的误差

其他分波分析常用"协方差抽样"，但前提是参数少（<50）且矩阵良态。本仓库实测：

| 事实 | 数值 | 含义 |
|---|---|---|
| `hessian_cov_status` | 2（被强制正定） | 原始二阶导非正定 |
| 条件数 | ~2×10⁴ | 近退化方向存在 |
| VIF = diag(C)·diag(H)：中位数 / 最大 | 4.1 / 11 | 参数间强关联，抽样点会沿退化方向跑很远 |
| 自由参数数 | 154 / 201（不同模型） | 维度远大于文献里的几十个 |

结论：协方差抽样得到的"分布"不是似然，误差既非保守也非精确。

### 5.2 MINOS 不能替代协方差

- `MnMinos` 的定义就是 "asymmetric errors"（`Minuit2/MnMinos.h` 类注释），返回 `std::pair<double,double>`。
- `MinosError` 只有 `Lower()` / `Upper()`（`Minuit2/MinosError.h:53-59`），没有矩阵。
- RooFit 把结果写进参数的非对称误差：`RooRealVar::setAsymError` / `getAsymErrorLo/Hi`（`RooRealVar.h:64-68`）；`RooFitResult` 里没有 minos 字段。
- 反过来，MINOS **消费**协方差：搜索方向与步长来自 Hesse 误差（`MinosError::Lower()` 里 `LowerState().Error(Parameter()) * (1. + fLower.Value())`）。

因此：单参数误差 MINOS 最稳；**派生量（fit fraction、$A_{CP}$）需要联合信息，只能靠 Hessian、二维轮廓或重采样**。

### 5.3 显著度的统计约定

- 单参数：$\Delta\mathrm{NLL} = \mathrm{NLL}_{\rm null} - \mathrm{NLL}_{\rm free}$，$Z = \sqrt{2\Delta\mathrm{NLL}}$（Wilks，1 dof）。
- 多个参数同时钉零：用 $\chi^2$ 尾概率，自由度 = 钉住的独立参数数；**不能**把 $\sqrt{2\Delta\mathrm{NLL}}$ 当多 dof 的 $Z$。
- 边界情形：把复耦合的实部/虚部钉零时参数本可正可负，Wilks 适用；若钉的是**模**（钉零后相位不可定义），要用 Chernoff 的保守版本。`result.json` 必须写明用了哪一种。
- null 与 free 两侧都要走同一套多起点取最优，否则 $\Delta\mathrm{NLL}$ 里混进收敛差异，显著度被高估。

## 6. 待定问题

1. 假设的写法：通配符（`Pc4457_*`）够用，还是要结构化的"共振子 + 螺旋度"表达？
2. null 拟合是否也走多起点取最优（推荐是，代价是时长成倍）？
3. toy 统计误差的样本量 $N$：$\sigma$ 的相对精度约 $1/\sqrt{2(N-1)}$（$N=10$ → 24%，$N=50$ → 10%，$N=100$ → 7%）与现有单条 2.5–72 分钟的耗时权衡。
4. v1 是否只做"本机 GPU 列表"，把 HTCondor 提交器留到 v2？
5. `tools/pipeline/` 与 `config/*.yaml` 的命名是否可接受（仓库已有 `tools/func/`）。

## 7. 变更记录

| 日期 | 内容 |
|---|---|
| 2026-11-16 | 初版草案：记录四流程现状、目录/配置设计、子命令接口、统计方法决策（协方差抽样为何不适用、MINOS 无协方差、显著度约定）与 5 条待定问题 |
| 2026-11-26 | toy 统计误差先以 `statistical/` 独立落地（生成点、多起点选优、fit fraction 与 $A_{CP}$ 汇总）；`fits` / `hypo` / 统一 CLI 仍未实现 |
