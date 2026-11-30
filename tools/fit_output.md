# 拟合输出文件格式

> 状态：已实现。Hessian / 协方差矩阵随 `-r/--result` 一起写盘，五个 exe 共用同一段代码。

本文只讲**拟合输出文件里有什么**。怎么跑拟合见 `docs/physics/amplitude-parameters-june2026.md`（编译运行一节）。

## 1. 两个输出路径

`RCModel* fit` 有两个可选的输出路径，都在 `src/execute/fit.cpp` 的 `run_minimizer()` 里写：

| 选项 | 内容 | 写入函数 |
|---|---|---|
| `-r` / `--result` | 拟合结果（`RooFitResult` + 二阶导矩阵） | `run_minimizer()` 写结果，`store_second_derivatives()` 写二阶导 |
| `-h` / `--history` | 逐步的梯度/二阶导对角分量历史 | `store_fit_history()` |

路径留空即跳过该文件的写入。两者互不依赖。

## 2. `-r` 结果文件的对象

| 对象名 | 类型 | 内容 |
|---|---|---|
| `fitresults` | `RooFitResult` | 拟合结果本身：参数终值、协方差、状态码 |
| `hessian` | `TMatrixDSym` | 二阶导矩阵，由 `ROOT::Math::Minimizer::GetHessianMatrix()` 原样输出 |
| `covariance` | `TMatrixDSym` | Minuit 保存的协方差矩阵，由 `GetCovMatrix()` 输出 |
| `hessian_variables` | `TObjArray`（`TObjString`） | 第 $i$ 个元素 = 矩阵第 $i$ 行/列的参数名 |
| `hessian_cov_status` | `TParameter<int>` | Minuit 协方差质量码 |
| `hessian_from_hesse` | `TParameter<int>` | 1 = 本次运行里 HESSE 跑过且返回 0；0 = 没跑，或跑了但没成功 |

`hessian` / `covariance` / `hessian_variables` 三个对象在极小值器拿不出可逆协方差时都不写。`covariance` 另有一道保护：即使 Hessian 写得出、`GetCovMatrix()` 却失败（两者理论上不会分开），也只缺 `covariance` 一个对象并打印提示，绝不写零矩阵冒充。`hessian_cov_status` 与 `hessian_from_hesse` 则任何时候都会写，用来回答"矩阵为什么不在"。

`RooFitResult` 的对象名由 `Constant::fitresult_name` 决定（`include/common/constant.h`），当前是 `fitresults`。读取端按名取对象（`configure_parameters.cpp` 的 `-r` 回灌逻辑），同文件多存几个对象不影响它。

协方差质量码的取值：

| 码 | 含义 |
|---|---|
| −1 | 不可用 |
| 0 | 非正定 |
| 1 | 近似 |
| 2 | 强制正定 |
| 3 | 精确 |

## 3. 语义（三条，容易踩）

**第一，Hessian 是协方差的逆，不是"裸二阶导"。** Minuit2 的定义写在 `MnUserParameterState::Hessian()` 的注释里——"inverse of covariance matrix"；`GetHessianMatrix()` 就是把这个量按外部参数顺序摊平。所以 `hessian × covariance = 单位矩阵`（在自由参数块上）应当成立，可以拿来自检。

**第二，矩阵的行列顺序是极小值器自己的参数顺序。** 它不保证等于 `RooFitResult::floatParsFinal()` 的顺序，所以必须用 `hessian_variables` 对齐参数名，不要按位置硬套。

**第三，矩阵只含自由参数。** `GetHessianMatrix()` 本身会把固定/常数参数的行列填 0（`src/minimizer/Minuit3Minimizer.cpp:764-793`），但 RooMinimizer 根本不把常数参数交给极小值器：模型共 362 个参数、其中 161 个常数时，写出矩阵的维度是 201，正好等于自由参数个数（与 `RooFitResult::floatParsFinal()` 同规模，顺序另按 `hessian_variables`）。所以正常配置下矩阵里不会有零行零列，维度就是拟合的自由度数。

## 4. `--hesse` 决定矩阵的成色

`--hesse` 默认 false（`src/common/parser.cpp`）。没跑 HESSE 时，矩阵来自 MIGRAD 收敛过程中攒下的近似协方差——它是"极小值器心目中的二阶导"，不是数值微分的二阶导。要真 Hessian 就在命令行加 `--hesse`。

程序不主动补跑 HESSE，**只有一个例外：指定了 `--minos`**（MINOS 需要 HESSE，`run_minimizer()` 会先补跑一次）。

落盘的 `hessian_from_hesse` 记的是**实际结果**而非命令行请求：`1` = HESSE 跑过且返回 0，`0` = 没跑或跑了但没成功；真正的质量看 `hessian_cov_status`。stdout 分三种情形告知：

```
Storing Hessian matrix (201 x 201), covariance status 1
HESSE was not run: these matrices are the approximate ones built by the minimizer,
not numerical second derivatives. Rerun with --hesse for a true Hessian.
```

```
HESSE was called but did not succeed (status 3): these matrices are the ones the
minimizer had before that call.
```

无协方差（极小值器没有可逆的协方差）时 `GetHessianMatrix()` 返回 false，程序打印提示并跳过写入，不写零矩阵冒充：

```
Storing fit results to path : <file>
Hessian matrix is not available (no covariance in the minimizer).
Skipping store Hessian...
```

这条路径实测于"拟合未收敛 + 强跑 HESSE 且 Hesse 失败"的情形（Minuit 报 `Hesse failed - matrix is not valid` 后协方差失效）：结果文件里只剩 `RooFitResult` 加两个状态参数 `hessian_cov_status = 0`、`hessian_from_hesse = 0`，不产出半成品矩阵。这一条同时也是 `hessian_from_hesse` 的反向验证——HESSE 调了但失败时它确实是 0，而不是 1。

## 5. 读取：`python/read_hessian.py`

```bash
python python/read_hessian.py Fit_cpuni/fitresults/test.root
python python/read_hessian.py <file> --names --json /tmp/hessian.json
```

默认打印：维度、协方差质量码、是否跑过 HESSE、反对称度、自由参数个数、`max|H·C−I|`、条件数、最大的 5 个相关系数。`--names` 逐个打印参数名（方差为 0 的退化参数标 `(zero variance)`；本程序写出的矩阵不含固定参数，平时不会出现该标记），`--json` 把矩阵与名字落成 JSON。文件里没有 `hessian_from_hesse` 对象时（旧文件）显示 `unknown`，不猜成 `no`。

Python 侧同样可以直接开文件：

```python
names = [str(x) for x in file.Get("hessian_variables")]
hessian = file.Get("hessian")      # TMatrixDSym，hessian[i][j]
```

## 6. 已核对的数字

**未跑 HESSE 的常规短拟合**（`RCModel_cpuni fit --max_calls 3000`，未收敛，协方差质量码 1）：

| 检查项 | 结果 |
|---|---|
| 矩阵维度 / 名字个数 | 201 × 201 / 201 |
| `max\|H − Hᵀ\|` | 0 |
| `max\|H·C − I\|`（自由参数块） | 2.2 × 10⁻¹⁶ |
| `hessian_from_hesse` | 0 |

**真的跑了 HESSE 的收敛拟合**（把 201 个自由参数钉到 20 个后的同一套输入，`--hesse`，协方差质量码 3）：

| 检查项 | 结果 |
|---|---|
| 矩阵维度 / 名字个数 | 20 × 20 / 20 |
| `max\|H − Hᵀ\|` | 0 |
| `max\|H·C − I\|` | 1.5 × 10⁻¹⁵ |
| `hessian_from_hesse` | 1 |
| 条件数 | 38 |

两种情形都满足 `H·C = I`——存下来的 Hessian 确实就是 Minuit 协方差的逆，与 `RooFitResult` 里的误差自洽。

五个 exe 的 `nll` 基线在改动前后逐位一致，写矩阵只是往结果文件多加对象，不参与任何计算：

| exe | `Total log-likelihood` |
|---|---|
| `RCModel` | -3333.8075729 |
| `RCModel_cp` | -2903.6828788 |
| `RCModel_cpcor` | -2958.4827571 |
| `RCModel_cpextend` | -2969.9155051 |
| `RCModel_cpuni` | -3333.8075729 |

`RCModel_cpuni` 与 `RCModel` 相同是设计要求（cp_uni 的零假设：U 全取 1 时退化成无 CP 破坏）。

## 7. 权重不是拟合产物

`RCModel weights` 产出的每事件权重（`-w` 数据、`-e` MC）不由 `fit` 写。`fit` 只写 `-r` 与 `-h` 两条路径。旧流程把权重当拟合输出存进 `fitresults/`，一份 `mc_weights.root` 约 198 MB，每换一次拟合就重存一次；而它唯一的用途是喂给画图，画完即废。

现在的约定：

| 环节 | 做法 |
|---|---|
| `rule fit` | 不传 `-w` / `-e` |
| `rule draw` | shell 里现算 `RCModel weights` → 画图 → 删；临时文件在 `fitresults/weights/draw/` |
| `rule draw_best` | 同上，从 `results/multi2/best_result.root` 算，临时文件在 `fitresults/weights/draw_best/` |
| 清理 | `trap ... EXIT`，画图成功或失败都删 |

两条规则各用各的子目录，同一个 DAG 里并发跑不会互相删掉对方正在读的文件。权重清理必须走 `trap`：用 `&&` 串下去时，画图那步一失败，198 MB 就永久留在 `fitresults/` 里。

`draw_best` 的结果路径直接写在 shell 里，不声明成 `input`。声明成 input 会把 `multi2_fit` 4 次拟合拉进 DAG——画图不该触发几小时的拟合。文件缺失时由 shell 里的 `test -s` 明确报错。

`draw` 的 shell 用调用者的 `PATH`：python 要能 `import ROOT`，所以先 `conda activate` 再跑 snakemake，或 `PATH=<env>/bin:$PATH snakemake ...`。

手跑脚本（`draw*.sh`、`run*.sh`）仍指向旧的 `fitresults/data_weights.root`，尚未改。

## 8. 变更记录

| 日期 | 内容 |
|---|---|
| 2026-11-10 | 初版：`-r` 结果文件增加 `hessian` / `covariance` / `hessian_variables` / `hessian_cov_status` / `hessian_from_hesse`；新增 `python/read_hessian.py`；顺手修掉 `result_file` 的 `new` 未 `delete` 泄漏 |
| 2026-11-10 | 收评审意见：`hessian_from_hesse` 改为记 HESSE 的**实际结果**（原先只记命令行请求，`--minos` 补跑与 Hesse 失败两种情形会记错）；矩阵缺失时也写两个状态参数；`read_hessian.py` 的 `(fixed)` 标成 `(zero variance)`、未知来源显示 `unknown`、异常路径也会关文件 |
