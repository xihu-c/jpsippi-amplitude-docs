# C-G 系数的逆运算与 $\bar B_{LS}$ 的关系

> 本文由两份手稿合并整理，并补充验证：
>
> - `temp/cg.jpg`：手写笔记（C-G 系数推导 / 想求逆运算 / 要解决的问题）
> - `temp/4_clebsch.md`：C-G 系数的 Racah 形式与对称性
>
> 验证脚本：`temp/verify_cg_bs.py`，日志：`temp/verify_cg_bs.log`
> （sympy 1.14 取自 cvmfs，运行方式见文末。）
>
> **结论速览**
> 1. $S^{j_1 j_2}_{-n_1\,-n_2\,j\,-n} = S^{j_2 j_1}_{m_2 m_1 j m} = (-1)^{j_1+j_2-j} S^{j_1 j_2}_{m_1 m_2 j m}$ —— **成立** ✅
> 2. 在 $\mathcal{H}_{\lambda_B\lambda_C} = \overline{\mathcal{H}}_{-\lambda_B,-\lambda_C}$ 的前提下，
>    $\overline{B}_{LS} = (-1)^{J_B+J_C+L-J_A} B_{LS}$ —— **成立** ✅（$L$ 指数上的符号可任意取，见 §4.4）

---

## 1. 手稿 (cg.jpg)：C-G 系数推导

### 1.1 出发点

根据 note（手稿原文如此标注出处，未给出具体文献）：

$$
\mathcal{H}^{A\to BC}_{\lambda_B\lambda_C}
= \sum_L \sum_S \sqrt{\frac{2L+1}{2J_A+1}}\,
B_{LS}\,
\left(\begin{array}{cc|c}J_B & J_C & S\\ \lambda_B & -\lambda_C & \lambda_B-\lambda_C\end{array}\right)
\times
\left(\begin{array}{cc|c}L & S & J_A\\ 0 & \lambda_B-\lambda_C & \lambda_B-\lambda_C\end{array}\right)
$$

> **不是 3j 符号，就是普通的 C-G 系数。**

即约定

$$
\left(\begin{array}{cc|c}j_1 & j_2 & j\\ m_1 & m_2 & m\end{array}\right)
\;\equiv\; S^{j_1 j_2}_{m_1 m_2 j m}
\;\equiv\; \langle j_1 j_2\, j m\,|\,j_1 m_1\, j_2 m_2\rangle ,
$$

其中 $j=m_1+m_2$。物理含义：$A\to BC$ 的螺旋度振幅 $\mathcal{H}_{\lambda_B\lambda_C}$ 由 LS 振幅 $B_{LS}$
（$L$：$B\!-\!C$ 之间的轨道角动量；$S$：$J_B\otimes J_C$ 合成的自旋）线性组合而成。

### 1.2 想做的事：求它的逆运算

> 我们想得到它的逆运算：已知 $\mathcal{H}$，求 $B_{LS}$。

### 1.3 下一步要解决的问题

手稿把系数简写成 $K$（正向）与 $k$（逆运算）—— 大小写是两个**不同**的符号。
（这几行把 $\mathcal{H}$ 写成 $H$，本文统一记作 $\mathcal{H}$。）假设

$$
\mathcal{H}_{\lambda_B\lambda_C} = \sum_{LS} K_{\lambda_B\lambda_C,\,L,S}\, B_{LS},
\qquad
B_{LS} = \sum_{\lambda_B\lambda_C} k_{\lambda_B\lambda_C,\,L,S}\, \mathcal{H}_{\lambda_B\lambda_C},
$$

$$
\overline{\mathcal{H}}_{\lambda_B,\lambda_C} = \sum_{LS} K_{\lambda_B,\lambda_C,\,L,S}\, \overline{B}_{LS},
\qquad
\overline{B}_{LS} = \sum_{\lambda_B\lambda_C} k_{\lambda_B\lambda_C,\,L,S}\, \overline{\mathcal{H}}_{\lambda_B,\lambda_C},
$$

并**假设**

$$
\boxed{\;\mathcal{H}_{\lambda_B,\lambda_C} = \overline{\mathcal{H}}_{-\lambda_B,-\lambda_C}\;}
\qquad\Longleftrightarrow\qquad
\overline{\mathcal{H}}_{\lambda_B,\lambda_C} = \mathcal{H}_{-\lambda_B,-\lambda_C},
$$

> **那么，$B_{LS}$ 和 $\overline{B}_{LS}$ 之间有什么关系？**

（$K$ 与 $k$ 都是"把 $\mathcal{H}$ 与 $B$ 线性联系起来的系数"的简写，手稿先写下它们的一般形式；
要回答问题，需要知道 $k$ 与 $K$ 的具体关系 —— 下面的验证表明：逆运算的系数恰好就是正向系数
（$k_{LS,\lambda_B\lambda_C} = K_{\lambda_B\lambda_C,LS}$，即两者互为转置）。）

### 1.4 手稿写下的逆运算

$$
\boxed{\;
B_{LS} = \sum_{\lambda_B\lambda_C}
\sqrt{\frac{2L+1}{2J_A+1}}\,
\left(\begin{array}{cc|c}J_B & J_C & S\\ \lambda_B & -\lambda_C & \lambda_B-\lambda_C\end{array}\right)
\left(\begin{array}{cc|c}L & S & J_A\\ 0 & \lambda_B-\lambda_C & \lambda_B-\lambda_C\end{array}\right)\,
\mathcal{H}_{\lambda_B\lambda_C}
\;}
$$

即：**逆运算的系数 $k$ 与 §1.1 正向的 $K$ 是同一个 C-G 表达式**
（数值上二者互为转置，见 §4.2）。

---

## 2. 手稿 (4_clebsch.md)：C-G 系数的 Racah 形式与对称性

（原文照录）

$\left(\begin{array}{cc|c}j_1 & j_2 & j\\ m_1 & m_2 & m\end{array}\right)$ 并不是 $3j$ 符号，它就是常见的 C-G 系数

$$
S^{j_1 j_2}_{m_1 m_2 j m} = \langle j_1 j_2 jm|j_1m_1j_2m_2\rangle .
$$

C-G 系数的 Racah 形式如下：

$$
\begin{aligned}
S^{j_1 j_2}_{m_1 m_2 j m} &= \delta(m_1+m_2,m) \sqrt{(2j+1)\frac{(j_1+j_2-j)!(j+j_2-j_1)!(j+j_1-j_2)!}{(j+j_1+j_2+1)!}} \\
&\quad \times \sqrt{(j+m)!(j-m)!(j_1+m_1)!(j_1-m_1)!(j_2+m_2)!(j_2-m_2)!} \\
&\quad \times \sum_z (-1)^z \frac{1}{z!(j_1+j_2-j-z)!(j_1-m_1-z)!(j_2+m_2-z)!} \\
&\quad \times \frac{1}{(j-j_2+m_1+z)!(j-j_1-m_2+z)!}
\end{aligned}
$$

作变换 $m \to -n$:

$$
\begin{aligned}
S^{j_1 j_2}_{-n_1 \, -n_2 \, j \, -n} &= \delta(-n_1-n_2,-n) \sqrt{(2j+1)\frac{(j_1+j_2-j)!(j+j_2-j_1)!(j+j_1-j_2)!}{(j+j_1+j_2+1)!}} \\
&\quad \times \sqrt{(j-n)!(j+n)!(j_1-n_1)!(j_1+n_1)!(j_2-n_2)!(j_2+n_2)!} \\
&\quad \times \sum_z (-1)^z \frac{1}{z!(j_1+j_2-j-z)!(j_1+n_1-z)!(j_2-n_2-z)!} \\
&\quad \times \frac{1}{(j-j_2-n_1+z)!(j-j_1+n_2+z)!}\\
&= \delta(n_1+n_2,n) \sqrt{(2j+1)\frac{(j_1+j_2-j)!(j+j_2-j_1)!(j+j_1-j_2)!}{(j+j_1+j_2+1)!}} \\
&\quad \times \sqrt{(j-n)!(j+n)!(j_1-n_1)!(j_1+n_1)!(j_2-n_2)!(j_2+n_2)!} \\
&\quad \times \sum_z (-1)^z \frac{1}{z!(j_1+j_2-j-z)!(j_1+n_1-z)!(j_2-n_2-z)!} \\
&\quad \times \frac{1}{(j-j_2-n_1+z)!(j-j_1+n_2+z)!}
\end{aligned}
$$

这时，考虑另一层变换。 $j$ 和 $m$ 的对易。

$$
\begin{aligned}
 S^{j_2 j_1}_{m_2 m_1 j m}
&= (-1)^{j_1+j_2-j} S^{j_1 j_2}_{m_1 m_2 j m}\\
&= \delta(m_2+m_1,m) \sqrt{(2j+1)\frac{(j_2+j_1-j)!(j+j_1-j_2)!(j+j_2-j_1)!}{(j+j_2+j_1+1)!}} \\
&\quad \times \sqrt{(j+m)!(j-m)!(j_2+m_2)!(j_2-m_2)!(j_1+m_1)!(j_1-m_1)!} \\
&\quad \times \sum_z (-1)^z \frac{1}{z!(j_2+j_1-j-z)!(j_2-m_2-z)!(j_1+m_1-z)!} \\
&\quad \times \frac{1}{(j-j_1+m_2+z)!(j-j_2-m_1+z)!}
\end{aligned}
$$

---

## 3. 结论一：C-G 对称性 —— 成立 ✅

**命题**

$$
S^{j_1 j_2}_{-n_1 \, -n_2 \, j \, -n}
\;=\; S^{j_2 j_1}_{m_2 m_1 j m}
\;=\; (-1)^{j_1+j_2-j}\, S^{j_1 j_2}_{m_1 m_2 j m}
\qquad (n_i = m_i,\; n = m)
$$

**为什么成立**：这就是两条标准对称性（Condon–Shortley 相位约定）的直接组合：

$$
\langle j_1 j_2,\,-m_1,\,-m_2\,|\,j,\,-m\rangle
= (-1)^{j_1+j_2-j}\,\langle j_1 j_2\, m_1 m_2\,|\,j m\rangle
\tag{S1}
$$

$$
\langle j_2 j_1\, m_2 m_1\,|\,j m\rangle
= (-1)^{j_1+j_2-j}\,\langle j_1 j_2\, m_1 m_2\,|\,j m\rangle
\tag{S2}
$$

取 $m_i = n_i$，$m=n$，则 (S1) 左边正是 $S^{j_1 j_2}_{-n_1 -n_2 j -n}$，(S2) 左边正是 $S^{j_2 j_1}_{m_2 m_1 j m}$，两者都等于右端，
故三者相等。（等价地，直接对 §2 的 Racah 形式做手稿里的 $m\to-n$ 变换也能得到 —— 手稿走的就是这条路。）

**sympy 验证**（脚本 §结论 1）：对 $(j_1,j_2)\in\{(\tfrac12,\tfrac12),(\tfrac12,\tfrac32),(\tfrac32,\tfrac52),(1,1),(1,2),(2,\tfrac32),(0,\tfrac12),(1,0)\}$
及物理相关组 $(1,\tfrac12),(1,\tfrac32),(1,\tfrac52),(1,2)$，遍历所有合法的 $j,m_1,m_2$：

- 共检验 **338 组** $(j_1,j_2,j,m_1,m_2)\times 3$ 个等式，
- 三个等式全部成立，**0 个反例**。

---

## 4. 结论二：$\overline{B}_{LS} = (-1)^{J_B+J_C+L-J_A} B_{LS}$ —— 成立 ✅

### 4.1 写成矩阵

记 $\lambda=\lambda_B-\lambda_C$。把物理的螺旋度组合 $(\lambda_B,\lambda_C)$（满足 $|\lambda_B-\lambda_C|\le J_A$）
当作行、$(L,S)$ 当作列，定义系数矩阵

$$
M_{(\lambda_B\lambda_C),\,(LS)}
= \sqrt{\frac{2L+1}{2J_A+1}}\,
\langle J_B \lambda_B,\; J_C(-\lambda_C)\,|\,S,\lambda\rangle\,
\langle L\,S\,0,\lambda\,|\,J_A,\lambda\rangle .
$$

于是 $h = M B$（$h$ 是螺旋度振幅矢量，$B$ 是 LS 振幅矢量）：$M$ 就是 §1.3 里正向系数 $K$ 的具体形式；
而手稿 §1.4 的"逆运算"（系数 $k$）成立，就等价于 $B = M^{T} h$，即 $k$ 是 $K$ 的转置。

> 注意：只有当"物理的螺旋度组合数 = 合法 $(L,S)$ 数"，$M$ 才是方阵、逆运算才谈得上。
> 对物理情形（$J_A=\tfrac12$，$J_B=1$，$J_C$ 为半整数）这个数目相等，脚本对每个算例都检查了这一点。

### 4.2 为什么"转置即逆"（$M^{T}M = I$）

$$
\sum_{\lambda_B\lambda_C} M_{(\lambda_B\lambda_C)(LS)}\, M_{(\lambda_B\lambda_C)(L'S')}
= \frac{\sqrt{(2L+1)(2L'+1)}}{2J_A+1}
\sum_{m} \underbrace{\Big[\sum_{\lambda_B-\lambda_C=m}
\langle J_B\lambda_B J_C(-\lambda_C)|S,m\rangle
\langle J_B\lambda_B J_C(-\lambda_C)|S',m\rangle\Big]}_{\text{(h2) }\;=\;\delta_{SS'}}
\langle LS0m|J_A m\rangle \langle L'S'0m|J_A m\rangle
$$

这里 (h2) 是螺旋度 C-G 的**部分正交性**（把 $m$ 固定的那些行拿出来，各块仍是正交列；
对物理的 $m$（$|m|\le J_A$）成立）。于是要求

$$
\sum_{m}\langle LS0m|J_A m\rangle\langle L'S0m|J_A m\rangle
= \frac{2J_A+1}{\sqrt{(2L+1)(2L'+1)}}\,\delta_{LL'}
\tag{h1}
$$

用 (S1)/(S2) 把它换成等价形式 $\langle LS0m|J_A m\rangle = (-1)^{S+m}\sqrt{\tfrac{2J_A+1}{2L+1}}\,\langle S J_A m,-m|L0\rangle$，
(h1) 等价于

$$
\sum_m \langle S J_A\, m,-m\,|\,L\,0\rangle\,\langle S J_A\, m,-m\,|\,L'\,0\rangle = \delta_{LL'} ,
$$

即那些（固定第三分量 $M=0$ 的）C-G 矢量正交归一 —— 成立。

**因此 $M^{T}M = I$：手稿 §1.4 的逆运算系数 $k$ 确实与正向系数 $K$ 互为转置，§1.4 的公式成立。**

### 4.3 主结论的证明

记手稿假设对应的"螺旋度翻转"算符 $P$：$(P h)_{\lambda_B\lambda_C} = h_{-\lambda_B,-\lambda_C}$。逐项算

$$
\begin{aligned}
(P M)_{(\lambda_B\lambda_C),(LS)}
&= M_{(-\lambda_B,-\lambda_C),(LS)}\\
&= \sqrt{\frac{2L+1}{2J_A+1}}
\underbrace{\langle J_B(-\lambda_B),J_C(\lambda_C)|S,-m\rangle}_{=(-1)^{J_B+J_C-S}\langle J_B\lambda_B,J_C(-\lambda_C)|S,m\rangle}
\underbrace{\langle LS0,-m|J_A,-m\rangle}_{=(-1)^{L+S-J_A}\langle LS0m|J_A m\rangle}\\
&= (-1)^{J_B+J_C-S+L+S-J_A}\; M_{(\lambda_B\lambda_C),(LS)}
= (-1)^{J_B+J_C+L-J_A}\; M_{(\lambda_B\lambda_C),(LS)} ,
\end{aligned}
$$

其中两处用了 (S1)（$S$ 在相位里自动抵消）。写成矩阵形式就是

$$
\boxed{\;P M = M D ,\qquad D_{LS} = (-1)^{J_B+J_C+L-J_A}\;}
$$

于是（$\bar h = P h$，并用 §4.2 的 $M^{-1} = M^{T}$）

$$
\overline{B} = M^{-1}\bar h = M^{-1}P\,h = \underbrace{M^{-1}P M}_{D}\,B = D B
\qquad\Longrightarrow\qquad
\boxed{\;\overline{B}_{LS} = (-1)^{J_B+J_C+L-J_A}\, B_{LS}\;}
$$

—— **成立**。注意这个证明只用到 (S1)（C-G 的对称性），并不依赖 (h1)/(h2)；后两者只是用来确认手稿那条"转置即逆"的路也走得通。

### 4.4 sympy 数值验证

对每个 $(J_A,J_B,J_C)$：构造 $M$、随机 $B$（有理数/复数都试）、$h=MB$、$\bar h=Ph$、$\bar B = M^{T}\bar h$，
再与 $(-1)^{J_B+J_C+L-J_A}B$ 逐项比较：

| $(J_A,J_B,J_C)$ | 螺旋度振幅数 = $(L,S)$ 数 | $M^{T}M=I$ | 往返 $M^{T}h=B$ | $PM=MD$ | $\bar B_{LS}=(-1)^{J_B+J_C+L-J_A}B_{LS}$ |
|---|---|---|---|---|---|
| $(1/2,\,1,\,1/2)$ | 4 | ✅ | ✅ | ✅ | ✅ |
| $(1/2,\,1,\,3/2)$ | 6 | ✅ | ✅ | ✅ | ✅ |
| $(1/2,\,1,\,5/2)$ | 6 | ✅ | ✅ | ✅ | ✅ |
| $(1/2,\,1,\,7/2)$ | 6 | ✅ | ✅ | ✅ | ✅ |
| $(3/2,\,1,\,1/2)$ | 6 | ✅ | ✅ | ✅ | ✅ |
| $(3/2,\,1,\,3/2)$ | 10 | ✅ | ✅ | ✅ | ✅ |

（$J_B=1$ 对应 $J/\psi$，$J_C$ 是 $pK$ 系统的自旋，$J_A=1/2$ 是 $\Lambda_b$；$(3/2,\cdot,\cdot)$ 的两行是脱离物理情形的普适性检查。）
辅助恒等式 (h1) 与 (h2) 也逐项验证通过。脚本总共 **1260 个断言，0 个失败**。

**相位约定交叉检查**（(h) 组里一并跑了）：以 $(J_A,J_B,J_C)=(1/2,1,1/2)$ 为例，
$(L,S) = (0,\tfrac12),(1,\tfrac12),(1,\tfrac32),(2,\tfrac32)$ 对应的相位是 $[-1,+1,+1,-1]$

- $(-1)^{J_B+J_C-L-J_A}$：与结果**恒等**（因为 $2L$ 是偶数，$(-1)^{-L}=(-1)^{L}$）—— 所以 $L$ 指数上的符号随便取；
- $(-1)^{J_B+J_C-L+J_A}$、$(-1)^{J_B+J_C+L+J_A}$、$(-1)^{L-J_A}$：与结果**不符，排除** —— 即 $-J_A$ 这个符号不能改（$2J_A$ 为奇/偶决定了它真的不同）。

**$(J_A,J_B,J_C)=(1/2,1,1/2)$ 的显式系数矩阵**（行：$(\lambda_B,\lambda_C)=(-1,-\tfrac12),(0,-\tfrac12),(0,\tfrac12),(1,\tfrac12)$；
列：$(L,S)=(0,\tfrac12),(1,\tfrac12),(1,\tfrac32),(2,\tfrac32)$）：

$$
M=\left[\begin{matrix}
-\frac{\sqrt{3}}{3} & -\frac{\sqrt{3}}{3} & -\frac{\sqrt{6}}{6} & -\frac{\sqrt{6}}{6}\\
-\frac{\sqrt{6}}{6} &  \frac{\sqrt{6}}{6} & -\frac{\sqrt{3}}{3} &  \frac{\sqrt{3}}{3}\\
 \frac{\sqrt{6}}{6} &  \frac{\sqrt{6}}{6} & -\frac{\sqrt{3}}{3} & -\frac{\sqrt{3}}{3}\\
 \frac{\sqrt{3}}{3} & -\frac{\sqrt{3}}{3} & -\frac{\sqrt{6}}{6} &  \frac{\sqrt{6}}{6}
\end{matrix}\right],
\qquad M^{T}M = I .
$$

---

## 5. 小结

1. **结论一成立**：$S^{j_1 j_2}_{-n_1\,-n_2\,j\,-n} = S^{j_2 j_1}_{m_2 m_1 j m} = (-1)^{j_1+j_2-j} S^{j_1 j_2}_{m_1 m_2 j m}$
   —— 就是 C-G 的两条标准对称性 (S1)、(S2)。
2. **结论二成立**：在 $\mathcal{H}_{\lambda_B\lambda_C} = \overline{\mathcal{H}}_{-\lambda_B,-\lambda_C}$ 的前提下，
   $\overline{B}_{LS} = (-1)^{J_B+J_C+L-J_A} B_{LS}$；且手稿 §1.4 的逆运算成立 ——
   逆运算系数 $k$ 就是正向系数 $K$ 的转置（$k_{LS,\lambda_B\lambda_C}=K_{\lambda_B\lambda_C,LS}$，等价地 $M^{T}M=I$）。
   关键的一步是 $PM = MD$，它只用到 (S1)。
3. **"$K=k$"（逆运算系数 = 正向系数）是对的**，文献里是同一条"正交变换"（见 §6）；注意约定：两边归一化一致、$\lambda_C$ 的负号一致、只对物理螺旋度组合成立。
4. 对 $\Lambda_b\to J/\psi\,(pK)$ 的实际情形（$J_A=\tfrac12$，$J_B=1$，$J_C$ 半整数）：
   $\overline{B}_{LS} = (-1)^{J_C + L - 1/2}\,B_{LS}$ —— 即共轭振幅与本源振幅只差一个**与 $L$ 有关**的符号，
   $S$ 不出现在相位里。

---

## 6. 文献佐证：手稿的写法与文献一致

（用网络检索核对了 §1 的正向公式、以及 §1.4"逆运算 = 同一套系数"这条。文献编号见 §7。）

手稿的公式就是螺旋度形式学 [1] 里的 $LS$ 展开；**正向公式**与文献逐字一致
（同样的 $\mathcal{H}_{\lambda_B\lambda_C}$、$B_{LS}$、$\sqrt{(2L+1)/(2J_A+1)}$ 和两个 C-G，
连 $\lambda_C$ 前的负号都一样）：

- **[4]**（LHCb-PUB-2010-003）Eq. 23–24：
  $A_{\lambda_1\lambda_2}=\sum_{LS}\left(\frac{2L+1}{2J+1}\right)^{1/2}
  \langle L\,0\,;S(\lambda_1{-}\lambda_2)\,|\,J(\lambda_1{-}\lambda_2)\rangle
  \langle S_1\lambda_1\,;S_2(-\lambda_2)\,|\,S(\lambda_1{-}\lambda_2)\rangle\,B_{LS}$
- **[7]**（pentaquark 综述 Eq. 2）—— 用的正是 $\Lambda_b\to J/\psi\,\Lambda^*$ 这个道；**[6]**（Eq. 11）同式
- **[8]**（CERN-THESIS-2021-303 §3.4.5 Eq. 3.83，同样的 $\sqrt{(2L+1)/(2J_A+1)}$ 结构）
- 其它独立出现处（据检索摘要，未逐一核对原文）：IHEP 的 $\Lambda_b\to J/\psi pK$ 振幅分析报告、BESIII 的
  $\psi(3686)\to\Lambda\bar\Sigma^0\pi^0$ 分析（用 Chung 的 LS 公式）、Bonn 学位论文附录 B 的变换矩阵元

**"逆运算 = 同一套系数"**：JPAC 的 *What is the right formalism to search for resonances?* [2] 正文明确写：

> "The relation between the helicity and LS basis is a **straightforward orthogonal transformation**."

正交变换 $\Rightarrow$ 逆变换就是转置、系数完全相同 ✓。其续作 [3]（专门讲 $\Lambda_b\to J/\psi pK$ 的 pentaquark 链）
同样在这两个基之间来回换算。

LHCb 自己的公开材料里也直接写了反方向：[5]（LHCb-PAPER-2022-002 的 supplementary）中
Table 19 用到的 spin-orbit 耦合 "can be expressed in terms of the helicity couplings"，
式子里带 $\sqrt{(2L+1)/(2J_A+1)}$ 型归一化和 Wigner 3j —— 即实际分析中用的正是这条转置关系。

**约定上的坑**（文献里能踩到的）：

1. **归一化必须两边一致**。JPAC 把阈值因子单独提出来：$G^j_{j\pm1}(s)=p^{j\pm1}q^j\hat G^j_{j\pm1}(s)$；
   若 LS 振幅里带了这类因子，"同一套系数"就不再成立，逆变换要带上相应的逆因子（对角阵）。
2. $\lambda_C$ 前负号的约定要前后一致；JPAC II 提到 $\langle L\,0;S\lambda|j\lambda\rangle$ 与
   $\langle S\lambda;L\,0|j\lambda\rangle$ 只差个符号（对各 $L$ 是 $\pm$）。
3. 只对**物理的螺旋度组合**（$|\lambda_B-\lambda_C|\le J_A$）成立，且要求个数与 $(L,S)$ 个数相等。

（抓 PDF 时 cds.cern.ch / arxiv.org 等域名被网络策略拦了，上面引文来自检索返回的正文摘录；公式结构在多个独立来源里互相印证。§4.4 的精确符号计算与这些文献结论一致。）

---

## 7. 参考文献

（本表与 LaTeX 附录 `temp/ana_appendix_ls_couplings.tex` 末尾注释里的 `\bibitem` 一一对应。）

1. M. Jacob and G. C. Wick, *On the general theory of collisions for particles with spin*,
   Annals Phys. **7** (1959) 404.
2. M. Mikhasenko *et al.* [JPAC], *What is the right formalism to search for resonances?*,
   Eur. Phys. J. C **78** (2018) 229, [arXiv:1712.02815](https://arxiv.org/abs/1712.02815).
   —— 明确写"螺旋度基与 LS 基之间是正交变换"。
3. A. Pilloni *et al.* [JPAC], *What is the right formalism to search for resonances? II. The pentaquark chain*,
   Eur. Phys. J. C **78** (2018) 727, [arXiv:1805.02113](https://arxiv.org/abs/1805.02113).
   —— 针对 $\Lambda_b\to J/\psi pK$ 的 pentaquark 链。
4. LHCb public note [LHCb-PUB-2010-003](http://cds.cern.ch/record/1236331)（Eq. 23–24 即手稿的正向公式）。
5. LHCb collaboration, [Supplementary material for LHCb-PAPER-2022-002](https://lhcbproject.web.cern.ch/lhcbproject/Publications/p/Directory_LHCb-PAPER-2022-002/supplementary/supplementary.pdf)
   —— Table 19 用 LS 耦合表示螺旋度耦合。
6. A. Ali, J. S. Lange and S. Stone, *Exotics: Heavy pentaquarks and tetraquarks*,
   Prog. Part. Nucl. Phys. **97** (2017) 123, [arXiv:1706.00610](https://arxiv.org/abs/1706.00610)（Eq. 11 为同一正向公式）。
7. *Pentaquark* review article, [PDF](https://www.nuklearforum.ch/sites/default/files/Pentaquark_Article.pdf)
   —— Eq. 2 为同一正向公式，应用于 $\Lambda_b^0\to J/\psi\,\Lambda^*$。
8. CERN-THESIS-2021-303, §3.4.5 Eq. 3.83, [PDF](https://repository.cern/records/rtpeh-v9p18/files/CERN-THESIS-2021-303.pdf?download=1)。

> 说明：检索返回的摘录里 [6][7][8] 的排版公式有 OCR 残缺，本表按结构一致的原则列出；
> 需要精确引用时请核对原文。§3–§4 的结论不依赖这些引文，引文只用于说明写法与文献一致。

---

## 附：验证脚本的运行方式

本机 python 无 sympy、无外网，sympy 取自 cvmfs（LbEnv 的 python3.12）：

```bash
export PYTHONPATH=/cvmfs/lhcb.cern.ch/lib/lcg/releases/sympy/1.14.0-246b9/x86_64-el9-gcc13-opt/lib/python3.12/site-packages:\
/cvmfs/lhcb.cern.ch/lib/lcg/releases/mpmath/1.2.1-2438e/x86_64-el9-gcc13-opt/lib/python3.11/site-packages
/cvmfs/lhcb.cern.ch/lib/var/lib/LbEnv/3985/stable/linux-64/bin/python3 temp/verify_cg_bs.py | tee temp/verify_cg_bs.log
```

（脚本内 $\langle j_1 m_1 j_2 m_2|j m\rangle$ 直接调用 `sympy.physics.wigner.clebsch_gordan`，全部按精确表达式比较，无浮点近似。）
