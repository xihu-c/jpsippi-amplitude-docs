# 第一期：振幅分析及其函数实现（当前版本）

本文档对应重构后的当前版本代码: 头文件在 `include/`, 实现文件在 `src/`, 构建用 CMake. 旧版本 (单一 `src/` 目录、`kernel_calEva.cu`、`cu_DPFPropogator.cu`) 的文档是 `amplitude-parameters.md`.

本文档作为清华组 $\Lambda_b^0 \to J/\psi p \pi^-$ 衰变分波分析代码的文档. 
这套代码最早的贡献者是 Tomasz 带领的雪城大学团队, 后由清华-北大团队发展完善.
将结合振幅分析文档 LHCb-ANA-2015-069 (LHCb-PAPER-2016-015) 以及PDG来说明. 

- [第一期：振幅分析及其函数实现（当前版本）](#第一期振幅分析及其函数实现当前版本)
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

耦合系数用 $\mathcal{H}$ 表示， 质量谱形状用 $R$ 表示，角度因子就是一系列的相位角和 wigner-$d$ 函数. 我们看到 `include/device/kernel.cuh` 文件中的 `GetAmpLz` 函数, 有这样两行:

```cpp
const float2 angular = make_cuFloatComplex(Lz_angle_real[i][j][m], Lz_angle_imag[i][j][m]) *
                       Lz_dfun[spin_index][k][m];
H_L_Zcs[i][j][k] =
    H_L_Zcs[i][j][k] + angular * mass_amplitude * coupling;
```
 
上面这两行代码中的 `coupling` 就是耦合系数, `mass_amplitude` 为质量谱形状 (已含 $\Lambda_b$ 侧的势垒因子), 而角度因子被拆成了三部分: `Lz_dfun` 和复数 (`Lz_angle_real` + i * `Lz_angle_imag`).

## 矩阵元的函数实现 

这个程序的设计思路是, 角度量由CPU计算完成, 质量分布以及最终的矩阵元模方由GPU计算完成. 这么做的原因是, 与角度相关的因子 ($d$-函数、 相位因子) 都不含拟合参数, 只需在程序运行之初计算一次. 而拟合参数需要反复尝试、反复计算, 因此这一步最需要GPU加速. 角度的预计算在 `src/roofit/RooDalitzAmplitude.cpp` 的 `FillAngleAmplitudes` 中完成, 它把三条链的角度因子与 $d$ 函数一次性算好存成数组; 质量分布与振幅求和、模方则在 `include/device/kernel.cuh` 中由 GPU 完成. 本文档仅介绍 GPU 实现.

### 角向
$N^{*0}$ 共振态的角度因子表达式为
$$e^{i \lambda_{\psi} \phi_{\mu}} d^{1}_{\lambda_\psi,\Delta\lambda_\mu}(\theta_\psi) e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right).$$
上述因子除最后的 $d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right)$ 外, 大部分在函数 `MEangPart` 中定义 (`src/roofit/RooDalitzAmplitude.cpp`). 其输入参数顺序为 $(2\lambda_{\Lambda_b}, \Delta\lambda_\mu, 2\lambda_{N^*}, \lambda_\psi, \phi_p, \phi_\mu, \theta_{\Lambda_b}, \theta_\psi)$, 螺旋度一律以两倍整数传入, 角度以弧度传入. 


而  $d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right)$ 的计算在 `RooDalitzAmplitude::FillAngleAmplitudes` 中 (`src/roofit/RooDalitzAmplitude.cpp`), 它把每个事例的 $d$ 函数一次性算好, 存进 `Lz_dfun`. 四重循环依次是共振态序号、质子螺旋度、$N^*$ 螺旋度、事例序号, 具体写法如下:

```cpp
const int lambda_spin2 = Decay::Spins::Lambda_2X[i];   // 2J = 1,3,5,7,9
// 禁戒组合: |λ| > J 的元素直接置零
if (std::abs(lambda_hel2) > lambda_spin2) { /* std::fill(... , 0) */ continue; }
m_data_Dalitz->Lz_dfun(i, j, k, index + begin) =
    Wigner::dfun(theta_L[index], lambda_spin2, lambda_hel2, proton_hel2);
```

与旧版本不同, 这里不再把 6 种螺旋度组合硬编码在循环里: 自旋取自 `Decay::Spins::Lambda_2X`, 螺旋度取自 `Decay::Helicities::LzChain`, $d$ 函数则是通用实现 `Wigner::dfun(beta, 2J, 2\lambda_1, 2\lambda_2)` (`include/math/wigner.h`). 存下来的数组类型是 `Lz_Dfunc` = `Nested3<float, Lz_Spin, Proton_Hel, Lz_Hel>` (`include/amplitude/decay.h`), 在 GPU 侧只读不算.

类似地, $P_c$ 和 $Z_c$ 共振态也有部署: 角度因子在 `MEangZPart`、`MEangXPart` 中, $d$ 函数在同一个 `FillAngleAmplitudes` 里填进 `Pc_dfun` 与 `Zcs_dfun`. 它们分别计算了如下角度因子:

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

这一部分的代码实现请参见 `include/device/lineshapes.cuh` 中的 `BreitWignerAmplitude` 函数. 三条链 (N\*、Pc、Tcc) 共用这一个函数, 区别只在调用处传入的耦合与势垒取法: 传播子是 `breit_wigner`, 势垒因子是 `blatt_weisskopf_barrier`, 归一化因子是 `breit_wigner_normalization`.

**需要注意, 非共振态用的是另一个函数 `NonResonant`: 它只保留势垒因子 $(p/p_0)^{L}F_L(qd)$, 不再依赖 $p\pi^-$ 不变质量, 与分析文档中的 $1/s$ 依赖有所不同.**

此外, 振幅末尾还乘有一个归一化因子, 它是单独的一个函数, 不再与势垒因子混写在一起:

```cpp
constexpr float constant_factor = 0.948850f; // sqrt(2.0f * sqrt(2.0f) / Constant::PI)
const float kr = sqrt(mass_r * mass_r + gamma_r * gamma_r);
return constant_factor * mass_r * sqrt(gamma_r * kr / sqrt(mass_r * (mass_r + kr)));
```

`BreitWignerAmplitude` 把势垒因子与这个归一化因子相乘, 后者的解析形式是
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
K 矩阵在 `include/device/lineshapes.cuh` 的命名空间 `Device::Lineshapes` 里实现, 是模板化的设备端代码. 入口是分发器 `KMatrix`: `ISOSPIN_SIGMACD` 打开时走 `Isospin_KMatrix`, 否则走 `Equilibration_KMatrix` (默认路径). 另有 `Default_KMatrix` 与 `Epsilon_KMatrix` 两个变体留在文件里, 但当前不被实例化. 旧版的默认调用函数是 `Default_KMatrix`, 新版的默认调用函数是 `Equilibration_KMatrix`.

在这套代码中, K-matrix 模型的实现大致与前面的介绍相同. 但是有两个细微的差别:

1. 在 S 波分波中, 当共振态质量接近某个衰变道的阈值时, 代码施行受 Flatté 模型启发的极点质量修正. 这个修正把 K 矩阵的高阶再散射项重求和后吸收进极点定义; 在数学上直接使用裸拟合质量 $m_{\text{fit}}$ 是等价的. 修正仅加速 $(I - i\mathcal{K}\rho)^{-1}$ 级数的收敛, 从而在有限截断下提高数值精度. 具体地, 代码计算 $i g^2 \rho_{\text{channel}}$ 的实部, 并将其吸收进共振态的极点质量 $m_0$ 中:
   $$ m_0^2 = m_{\text{fit}}^2 + \operatorname{Re} \big( i g^2 \rho_{\text{channel}}(m_{\text{fit}}) \big), $$
   其中 $\rho_{\text{channel}}$ 使用带展宽的复质量 $M - i\Gamma/2$ 来计算 (见第 2 点). 修正后的传播子分母依然保持 $1/(m_0^2 - s)$ 的形式, 而非完整的 Flatté 传播子 $1/(M_0^2 - s - i M_0 \Gamma(s))$.
   **在当前版本中, 这一步已从 GPU 移到主机侧**: `Equilibration_KMatrix` 直接从参数对象读已修正的 $m_0$; 只有 `Isospin_KMatrix` 仍在函数内就地修正.
2. 在 S 波分波中描述相空间因子 $\rho$ 时, 亦即计算质心动量 $q(\sqrt{s}, m_1, m_2)$ 时, 允许 $m_1$, $m_2$ 有展宽, 质量写成复数形式 $M - i\Gamma/2$.

只有 $J^P$ 相同的态才能出现在同一个 K 矩阵中. 如果两个共振态的$J^P$ 相同, 那么在质量谱上将出现双峰结构, 这是顺理成章的. $J^P$ 用内部指标 `ik` 标识, 由 `KMatrix::get_spin_parity_index(spin2, parity)` 算出 (`include/common/kmatrix.h`):

| `ik` 的数值 | $J^P$ |
|:----------:|:-------:|
| 0         | ${\frac{1}{2}}^{-}$|
| 1         | ${\frac{3}{2}}^{-}$|
| 2         | ${\frac{1}{2}}^{+}$|
| 3         | ${\frac{3}{2}}^{+}$|

极点分成哪几组、组内顺序如何, 在初始化时由 `Device::Functions::initialize` 算好并上传到常量内存 (`Pc_pole_offsets`、`kmatrix_alpha_offsets`), 因此在主程序里不必再靠参数的先后顺序保证编号正确.

以下描述默认路径 `Equilibration_KMatrix`, 其他变体的差异在行文中注明.

**步骤 1 — 初始化.** 质量与半宽度取自集中常量 `Constant::Mass::Float` 与 `Constant::HalfWidth::Float`. 轨道角动量按宇称取: 正宇称态 ($P$ 波) 取 $L = 1$, 负宇称态 ($S$ 波) 取 $L = 0$.

**步骤 2 — 计算相空间因子 $\rho$.** 对每个衰变道计算相空间因子 $\rho$ (已乘上角动量势垒因子的平方 $n^2$), 存入长度为 4 的数组 `rho`; 道到 $\rho$ 的对应关系是 ($p$ 波未考虑 $\Sigma_c^{*}\overline{D}^{*}$):

| $J^P$ | $\rho[0]$ | $\rho[1]$ | $\rho[2]$ | $\rho[3]$ |
|:--|:--|:--|:--|:--|
| ${\frac{1}{2}}^{-}$ | $J/\psi p$（带势垒） | $\Sigma_c \bar{D}^*$（复） | $\Sigma_c^* \bar{D}^*$（复） | $\Sigma_c \bar{D}$（复） |
| ${\frac{3}{2}}^{-}$ | $J/\psi p$（带势垒） | $\Sigma_c \bar{D}^*$（复） | $\Sigma_c^* \bar{D}^*$（复） | $\Sigma_c^* \bar{D}$（复） |
| ${\frac{1}{2}}^{+}$, ${\frac{3}{2}}^{+}$ | $J/\psi p$（带势垒） | $\Sigma_c \bar{D}^*$（实, 带势垒） | $\Sigma_c \bar{D}$（实, 带势垒） | $\Sigma_c^* \bar{D}$（实, 带势垒） |

对 $S$ 波道 (${\frac12}^-$ 与 ${\frac32}^-$ 下的 $\rho[1]$–$\rho[3]$), 子粒子质量取复值 ($M - i\Gamma/2$), 势垒因子为 1; 对 $P$ 波道用实质量, 并带势垒因子 $n^2 = (q/q_0)^{2L} \cdot F_L^2(q r) / F_L^2(q_0 r)$.

**步骤 3 — 配置耦合 $g_a^\mathrm{r}$ 并计算分母 $m^2 - s$.**

`coupled_to_channel()` 判断给定的极点 (共振态) 耦合到哪些道. 每个极点都耦合到 `Jpsip`; 此外每个极点至多再耦合一个额外的道 (例如 `SigmacDst` 对应 $P_c(4457)^+$ 与 $P_c(4440)^+$, `SigmacD` 对应 ${\frac12}^-$ 下的 $P_c(4312)^+$). `SigmacstDst` 与 `SigmacstD` 没有极点耦合. 耦合值从 `Kmatrix_alpha` 读取.

为避免显式除以 $(m^2 - s)$, 代码累积这些分母的乘积. 对每个道 $i$, 用累进乘积 `product_delta_s` 追踪耦合到该道的极点; 处理某个极点时, 其 K 矩阵贡献乘以 `factor` —— 所有*其他*耦合极点的 $(m_k^2 - s)$ 之积 —— 使分母经矩阵求逆和输出后得以约去. 最终乘积保存在 `ScalingDiagonal[i]`. 若 $|m_0^2 - s| < 10^{-4}$, 则将其裁剪为 `KMatrix::Epsilon`.

**步骤 4 — 构造 K 矩阵.**

此步骤在步骤 3 的逐道循环中完成. 对每个道 $i$, K 矩阵元以共振贡献 $g_i^\mathrm{r} g_j^\mathrm{r}$ 乘以步骤 3 所述因子的形式累积到 `KMatrixElements[i][j]` 中. 该道的极点贡献处理完毕后, 加入非共振 (散射) 项 —— 但仅对 $S$ 波 (${\frac12}^-$ 和 ${\frac32}^-$):

$$\texttt{KMatrixElements}[i][j] \;\; +\!\!=\;\; \texttt{product\_delta\_s} \;\cdot\; \texttt{Kmatrix\_scatter}(i_{JP}, i, j).$$

**步骤 5 — 构造 $I - i\mathcal{K}\rho n^2$.** $\rho$ 数组已包含势垒因子的平方 ($n^2$). 步骤 4 构造的 `KMatrixElements[i][j]` 是真正的 K 矩阵乘以逐道 scaling 因子: $\texttt{KMatrixElements}[i][j] = \texttt{ScalingDiagonal}[i] \cdot \mathcal{K}_{ij}$. 因此待求逆的矩阵为

$$\texttt{I\_minus\_iKrho}[i][j] = \delta_{ij} \cdot \texttt{ScalingDiagonal}[i] \;-\; i \cdot \texttt{KMatrixElements}[i][j] \cdot \rho[j].$$

**步骤 6 — 求解逆矩阵的第一行.** 4×4 系统通过 LU 分解 (`symbolic_solve_4x4`) 求解, 得到 $(I - i\mathcal{K}\rho n^2)^{-1}$ 的第一行, 存入复向量 `T[0..3]`. 只需第一行, 因为我们只关心 $J/\psi\,p$ 末态 (道 0).

**步骤 7 — 输出振幅.** 共振 (P 矢量) 和非共振振幅由 `T` 与耦合因子构成. 各项均乘以 $(m^2 - s)$ 因子以约去求逆时带入的 `ScalingDiagonal`. 最后, 所有结果乘以 $J/\psi\,p$ 道的势垒因子 `na` ($S$ 波为 1, $P$ 波为 $n_{J/\psi p}$).

**关于全局因子.** 把上述三个表达式逐项代入 $\mathcal{M}_{ba}$ 可以验证, 代码里多乘的因子恰好相互抵消, 没有残留. 记 $\Delta_r \equiv m_r^2 - s$, $D_c \equiv \prod_{r \text{ couples to } c} \Delta_r$ (即 `ScalingDiagonal[c]`):

- 步骤 5 构造的矩阵是 $M = D \cdot (I - i\mathcal{K}\rho n^2)$, 其中 $D = \operatorname{diag}(D_0, \dots, D_3)$ —— 第 $i$ 行的全体元素都被乘了 $D_i$;
- 于是 $T_c = [M^{-1}]_{0c} = [(I - i\mathcal{K}\rho n^2)^{-1}]_{0c} / D_c$; 而共振项里代码乘的 `factor` 等于 $D_c / \Delta_k$ ($k$ 自己的分母被排除在外), 三者相乘后 $D_c$ 消去, 得到
  $$\sum_c [(I - i\mathcal{K}\rho n^2)^{-1}]_{0c} \cdot \frac{g_{kc}}{m_k^2 - s},$$
  与理论上的 $\mathcal{P}^\mathrm{r}_c = \alpha^\mathrm{r} g^\mathrm{r}_c / \Delta_r$ 相比只差一个公因子 $\alpha^\mathrm{r}$ —— 产生耦合由 K 矩阵外部的螺旋度振幅提供, 在代码中被视为 1;
- 非共振项乘的 `product_delta_s` 正是 $D_c$, 于是 $T_c \cdot D_c = [(I - i\mathcal{K}\rho n^2)^{-1}]_{0c}$, 系数恰为 1; $n_b$ 在代码中记录为 `na`, 仅在非 $S$ 波时启用.

**变体: `Isospin_KMatrix`.** 当 `ISOSPIN_SIGMACD` 标志位开启时, 分发器调用它而非 `Equilibration_KMatrix`. 这一变体将 K 矩阵从 4×4 扩展到 **7×7**, 区分了 $\Sigma_c^{(*)}$ 和 $D^{(*)}$ 态的同位旋分量: 默认路径对它们使用同位旋平均的质量和半宽度, 而同位旋变体将它们分开. 7 个道以及它们与底层 4×4 参数化的关系如下:

| 7道指标 | 物理道 | 同位旋因子 | 映射到4×4指标 |
|:--:|:--|:--:|:--:|
| 0 | $J/\psi \, p$ | $1$ | 0 |
| 1 | $D^{*-}\,\Sigma_c^{++}$ | $+\sqrt{2/3}$ | 1 |
| 2 | $D^{*0}\,\Sigma_c^{+}$ | $-\sqrt{1/3}$ | 1 |
| 3 | $D^{*-}\,\Sigma_c^{*++}$ (或 $\Sigma_c^{++}$)| $+\sqrt{2/3}$ | 2 |
| 4 | $D^{*0}\,\Sigma_c^{*+}$ (或 $\Sigma_c^{+}$)| $-\sqrt{1/3}$ | 2 |
| 5 | $D^{-}\,\Sigma_c^{++}$ (或 $\Sigma_c^{*++}$)| $+\sqrt{2/3}$ | 3 |
| 6 | $D^{0}\,\Sigma_c^{+}$ (或 $\Sigma_c^{*+}$)| $-\sqrt{1/3}$ | 3 |

指标 3–6 的具体物理道取决于 $J^P$, 遵循与默认路径相同的道模式; 从 7 道指标到 4 道指标 (prime index) 的映射为 $i' = \lfloor (i+1)/2 \rfloor$. 同位旋因子是同位旋-1/2 态耦合为 $I=1/2$ $P_c^+$ 系统的 Clebsch-Gordan 系数:
$$ \langle \tfrac{1}{2}, +\tfrac{1}{2} | 1,0; \tfrac{1}{2},0 \rangle = +\sqrt{2/3} \approx 0.8165, \qquad
   \langle \tfrac{1}{2}, -\tfrac{1}{2} | 1,1; \tfrac{1}{2},0 \rangle = -\sqrt{1/3} \approx -0.5774. $$
奇数指标的道 $(1,3,5)$ 携带 $+\sqrt{2/3}$ 因子, 对应 $D^{(*)-}\Sigma_c^{(*++)}$ 分量; 偶数指标的道 $(2,4,6)$ 携带 $-\sqrt{1/3}$ 因子, 对应 $D^{(*)0}\Sigma_c^{(*)+}$ 分量; 道 0 不受影响.

带同位旋的 Flatté 近阈修正与默认路径不同: 对阈值道为 `SigmacDst` 或 `SigmacD` 的极点, 阈值道的两个同位旋分量被分别计算并按同位旋权重组合:
$$ m_0^2 = m_{\text{fit}}^2 + \operatorname{Re}\!\Big( i\,\frac{g^2}{3}\,\big(2\cdot\rho_{\text{ch},D^{(*)-}\Sigma_c^{++}} + 1\cdot\rho_{\text{ch},D^{(*)0}\Sigma_c^{+}}\big) \Big), $$
分子中的因子 $2$ 和 $1$ 来自两个分量的同位旋系数平方 $(2/3)$ 和 $(1/3)$, 公共的 $1/3$ 被提取到 $g^2$ 中. 7×7 K 矩阵由 4×4 底层参数通过将每个矩阵元乘以相应的同位旋因子乘积而构造:
$$ K_{ij} = \mathrm{iso}_i \cdot \mathrm{iso}_j \cdot \Big( f'_{i' j'} \cdot ms[0] + \sum_k g_{k,i'} \, mg_{k,j'} \Big), $$
其中 $\mathrm{iso}_0 = 1$, $\mathrm{iso}_{i>0} = \text{isospin\_factors}[(i+1)\%2]$. 解出 $T_j = [(I - i\mathcal{K}\rho)^{-1}]_{0j}$ 后约化回 4 个道:
$$ T^{\text{4ch}}_0 = T_0, \qquad
   T^{\text{4ch}}_1 = +\sqrt{\tfrac{2}{3}}\,T_1 - \sqrt{\tfrac{1}{3}}\,T_2, \qquad
   T^{\text{4ch}}_2 = +\sqrt{\tfrac{2}{3}}\,T_3 - \sqrt{\tfrac{1}{3}}\,T_4, \qquad
   T^{\text{4ch}}_3 = +\sqrt{\tfrac{2}{3}}\,T_5 - \sqrt{\tfrac{1}{3}}\,T_6. $$
此约化在数学上等价于将同位旋因子在求逆之前施于耦合常数上; 代码则把因子施于 $T$ 上, 以免修改参数数组. 后续步骤 —— P 矢量乘法、全局因子处理、$n_b$ 势垒因子 —— 均与默认路径相同.

**变体: `Epsilon_KMatrix`.** 它不累积上述分母乘积, 输出就是 $n_b \times \sum_c T_c$.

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

我们只需要第一行的 $\mathcal{A}_{p\pi}$. Flatté 函数的代码实现见 `include/device/lineshapes.cuh` 中的 `FlatteAmplitude` (传播子是 `flatte`). 两道的耦合比例现在是一个固定常数 `Constant::Default::Nst1535_flatte_gammasq = 0.5128` (`include/common/constant.h`), 即 $\gamma_1^2:\gamma_2^2 \approx 0.5128:0.4872$ —— 正是 $1/(1+0.95) \approx 0.51$ 那个比值.


### 加和

这些衰变矩阵元的求和见 `include/device/kernel.cuh` 中的 `Get_Amp2s_Lz_Zcs` 函数 (它调用 `GetAmpLz` 与 `GetAmpZcs`; $P_c$ 链另由 `GetAmpPc` 求和). 按事例算模方的入口是 `per_event_amp2` 与 `per_event_amp2_weight`, 其实现与 `__global__` 壳在 `src/device/kernel.cu`.

## 参数传递
参数传递靠两部分: 组件构造 ( `include/components/*.h` 中的 `create_lambda_component`、`create_Pc_component`、`create_Jpsip_nonresonant`、`create_Tccs_component` ) 与 `ConfigureParalist()`、`ConfigureCouplings()` 两个函数 (`src/roofit/RooDalitzAmplitude.cpp`).
前者处理粒子的宇称、角动量、函数形状的选择, 并一次性建好该共振态的全部参数对象;
后者主要处理一些相对比较 "不固定" 的量, 如耦合系数、粒子的共振峰位置、宽度, 并把它们写进传给 GPU 的参数块.
$K$ 矩阵的耦合系数是和宽度直接相关的, 它也在 `ConfigureCouplings` 中定义.

在这些参数中, 强衰变的耦合系数具有对称性. 可以通过宇称守恒来减少一部分参数. 

`ConfigureCouplings` 这个函数还调用了 `PartWaveCoff` (`PartWaveCoffZ`、`PartWaveCoffX`) 对参数作进一步简化.
这部分内容将在下一期更新.

下面列出三个衰变链的参数列表.

### 参数传递: $\Lambda_b^0 \to J/\psi N^{*0}$ 衰变链

这些参数由 `include/components/NStar.h` 定义. 每个共振态一行 `create_lambda_component` 调用:

```cpp
RooArgList * Nst_1535 = create_lambda_component("1535", Flatte, 1, -1, 1.535, 0.15);
```

依次给出: 标识 (自动加成前缀 `Lz`, 如 `Lz1535_*`)、质量函数类型 ( `BreitWigner`/`Flatte`/`NonResonant` )、$2J$、宇称、质量、宽度.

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
| `Lz1XXX_m0` | $m_\mathrm{BW}$   | $N^{*0}(\mathrm{1XXX})$ 的质量. 若为非共振态, 该值为 `-1`.  |
|`Lz1XXX_width` | $\Gamma_{0}$    | PDG宽度.|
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
|`Lz1XXX_p1p1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的实部. |
|`Lz1XXX_p1p1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +0,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的虚部. |
|`Lz1XXX_p100_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +0,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_p100_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +0,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_m100_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +1,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_m100_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +1,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_m1m1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +1,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_m1m1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +1,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_p3p1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +2,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_p3p1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +2,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_m3m1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +2,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`Lz1XXX_m3m1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +2,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
| `1.0` | $\mathcal{H}_{\lambda_{p}=+1/2}^{N_{n}^{*} \rightarrow p \pi}$ | 实数. 它的相角吸收进上面的耦合系数.|
| `--` | $\mathcal{H}_{\lambda_{p}=-1/2}^{N_{n}^{*} \rightarrow p \pi}$ | 等于 $(-1)^{J_{N^{*}_{n}}-\frac{3}{2}} P_{N^{*}_{n}} \mathcal{H}_{+1/2}^{N_{n}^{*} \rightarrow p \pi}$. |
| `TYPE` | 质量函数选择 | `RooArgList` 中的倒数第三个参数. |
| `SPIN` | $2\times J_{N^{*}_{n}}$ | 自旋的两倍. 倒数第二个参数.|
 `PARITY` | $P_{N^{*}_{n}}$ | 宇称.  倒数第一个参数.|

*注: $S=| \vec{J}_{J/\psi} +  \vec{J}_{N^{*0}} |$, 是二者自旋矢量和的量子数. $L$ 是二者之间轨道角动量的量子数. 当 $\vec{J}_{N^{*0}}=1/2$ 时, 只有前四个参数起作用.*
在质量较大的几个 $N^{*0}$ 共振态, 一部分耦合可以通过 `randomize_and_fix_Lambda_parameters` (`src/execute/configure_parameters.cpp`) 固定住, 以减少自由参数. 耦合系数 $B_{LS}$ 通过CG系数给变换到耦合系数 $\mathcal{H}_{\lambda_1,\lambda_2}$. 这一变换通过 `PartWaveCoff` 函数实现. 对于 $P_c^+$ 和 $Z_c(4200)^-$, 通过 `PartWaveCoffZ`, `PartWaveCoffX` 函数实现.

### 参数传递: $\Lambda_b^0 \to P_c^+ \pi^-$ 衰变链

$\Lambda_b^0 \to P_c^+ \pi^-$ 衰变链的各参数由 `include/components/ResZKM_alternateCoupling.h` 定义: 每个共振态由 `create_Pc_component` 建出, 质量、宽度、质量区间与阈值衰变道都写在调用处, 参数名前缀为 `Pc<标识>_`.

$P_c^+$ 共振态的标识与质量的对应关系如下：

| 代码中的标识 | $P_c^+$ 质量 |
|:---:|--------------|
| `Pc4457` |     4457         |
| `Pc4500` |     4500         |
| `Pc4312` |     4312         |
| `Pc4440` |     4440         |

$\Lambda_b^0 \to P_c^+ \pi^-$ 衰变链的各参数和 $\Lambda_b^0 \to J/\psi N^{*0}$ 衰变链的很相似. 共振态和非共振态的参数设置很不同. 列举出共振态的参数如下: 

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
| `Pc<j>_m0` | $m_\mathrm{BW}$   | $P_c^+(\mathrm{j})$ 的质量 |
|`Pc<j>_Bp_re` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`Pc<j>_Bp_im` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
| `1.0`     |  $B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}$  |  实数. 它的相角吸收进其他的耦合系数.  |
|`Pc<j>_L0_re` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`Pc<j>_L0_im` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`Pc<j>_L1_re` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`Pc<j>_L1_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`Pc<j>_L2_re` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`Pc<j>_L2_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |
|`Pc<j>_g1`   | $g_1^{P_{cj}}$    | K矩阵的耦合系数, 实数, 可正可负.  |
|`Pc<j>_g2`   | $g_2^{P_{cj}}$   |    |
|`Pc<j>_g3`   | $g_3^{P_{cj}}$   |    |
|`Pc<j>_g4`   | $g_4^{P_{cj}}$   |    |
| `--`   | 阈值衰变道选择 | `RooArgList` 中的倒数第四个参数 (`KMatrix::Channel::Jpsip`/`SigmacD`/`SigmacDst` 之一). 使领头阶为 Flatté 形式传播子. |
| `TYPE` | 质量函数选择 | 倒数第三个参数. |
| `SPIN` | $2\times J_{P_c}$ | 自旋的两倍. 倒数第二个参数.|
 `PARITY` | $P_{P_c}$ | 宇称.  倒数第一个参数.|

$P_c^+ \to J/\psi p$ 的耦合系数是强耦合系数. 它使用L0, L1, L2 来命名, 但是实际表示的是 $B_{S, L=S-1/2}$, $B_{S, L=S+1/2}$, ... 按照 $S$ 从小到大一字排开对应的有物理意义的耦合系数. 不符合物理约束的耦合系数 (宇称不对, 或$| \vec{J}_{J/\psi} +  \vec{J}_{p} |<|\lambda_{J/\psi}-\lambda_p|$) 将不占用参数存储空间. 总的耦合系数的数量不多于螺旋度组合的个数: $(+1,+1/2)$, $(0,+1/2)$, $(+1,-1/2)$ (仅$J_{P_c^+}=3/2$时有最后一种组合).

非共振态的耦合系数 $\mathcal{F}$ 如下, $\frac12^-$ 和 $\frac32^-$ 各有四个, 都是复数:

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
|`PcScat_S1_Bp_re` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`PcScat_S1_Bp_im` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
|`PcScat_S1_L0_re` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`PcScat_S1_L0_im` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`PcScat_S1_L1_re` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`PcScat_S1_L1_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`PcScat_S1_L2_re` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`PcScat_S1_L2_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |
|`PcScat_S3_Bp_re` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`PcScat_S3_Bp_im` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
|`PcScat_S3_L0_re` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`PcScat_S3_L0_im` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`PcScat_S3_L1_re` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`PcScat_S3_L1_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`PcScat_S3_L2_re` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`PcScat_S3_L2_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |

但是由于 $L$ 必定等于0, 因此 $S=J$. 不需要如此多的LS耦合系数.

K矩阵的非共振项也是$\frac12^-$ 和 $\frac32^-$ 各4个, 都是实数:

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
|`PcScat_S1_fscat_C1` | $f_{00}$ | $\frac12^-$  K 矩阵非共振项 |
|`PcScat_S1_fscat_C2` | $f_{01}=f_{10}$ |  |
|`PcScat_S1_fscat_C3` | $f_{02}=f_{20}$ |  |
|`PcScat_S1_fscat_C4` | $f_{03}=f_{30}$ |  |
|`PcScat_S3_fscat_C1` | $f_{00}$ | $\frac32^-$ K 矩阵非共振项 |
|`PcScat_S3_fscat_C2` | $f_{01}=f_{10}$ |  |
|`PcScat_S3_fscat_C3` | $f_{02}=f_{20}$ |  |
|`PcScat_S3_fscat_C4` | $f_{03}=f_{30}$ |  |

这个非共振项的 $4\times 4$ 矩阵是对称矩阵, 除了上表所示的矩阵元都为零.

### 参数传递: $\Lambda_b^0 \to Z_c^- p$ 衰变链

**注:** 本文档中的 $Z_c(4200)^-$ 在代码里也记作 `Tcc`: 组件是 `include/components/Tcc.h` 的 `create_Tccs_component`, 参数名前缀为 `Tccs<标识>_`; 而“拟合变量”表里的分支名仍沿用 `X_` 前缀.

这条链的耦合系数分属两个顶点 (见 `PartWaveCoffX`, `src/roofit/RooDalitzAmplitude.cpp`): `Tccs<标识>_Bp_re/_im` 与 `Tccs<标识>_L0/L1/L2` 属于弱顶点 $\Lambda_b^0 \to Z_c^- p$; `Tccs<标识>_L3` 属于强顶点 $Z_c^- \to J/\psi\pi^-$, 该顶点上最低阶的耦合固定为 1, $L_3$ 是 $L=3$ 的耦合与它之比. $B_p$ 是弱顶点上一对耦合系数之比, 地位与 $P_c$ 链里的 `Pc<标识>_Bp` 相同.

$L_0$--$L_3$ 实际表示的是 $B_{S, L=S-1/2}$, $B_{S, L=S+1/2}$, ... 按照 $S$ 从小到大一字排开对应的有物理意义的耦合系数. 不符合物理约束的耦合系数 ($| \vec{J}_{Z_c^-} +  \vec{J}_{p} |<|\lambda_{Z_c^-}-\lambda_p|$) 将不占用参数存储空间.

---

除了上述参数外, 还有两个参数 `FFR` (`FFR_var`) 与 `FFB` (`FFB_var`), 它们的数值相同, 都是 $3.0 \mathrm{GeV}^{-1}$ (范围 $[1,5]$), 主程序将其设为常数. 这就是 Blatt-Weisskopf 因子的尺度因子 $d$.

### 参数传递到GPU

参数与事例变量分两路到 GPU.

**拟合参数.** 所有参数被压进一个扁平的字节块: 主机侧缓冲是 `RooDalitzAmplitude::m_parameter_data` (`std::vector<char>`), 由 `ConfigureParalist()` 填量子数、`ConfigureCouplings()` 填质量/宽度/耦合/半径/样条, 然后经 `Device::Functions::calculate_nll` → `set_paraList` 用 `cudaMemcpyToSymbolAsync` 拷进 `__constant__ char parameter_data[8192]` (`include/device/constant_memory.cuh`). 设备端用 `Parameters::AmplitudeParameters` (`include/amplitude/parameters.h`) 按偏移读出各段.

|参数| 在参数块中的位置 | 
|:-------:|:------:|
|质量<br>宽度<br>宇称<br>自旋<br>最低阶角动量<br>形状模型 | 每个共振态一段, 长度 `2*sizeof(float)+4*sizeof(int)` |
|耦合系数 $\mathcal{H}$ | `n_couplings_Lz` / `n_couplings_Pc` / `n_couplings_Zcs` 三段 |
|K矩阵耦合系数g | `Kmatrix_alpha` 段 |
|K矩阵非共振项 | `Kmatrix_scatter` 段 |


**事例变量.** 事例级的量放在 `Decay::Amplitude::JpsipK<float>` (`include/amplitude/decay.h`) 里: 三条链各自的角度因子与 $d$ 函数都是张量. 这个结构不能直接传给 kernel, 因此另有可平凡拷贝的视图 `JpsipKView` (同文件), 由 `make_view` 构造; 设备内存由 `src/device/device.cu` 分配, 主机到设备的拷贝是 `SingleDevice::copy_host_to_device`.

|拟合变量| `JpsipK` 中的成员 |
|:-------:|:------:|
|不变质量| `mkp`, `mjpsip`, `mjpsik` |
|MC相空间权重 / sWeight | `weight` |
|$N^*$道角度因子与 $d$ 函数| `Lz_angle_real`, `Lz_angle_imag`, `Lz_dfun` |
|$P_c$道角度因子与 $d$ 函数| `Pc_angle_real`, `Pc_angle_imag`, `Pc_dfun` |
|$Z_c$道角度因子与 $d$ 函数| `Zcs_angle_real`, `Zcs_angle_imag`, `Zcs_dfun` |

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
  - conda 环境 `root_24` (见仓根 `root_24.yml`: `python 3.*`、`root 6.24.6`、`boost`、`snakemake`、`matplotlib` 等)
  - CUDA toolkit (构建脚本用 `/usr/local/cuda-13.0/bin/nvcc`)
  - cmake (>= 3.12) 与支持 C++17 的编译器

环境可用 `root_24.yml` 建:

```bash
conda env create -f root_24.yml
conda activate root_24
```

也可以自己装, ROOT 需限定 6.24 版本, 且要带 RooFit/RooFitCore/Minuit2/Minuit. 解算器换成 libmamba 就行, 不需要安装 `mamba` 这个包:

```bash
conda create --name root_24
conda activate root_24
conda config --set solver libmamba
conda install root=6.24 -c conda-forge
conda install snakemake -c conda-forge -c bioconda
```


### 编译运行

构建用 CMake (`CMakeLists.txt`), 不再有 `build0.sh`/`build1.sh`/`clean.sh`. 步骤如下 (与 `cmakecommand.txt` 一致):

```bash
conda activate root_24
mkdir build && cd build
cmake -DCMAKE_CUDA_ARCHITECTURES=86 -DCMAKE_CUDA_COMPILER=/usr/local/cuda-13.0/bin/nvcc ../
make -j 32
```

`main/*.cpp` 每个编译成一个可执行文件, 落在 `build/bin/`: `RCModel`, `RCModel_cp`, `RCModel_cpcor`, `RCModel_cpextend`, `RCModel_cpuni`, 以及 `check_ls_helicity`、`dump_couplings`、`subsample`、`mjpsip_order`、`mc_mjpsip_order`、`reorder_mjpsip`. 想清掉重编就删掉 `build/` 目录.

运行时按拟合场景进入对应目录 (如 `Fit_cpuni`), 直接跑 snakemake:

```bash
cd Fit_cpuni
snakemake --cores 1        # 单次 fit + draw
snakemake --cores 4 multi  # 多次 fit + 收敛检查
```

`Snakefile` 里的 `fit` 规则实际跑的是 `../build/bin/RCModel_cpuni fit`, 参数形如

```bash
RCModel_cpuni fit --Pc4312 1,-1 --Pc4440 1,-1 --Pc4457 3,-1 --Pc4500 3,1 \
    -d <data root> -m <mc root> -c <约束 json> -i <初值 func> \
    -f <结果 func> -r <结果> -w <data 权重> -e <mc 权重> -h <history> \
    --randomLs --randomPc --randomZcs --largeRandom
```

初值与结果都用 ROOT 参数卡 (`.func`) 保存: `-i` 读初值 (如 `func/new_default_initial.func`), `-f` 写拟合后的参数卡.

程序运行时有一些参数. 请参阅 `src/common/parser.cpp` (`include/common/parser.h`) 来了解这些参数的用法, 其中包括 `fit`/`nll`/`weights`/`amp2`/`fit_fractions` 几个模式, 以及 `--devices`、`--nthreads`、`--seed`、`--hesse`、`--minos`、`--spline` 等选项.

输出文件在 `fitresults`、`history`、`log`、`err` 文件夹. 前者是最终拟合结果, `history` 是拟合分步的中间结果. `-r` 写出的结果文件里除了 `RooFitResult` (对象名 `fitresults`) 还有 `hessian`、`covariance` 等二阶导对象, 其格式与语义见 `docs/tools/fit_output.md`.

在拟合结束后可以执行:

```bash
snakemake draw -c4 -F
```

`draw` 规则调用 `python resonanceplot_cp.py ...` 画图, 脚本本体在 `Fit_cp/resonanceplot_cp.py` (非 CP 场景是 `resonanceplot.py`), 图片输出到 `plots_rcp`.

**重要: 若想对代码作修改以适应其他衰变道, 请检查 `include/common/constant.h` 里的共振态数量上限与默认模型常数 (`Resonances::max_number_of_*`、`Constant::Mass`、`Constant::HalfWidth`), 以及 `include/amplitude/decay.h` 里的道与螺旋度维度 (`Count::*`).**

### 数据准备

拟合之前, 数据和 MC 样本要按程序的要求准备好. 有两件事必须对齐.

**第一, $m_{J/\psi p}$ 要按程序预定的区间切分, 并且同一区间的事例在文件中必须连续排列.**

程序对不同 $m_{J/\psi p}$ 区间施加不同的弥散 (smear), 区间写在 `src/common/smear.cpp` 里. 数据分三段 (Fine / Granular / NoSmear), MC 分两段 (Coarse / NoSmear):

| 样本 | $m_{J/\psi p}$ | 区段 |
|:---:|:---|:---|
| data | $4.43 < m_{J/\psi p} < 4.47$ | Fine |
| data | $4.20 < m_{J/\psi p} \le 4.43$, 或 $4.47 \le m_{J/\psi p} < 4.60$ | Granular |
| data | 其余 | NoSmear |
| MC | $4.40 < m_{J/\psi p} < 4.48$, 或 $4.27 < m_{J/\psi p} < 4.34$ | Coarse |
| MC | 其余 | NoSmear |

若做 CP 测量, 每个区段还要再按 $\Lambda_b^0$ / $\overline{\Lambda}_b^0$ (`Lb_ID`) 切开, 于是段数至多加倍 (data 6 段, MC 4 段). 同一个区段内的事例必须连续排列: 顺序一旦断裂, `ContiguousSmearRegions` 会直接抛出 `runtime_error` 退出. 送进程序之前可以用 `main/mjpsip_order.cpp` 检查顺序, 用 `main/reorder_mjpsip.cpp` 重排 (`mc_mjpsip_order.cpp` 对应 MC).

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
