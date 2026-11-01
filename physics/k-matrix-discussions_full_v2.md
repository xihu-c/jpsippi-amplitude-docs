# K-matrix专题讨论
### 质量分布: K-matrix 的通用描述

![一张典型的共振态费曼图](feynman-bw.png)

**记号.** 以下符号出现在后文的各个公式中.

- **$s$** — 两体系统的不变质量平方: $s = m_{ab}^2 = (p_1 + p_2)^2$. 在 $\Lambda_b^0 \to J/\psi \, p \, K^-$ 分析中, $s = m_{J/\psi p}^2$.
- **$q_a(\sqrt{s}, m_{1a}, m_{2a})$** — 道 $a$ 的质心系（碎裂）动量, 子粒子质量为 $m_{1a}, m_{2a}$:
  $$q_a = \frac{\sqrt{\big(s - (m_{1a}+m_{2a})^2\big)\big(s - (m_{1a}-m_{2a})^2\big)}}{2\sqrt{s}}.$$
  阈值以下 ($s < (m_{1a}+m_{2a})^2$) 取 $q_a = i\sqrt{-q_a^2}$.
- **$\rho_a(s)$** — 道 $a$ 的两体相空间因子:
  $$\rho_a(s) = \frac{2q_a}{\sqrt{s}}.$$
  阈值以下为纯虚数.
- **$n_a$** — 道 $a$ 的 Blatt-Weisskopf 角动量势垒因子. 其中 $L_a$ 为轨道角动量, $r$ 为相互作用半径（代码中固定为 $3.0\ \mathrm{GeV}^{-1}$）, $q_{a0}$ 为参考动量（在参考质量处计算; 对 $J/\psi p$ 为 $5.0\ \mathrm{GeV}$）:
  $$n_a = \left(\frac{q_a}{q_{a0}}\right)^{L_a} \cdot \frac{F_{L_a}(q_a r)}{F_{L_a}(q_{a0} r)},$$
  其中 $F_L$ 是 Blatt-Weisskopf 形函数. 前几个 $L$ 的 $F_L^2$ 值（记 $z \equiv qr$）为:
  $$F_{0}^{2}(z)=1, \qquad F_{1}^{2}(z)=\frac{1}{1+z^{2}}, \qquad F_{2}^{2}(z)=\frac{1}{9+3z^{2}+z^{4}}.$$
  对 $S$ 波 ($L=0$), $n_a = 1$. 在代码中势垒因子以平方形式 ($n_a^2$) 出现在 $\rho$ 和输出归一化中.

一个典型的衰变矩阵元对应上图的 (a), 它描述共振态 $\mathrm{r}$ 到二体末态 $b_1 b_2$ 的衰变. 衰变的具体过程可以很复杂, 比如由初态 $\mathrm{r}$ 可以衰变到 $c_1 c_2$, 再由  $c_1 c_2$ 重新散射到末态 $b_1 b_2$, 如图 (b) (c) 所示. K矩阵模型可处理这样的复杂的衰变模式. 我们首先写下衰变 $S$ 算符的形式:
$$S = I + 2i\mathcal{T},$$
式中的系数2是为了方便计算而选取的系数. 算符 $\mathcal{T}$ 就是我们常说的 "转移算符 (transition operator)". 

引入 $K$ 算符, 它满足
$$K^{-1} = \mathcal{T}^{-1} + iI, $$

由于 S 算符是幺正的, K 算符是一个厄米算符; 由于 $S$ 算符的时间反演不变性, $K$ 算符是对称算符. 也就是说它可以表示为一个实的、对称的矩阵.

根据 $K$ 算符将 $\mathcal{T}$ 算符反解出来, 可以得到
$$\mathcal{T} = K(I-iK)^{-1} = (I-iK)^{-1}K. $$


根据 S 算符的幺正性可得
$$ S S^\dagger = S^\dagger S= I.$$
也就是说,
$$ I + 2i\mathcal{T} -2i \mathcal{T}^\dagger + 4 \mathcal{T} \mathcal{T}^\dagger = I. $$
上式消去两边的单位算符 $I$, 整理得到
$$ 2\mathcal{T} \mathcal{T}^\dagger = i\mathcal{T}^\dagger - i\mathcal{T} ,$$
两边同乘2得到
$$ 2i\mathcal{T} \mathcal{T}^\dagger = \mathcal{T} - \mathcal{T}^\dagger .$$
将上式的两边同时左乘 $\mathcal{T}^{-1}$, 右乘 $(\mathcal{T}^\dagger)^{-1}= (\mathcal{T}^{-1})^\dagger$, 得到
$$(\mathcal{T}^{-1})^\dagger - \mathcal{T}^{-1} = 2iI.$$
移项得到
$$\mathcal{T}^{-1} + iI = (\mathcal{T}^{-1})^\dagger - iI,$$
即
$$\mathcal{T}^{-1} + iI = (\mathcal{T}^{-1} + iI)^\dagger.$$
这个式子两边都是厄米的.
由此证明 K 算符的厄米性.

$\Box$

我们看 $K$ 矩阵元与费曼图的关系.
还是使用由初态 $a$ 向 末态 $b$ 衰变的S矩阵元 $\mathcal{M}_{ba}$ 来写. 它和转移矩阵 $\mathcal{T}_{ba}$ 之间相差一个相空间因子.
相应地, 写下 $\mathcal{M}_{ba}$ 与 K 矩阵元的变换关系:
$$ n_{b}[\mathcal{M}^{-1}]_{b a}n_{a}=[\mathcal{K}^{-1}]_{b a}-i\delta_{b a}\rho_{a} n_{a}^{2}. $$
将上式两边右乘 $n^{-1} \mathcal{M}$, 左乘 $\mathcal{K}$, 得到
$$\sum_{c,d} \mathcal{K}_{bd} n_d [\mathcal{M}^{-1}]_{dc}n_c n_c^{-1} \mathcal{M}_{ca} = \sum_{c,d} \big( \mathcal{K}_{bd} [\mathcal{K}^{-1}]_{dc} n_c^{-1} - i \mathcal{K}_{bd}\delta_{dc}\rho_c n_c^2 n_c^{-1} \big)\mathcal{M}_{ca}.$$

整理得到
$$\mathcal{K}_{ba} n_a = \sum_c (\delta_{bc}  - i\rho_c n_c^2 \mathcal{K}_{bc} )n_c^{-1} \mathcal{M}_{ca} .$$
计矩阵 $[I - i \mathcal{K}\rho n^2]_{bc} = \delta_{bc} - i\rho_c n_c^2 \mathcal{K}_{bc}$, 上式两边同时左乘这一矩阵的逆, 得到
$$\sum_d [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} \mathcal{K}_{da} n_a = \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc} n_c^{-1} \mathcal{M}_{ca},  $$
上式右边等于
$$
\begin{aligned}
& \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc} n_c^{-1} \mathcal{M}_{ca}\\
= & \sum_c \delta_{bc} n_c^{-1} \mathcal{M}_{ca} \\
= & n_b^{-1}\mathcal{M}_{ba}.
\end{aligned}
$$

最终得到 
$$\mathcal{M}_{ba} = n_b \sum_c [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} \mathcal{K}_{ca} n_a,$$
即PDG中的
$$\mathcal{M} = n \sum_c (I - i \mathcal{K}\rho n^2)^{-1} \mathcal{K} n.$$


$\Box$


这是我们用于计算振幅和概率所使用的式子.
$K$ 矩阵是两体质心能量的平方 $s$ 的函数, 一般表示为如下形式:
$$\mathcal{K}_{ba}(s) = \sum_{\mathrm{r}} \frac{g^\mathrm{r}_b g^\mathrm{r}_a}{m_\mathrm{r}^2 - s} + f_{ba}(s), $$
式中的 $g$ 为耦合系数, 可以为正或为负.
前面的求和项代表图 (c) 中 $c_1 c_2 \to b_1 b_2$ 经历共振态 $\mathrm{r}$ 的过程的总和 (图中为了区分初态共振态 $\mathrm{r}$, 所以加了撇号); 最后的 $f_{ba}(s)$ 代表平滑的非共振项, 对应图 (b) 中 $c_1 c_2 $ 经由非共振过程到达 $ b_1 b_2$. 所以一个 K 矩阵元代表两体散射经过各种共振态和非共振态的总和. 
而 $(I - i \mathcal{K}\rho n^2)^{-1}$ 使用泰勒展开, 约等于 $I + i\mathcal{K}\rho n^2 + (i\mathcal{K}\rho n^2)^2 + \cdots$, 相当于一连串这种圈图结构的总和, 不限项数, 且中间可以经过各个共振态及非共振态的排列组合.

图 (b) (c) 中由初态 $\mathrm{r}$ 到 $c_1 c_2$ 的部分由 $P$ 矢量 ($P$-vector) 来
描述. P 矢量分量的形式与 K 矩阵元相似, 但是它可以是复的.
完整的产生振幅 (production amplitude) 写作
$$\mathcal{A}_b = n_b \sum_c  [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} \mathcal{P}_c,$$
其中
$$\mathcal{P}_c = \sum_\mathrm{r} \frac{\alpha^\mathrm{r} g^\mathrm{r}_c}{m_\mathrm{r}^2 - s} + \mathcal{F}_c.$$


如果初态是确定的共振态 $\mathrm{r}$, 那么上式就不用求和符号,
$$\mathcal{P}^\mathrm{r}_c =  \frac{\alpha^\mathrm{r} g^\mathrm{r}_c}{m_\mathrm{r}^2 - s}.$$

当 K 矩阵为一维矩阵 (一个数) 时, 上述 $\mathcal{A}_b$ 的表达式退化为 Breit-Wigner 形式. 可见 Breit-Wigner 模型的虚部是来自高阶项中的多次重复散射.

值得注意的是, 上面的一系列式子涉及质心系中动量 $q$ 的计算. 如果遇到 $q^2<0$, 也就是衰变母粒子的质量小于两个衰变产物之和, 取
$$q = i\sqrt{-q^2}$$
这一分支.

$P_c^+$ 可能衰变至 $\Sigma_c \overline{D}$, $\Sigma_c \overline{D}^{*}$, $\Sigma_c^{*} \overline{D}$ 态. 其中 $\Sigma_c^{*}$ 的自旋宇称为 ${\frac32}^+$，$\overline{D}^{*}$ 的自旋宇称为 $1^-$.

### 质量分布: K-matrix 的代码实现
**旧版的默认调用函数是 `Default_KMatrix`, 新版的默认调用函数是 `Equilibration_KMatrix`.**

在这套代码中, K-matrix 模型的实现大致与前面的介绍相同. 但是有两个细微的差别:

1. 在 S 波分波中, 当共振态质量接近某个衰变道的阈值时, 代码施行受 Flatté 模型启发的极点质量修正. 此修正将 K 矩阵的高阶再散射项重求和并吸收进极点定义; 在数学上直接使用裸拟合质量 $m_{\text{fit}}$ 是等价的. 修正仅加速 $(I - i\mathcal{K}\rho)^{-1}$ 级数的收敛, 从而在有限截断下提高数值精度. 具体地, 代码计算 $i g^2 \rho_{\text{channel}}$ 的实部, 并将其吸收进共振态的极点质量 $m_0$ 中, 即
   $$ m_0^2 = m_{\text{fit}}^2 + \operatorname{Re} \big( i g^2 \rho_{\text{channel}}(m_{\text{fit}}) \big), $$
   其中 $\rho_{\text{channel}}$ 使用带展宽的复质量 $M - i\Gamma/2$ 来计算（见第 2 点）. 修正后的传播子分母依然保持 $1/(m_0^2 - s)$ 的形式, 而非完整的 Flatté 传播子 $1/(M_0^2 - s - i M_0 \Gamma(s))$. 
2. 在 S 波分波中描述相空间因子 $\rho$ 时, 亦即计算质心动量 $q(\sqrt{s}, m_1, m_2)$ 时, 允许 $m_1$, $m_2$ 有展宽, 质量写成复数形式 $M - i\Gamma/2$.

执行步骤如下:

首先, 通过 `kernel_calEva.cu` 中的 `cuda_configure_Pc_KMatrix` 函数来对各个共振态和非共振态根据 $J^P$ 来分门别类, 并编号. 只有 $J^P$ 相同的态才能出现在同一个 K 矩阵中. 如果两个共振态的$J^P$ 相同, 那么在质量谱上将出现双峰结构, 这是顺理成章的. 这里利用到了一个内部变量 `ik` 来对 $J^P$ 进行标识（在新代码中由函数 `KMatrix::get_spin_parity_index(spin2, parity)` 计算）:

| `ik` 的数值 | $J^P$ |
|:----------:|:-------:|
| 0         | ${\frac{1}{2}}^{-}$|
| 1         | ${\frac{3}{2}}^{-}$|
| 2         | ${\frac{1}{2}}^{+}$|
| 3         | ${\frac{3}{2}}^{+}$|

对 K 矩阵的计算在 `cu_DPFPropogator.cu` 文件中的 `Default_KMatrix` 函数.
这个函数比较长, 简述其流程如下:

1. 初始化内部变量. 将所需质量硬编码在函数内部.
2. 定义 4x4 K 矩阵的第几行代表什么衰变, 以及这个衰变对应的相空间因子 $\rho$ (乘上角动量压低因子后用长度为4的数组 `rho` 表示). 对应关系如下 ($p$ 波未考虑 $\Sigma_c^{*}\overline{D}^{*}$):

| $J^P$    | 衰变道 0 | 衰变道 1 | 衰变道2 | 衰变道3 |
|:--------:|:-------:|:-------:|:-------:|:-------:|
| ${\frac{1}{2}}^{-}$| $J/\psi p$ | $\Sigma_c^{}\overline{D}^{*}$ | $\Sigma_c^{*}\overline{D}^{*}$ |$\Sigma_c^{}\overline{D}^{}$ |
| ${\frac{3}{2}}^{-}$| $J/\psi p$ | $\Sigma_c^{}\overline{D}^{*}$ | $\Sigma_c^{*}\overline{D}^{*}$ |$\Sigma_c^{*}\overline{D}^{}$ |
| ${\frac{1}{2}}^{+}$, ${\frac{3}{2}}^{+}$| $J/\psi p$ | $\Sigma_c^{}\overline{D}^{*}$ | $\Sigma_c^{}\overline{D}^{}$ |$\Sigma_c^{*}\overline{D}^{}$ |

3. 读入拟合参数 (耦合因子 $g$ 存放在 `g_alpha`, 非共振态参数 $f$ 存放在 `f_scat`)
4. 统计共振态个数到内部变量 `Npole`, 指定 S 波的各共振态的 Flatté 阈值衰变道, 并修正该共振态的极点质量. 这个阈值衰变道的编号用 `iChannel` 表示, 该编号与第 2 步的衰变道无关. 规则如下:

| 共振态 |  Flatté 阈值衰变道 | `iChannel` |
|:---:|----|----|
|$P_c(4457)^+$|$\Sigma_c^{}\overline{D}^{*}$|1|
|$P_c(4500)^+$|不修正|0|
|$P_c(4312)^+$|$\Sigma_c^{}\overline{D}^{}$|3|
|$P_c(4440)^+$|$\Sigma_c^{}\overline{D}^{*}$|1|
|无|$\Sigma_c^{*}\overline{D}^{}$|2|

5. 构造 P 矢量, 存储到 4 维数组 `mg`, 构造 K 矩阵并存储到 4x4 维数组 `kma`.
6. 计算 $(I - i \mathcal{K}\rho n^2)$ 存储到 `KK`.
7. 计算它的逆矩阵的第一行 $[(I - i \mathcal{K}\rho n^2)^{-1}]_{0b}$ 存储到 `T`. 因为我们只需要末态 $J/\psi p$ 的产生振幅 $\mathcal{A}_0$, 不需要其他行. 
8. 输出五夸克共振态  $\mathrm{r} \to J/\psi p$ 的产生振幅 $n_b\times \sum_c [(I - i \mathcal{K}\rho n^2)^{-1}]_{0c}\mathcal{P}^\mathrm{r}_c$, 以及非共振态  $c_1c_2 \to J/\psi p$ 的产生振幅 $[(I - i \mathcal{K}\rho n^2)^{-1}]_{0c}$, 存储到复的数组 `Mtr`.

   - 注意代码实现与上述公式有细微的全局因子差异: 在构造 $I - i\mathcal{K}\rho$ 时, 代码将 $\mathrm{ms[0]} = \prod_{k} (m_{0,k}^2 - s)$ 吸收进了对角元 (见步骤 6), 使得矩阵求逆后自然带出一个全局因子. 同时在输出时, 非共振态项额外乘了 $\mathrm{ms[0]}$, 共振态项则通过 `mg` 中已吸收的 `ms[i+1]` 因子自动补偿. P 矢量里的 $\alpha^\mathrm{r}$ 被视为 1.
   
   - $n_b$ 在代码中记录为 `na`, 是 $J/\psi p$ 道的 Blatt-Weisskopf 角动量势垒因子, 仅在非 $S$ 波时启用.

### 区分同位旋的变体: `Isospin_KMatrix`

**本章节可跳过 —— 该函数在各版代码中均非默认实现函数, 仅为默认实现函数的一个补充.**

当 `ISOSPIN_SIGMACD` 标志位开启时, 第 958 行的分配器 `KMatrix()` 调用 `Isospin_KMatrix` 而非 `Default_KMatrix`. 这一变体将 K 矩阵从 4×4 扩展到 **7×7**, 区分了 $\Sigma_c^{(*)}$ 和 $D^{(*)}$ 态的同位旋分量. 其结构与 `Default_KMatrix` 类似; 这里只强调不同之处.

`Default_KMatrix` 对 $\Sigma_c^{(*)}$ 和 $D^{(*)}$ 态使用同位旋平均的质量和半宽度. 同位旋变体则将它们分开: 例如 $\Sigma_c^{++}$ 与 $\Sigma_c^{+}$ 的质量和宽度略有不同, 而 $P_c^{+}$ 态通过 Clebsch-Gordan 系数与这些分量耦合.

7 个道以及它们与底层 4×4 参数化的关系如下:

| 7道指标 | 物理道 | 同位旋因子 | 映射到4×4指标 |
|:--:|:--|:--:|:--:|
| 0 | $J/\psi \, p$ | $1$ | 0 |
| 1 | $D^{*-}\,\Sigma_c^{++}$ | $+\sqrt{2/3}$ | 1 |
| 2 | $D^{*0}\,\Sigma_c^{+}$ | $-\sqrt{1/3}$ | 1 |
| 3 | $D^{*-}\,\Sigma_c^{*++}$ (或 $\Sigma_c^{++}$)| $+\sqrt{2/3}$ | 2 |
| 4 | $D^{*0}\,\Sigma_c^{*+}$ (或 $\Sigma_c^{+}$)| $-\sqrt{1/3}$ | 2 |
| 5 | $D^{-}\,\Sigma_c^{++}$ (或 $\Sigma_c^{*++}$)| $+\sqrt{2/3}$ | 3 |
| 6 | $D^{0}\,\Sigma_c^{+}$ (或 $\Sigma_c^{*+}$)| $-\sqrt{1/3}$ | 3 |

指标 3–6 的具体物理道取决于 $J^P$, 遵循与 `Default_KMatrix` 相同的道模式. 从 7 道指标 $i$ 到 4 道指标 ("prime index") 的映射为 $i' = \lfloor (i+1)/2 \rfloor$: $i=0$ 映射到 0, $i=1,2$ 映射到 1, $i=3,4$ 映射到 2, $i=5,6$ 映射到 3.

同位旋因子是将同位旋-1/2 态 ($\Sigma_c^{(*)}$, $D^{(*)}$) 耦合为 $I=1/2$ $P_c^{+}$ 系统的 Clebsch-Gordan 系数:

$$ \langle \tfrac{1}{2}, +\tfrac{1}{2} | 1,0; \tfrac{1}{2},0 \rangle = +\sqrt{2/3} \approx 0.8165, \qquad
   \langle \tfrac{1}{2}, -\tfrac{1}{2} | 1,1; \tfrac{1}{2},0 \rangle = -\sqrt{1/3} \approx -0.5774. $$

奇数指标的道 $(1,3,5)$ 携带 $+\sqrt{2/3}$ 因子 —— 它们对应 $D^{(*)-}\Sigma_c^{(*++)}$ 分量. 偶数指标的道 $(2,4,6)$ 携带 $-\sqrt{1/3}$ 因子 —— 它们对应 $D^{(*)0}\Sigma_c^{(*)+}$ 分量. 道 0 不受影响.

**7×7 $\rho$ 数组的构造.** 对每个 $J^P$, 六个道 (1–6) 使用同位旋特定的质量和半宽度来填充. 对于 $S$ 波, 所有道 1–6 使用带适当半宽度的复质量. 对于 $P$ 波, 使用带势垒因子的实质量.

**带同位旋的 Flatté 近阈值修正.** 质量修正与 `Default_KMatrix` 不同. 对于耦合到 `iChannel == 1` 或 `3` 的极点, 阈值道的两个同位旋分量被分别计算并按同位旋权重组合:

$$ m_0^2 = m_{\text{fit}}^2 + \operatorname{Re}\!\Big( i\,\frac{g^2}{3}\,\big(2\cdot\rho_{\text{ch},D^{(*)-}\Sigma_c^{++}} + 1\cdot\rho_{\text{ch},D^{(*)0}\Sigma_c^{+}}\big) \Big). $$

分子中的因子 $2$ 和 $1$ 来自两个分量的同位旋系数平方 $(2/3)$ 和 $(1/3)$. 公共的 $1/3$ 被提取到 $g^2$ 中.

**K 矩阵构造与同位旋约化.** 7×7 K 矩阵由 4×4 底层参数 $(g_\alpha, f_{\text{scat}})$ 通过将每个矩阵元乘以相应的同位旋因子乘积而构造:

$$ K_{ij} = \mathrm{iso}_i \cdot \mathrm{iso}_j \cdot \Big( f'_{i' j'} \cdot ms[0] + \sum_k g_{k,i'} \, mg_{k,j'} \Big), $$

其中 $i', j'$ 是 4×4 prime 指标, $\mathrm{iso}_0 = 1$, $\mathrm{iso}_{i>0} = \text{isospin\_factors}[(i+1)\%2]$.

求解 7×7 线性方程组得到 $T_j = [(I - i\mathcal{K}\rho)^{-1}]_{0j}$ 后, 将解约化回 4 个道, 通过对同位旋对求和:

$$ T^{\text{4ch}}_0 = T_0, \qquad
   T^{\text{4ch}}_1 = +\sqrt{\tfrac{2}{3}}\,T_1 - \sqrt{\tfrac{1}{3}}\,T_2, \qquad
   T^{\text{4ch}}_2 = +\sqrt{\tfrac{2}{3}}\,T_3 - \sqrt{\tfrac{1}{3}}\,T_4, \qquad
   T^{\text{4ch}}_3 = +\sqrt{\tfrac{2}{3}}\,T_5 - \sqrt{\tfrac{1}{3}}\,T_6. $$

此约化在数学上等价于将同位旋因子在求逆之前施于耦合常数上; 代码而将因子施于 $T$ 上, 以免修改参数数组.

后续步骤 —— P 矢量乘法、全局因子处理、$n_b$ 势垒因子 —— 均与 `Default_KMatrix` 相同.

### 新版代码（仅 `Equilibration_KMatrix`）

K 矩阵的计算已重写于 `include/device/lineshapes.cuh`，位于命名空间 `Device::Lineshapes` 内。代码为模板化的 C++。参数的读取通过 `Parameters::AmplitudeParameters` 进行，而非原始的 `float*` 数组。质量和宽度集中存放于 `Constant::Mass::Float` 和 `Constant::HalfWidth::Float`。

在默认路径中，Flatté 近阈值质量修正不再在 K 矩阵函数内部进行。在 `Default_KMatrix`、`Epsilon_KMatrix` 和 `Equilibration_KMatrix` 中，极点质量 $m_0$ 直接从参数对象读取；假设它已在上游被修正。仅 `Isospin_KMatrix` 保留了原位的 Flatté 修正。

以下的执行流程描述 `Equilibration_KMatrix`，即当前默认生效的变体。其他变体的差异在行文中注明。

**步骤 1 — 初始化。** 质量和半宽度取自集中常量 `Constant::Mass::Float` 和 `Constant::HalfWidth::Float`。轨道角动量设为：正宇称态（$P$ 波）取 $L = 1$，负宇称态（$S$ 波）取 $L = 0$。

**步骤 2 — 计算相空间因子 $\rho$。** 对每个衰变道计算相空间因子 $\rho$（已乘上角动量势垒因子的平方 $n^2$），存入长度为 4 的数组 `rho`。道到 $\rho$ 的映射与旧代码相同：

| $J^P$ | $\rho[0]$ | $\rho[1]$ | $\rho[2]$ | $\rho[3]$ |
|:--|:--|:--|:--|:--|
| $1/2^-$ | $J/\psi p$（带势垒） | $\Sigma_c \bar{D}^*$（复） | $\Sigma_c^* \bar{D}^*$（复） | $\Sigma_c \bar{D}$（复） |
| $3/2^-$ | $J/\psi p$（带势垒） | $\Sigma_c \bar{D}^*$（复） | $\Sigma_c^* \bar{D}^*$（复） | $\Sigma_c^* \bar{D}$（复） |
| $1/2^+$, $3/2^+$ | $J/\psi p$（带势垒） | $\Sigma_c \bar{D}^*$（实, 带势垒） | $\Sigma_c \bar{D}$（实, 带势垒） | $\Sigma_c^* \bar{D}$（实, 带势垒） |

对 $S$ 波道（$1/2^-$ 和 $3/2^-$ 下的 $\rho[1]$–$\rho[3]$），子粒子质量为复数（$M - i\Gamma/2$），势垒因子为 1。对 $P$ 波道，使用实质量，并包含势垒因子 $n^2 = (q/q_0)^{2L} \cdot F_L^2(q r) / F_L^2(q_0 r)$。

**步骤 3 — 配置耦合 $g_a^\mathrm{r}$ 并计算分母 $m^2 - s$。**

`coupled_to_channel()` 判断给定的极点（共振态）耦合到哪些道。每个极点都耦合到 `Jpsip`；此外每个极点至多耦合到一个额外的道（例如 `SigmacDst` 对应 $P_c(4457)^+$ 和 $P_c(4440)^+$，`SigmacD` 对应 $1/2^-$ 下的 $P_c(4312)^+$）。`SigmacstDst` 和 `SigmacstD` 没有极点耦合。耦合值从 `Kmatrix_alpha` 读取。

为避免显式除以 $(m^2 - s)$，代码累积这些分母的乘积。对每个道 $i$，用累进乘积 `product_delta_s` 追踪耦合到该道的极点。当处理某个极点时，其 K 矩阵贡献乘以 `factor` —— 所有*其他*耦合极点的 $(m_k^2 - s)$ 之积 —— 使得经过矩阵求逆和输出后分母得以约去。最终乘积保存在 `ScalingDiagonal[i]`。若 $|m_0^2 - s| < 10^{-4}$，则将其裁剪为 `KMatrix::Epsilon`。

**步骤 4 — 构造 K 矩阵。**

此步骤在步骤 3 的逐道循环中完成。对每个道 $i$，K 矩阵元以共振贡献 $g_i^\mathrm{r} g_j^\mathrm{r}$ 乘以步骤 3 所述因子的形式累积到 `KMatrixElements[i][j]` 中。该道的极点贡献处理完毕后，加入非共振（散射）项 —— 但仅对 $S$ 波（$1/2^-$ 和 $3/2^-$）：

$$\texttt{KMatrixElements}[i][j] \;\; +\!\!= \;\; \texttt{product\_delta\_s} \;\cdot\; \texttt{Kmatrix\_scatter}(i_{JP}, i, j).$$

**步骤 5 — 构造 $I - i\mathcal{K}\rho n^2$。** $\rho$ 数组已包含势垒因子的平方 ($n^2$)。步骤 4 构造的 `KMatrixElements[i][j]` 是真正的 K 矩阵乘以逐道 scaling 因子：$\texttt{KMatrixElements}[i][j] = \texttt{ScalingDiagonal}[i] \cdot \mathcal{K}_{ij}$。因此待求逆的矩阵为

$$\texttt{I\_minus\_iKrho}[i][j] = \delta_{ij} \cdot \texttt{ScalingDiagonal}[i] \;-\; i \cdot \texttt{KMatrixElements}[i][j] \cdot \rho[j].$$

**步骤 6 — 求解逆矩阵的第一行。** 4×4 系统通过 LU 分解求解（`symbolic_solve_4x4`），得到 $(I - i\mathcal{K}\rho n^2)^{-1}$ 的第一行，存入复向量 `T[0..3]`。只需第一行，因为我们只关心 $J/\psi\,p$ 末态（道 0）。

**步骤 7 — 输出振幅。** 共振（P 矢量）和非共振振幅由 `T` 与耦合因子构成。各项均乘以 $(m^2 - s)$ 因子以约去求逆时带入的 `ScalingDiagonal`。最后，所有结果乘以 $J/\psi\,p$ 道的势垒因子 `na`（$S$ 波为 1，$P$ 波为 $n_{J/\psi p}$）。
