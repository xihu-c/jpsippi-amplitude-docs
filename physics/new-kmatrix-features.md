# 新代码 K-matrix 实现
关于新特性：

真正的算法级改动只有：

  1. 耦合结构 — 每个极点只耦合到 J/ψp + 做 Flatté 修正的道
  2. 非共振项只留 S 波
  3. Flatté 修正从 GPU kernel 移 host-side
  4. Epsilon 正规化

其他的（逐道 ScalingDiagonal、参数对象化、集中常量、函数统一等）全是代码组织或性能优化，不改物理。


关于 K-matrix 的 $(I - i \mathcal{K}\rho n^2)_{bc}$ 与定义是否一致：
  - L1282, I_minus_iKrho[i][j] 相当于实际上的 $(I - i \mathcal{K}\rho n^2)_{bc}$ 乘上什么因子？                                                                          
  - L1320-1322, T[i_channel] *  parameters.Kmatrix_alpha(iPc, i_channel) * factor 相当于 P-vector 的共振项乘上什么因子？                                               
  - L1334, T[i_channel] * product_delta_s 相当于 P-vector 的非共振项乘上什么因子？ 

**解析：** 把三个表达式逐一代入第 74 行的 $\mathcal{M}_{ba}$ 公式，用道指标 $c$ 标记行号，用 $\Delta_r \equiv m_r^2 - s$。
   
  记 $D_c \equiv \prod_{r \text{ couples to } c} \Delta_r$（即代码中的 ScalingDiagonal[c]）。

  ---
  Q1: L1282 — $M_{ij}$ 相对于 $(I - i\mathcal{K}\rho n^2)_{ij}$ 乘了什么？
  
  代码构造的 $M_{ij} = -i K_{ij} \rho_j$（非对角）和 $M_{ii} = D_i - i K_{ii} \rho_i$（对角）。

  而 $K_{ij}$ 本身就是 $D_i \times \mathcal{K}_{ij}^{\text{can}}$（见步骤 3 构造：每行的极点项和散射项都带了 $D_i$）。因此

  $$M_{ij} = D_i \cdot \big(\delta_{ij} - i \mathcal{K}{ij}^{\text{can}} \rho_j n_j^2\big) = D_i \cdot (I - i\mathcal{K}\rho n^2)_{ij}.$$

  答：第 $i$ 行的全体元素均被乘了 $D_i$。写成矩阵形式，$M = D \cdot (I - i\mathcal{K}\rho n^2)$，其中 $D = \operatorname{diag}(D_0, D_1, D_2, D_3)$。

  ---
  Q2: L1320–1322 — T[c] * α(k,c) * factor 相对于 $\mathcal{P}^\mathrm{r}_c$ 乘了什么？

  先看逆矩阵：$T_c = [M^{-1}]{0c} = [(I - i\mathcal{K}\rho n^2)^{-1} D^{-1}]{0c} = [(I - i\mathcal{K}\rho n^2)^{-1}]_{0c} ;/; D_c.$

  再看 factor。对极点 $k$ 耦合到的道 $c$，它等于 $D_c / \Delta_k$（$k$ 自己的分母被排除在外）。

  三者相乘：

  $$T_c \cdot g_{kc} \cdot \frac{D_c}{\Delta_k}
   = \frac{[(I - i\mathcal{K}\rho n^2)^{-1}]{0c}}{D_c} \cdot g{kc} \cdot \frac{D_c}{\Delta_k}
   = [(I - i\mathcal{K}\rho n^2)^{-1}]{0c} \cdot \frac{g{kc}}{\Delta_k}.$$

  答：乘完等价于 $\mathcal{P}^\mathrm{r}_c$ 缺少产生耦合 $\alpha^\mathrm{r}$ 的纯极点部分，即

  $$\text{代码输出}k = \sum_c [(I - i\mathcal{K}\rho n^2)^{-1}]{0c} \cdot \frac{g_{kc}}{m_k^2 - s}.$$

  与理论公式 $\mathcal{P}^\mathrm{r}_c = \alpha^\mathrm{r} g^\mathrm{r}_c / \Delta_r$ 相比，差了一个公因子 $\alpha^\mathrm{r}$（产生耦合，由 K-matrix
  外部的螺旋度振幅提供）。$D_c$ 已在第一步被消去，没有残余。

  ---
  Q3: L1334 — T[c] * product_delta_s 相对于非共振项乘了什么？

  这一步里 product_delta_s 已累乘到 $D_c$（该道所有极点分母之积）。

  $$T_c \cdot D_c = \frac{[(I - i\mathcal{K}\rho n^2)^{-1}]{0c}}{D_c} \cdot D_c = [(I - i\mathcal{K}\rho n^2)^{-1}]{0c}.$$

  答：系数恰好为 1。新代码的非共振输出就是标准的逆矩阵第一行求和（再乘 $n_b$ 势垒因子），没有多余因子残留。