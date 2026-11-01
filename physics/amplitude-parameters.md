# 第一期：振幅分析及其函数实现

本文档作为清华组 $\Lambda_b^0 \to J/\psi p \pi^-$ 衰变分波分析代码的文档. 
这套代码最早的贡献者是 Tomasz 带领的雪城大学团队, 后由清华-北大团队发展完善.
将结合振幅分析文档 LHCb-ANA-2015-069 (LHCb-PAPER-2016-015) 以及PDG来说明. 

- [第一期：振幅分析及其函数实现](#第一期振幅分析及其函数实现)
  - [矩阵元的函数实现](#矩阵元的函数实现)
    - [角向](#角向)
    - [质量分布: Breit-Wigner](#质量分布-breit-wigner)
    - [质量分布: K-matrix 的通用描述](#质量分布-k-matrix-的通用描述)
    - [质量分布: K-matrix 的代码实现](#质量分布-k-matrix-的代码实现)
    - [质量分布: Flatté 形式](#质量分布-flatté-形式)
    - [加和](#加和)
  - [参数传递](#参数传递)
    - [参数传递: $\\Lambda\_b^0 \\to J/\\psi N^{\*0}$ 衰变链](#参数传递-lambda_b0-to-jpsi-n0-衰变链)
    - [参数传递: $\\Lambda\_b^0 \\to P\_c^+ \\pi^-$ 衰变链](#参数传递-lambda_b0-to-p_c-pi--衰变链)
    - [参数传递: $\\Lambda\_b^0 \\to Z\_c^- p$ 衰变链](#参数传递-lambda_b0-to-z_c--p-衰变链)
    - [参数传递到GPU](#参数传递到gpu)
    - [拟合变量](#拟合变量)
  - [程序功能](#程序功能)
    - [配置环境](#配置环境)
    - [编译运行](#编译运行)
    - [数据准备](#数据准备)
  - [待完善](#待完善)
  - [下期预告](#下期预告)


我们首先写下  $\Lambda_b^0 \to J/\psi p \pi^-$ 衰变矩阵元模方的表达式. 这是三个衰变路径 ( $\Lambda_b^0 \to J/\psi N^{*0}$,  $\Lambda_b^0 \to P_c^+ \pi^-$,  $\Lambda_b^0 \to Z_c^- p$) 的衰变矩阵元之和求模方, 再按末态螺旋度 $\lambda_p$, $\Delta\lambda_\mu$ 相加, 按初态螺旋度 $\lambda_{\Lambda_b}$ 求平均 (密度矩阵为 $\mathrm{diag}(1/2,\,1/2)$) 的结果.

$$
\begin{aligned}
|\mathcal{M}|^{2} = \frac12 \sum_{\lambda_{\Lambda_{b}^{0}} = \pm\frac{1}{2}} \sum_{\lambda_{p} = \pm\frac{1}{2}} \sum_{\Delta\lambda_{\mu} = \pm 1}
\Bigg| &
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta\lambda_{\mu}}^{N^{*}}
+ e^{i\Delta\lambda_{\mu} \alpha_{\mu}} \sum_{\lambda_{p}^{P_{c}}} d_{\lambda_{p}^{P_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}) \mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}^{P_{c}}, \Delta\lambda_{\mu}}^{P_{c}} \\
&
+ e^{i\Delta\lambda_{\mu} \alpha_{\mu}^{Z_{c}}} \sum_{\lambda_{p}^{Z_{c}}} d_{\lambda_{p}^{Z_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}^{Z_{c}}) \mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}^{Z_{c}}, \Delta\lambda_{\mu}}^{Z_{c}}
\Bigg|^{2}.
\end{aligned}
$$


这几项衰变矩阵元是洛伦兹不变的, 可以直接相加. 
如果后面乘上统一的相空间体积因子 (可以显式地表达出来) 就可以得到微分衰变率. 再乘上效率修正因子, 就可以得到微分探测率.

<!-- , 这时候利用一个相空间上均匀分布的蒙特-卡洛样本, 它每个小区间上的事例数就与这个小区间上的相空间体积值乘上效率值成正比:
$$\text{小区间内的蒙特-卡洛事例数} \propto \Pi \times \epsilon.$$ -->
再将每一项矩阵元展开, 得到如下形式:

$\Lambda_b^0 \to J/\psi N^{*0}$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta \lambda_{\mu}}^{N^{*}} = & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \mathcal{H}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \mathcal{H}_{\lambda_{N^{*}}, \lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) .
\end{aligned}
$$

$\Lambda_b^0 \to P_c^+ \pi^-$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p}^{P_{c}},\Delta\lambda_{\mu}^{P_{c}}}^{P_{c}}= & e^{i\lambda_{\Lambda_{b}^{0}}\phi_{P_{c}}}\sum_{j}R_{P_{cj}}(M_{\psi p})\sum_{\lambda_{\psi}^{P_{c}}}e^{i\lambda_{\psi}^{P_{c}}\phi_{\mu}^{P_{c}}}d_{\lambda_{\psi}^{P_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{P_{c}}) \\
& \times \sum_{\lambda_{P_{c}}}\mathcal{H}_{\lambda_{P_{c}}}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}e^{i\lambda_{P_{c}}\phi_{\psi}^{P_{c}}}d_{\lambda_{\Lambda_{b}^{0}},\lambda_{P_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{P_{c}})\,\mathcal{H}_{\lambda_{\psi}^{P_{c}},\lambda_{p}^{P_{c}}}^{P_{cj}\rightarrow\psi p}d_{\lambda_{P_{c}},\lambda_{\psi}^{P_{c}}-\lambda_{p}^{P_{c}}}^{J_{P_{cj}}}\big(\theta_{P_{c}}\big)
\end{aligned}
$$

$\Lambda_b^0 \to Z_c^- p$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p}^{Z_{c}},\Delta\lambda_{\mu}}^{Z_{c}} = & e^{i\lambda_{\Lambda_{b}^{0}}\phi_{Z_{c}}} e^{i\lambda_{p}^{Z_{c}}(-\phi_{\pi}^{Z_{c}})} \sum_{f} R_{Z_{cf}}(M_{\psi\pi}) \sum_{\lambda_{\psi}^{Z_{c}}} e^{i\lambda_{\psi}^{Z_{c}}\phi_{\mu}^{Z_{c}}} d_{\lambda_{\psi}^{Z_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{Z_{c}}) \\
& \times \sum_{\lambda_{Z_{c}}} \mathcal{H}_{\lambda_{Z_{c}},\lambda_{p}^{Z_{c}}}^{\Lambda_{b}^{0}\rightarrow Z_{cf}p} e^{i\lambda_{Z_{c}}\phi_{\pi}^{Z_{c}}} d_{\lambda_{\Lambda_{b}^{0}},\lambda_{Z_{c}}-\lambda_{p}^{Z_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{Z_{c}}) \,\mathcal{H}_{\lambda_{\psi}^{Z_{c}}}^{Z_{cf}\rightarrow\psi\pi} d_{\lambda_{Z_{c}},-\lambda_{\psi}^{Z_{c}}}^{J_{Z_{cf}}}(\theta_{Z_{c}}),
\end{aligned}
$$

很恐怖吧? 但是这些繁多的因子不外乎以下形式: 

> 衰变振幅 = 耦合系数 x 角度因子 x 质量谱形状. 

耦合系数用 $\mathcal{H}$ 表示， 质量谱形状用 $R$ 表示，角度因子就是一系列的相位角和 wigner-$d$ 函数. 我们看到 `kernel_calEva.cu` 文件中的 `GetAmpLz` 函数, 有这样两行:

```cpp
const float2 Atmp2 = DL_[spin_index][k][m] * (make_cuFloatComplex(ARe_[i][j][m], AIm_[i][j][m]) * BW);
H_L_Zcs[4 * i + 2 * j + k] = H_L_Zcs[4 * i + 2 * j + k] + Atmp2 * ampCoff;
```
 
上面这两行代码中的 `ampCoff` 就是耦合系数, `BW` 为质量谱形状, 而角度因子被拆成了两部分: `DL_` 和复数 (`ARe_` + i * `AIm_`).

## 矩阵元的函数实现 

这个程序的设计思路是, 角度量由CPU计算完成, 质量分布以及最终的矩阵元模方由GPU计算完成. 这么做的原因是, 与角度相关的因子 ($d$-函数、 相位因子) 都不含拟合参数, 只需在程序运行之初计算一次. 而拟合参数需要反复尝试、反复计算, 因此这一步最需要GPU加速. 在 `RooDalitzAmplitude.cxx` 和 `kernel_calEva.cu` 中均有矩阵元计算、似然函数计算的函数, 存在重复定义. 前者利用CPU (已失去维护), 后者利用GPU. 本文档仅介绍 GPU 实现.

### 角向
$N^{*0}$ 共振态的角度因子表达式为
$$e^{i \lambda_{\psi} \phi_{\mu}} d^{1}_{\lambda_\psi,\Delta\lambda_\mu}(\theta_\psi) e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right).$$
上述因子除最后的 $d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right)$ 外, 大部分在函数 `RooDalitzAmplitude::MEangPart` 中定义. 其输入参数顺序为 $(\lambda_{\Lambda_b}, \Delta \lambda_\mu, \lambda_{N^*}, \lambda_\psi, \theta_{\Lambda_b}, \theta_\psi)$. 


而  $d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right)$ 的计算在 `RooDalitzAmplitude::filldlz` 中, 具体写法如下:

```cpp
for (int s = 0; s < 5; ++s) {
    S2 = 2 * s + 1;
    S = ((float)S2) / 2.;
    for (int k = 0; k <= 1; ++k) {
        hel3 = (k == 0) ? -0.5 : 0.5;

        // [1/2,1] [1/2,0] [-1/2, 0] [-1/2, -1] [3/2,1] [-3/2, -1]
        for (int m = 0; m < 6; ++m) {
            if (fabs(S - 0.5) < 1e-10 && m >= 4) {
                dlz.DL[s][k][m] = 0;
                continue;
            }
            hel1 = (float)Hel1Two[m] / 2.;
            // hel2 = Hel2[m];

            dlz.DL[s][k][m] = dfun(theta1, S, hel1, hel3);
        }
    }
}
```

类似地, $P_c$ 和 $Z_c$ 共振态也有部署. 请参见 `MEangZPart`, `MEangXPart` 以及 `filldlz` 中的部署. 它们分别计算了如下角度因子:

$\Lambda_b^0 \to P_c^+ \pi^-$:
$$
e^{i\Delta\lambda_{\mu} \alpha_{\mu}} d_{\lambda_{p}^{P_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}) e^{i\lambda_{\Lambda_{b}^{0}}\phi_{P_{c}}}e^{i\lambda_{\psi}^{P_{c}}\phi_{\mu}^{P_{c}}}d_{\lambda_{\psi}^{P_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{P_{c}}) e^{i\lambda_{P_{c}}\phi_{\psi}^{P_{c}}} d_{\lambda_{\Lambda_{b}^{0}},\lambda_{P_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{P_{c}})d_{\lambda_{P_{c}},\lambda_{\psi}^{P_{c}}-\lambda_{p}^{P_{c}}}^{J_{P_{cj}}}\big(\theta_{P_{c}}\big)

$$

$\Lambda_b^0 \to Z_c^- p$:
$$
\begin{aligned}
&e^{i\Delta\lambda_{\mu} \alpha_{\mu}^{Z_{c}}}  d_{\lambda_{p}^{Z_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}^{Z_{c}})\\
&\quad\times e^{i\lambda_{\Lambda_{b}^{0}}\phi_{Z_{c}}} e^{i\lambda_{p}^{Z_{c}}(-\phi_{\pi}^{Z_{c}})} e^{i\lambda_{\psi}^{Z_{c}}\phi_{\mu}^{Z_{c}}} d_{\lambda_{\psi}^{Z_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{Z_{c}}) e^{i\lambda_{Z_{c}}\phi_{\pi}^{Z_{c}}} d_{\lambda_{\Lambda_{b}^{0}},\lambda_{Z_{c}}-\lambda_{p}^{Z_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{Z_{c}}) d_{\lambda_{Z_{c}},-\lambda_{\psi}^{Z_{c}}}^{J_{Z_{cf}}}(\theta_{Z_{c}}),
\end{aligned}
$$



### 质量分布: Breit-Wigner

Breit-Wigner 是常用的质量分布模型. 这正是量子场论中 “传播子” 的函数形式.
根据PDG的 "50. Resonance" 一章,
式 (50.31) -- (50.33) 和 式 (50.38) 描述了这一函数. 假设初态为 $a$, 末态为 $b$, 质心能量的平方为 $s$, 那么散射 (衰变) 矩阵元 $\mathcal{M}_{ba}$ 表示为
$$\mathcal{M}_{ba} = g_b n_b(s) \mathrm{BW}(s) g_a n_a(s),$$
其中 $g_a$, $g_b$ 为耦合系数, 就是note里面提到的 $\mathcal{H}$ (可以通过拟合来确定), $n_a$, $n_b$ 为轨道角动量压低系数.  在衰变情形下, $a$ 为单粒子态, $n_a$ 为 1,  $g_a$ 吸收进 $g_b$. 

上式的主体部分 $\mathrm{BW}(s)$ 的定义如下:
$$\mathrm{BW}(s) = \frac{1}{ m_\mathrm{BW}^2 - s - im_\mathrm{BW} \Gamma(s)}.$$

式中的 $m_\mathrm{BW}$ 为常数, 通常等于PDG质量, $\Gamma(s)$ 是个衰变宽度, 其定义式为
$$\Gamma(s) = \sum_b \frac{1}{m_\mathrm{BW} } g_b^2 \rho_b(s) n_b^2(s),$$
这个宽度的物理意义是它衰变到所有末态的概率之和, 可以和PDG上的衰变宽度 (记作$\Gamma_0$) 挂钩, 后述. $\rho_b$ 为相空间体积因子.
 
接下来还有一个轨道角动量压低系数 $n$ 没有说明白.
$$n = (q d)^{l} F_{l}(q d).$$

$q$ 可以理解为二体衰变中的子粒子在质心系中动量大小. 某个衰变为 $1 \to 2\,3$, 质心能量的平方为 $s$, 那么动量 $q$ 的计算公式为可以通过联立以下两式:
$$
\begin{cases}
    E_2 + E_3 = \sqrt{s},\\
    E_3^2 - E_2^2 = m_3^2 - m_2^2,
\end{cases}$$ 
再根据 $q = \sqrt{E_2^2 - m_2^2} = \sqrt{E_3^2 - m_3^2}$ , 解得 
$$q = \frac{ \sqrt{ (s - (m_2+m_3)^2) (s - (m_2-m_3)^2) } }{2\sqrt{s}}.$$
而$d$是一个尺度因子, 这里定为 $3.0 \mathrm{GeV}^{-1}$.


在积分体积元为 $ds=dm_{23}^2$ 的时候, 相空间体积元满足
$$\rho = \frac{1}{16\pi}\frac{2q}{\sqrt{s}}.$$

$F_{l}(z)$ 是 Blatt-WeissKopf 因子. 它的作用是将轨道角动量过高的项给压低. 它的前几项是:
$$ F_{0}^{2}(z)=1,$$
$$ F_{1}^{2}(z)=1/\left(1+z^{2}\right),$$
$$ F_{2}^{2}(z)=1/\left(9+3 z^{2}+z^{4}\right).$$

现在我们可以给出极点虚部中的宽度 $\Gamma(s)$ 与 PDG 上的衰变宽度 $\Gamma_0$ 之间的函数关系了:
$$\Gamma(s) = \Gamma_0 \Big(\frac{q(s)}{q(m_\mathrm{BW}^2)} \Big)^{2l+1}\frac{m_\mathrm{BW}}{\sqrt{s}} B_l' \big(q(s), q(m_\mathrm{BW}^2), d \big)^2.$$
式中 
$$B_l' \big(q(s), q(m_\mathrm{BW}^2), d \big) = \frac{F_l\big(q(s)\,d\big)}{F_l\big(q(m_\mathrm{BW}^2)\,d\big)}.$$


好, 接着我们来看, 具体到本分析中使用的 Breit-Wigner 形式的函数.
我们先看 $N^{*0}$ 共振态. 在这个分析中, 它能衰变到 $p\pi^-$.
它的函数形式是:
![$N^{*0}$ 共振态表达式](ppi-resonance.png)

首先我们会好奇, 为什么只有 $N^{*0} \to p\pi^-$ 衰变的函数形式 $\mathrm{BW}(m_{p\pi^-})$, 没有 $\Lambda_b^{0} \to J/\psi N^{*0}$ 衰变的 $\mathrm{BW}(m_{J/\psi N^{*0}})$?
这是由于本分析使用的末态粒子动量信息都是使用 `DecayTreeFitter` 再次拟合的, 为了得到这些数据, 假定 $m(\mu^+\mu^- p\pi^-)$ 不变质量恒为 $\Lambda_b^{0}$ 粒子的已知质量, 且 $\mu^+\mu^-$ 的不变质量恒为 $J/\psi$ 粒子的已知质量. 所以不需描述 $m_{J/\psi N^{*0}}$ 的分布. 但是仍然遗留了与轨道角动量 $L_{\Lambda_b^{0}}^{N^{*0}}$ 相关的角动量压低因子. 

这一部分的代码实现请参见 `cu_DPFPropogator.cu` 文件中的 `BW_AMP` 函数.
对 $Z_c(4200)^-$ 的 Breit-Wigner 实现请参见 `BW_AMPX` 函数.

**需要注意, 非共振态也使用 `BW_AMP` 来定义. 它恒为1.0, 不再依赖 $p\pi^-$ 不变质量, 与分析文档中的 $1/s$ 依赖有所不同.**

此外, 这两个函数末尾还乘有一个归一化因子, 它不属于前面的势垒因子. 旧版本把它和势垒因子混写在同一个 `factor` 里:

```cpp
float kr = sqrt(m_r * m_r + gamma_r * gamma_r);
float factor = FR * powf((pR / pR0), LR) * 0.948850f * m_r
            * sqrt(gamma_r * kr / sqrt(m_r * (m_r + kr)));
```

`FR` 与 `powf(pR / pR0, LR)` 是前面定义的势垒因子, 后面那一长串才是归一化因子 $\sqrt{k}$:
$$\sqrt{k} = \sqrt{\frac{2\sqrt2}{\pi}}\; m_\mathrm{BW}\sqrt{\frac{\Gamma_0\, k_r}{\sqrt{m_\mathrm{BW}\big(m_\mathrm{BW}+k_r\big)}}},\qquad k_r = \sqrt{m_\mathrm{BW}^2+\Gamma_0^2}.$$

它的来历是相对论 Breit-Wigner 分布: 振幅乘上 $\sqrt{k}$ 之后, 模方成为
$$f(s) = \frac{k}{\big(s-m_\mathrm{BW}^2\big)^2 + m_\mathrm{BW}^2\Gamma_0^2},\qquad
k = \frac{2\sqrt2}{\pi}\frac{m_\mathrm{BW}\,\Gamma_0\,\gamma}{\sqrt{m_\mathrm{BW}^2+\gamma}},\qquad
\gamma = m_\mathrm{BW}\,k_r,$$
也就是 Wikipedia 的 "Relativistic Breit–Wigner distribution". 代码里把 $\sqrt{2\sqrt2/\pi}$ 写成了常数 `0.948850`, 剩下的 $m_\mathrm{BW}\sqrt{\Gamma_0 k_r/\sqrt{m_\mathrm{BW}(m_\mathrm{BW}+k_r)}}$ 正好补齐 $\sqrt{k}$.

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

上式就是 PDG 中常见的标准形式. 需要留意的是矩阵 $(I-i\mathcal{K}\rho n^2)$ 有两种写法: 本节用的是 $[I-i\mathcal{K}\rho n^2]_{bc}=\delta_{bc}-i\rho_c n_c^2\mathcal{K}_{bc}$ ($n$ 只出现在右侧), 另一种写法把 $n$ 分写在两侧, 即 $\delta_{bc}-i\rho_c n_b n_c \mathcal{K}_{bc}$. 两个矩阵由相似变换联系 ($\mathrm{Id}_1 = n\,\mathrm{Id}_2\,n^{-1}$), 反解出来的 $\mathcal{M}_{ba}$ 完全相同, 所以 P-vector 前面乘不乘 $n_a$、$n_c$ 写在求和符号里面还是外面, 只是同一个结果的不同排法, 不影响物理.
两份推导见同目录 `kmatrix_deduction1.md` (两侧 $n_b n_c$) 与 `kmatrix_deduction2.md` (右侧 $n_c^2$), 相似变换与 $\mathcal{M}_{ba}$ 相等的核对见 `verification_report.md` 的 Check 1.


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
$$\mathcal{A}_b =n_b \sum_c   [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} \mathcal{P}_c,$$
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
8. 输出五夸克共振态  $\mathrm{r} \to J/\psi p$ 的产生振幅 $\sum_c n_c[(I - i \mathcal{K}\rho n^2)^{-1}]_{0c}\mathcal{P}^\mathrm{r}_c$, 以及非共振态  $c_1c_2 \to J/\psi p$ 的产生振幅 $[(I - i \mathcal{K}\rho n^2)^{-1}]_{0c}$, 存储到复的数组 `Mtr`.

### 质量分布: Flatté 形式

Flatté 形式是 $s$ 波情形下 $2\times2$ 维 K 矩阵的特殊情况. 在本分析中, $N^*(1535)^0$ 的自旋宇称为 ${\frac12}^-$, 是一个  $s$ 波过程. $N^*(1535)^0 \to p \pi^-$ 衰变将和  $N^*(1535)^0 \to n\eta$ 过程发生作用, 使 $p \pi^-$ 质量谱在阈值质量 $m(n\eta)$ 附近有一突变. 这个 $2\times2$ 维 K 矩阵的解为

$$n[I-\mathcal{K}i\rho n^2 ]^{-1}\mathcal{K}n = \frac{m_0\Gamma_0}{m_0^2 - s - im_0 \Gamma_0(\gamma_1^2 \rho_1/\rho_{01}+ \gamma_2^2 \rho_2/\rho_{02} )} 
\left[\begin{matrix}
\gamma_1^2 & \gamma_1\gamma_2 \\ \gamma_1\gamma_2 & \gamma_2^2
\end{matrix}\right].
$$

式中衰变道 $1=p \pi^-$, $2=  n\eta$. $\rho_{1,2}$ 为当前衰变道的相空间因子, 
$\rho_{0;1,2}$ 为该衰变道的相空间因子在 $\sqrt{s} = m_0$ 时的取值. 
即 
$$\frac{\rho_{1,2}}{\rho_{0;1,2}} = \frac{q_{1,2}(s)}{q_{1,2}(m_0^2)} \frac{m_0}{\sqrt{s}}.$$
$q$ 为二体质心动量. 

**注意:** 由于 Flatté 形式是 K 矩阵的特殊情况，遇 $q^2<0$ 也取 $q=i\sqrt{-q^2}$ 分支.

耦合系数 $\gamma_{1,2}$ 满足 
$$\gamma_1^2 + \gamma_2^2 = 1,$$
以及
$$\gamma_1^2/\gamma_2^2 = \mathrm{Br}(N^*(1535)^0 \to p \pi^-)/\mathrm{Br}(N^*(1535)^0 \to n\eta).$$

对于衰变过程, 将最右端的 $\mathcal{K}$ 矩阵改写为 $\mathcal{P}$ 矢量, 亦即

$$
\left[\begin{matrix}
\mathcal{A}_{p\pi} \\ \mathcal{A}_{n\eta}
\end{matrix}\right]
= \frac{\alpha m_0\Gamma_0}{m_0^2 - s - im_0 \Gamma_0(\gamma_1^2 \rho_1/\rho_{01}+ \gamma_2^2 \rho_2/\rho_{02} )} 
\left[\begin{matrix}
\gamma_1\\ \gamma_2
\end{matrix}\right].
$$

我们只需要第一行的 $\mathcal{A}_{p\pi}$. Flatté 函数的计算代码实现见  `cu_DPFPropogator.cu` 中的 `FLATTE_n_eta` 函数.


### 加和

这些衰变矩阵元的求和见 `kernel_calEva.cu` 中的 `GetAmp2s` 和 `TemplateGetAmp2s` 函数.

## 参数传递
参数传递主要通过 `setup_paraList` 和 `ConfigureCouplings` 这两个函数实现.
前者处理粒子的宇称、角动量、函数形状的选择;
后者主要处理一些相对比较 "不固定" 的量, 如耦合系数、粒子的共振峰位置、宽度. 
$K$ 矩阵的耦合系数是和宽度直接相关的, 它也在 `ConfigureCouplings` 中定义.

在这些参数中, 强衰变的耦合系数具有对称性. 可以通过宇称守恒来减少一部分参数. 

`ConfigureCouplings` 这个函数还调用了 `PartWaveCoff` 这个功能对参数作进一步简化.
这部分内容将在下一期更新.

下面列出三个衰变链的参数列表.

### 参数传递: $\Lambda_b^0 \to J/\psi N^{*0}$ 衰变链

这些参数的定义在 `NStar.h`. 

*请注意检查, 有部分版本的第140行缺少如下的一句:*

```cpp
 L_1650->add(RooRealConstant::value(typeR));
```
*若此行缺失, 请添加这一句.*


该头文件有一个变体: `NStar_flatteFloating.h`, 可以将 $N(1535)$ 的 Flatté 函数中两个衰变道的比例作为浮动参数. 需同时在编译过程或 `Resonances.h` 中将 `FLOAT_FLATTE` 给宏定义了. 否则, 该比例将固定为 $1 / (1+0.95) \approx 0.51$.

回到它这个振幅表达式,
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta \lambda_{\mu}}^{N^{*}} = & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \mathcal{H}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \mathcal{H}_{\lambda_{N^{*}}, \lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) .
\end{aligned}
$$
头文件 `NStar.h` 与上式中的各参数对比表格如下:

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
| `m0_1XXX` | $m_\mathrm{BW}$   | $N^{*0}(\mathrm{1XXX})$ 的质量. 若为非共振态, 该值为 `-1`.  |
|`width_1XXX` | $\Gamma_{0}$    | PDG宽度.|
|`--`| $\mathrm{Re}(\mathcal{H}_{\lambda_{N^{*}}=+1/2,\, \lambda_{\psi}=+1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的实部. |
|`--`| $\mathrm{Im}(\mathcal{H}_{\lambda_{N^{*}}=+1/2,\, \lambda_{\psi}=+1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的虚部. |
|`--`| $\mathrm{Re}(\mathcal{H}_{\lambda_{N^{*}}=+1/2,\, \lambda_{\psi}=0}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Im}(\mathcal{H}_{\lambda_{N^{*}}=+1/2,\, \lambda_{\psi}=0}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Re}(\mathcal{H}_{\lambda_{N^{*}}=-1/2,\, \lambda_{\psi}=0}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Im}(\mathcal{H}_{\lambda_{N^{*}}=-1/2,\, \lambda_{\psi}=0}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Re}(\mathcal{H}_{\lambda_{N^{*}}=-1/2,\, \lambda_{\psi}=-1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Im}(\mathcal{H}_{\lambda_{N^{*}}=-1/2,\, \lambda_{\psi}=-1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Re}(\mathcal{H}_{\lambda_{N^{*}}=+3/2,\, \lambda_{\psi}=+1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Im}(\mathcal{H}_{\lambda_{N^{*}}=+3/2,\, \lambda_{\psi}=+1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Re}(\mathcal{H}_{\lambda_{N^{*}}=-3/2,\, \lambda_{\psi}=-1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`--`| $\mathrm{Im}(\mathcal{H}_{\lambda_{N^{*}}=-3/2,\, \lambda_{\psi}=-1}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`a_p1p1_1XXX`| $\mathrm{Re}(B_{S=\vert J_N-1\vert,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的实部. |
|`p_p1p1_1XXX`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +0,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的虚部. |
|`a_p100_1XXX`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +0,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p_p100_1XXX`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +0,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`a_m100_1XXX`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +1,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p_m100_1XXX`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +1,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`a_m1m1_1XXX`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +1,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p_m1m1_1XXX`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +1,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`a_p3p1_1XXX`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +2,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p_p3p1_1XXX`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +2,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`a_m3m1_1XXX`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +2,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p_m3m1_1XXX`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +2,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
| `1.0` | $\mathcal{H}_{\lambda_{p}=+1/2}^{N_{n}^{*} \rightarrow p \pi}$ | 实数. 它的相角吸收进上面的耦合系数.|
| `--` | $\mathcal{H}_{\lambda_{p}=-1/2}^{N_{n}^{*} \rightarrow p \pi}$ | 等于 $(-1)^{J_{N^{*}_{n}}-\frac{3}{2}} P_{N^{*}_{n}} \mathcal{H}_{+1/2}^{N_{n}^{*} \rightarrow p \pi}$. |
| `TYPE` | 质量函数选择 | `RooArgList` 中的倒数第三个参数. |
| `SPIN` | $2\times J_{N^{*}_{n}}$ | 自旋的两倍. 倒数第二个参数.|
 `PARITY` | $P_{N^{*}_{n}}$ | 宇称.  倒数第一个参数.|

*注: $S=| \vec{J}_{J/\psi} +  \vec{J}_{N^{*0}} |$, 是二者自旋矢量和的量子数. $L$ 是二者之间轨道角动量的量子数. 当 $\vec{J}_{N^{*0}}=1/2$ 时, 只有前四个参数起作用.*
在质量较大的几个 $N^{*0}$ 共振态, 参数个数通过 `Parameter::SetLPar` 函数给简化到三个.

耦合系数 $B_{LS}$ 通过CG系数给变换到耦合系数 $\mathcal{H}_{\lambda_1,\lambda_2}$. 这一变换通过 `PartWaveCoff` 函数实现. 对于 $P_c^+$ 和 $Z_c(4200)^-$, 通过 `PartWaveCoffZ`, ``PartWaveCoffX` 函数实现.

### 参数传递: $\Lambda_b^0 \to P_c^+ \pi^-$ 衰变链

$\Lambda_b^0 \to P_c^+ \pi^-$ 衰变链的各参数由 `ResZKM_alternateCoupling.h` 定义. 
它有一个变体为 `ResZKM_ppialternate.h`, 考虑到 $\Lambda_b^0 \to J/\psi p \pi^-$ 的产额过少, 容易产生过拟合现象, 在这个变体中定义了一对整体的相位因子的实部和虚部, `R_Zj` 和 `I_Zj` (`j` = 空, 或 2,4,5) 这样可以直接利用拟合 $\Lambda_b^0 \to J/\psi p K^-$ 衰变的拟合结果, 将 $P_c$ 的各个耦合系数固定为  $\Lambda_b^0 \to J/\psi p K^-$, 仅乘上一个整体的相位因子, 二者产额的倍率也吸收进这个因子里面. 这样, 可以有效地减少过拟合.

$P_c^+$ 共振态代号 `Zj` 的对应关系如下：

| `Zj` | $P_c^+$ 质量 |
|:---:|--------------|
| `Z`   |     4457         |
| `Z2`  |     4500         |
| `Z4`  |     4312         |
| `Z5`  |     4440         |

$\Lambda_b^0 \to P_c^+ \pi^-$ 衰变链的各参数和 $\Lambda_b^0 \to J/\psi N^{*0}$ 衰变链的很相似. 共振态和非共振态的参数设置很不同. 列举出共振态的参数如下: 

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
| `m0_Zj` | $m_\mathrm{BW}$   | $P_c^+(\mathrm{j})$ 的质量 |
|`a_Bp_Zj` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`p_Bp_Zj` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
| `1.0`     |  $B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}$  |  实数. 它的相角吸收进其他的耦合系数.  |
|`a_L0_Zj` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`p_L0_Zj` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`a_L1_Zj` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`p_L1_Zj` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`a_L2_Zj` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`p_L2_Zj` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |
|`g1_Zj`   | $g_1^{P_{cj}}$    | K矩阵的耦合系数, 实数, 可正可负.  |
|`g2_Zj`   | $g_2^{P_{cj}}$   |    |
|`g3_Zj`   | $g_3^{P_{cj}}$   |    |
|`g4_Zj`   | $g_4^{P_{cj}}$   |    |
| `--`   | 阈值衰变道选择 | `RooArgList` 中的倒数第四个参数.使领头阶为 Flatté 形式传播子. 在GPU程序中称为 `iChannel`. |
| `TYPE` | 质量函数选择 | 倒数第三个参数. |
| `SPIN` | $2\times J_{P_c}$ | 自旋的两倍. 倒数第二个参数.|
 `PARITY` | $P_{P_c}$ | 宇称.  倒数第一个参数.|

$P_c^+ \to J/\psi p$ 的耦合系数是强耦合系数. 它使用L0, L1, L2 来命名, 但是实际表示的是 $B_{S, L=S-1/2}$, $B_{S, L=S+1/2}$, ... 按照 $S$ 从小到大一字排开对应的有物理意义的耦合系数. 不符合物理约束的耦合系数 (宇称不对, 或$| \vec{J}_{J/\psi} +  \vec{J}_{p} |<|\lambda_{J/\psi}-\lambda_p|$) 将不占用参数存储空间. 总的耦合系数的数量不多于螺旋度组合的个数: $(+1,+1/2)$, $(0,+1/2)$, $(+1,-1/2)$ (仅$J_{P_c^+}=3/2$时有最后一种组合).

非共振态的耦合系数 $\mathcal{F}$ 如下, $\frac12^-$ 和 $\frac32^-$ 各有四个, 都是复数:

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
|`a_Bp_ZM1SC1` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`p_Bp_ZM1SC1` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
|`a_L0_ZM1SC1` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`p_L0_ZM1SC1` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`a_L1_ZM1SC1` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`p_L1_ZM1SC1` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`a_L2_ZM1SC1` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`p_L2_ZM1SC1` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |
|`a_Bp_ZM3SC1` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`p_Bp_ZM3SC1` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
|`a_L0_ZM3SC1` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`p_L0_ZM3SC1` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`a_L1_ZM3SC1` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`p_L1_ZM3SC1` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`a_L2_ZM3SC1` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`p_L2_ZM3SC1` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |

但是由于 $L$ 必定等于0, 因此 $S=J$. 不需要如此多的LS耦合系数.

K矩阵的非共振项也是$\frac12^-$ 和 $\frac32^-$ 各4个, 都是实数:

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
|`fsc_ZM1SC1` | $f_{00}$ | $\frac12^-$  K 矩阵非共振项 |
|`fsc_ZM1SC2` | $f_{01}=f_{10}$ |  |
|`fsc_ZM1SC3` | $f_{02}=f_{20}$ |  |
|`fsc_ZM1SC4` | $f_{03}=f_{30}$ |  |
|`fsc_ZM3SC1` | $f_{00}$ | $\frac32^-$ K 矩阵非共振项 |
|`fsc_ZM3SC2` | $f_{01}=f_{10}$ |  |
|`fsc_ZM3SC3` | $f_{02}=f_{20}$ |  |
|`fsc_ZM3SC4` | $f_{03}=f_{30}$ |  |

这个非共振项的 $4\times 4$ 矩阵是对称矩阵, 除了上表所示的矩阵元都为零.

### 参数传递: $\Lambda_b^0 \to Z_c^- p$ 衰变链

`a_Bp_Xplus` 和 `p_Bp_Xplus` 分别是耦合系数之比 $B_{L_{\min}+2,\,S=1}^{Z_{cf} \rightarrow \psi \pi} \big/ B_{L_{\min},\,S=1}^{Z_{cf} \rightarrow \psi \pi}$ 的实部和虚部.

$Z_c(4200)^-$ 的 耦合系数 L0--L3 是弱耦合系数. 实际表示的是 $B_{S, L=S-1/2}$, $B_{S, L=S+1/2}$, ... 按照 $S$ 从小到大一字排开对应的有物理意义的耦合系数. 不符合物理约束的耦合系数 ($| \vec{J}_{Z_c^-} +  \vec{J}_{p} |<|\lambda_{Z_c^-}-\lambda_p|$) 将不占用参数存储空间.

---

除了上述参数外, 还有两个参数 `FFR`, `FFB`, 它们的数值相同, 都是 $3.0 \mathrm{GeV}^{-1}$. 这就是 Blatt-Weisskopf 因子的尺度因子 $d$.

### 参数传递到GPU

参数被填写到 `RooDalitzAmplitude` 类中, 并最终通过 `h_paraList` 数列传递到 GPU 程序 (接口为 `host_store_fx` 函数). 在GPU程序中再利用一系列 `cuda_configure...` 函数来切片.

|参数| `RooDalitzAmplitude.cxx` 中的变量名 | 
|:-------:|:------:|
|质量<br>宽度<br>宇称<br>自旋<br>最低阶角动量<br>形状模型 | `_paraList` |
|耦合系数 $\mathcal{H}$ | `_vamp` |
|K矩阵耦合系数g | `_galpha` |
|K矩阵非共振项 | `_fscat` |


拟合变量被填写到 `RooDalitzAmplitude.h` 所定义的 `Jpsihh_dlz` 结构体中, 并通过 `d_float...` 系列的数组传递给GPU.

|拟合变量| `RooDalitzAmplitude.cxx` 变量名 | `kernel_calEva.cu` 变量名 |
|:-------:|:------:|:------:|
|不变质量| `mjpsip`, `mppi` | `d_float_pp`, 下同 |
|MC相空间权重 | `w` | |
|$N^*$道角度因子| `ARe`,`AIm`,`DL` | |
|$P_c$道角度因子|`AZRe`,`AZIm`<br>`DZ`| `d_float_pp1`<br>`d_float_pp2` |
|不变质量|`mjpsipi`| `d_float_pp3` |
|$Z_c$道角度因子| `AXRe`,`AXIm`<br>`DX`|`d_float_pp3`<br>`d_float_pp4` |
|衰变信号的sWeight|`_sw` | `d_float_sw`|

### 拟合变量

参与拟合的变量名和实际物理意义有所不同. 见下表. 只有前六个物理量是相互独立的. 其他物理量都能通过这六个物理量计算出来.

|物理量| Branchname|
|:-------:|:------|
| $m_{p\pi}$ |`mkp` |
| $\cos \theta_{\Lambda_b}$  |`cosTheta_Lb` |
| $\cos \theta_{N^*}$ |`cosTheta_L` |
| $\cos \theta_{\psi}$ |`cosTheta_Jpsi` |
| $\phi_{p}$ |`phiK` |
| $\phi_\mu$ |`phiMu` |
| $m_{J/\psi p}$ |`mjpsip` |
| $\cos \theta_{\Lambda_b}^{P_c}$ |`Z_cosTheta_Lb` |
| $\cos \theta_{P_c}$ |`Z_cosTheta_Z` |
| $\cos \theta_{\psi}^{P_c}$ |`Z_cosTheta_Jpsi` |
| $\phi_{P_c}$ |`Z_phiZ` |
| $\phi_{\psi}^{P_c}$ |`Z_phiJpsi` |
| $\phi_{\mu}^{P_c}$ |`Z_phiMu` |
| $\cos\theta_p$ |`cosTheta_p` |
| $\alpha_\mu$ |`alpha_Mu` |
| $m_{J/\psi \pi}$ |`mjpsik` |
| $\cos \theta_{\Lambda_b}^{Z_c}$ |`X_cosTheta_Lb` |
| $\cos \theta_{Z_c}$ |`X_cosTheta_X` |
| $\cos \theta_{\psi}^{Z_c}$ |`X_cosTheta_Jpsi` |
| $\phi_{Z_c}$ |`X_phiX` |
| $\phi_\pi^{Z_c}$ |`X_phiJpsi` |
| $\phi_\mu^{Z_c}$ |`X_phiMu` |
| $\cos\theta_p^{Z_c}$ |`X_cosTheta_p` |
| $\alpha_\mu^{Z_c}$ |`X_alpha_Mu` |


## 程序功能

请在 `farm40` 或 `farm41` 上运行.

### 配置环境

环境依赖如下：
  - python=3.7
  - conda (解算器用 libmamba)
  - root=6.24
  - boost
  - snakemake
  - uproot
  - pandas

我自己使用如下顺序来安装环境依赖：

首先创建一个名叫 `myroot` 的环境, 其 python 版本为 3.7 .

```bash
conda create --name myroot python=3.7
```

激活该环境, 把 conda 的解算器换成 libmamba (不需要安装 `mamba` 这个包).

```bash
conda activate myroot
conda config --set solver libmamba
```

然后用 conda 去安装 ROOT (限定 6.24 版本).

```bash
conda install root=6.24 -c conda-forge
```

然后使用任意方法 (conda 或 pip) 安装其他包在当前环境下的最新版本.
需要注意, 使用 conda 安装 snakemake 时要同时使用两个仓库:


```bash
conda install snakemake -c conda-forge -c bioconda
```


### 编译运行

首先, 要在 `Fit_Jpsippi` 文件夹中新建如下几个文件夹:

```bash
cd lb2jpsipk_run12_aman/Fit_Jpsippi
mkdir func fitresults history log
```

为了编译, 请执行 `. build0.sh` 或 `. build1.sh` . 清除已编译的内容请使用 `clean.sh`.

运行时请执行:

```bash
snakemake fit -c4 -F
```

它将执行 `scripts/RCppi.C` 编译出来的二进制文件. 这套程序依赖Pc拟合结果, 请手动将评论区的 `default_4440m1-4457m3.func` 和 `default_4440m3-4457m1.func` 给粘贴到 `func`文件夹.

程序运行时有一些参数. 请参阅 `parser.h` 来了解这些参数的用法.

输出文件在 `fitresults` 和 `history` 文件夹. 前者是最终拟合结果, 后者是拟合分步的中间结果.

在拟合结束后可以执行:

```bash
snakemake draw -c4 -F
```

上述命令将拟合结果画图. 画出的图片在 `Fit_Jpsippi/draw/plots_r`. 

**重要: 若想对代码作修改以适应其他衰变道, 请检查 `NDefine.h` 和 `check.h` 中的共振态个数是否正确,**
**并检查 `cu_DPFPropogator.cu` 开头的末态粒子质量是否书写正确.**

### 数据准备

拟合之前, 数据和 MC 样本要按程序的要求准备好. 有两件事必须对齐.

**第一, $m_{J/\psi p}$ 要按程序预定的区间切分, 并且同一区间的事例在文件中必须连续排列.**

程序对不同 $m_{J/\psi p}$ 区间施加不同的弥散 (smear), 区间是程序内部固定好的. 数据分三段, MC 分两段:

| 样本 | $m_{J/\psi p}$ | 处理 |
|:---:|:---|:---|
| data | $4.43 < m_{J/\psi p} < 4.47$ | 细密弥散 |
| data | $4.20 < m_{J/\psi p} < 4.60$, 除去上面那一段 | 较粗弥散 |
| data | 其余 | 不弥散 |
| MC | $4.40 < m_{J/\psi p} < 4.48$, 或 $4.27 < m_{J/\psi p} < 4.34$ | 弥散 |
| MC | 其余 | 不弥散 |

若做 CP 测量, 每个区段还要再按 $\Lambda_b^0$ / $\overline{\Lambda}_b^0$ 切开, 于是段数加倍 (data 6 段, MC 4 段). 程序的实现依赖"同一区段连续"这个假定 (按区段的起止下标切片), 一旦顺序打散, 送进去之前要先自己重排或检查一遍事例顺序.

**第二, $\overline{\Lambda}_b^0$ 事例的角度变量要乘 $-1$.**

反粒子的事例需先把质心动量反转, 相当于
$$(m, \theta, \phi, \alpha) \rightarrow (m, \theta, -\phi, -\alpha),$$
也就是所有 $\phi$ 类角度和所有 $\alpha_\mu$ 乘 $-1$, 不变质量与 $\theta$ 不变 (推导见 `3.5_cp.md`). 落到"拟合变量"那张表的 Branchname 上:

- 乘 $-1$: `phiK`, `phiMu`, `Z_phiZ`, `Z_phiJpsi`, `Z_phiMu`, `X_phiX`, `X_phiJpsi`, `X_phiMu`, `alpha_Mu`, `X_alpha_Mu`
- 保持不变: `mkp`, `mjpsip`, `mjpsik`, `cosTheta_Lb`, `cosTheta_L`, `cosTheta_Jpsi`, `cosTheta_p`, `Z_cosTheta_Lb`, `Z_cosTheta_Z`, `Z_cosTheta_Jpsi`, `X_cosTheta_Lb`, `X_cosTheta_X`, `X_cosTheta_Jpsi`, `X_cosTheta_p`

这样处理以后, 反粒子的微分衰变概率与正粒子逐项对应, 只需把 $\mathcal{H}$ 换成 $\overline{\mathcal{H}}$, 正反粒子就能放进同一个似然函数里.

-----

## 待完善

在这期文档的撰写过程中, 尚有如下的疑难问题. 希望有相关解答:

1. 在 K-matrix 的定义中, 允许 $\Sigma_c$ 粒子有一定展宽. 这个展宽有无文献参考?


## 下期预告

下期将阐释如下功能的实现:
1. 分波耦合系数和螺旋度耦合系数的转换.
2. 似然函数的构建.
3. 考虑分辨率而对 $P_c$ 共振态作弥散.
4. 画图的机制.
