# K-matrix专题讨论
### 质量分布: K-matrix 的通用描述

![一张典型的共振态费曼图](feynman-bw.png)

一个典型的衰变矩阵元对应上图的 (a), 它描述共振态 $\mathrm{r}$ 到二体末态 $b_1 b_2$ 的衰变. 上一节使用的 Breit-Wigner 形式就可以表示这种矩阵元. 实际上的衰变更加复杂, 比如由初态 $\mathrm{r}$ 可以衰变到 $c_1 c_2$, 再由  $c_1 c_2$ 重新散射到末态 $b_1 b_2$, 如图 (b) (c) 所示. 相应地, 可以构造更加复杂的衰变模型来描述这种复杂情形. K矩阵模型就是这样一种. 我们首先写下衰变 $S$ 算符的形式:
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
在这套代码中, K-matrix 模型的实现大致与前面的介绍相同. 但是有两个细微的差别:

1. 在 S 波分波中遇到共振态的质量接近阈值时, 传播子使用 Flatté 形式来书写. Flatté 模型后述. 这一改动在物理上没有影响, 但是它在低阶项即收敛很快, 从而提高精度, 节省计算. 
2. 在 S 波分波中描述相空间因子 $\rho$ 时, 亦即计算质心动量 $q(\sqrt{s}, m_1, m_2)$ 时, 允许 $m_1$, $m_2$ 有展宽, 质量写成复数形式 $M - i\Gamma/2$.

执行步骤如下:

首先, 通过 `kernel_calEva.cu` 中的 `cuda_configure_Pc_KMatrix` 函数来对各个共振态和非共振态根据 $J^P$ 来分门别类, 并编号. 只有 $J^P$ 相同的态才能出现在同一个 K 矩阵中. 如果两个共振态的$J^P$ 相同, 那么在质量谱上将出现双峰结构, 这是顺理成章的. 这里利用到了一个内部变量 `ik` 来对 $J^P$ 进行标识.

| `ik` 的数值 | $J^P$ |
|:----------:|:-------:|
| 0         | ${\frac{1}{2}}^{-}$|
| 1         | ${\frac{3}{2}}^{-}$|
| 2         | ${\frac{1}{2}}^{+}$|
| 3         | ${\frac{3}{2}}^{+}$|

**注: 编写 `script` 文件夹里的主脚本时, 务必在 $P_c$ 共振态列表 `listZ` 先添加共振态参数, 再添加非共振态参数. 若不遵循此先后顺序, 将导致编号错误!**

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