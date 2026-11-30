# 干涉份额与两共振态相位强度 $\chi$

> 状态：原理说明。本文只定义观测量并给出它们的数学性质，不涉及实现，不引用任何具体拟合结果。

## 1. fit fraction 的定义

### 1.1 单共振态

共振态 $i$ 的振幅按其分波相干叠加：

$$A_i^\lambda(\Pi)=\sum_{LS}c^{i}_{LS}\,B^{i}_{LS}(\Pi)\,G^{\lambda}_{LS}$$

$c^{i}_{LS}$ 是弱顶点的复耦合，$B^{i}_{LS}$ 是该共振态的线型，$G^\lambda_{LS}$ 是自旋与角动量的几何因子。fit fraction 定义为

$$F_i=\frac{\int\sum_\lambda\lvert A_i^\lambda\rvert^2\,d\Pi}{\int\sum_\lambda\lvert A_{\rm tot}^\lambda\rvert^2\,d\Pi},\qquad A_{\rm tot}^\lambda=\sum_r A_r^\lambda$$

三处约定决定它的数值，写成公式时容易漏掉。

**相干在模方之内。** $\lvert\sum_{LS}\rvert^2$ 不能换成 $\sum_{LS}\lvert\cdot\rvert^2$。同一共振态的不同 $LS$ 是同一末态的不可区分途径，独立平方会丢掉它们之间的干涉，而该干涉正是这个共振态线型形状的来源。

**螺旋度求和对应不可测。** 对末态自旋求和是因为末态极化不可测；初态若极化则不能简单求和，须按极化权重。对 $F_i$ 这类比值，求和与平均在分子分母同时出现，互相抵消。

**线型约定进入数值。** 若 $B$ 含能量依赖宽度与势垒因子，$F_i$ 是"给定线型约定下"的比值，不是模型无关的部分宽度份额。换一套线型约定、哪怕参数相同，$F_i$ 也会变。

### 1.2 两共振态

$$F_{ij}=\frac{\int\sum_\lambda\lvert A_i^\lambda+A_j^\lambda\rvert^2\,d\Pi}{\int\sum_\lambda\lvert A_{\rm tot}^\lambda\rvert^2\,d\Pi}$$

展开成三项，其中一项是本征的干涉：

$$F_{ij}=F_i+F_j+I_{ij},\qquad I_{ij}=\frac{2}{\mathcal D}\int\sum_\lambda{\rm Re}\big(A_i^\lambda A_j^{\lambda*}\big)\,d\Pi,\qquad \mathcal D\equiv\int\sum_\lambda\lvert A_{\rm tot}^\lambda\rvert^2\,d\Pi$$

对全部共振态求和，并利用 $\lvert A_{\rm tot}\rvert^2=\sum_r\lvert A_r\rvert^2+2\sum_{i<j}{\rm Re}(A_iA_j^*)$，得到

$$\sum_r F_r=1-\sum_{i<j}I_{ij}$$

干涉项没有天然归属。$F_i$ 的定义只取本共振态的分波，等于把干涉全部归零，因此 $\sum_rF_r$ 一般不等于 1，偏离量恰是全部两两干涉之和。这一组数是自洽的，但不可加。

## 2. 归一化干涉强度 $\chi$

$\lvert I_{ij}\rvert\le 2\sqrt{F_iF_j}$ 由柯西–施瓦茨给出，故可归一化到 $[-1,1]$：

$$\chi_{ij}\equiv\frac{I_{ij}}{2\sqrt{F_iF_j}}\in[-1,1]$$

三个性质使它适合作为观测量。它**规范无关**：整体相位的选择进不去，因为分子分母都只含干涉的实部。它**有符号**：正为建设性干涉，负为破坏性干涉。它**无量纲**：可与不同组对直接比较。

### 2.1 与物理相位的关系

把每个共振态的振幅写成复耦合乘实形状，即 $A_i^\lambda=c_i f_i^\lambda$，则

$$\chi_{ij}=\rho_{ij}\cos\Delta\varphi_{ij}$$

$$\rho_{ij}=\frac{\int\sum_\lambda f_i^\lambda f_j^\lambda}{\sqrt{\int\sum_\lambda(f_i)^2\ \int\sum_\lambda(f_j)^2}}\in[-1,1],\qquad \Delta\varphi_{ij}=\arg c_j-\arg c_i$$

$\Delta\varphi_{ij}$ 是相对相位，$\rho_{ij}$ 是两个归一化形状的内积，称为形状重叠。$\rho_{ij}=1$ 要求两个形状成比例；质量与宽度相距越远、或自旋与线型差异越大，$\rho_{ij}$ 越小。

### 2.2 $\chi$ 是观测量，$\phi$ 是重参数化

记 $\phi_{ij}=\arccos\chi_{ij}$。它与 $\chi$ 在 $[0,\pi]$ 上一一对应且单调递减，因此不带来新信息，但会引入三处损失。

**符号丢失。** $\cos$ 是偶函数，$\Delta\varphi$ 与 $-\Delta\varphi$ 给出同一 $\chi$，因而同一 $\phi$。$\phi$ 只反映相对相位的绝对值。

**乘积不可分。** $\chi$ 是 $\rho$ 与 $\cos\Delta\varphi$ 的乘积。单独的 $\chi$ 不能给出两者中的任一个；$\phi$ 同样不能。

**端点畸变。** $\chi\to\pm1$ 时 $d\phi/d\chi\to\infty$。强干涉且形状相近的组对，$\phi$ 的误差被放大到不可控，而那恰是"相位夹角很小"最想说的话。

结论：$\phi$ 可以作为 $\chi$ 的可读标签，不能当作独立观测量，也不能单独用于 CP 判据。

## 3. 多共振态与表示能力

若试图用"每个共振态一个有效复振幅"来替代逐点振幅，可测数目与可调数目如下。

| 项 | 数目 |
|---|---|
| 观测量 $F_i$ | $n$ |
| 观测量 $I_{ij}$ | $n(n-1)/2$ |
| 观测量合计 | $n(n+1)/2$ |
| 参数：模 | $n$ |
| 参数：相对相位 | $n-1$ |
| 参数合计 | $2n-1$ |
| 过约束 | $(n-1)(n-2)/2$ |

| $n$ | 观测量 | 参数 | 过约束 |
|---|---|---|---|
| 2 | 3 | 3 | 0 |
| 3 | 6 | 5 | 1 |
| 4 | 10 | 7 | 3 |
| 5 | 15 | 9 | 6 |

两共振态时该表示精确；三个起过约束，即不存在一组有效复振幅能同时复现全部观测量。过约束对应的那条关系是各对余弦之间的相容性，它的不满足程度本身是一个诊断量：它测量这一表示是否还够用，而不是测量某个物理参数。

## 4. 多分波共振态

§2.1 的分解依赖 $A_i^\lambda=c_i f_i^\lambda$，即该共振态的全部 $LS$ 耦合共享同一复相位。

一个共振态若有多个 $LS$ 且它们之间的相对相位非零，$\sum_{LS}c_{LS}B_{LS}$ 的复相位随相空间点漂移，提不出公共的 $c_i$。此时干涉项多出一个"内部相位随 $\Pi$ 漂移"的破坏项，$\rho\cos\Delta\varphi$ 只剩近似。

| 情形 | 两两 $\chi$ 的相位解释 |
|---|---|
| 单 $LS$ 主导 | 成立 |
| 多 $LS$，相对相位为零 | 成立 |
| 多 $LS$，相对相位非零 | 仅为近似 |

## 5. CP 变换下的判据

CP 把 $\Lambda_b\to\bar\Lambda_b$ 的螺旋度振幅按 $\bar A^{-\lambda}=\eta_{CP}A^{\lambda}$ 相联系，并把 Dalitz 点映到自身（末态质量谱不变）。对螺旋度求和之后，CP 守恒要求两侧份额与干涉强度分别相等：

$$F_i^{\Lambda_b}=F_i^{\bar\Lambda_b},\qquad \chi_{ij}^{\Lambda_b}=\chi_{ij}^{\bar\Lambda_b}$$

### 5.1 为什么"整体取负"不可测

$\lvert A\rvert^2$ 型观测量只含 $\cos$。CP 把相对相位取负，$\Delta\varphi\to-\Delta\varphi$，而 $\cos(-\Delta\varphi)=\cos\Delta\varphi$。

因此，若 CP 破坏只表现为"所有相对相位同时取负"，它在任何 $\lvert A\rvert^2$ 量里都不可见。可测的只有**非一致翻转**：一部分共振态的相位翻了、另一部分没翻，或翻转量各不相等。

### 5.2 判据

$$\Delta\chi_{ij}\equiv\chi_{ij}^{\Lambda_b}-\chi_{ij}^{\bar\Lambda_b}\neq0$$

这是"非一致相位翻转"在份额层面的判据。它不需要 $\phi$ 的符号，也不需要单独知道任一侧的 $\Delta\varphi$。

两个必要前提：两侧的 $\rho$ 可比，且该组对在两份数据里份额都足够大。

### 5.3 混合来源

$\chi=\rho\cos\Delta\varphi$ 中的 $\rho$ 也会因幅度型 CP 破坏而改变。因此 $\Delta\chi\neq0$ 混合了相位型与幅度型两种来源，单靠 $\chi$ 不能分离。

分离需要两侧各自的 $\rho$，而 $\rho$ 由振幅模型给出，不属于 $\lvert A\rvert^2$ 份额层面的量。在只掌握份额的语境里，$\Delta\chi$ 只能报告为"干涉强度的两侧不一致"，不能直接称为相位差。

## 6. 适用边界

分母 $2\sqrt{F_iF_j}$ 使 $\chi$ 的误差在 $F$ 小时迅速放大，因此可用组对限于份额足够大的那些。

$\chi$ 定义在相干组之间。若 $i$ 本身是多个共振的相干组，$\chi_{ij}$ 是该组与另一组的整体干涉强度，不是单共振之间的量，不能直接读某一对共振态的相位。

$n=2$ 时 $\Delta\chi$ 只有一个自由度，没有内部一致性检验；要检验表示是否成立需要第三个组，见 §3 的过约束列。

全部结论条件于线型约定与干涉归属约定。换约定后数值改变，而定义与判据的形式不变。

## 7. 记号

| 记号 | 含义 |
|---|---|
| $\Pi$ | 相空间体积元 |
| $\lambda$ | 螺旋度指标，初末态求和 |
| $LS$ | 分波通道 |
| $c^{i}_{LS}$ | 弱顶点复耦合 |
| $B^{i}_{LS}$ | 共振态线型 |
| $G^{\lambda}_{LS}$ | 自旋与角动量几何因子 |
| $F_i,\ F_{ij}$ | 单共振、双共振份额 |
| $I_{ij}$ | 干涉项 |
| $\chi_{ij}$ | 归一化干涉强度 |
| $\rho_{ij}$ | 形状重叠 |
| $\Delta\varphi_{ij}$ | 相对相位 |
| $\Delta\chi_{ij}$ | 两侧干涉强度之差 |
