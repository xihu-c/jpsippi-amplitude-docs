# LS ↔ Helicity 变换矩阵

本文把 `PartWaveCoff*` 里隐含的 **LS 耦合 → 螺旋度耦合** 变换写成显式矩阵，并给出逆变换。
核函数、约定与正交性证明见 [4_clebsch.md](4_clebsch.md)、[5_cg_inverse_and_bbar.md](5_cg_inverse_and_bbar.md)、
`ana_appendix_ls_couplings.tex`；本文只做"矩阵化 + 数值核对 + 代码落位"。

代码实现：`include/amplitude/ls_helicity.h`（header-only，复用 `EvtCGCoefSingle`）；
验证程序：`main/check_ls_helicity.cpp`（`--check` 全部断言，`--latex` 打印矩阵）。

---

## 1. 核函数与约定

对两体衰变 $A\to B+C$（自旋 $J_A,J_B,J_C$）：

$$
h_{\lambda_B\lambda_C}
 =\sum_{L,S} M_{(\lambda_B\lambda_C),(LS)}\,B_{LS},
\qquad
M_{(\lambda_B\lambda_C),(LS)}
 =\sqrt{\frac{2L+1}{2J_A+1}}\,
  \langle J_B\lambda_B,\,J_C(-\lambda_C)\,|\,S,m\rangle\,
  \langle L\,S\,0,m\,|\,J_A,m\rangle,
\qquad m=\lambda_B-\lambda_C .
$$

约定（与仓库一致）：

- 所有指标以 **2×** 给出（`2*spin`、`2*helicity`），CG 用 `EvtCGCoefSingle`（Condon–Shortley）；
- $\lambda_C$ 以 $-\lambda_C$ 进入第一个 CG；$m$ 同时是 $J_A$ 与 $S$ 的投影（$m_L=0$）；
- 只保留 $|\lambda_B-\lambda_C|\le J_A$ 的螺旋度组合。

### 搓平顺序

与 `docs/verify_cg_bs.py` 和手稿 4×4 例子一致：

| 指标 | 顺序 |
|---|---|
| 行 `i_out` | $(\lambda_B,\lambda_C)$：$\lambda_B$ 升序在外、$\lambda_C$ 升序在内，保留 $\lvert\lambda_B-\lambda_C\rvert\le J_A$ |
| 列 `i_in` | $(L,S)$：$S$ 升序在外（跳过 $S<\lvert J_B-J_C\rvert$），$L$ 升序在内，保留 $\lvert L-S\rvert\le J_A\le L+S$ |

方阵条件（计数条件）：

$$
\#\{(\lambda_B,\lambda_C):|\lambda_B-\lambda_C|\le J_A\}
=\#\{(L,S): |L-S|\le J_A\le L+S,\ |J_B-J_C|\le S\le J_B+J_C\}.
$$

本模型各顶点都满足；反例：$J_A=1/2$ 且 $J_B,J_C$ 同为整数时不成立。

---

## 2. 模型里的五个顶点 → $(J_A,J_B,J_C)$

| 顶点 | $(J_A,J_B,J_C)$ | 代码里的 LS 槽（顺序 = 本文列顺序） |
|---|---|---|
| Lz 弱 $\Lambda_b\to J/\psi N^*$ | $(1/2,\,J_N,\,1)$ | `p1p1,p100,m100,m1m1`(,`p3p1,m3m1`)，全自由 |
| Pc 弱 $\Lambda_b\to P_c\pi$ | $(1/2,\,J_{P_c},\,0)$ | $L=J-\tfrac12$（固定 1）+ `Bp`（$L=J+\tfrac12$，比值） |
| Pc 强 $P_c\to J/\psi p$ | $(J_{P_c},\,1,\,1/2)$ | `L0,L1,L2`（按代码读取顺序），全自由 |
| Tcc 强 $T_{cc}\to J/\psi\pi$ | $(J_{T_{cc}},\,1,\,0)$ | 最低宇称允许 $L$（固定 1）+ `L3`（比值） |
| Tcc 弱 $\Lambda_b\to T_{cc}p$ | $(1/2,\,J_{T_{cc}},\,1/2)$ | `Bp,L0,L1,L2`，全自由 |

> 代码里 `factor` 列就是矩阵元 $M$（负 $\Delta$ 的相位已含在 CG 里）；调用点额外乘的
> $\pm1$、Misha 因子、`sc` **不属于** $M$。

---

## 3. 显式矩阵

### 3.1 $(J_A,J_B,J_C)=(1/2,1,1/2)$（手稿 4×4）

行 $(\lambda_B,\lambda_C)=(-1,-\tfrac12),(0,-\tfrac12),(0,\tfrac12),(1,\tfrac12)$，
列 $(L,S)=(0,\tfrac12),(1,\tfrac12),(1,\tfrac32),(2,\tfrac32)$：

$$
M=\begin{pmatrix}
-\frac{\sqrt3}{3} & -\frac{\sqrt3}{3} & -\frac{\sqrt6}{6} & -\frac{\sqrt6}{6}\\
-\frac{\sqrt6}{6} &  \frac{\sqrt6}{6} & -\frac{\sqrt3}{3} &  \frac{\sqrt3}{3}\\
 \frac{\sqrt6}{6} &  \frac{\sqrt6}{6} & -\frac{\sqrt3}{3} & -\frac{\sqrt3}{3}\\
 \frac{\sqrt3}{3} & -\frac{\sqrt3}{3} & -\frac{\sqrt6}{6} &  \frac{\sqrt6}{6}
\end{pmatrix},
\qquad M^{T}M=\mathbb{1}.
$$

本仓库代码生成的值与此矩阵逐元素相差 $\le 2.2\times10^{-7}$（见 §5 的精度说明）。

### 3.2 $(J_A,J_B,J_C)=(1/2,1,3/2)$（6×6，Lz 链 $3/2^-$）

行：$(-1,-\tfrac32),(-1,-\tfrac12),(0,-\tfrac12),(0,\tfrac12),(1,\tfrac12),(1,\tfrac32)$；
列：$(0,\tfrac12),(1,\tfrac12),(1,\tfrac32),(2,\tfrac32),(2,\tfrac52),(3,\tfrac52)$。

```latex
\begin{pmatrix}
+0.500000 & -0.500000 & +0.447214 & -0.447214 & +0.223607 & -0.223607 \\
+0.288675 & +0.288675 & +0.516398 & +0.516398 & +0.387298 & +0.387298 \\
-0.408248 & +0.408248 & +0.182574 & -0.182574 & +0.547723 & -0.547723 \\
-0.408248 & -0.408248 & -0.182574 & -0.182574 & +0.547723 & +0.547723 \\
+0.288675 & -0.288675 & -0.516398 & +0.516398 & +0.387298 & -0.387298 \\
-0.500000 & -0.500000 & +0.447214 & +0.447214 & -0.223607 & -0.223607
\end{pmatrix}
```

### 3.3 $(J_A,J_B,J_C)=(3/2,1,1/2)$（6×6，Pc 强顶点 $3/2^-$）

行：$(-1,-\tfrac12),(-1,\tfrac12),(0,-\tfrac12),(0,\tfrac12),(1,-\tfrac12),(1,\tfrac12)$；
列：$(1,\tfrac12),(2,\tfrac12),(0,\tfrac32),(1,\tfrac32),(2,\tfrac32),(3,\tfrac32)$
（注意 $S$ 是外层排序键，所以 $(0,\tfrac32)$ 排在 $(2,\tfrac12)$ 之后）。

```latex
\begin{pmatrix}
-0.577350 & -0.577350 & +0.288675 & +0.129099 & -0.288675 & -0.387298 \\
+0.000000 & +0.000000 & +0.500000 & +0.670820 & +0.500000 & +0.223607 \\
-0.408248 & +0.408248 & +0.408248 & -0.182574 & -0.408248 & +0.547723 \\
+0.408248 & +0.408248 & +0.408248 & +0.182574 & -0.408248 & -0.547723 \\
+0.000000 & +0.000000 & +0.500000 & -0.670820 & +0.500000 & -0.223607 \\
+0.577350 & -0.577350 & +0.288675 & -0.129099 & -0.288675 & +0.387298
\end{pmatrix}
```

其余组合（$(1/2,1,5/2)$、$(1/2,1,7/2)$、$(3/2,1,3/2)$）用
`./build/bin/check_ls_helicity --latex` 生成（会同时打印行/列标签）。

---

## 4. 矩阵性质与逆变换

| 性质 | 结论 |
|---|---|
| 实 | ✓（CG 与 $\sqrt{\cdot}$ 均为实） |
| 正交 | ✓ $M^{T}M=\mathbb{1}$（手稿证明 + sympy 精确验证） |
| **对称 / 自逆** | ✗ **不成立**。4×4 例子：$M_{12}=-\sqrt3/3\approx-0.5774$，$M_{21}=-\sqrt6/6\approx-0.4082$，故 $M\neq M^{T}$、$M^2\neq\mathbb{1}$ |
| 逆变换 | $B=M^{T}h$（**转置**，不是原矩阵） |

手稿的原话正是"正/逆运算系数互为转置"（`k=K^{T}`）：表达式层面复用同一套 CG、把螺旋度与
$(L,S)$ 的角色互换即可，但矩阵层面必须转置。

**固定归一化列**（Pc 弱顶点的 $L=J-\tfrac12$、Tcc 强顶点的最低 $L$，其 LS 取 1）要先移到右边：

$$
B_{\rm free}=M_{\rm free}^{T}\big(h-M_{\rm fixed}\cdot 1\big).
$$

**受限基**（例如只取宇称允许的 $L$ 列）时矩阵是长方形的，`LSHelicity::inverse` 自动用最小二乘
$(M^{T}M)^{-1}M^{T}h$；方阵正交基下它与 $M^{T}h$ 一致。

---

## 5. 数值验证（`main/check_ls_helicity.cpp`）

运行：

```bash
cmake . -B build && make -C build check_ls_helicity -j 8
./build/bin/check_ls_helicity --check
# 或 ctest：cd build/test && ctest --output-on-failure -L math
```

实测（2026-10-19）：

| 检验 | 结果 |
|---|---|
| 手稿 4×4 精确矩阵对照 | $2.2\times10^{-7}$ |
| $\lVert M^{T}M-\mathbb{1}\rVert_\infty$（6 组基） | $5.3\times10^{-7}\sim1.1\times10^{-5}$ |
| 随机 $B$ 往返（自由 / 一列固定） | $\le 4.4\times10^{-16}$ |
| 模型 1176 条 $(S,L)$ 项 vs 核 | $2.9\times10^{-6}$ |

分链覆盖（`--check` 实际输出）：

| 链 | 共振子 | 弱/产生项 | 强/衰变项 |
|---|---|---|---|
| NStar (Lz) | 15 | 840 | 0（$N^*\to p\pi$ 只有 $\pm1$，无 $(S,L)$ 项） |
| Pc | 6 | 120 | 144 |
| Tcc | 1 | 48 | 24 |

共 9 组不同的 $(J_A,J_B,J_C)$ 基、1176 条项、0 条基项缺失。

### 精度说明（重要）

`src/evtgen/EvtCGCoefSingle.cpp:96` 的 $J_-$ 递推用 `float fkwTmp`，所以 **CG 表本身只有
$\sim10^{-6}$ 精度**。物理矩阵是精确正交的（手稿/sympy），但**用这套 CG 构造出来的矩阵**只能
正交到 $10^{-6}$ 量级；它与手稿精确 4×4 的差异（$2.2\times10^{-7}$）正好在这个量级，
说明基与核是对的，残差来自 CG 实现。

模型代码在 $J_A=1/2$ 的 LS-CG 走的是硬编码 `C2` 表（精确 double），所以与我这边"全部走 CG"
的结果差 $\sim3\times10^{-6}$；对拟合无影响，但若需要机器精度的矩阵/逆变换，应改用 double
精度的 CG（例如按 `4_clebsch.md` 的 Racah 公式），而不是 `EvtCGCoefSingle`。

---

## 6. 用法

### 6.1 构建与自检

```bash
cd /path/to/bandq-lb2jpsipk-run12-aman
cmake -S . -B build              # 新增了 main/ 文件，需要 re-glob 一次
make -C build check_ls_helicity -j 8

./build/bin/check_ls_helicity --check     # 全部断言；失败返回非零
./build/bin/check_ls_helicity --latex     # 打印每个基的 M（含行/列标签），可直接贴进笔记

cd build/test && ctest -L math --output-on-failure   # 0.7 s，不需要 ROOT 数据/GPU
```

### 6.2 在 C++ 里调用

```cpp
#include "amplitude/ls_helicity.h"

// 例：Pc(4457) 强顶点 Pc -> J/psi p，即 J_A=3/2, J_B=1, J_C=1/2
const int JA2 = 3, JB2 = 2, JC2 = 1;                        // 一律 2x
LSHelicity::Basis basis = LSHelicity::build_basis(JA2, JB2, JC2);

// ① 矩阵：行 = 螺旋度 (lambda_B,lambda_C)，列 = (L,S)
std::vector<double> M = LSHelicity::build_matrix(basis);     // 行优先
// 第 row 行 / 第 col 列对应的指标：
//   basis.helicity[row] -> {lambda_B2, lambda_C2}
//   basis.ls[col]       -> {L2, S2}

// ② 正向：LS -> 螺旋度（B 按 basis.ls 的顺序给）
std::vector<double> B(basis.ls.size(), 0.);
std::vector<double> h = LSHelicity::forward(basis, B);       // h = M B

// ③ 逆变换：螺旋度 -> LS
std::vector<double> B_rec = LSHelicity::inverse(basis, h);   // B = M^T h

// ④ 含"固定为 1"的参考项（Pc 弱顶点 L=J-1/2、Tcc 强顶点最低 L）：
//    把该列下标放进 fixed，forward/inverse 都会按约定处理
std::vector<int> fixed = {0};
std::vector<double> h2 = LSHelicity::forward(basis, B, fixed);
std::vector<double> B2 = LSHelicity::inverse(basis, h2, fixed);
```

**复耦合**：`forward`/`inverse` 是实数接口（`M` 是实矩阵），对实部与虚部分别调用即可：

```cpp
std::vector<double> h_re = LSHelicity::forward(basis, B_re);
std::vector<double> h_im = LSHelicity::forward(basis, B_im);
```

顶点与 $(J_A,J_B,J_C)$ 的对应见 §2 的表；完整的参考实现是 `main/check_ls_helicity.cpp`。

### 6.3 从拟合/现有代码取矩阵

不需要新写任何变换：`dump_couplings` 输出的分解表里 **`factor` 列就是矩阵元**，
`LS slot`/`S`/`L` 指明列，`λ` 指明行：

```bash
./build/bin/dump_couplings --Pc4312 1,-1 --Pc4440 1,-1 --Pc4457 3,-1 --Pc4500 3,1 \
    --func <your>.func --format text | grep -E "^=== |LS\["
```

反过来，`check_ls_helicity --check` 会把这份 `factor` 与 `build_matrix` 逐元素对拍，
所以两条路（拟合输出 vs 解析构造）互相校验。

### 6.4 常见坑

1. **全部指标是 2x**：`JA2 = 2*J_A` 等；`λ` 半整数也按 2x（`±1`、`±3`），整数的 J/ψ 也是 `±2`、`0`。
2. **逆变换不要写成"再乘一次 M"**：`M` 不对称，必须用 `inverse()`（等价 `M^T`）。
3. **固定归一化列要先定**：Pc 弱顶点、Tcc 强顶点各有一列按约定取 1，不放进 `fixed` 会解出另一套等价解。
4. **受限基**（只取宇称允许的 LS 列）时矩阵是长方形的，`inverse()` 自动用最小二乘；不要自己拼接。
5. **整体标度/相位是约定**，不是自由参数；逆变换给出的解与正向同一归一化。
6. **精度**：`EvtCGCoefSingle` 递推里有 `float`，矩阵只正交到 ~1e-6（§5）；需要机器精度请用
   `4_clebsch.md` 的 Racah 公式重算 CG。
7. 若把阈因子/Blatt–Weisskopf 折进 $B_{LS}$，逆变换要再乘对角逆因子（§7）。

---

## 7. 其他注意事项

- **额外因子**：若把阈因子或 Blatt–Weisskopf 折进 $B_{LS}$，转置不再是精确逆，需要乘对应的
  对角逆因子。本仓库的 `factor` 不含这些（它们在 lineshape 里），故纯转置适用。
- **相位结果**：$\overline{B}_{LS}=(-1)^{J_B+J_C+L-J_A}B_{LS}$（前提 $\bar h_{(\lambda_B\lambda_C)}=h_{(-\lambda_B,-\lambda_C)}$），
  见 `5_cg_inverse_and_bbar.md` §4.3。
- **手稿笔误**：`ana_appendix_ls_couplings.tex:269-270` 说相位序列是 `(-,+,-,+)`，与同文件的
  $\overline{B}$ 公式矛盾；正确为 `(-,+,+,-)`（$=(-1)^{L+1}$），与 md/log 一致。
