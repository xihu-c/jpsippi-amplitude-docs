# CP破坏计算

## CP破坏的振幅
做CP共轭变换, 
使用算符形式书写, 写作:
$$CP:\quad \langle \vec{p}, \lambda_f | \hat{T}  | i , \lambda_i \rangle
\rightarrow \langle \vec{p}, \lambda_f | \left( \mathcal{U}_{CP} \hat{T} \mathcal{U}_{CP}^{-1} \right) | i , \lambda_i \rangle.
$$

由于CP共轭算符既能作用到$\widehat{T}$上, 也能作用到态上,
利用 $\mathcal{U}_{CP}^{-1}  | i , \lambda_i \rangle = | i^{CP} , -\lambda_{\overline{i}} \rangle$, 还有 $\mathcal{U}_{CP}^{-1}  | \vec{p}, \lambda_f  \rangle = | -\vec{p}, -\lambda_{\overline{f}}, \text{anti}  \rangle$ , 得到
$$
CP:\quad \langle \vec{p}, \lambda_f | \hat{T}  | i , \lambda_i \rangle
\rightarrow \langle -\vec{p}, -\lambda_{\overline{f}}, \text{anti}  | \hat{T} | i^{CP}, -\lambda_{\overline{i}} \rangle ,
$$
写成矩阵元形式为
$$
CP:\quad \mathcal{M}_{\lambda_f,\lambda_i}(\vec{p}) \rightarrow \overline{\mathcal{M}}_{-\lambda_{\overline{f}},-\lambda_{\overline{i}}}(-\vec{p}).
$$
由于 $\overline{\mathcal{M}}$ 上面有了一个横线来表示共轭态, 这里不妨省略$\lambda_{\overline{f}}$, $\lambda_{\overline{i}}$ 角标上的横线.

动量的反转意味着角度变量 $\alpha$ 和 $\phi$ 变号，$\theta$ 不变号。

耦合系数 $\mathcal{H}_{\lambda_1,\lambda_2}$ 在CP变换下变为: 
$$CP:\quad \mathcal{H}_{\lambda_1,\lambda_2} \rightarrow \overline{\mathcal{H}}_{-\lambda_1,-\lambda_2};$$
相位因子的变化为：
$$CP:\quad e^{i\lambda\phi} \rightarrow e^{i(-\lambda)(-\phi)}=e^{i\lambda\phi};$$
Wigner-d 函数的变化为：
$$CP:\quad d^J_{\lambda_1,\lambda_2}(\theta) \rightarrow d^J_{-\lambda_1,-\lambda_2}(\theta) = (-1)^{\lambda_1-\lambda_2} d^J_{\lambda_1,\lambda_2}(\theta).$$
其余和不变质量相关的因子在 CP 共轭变换下都不变。

如果遇到求和符号, 比如遇到
$$\sum_{\lambda=\lambda_\mathrm{min}}^{\lambda_{\mathrm{max}}} f(\lambda,\theta,\phi),$$
求和的指标&上下限在CP变换下不变, 即便求和指标是CP变换为奇的物理量. 仅对被求和的函数作CP变换.

因此，以 $\Lambda_b^0 \to J/\psi N^{*0}$ 为例:

$\Lambda_b^0 \to J/\psi N^{*0}$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta \lambda_{\mu}}^{N^{*}} = & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \mathcal{H}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \mathcal{H}_{\lambda_{N^{*}}, \lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) .
\end{aligned}
$$

$\overline{\Lambda}_b^0 \to J/\psi \overline{N}^{*0}$:
$$
\begin{aligned}
\overline{\mathcal{M}}_{-\lambda_{\lambda_{b}^{0}}, -\lambda_{p}, -\Delta \lambda_{\mu}}^{N^{*}} = & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{-\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{-\lambda_{\psi}, -\Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \overline{\mathcal{H}}_{-\Lambda_{N^{*}}, -\lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{-\lambda_{\Lambda_{b}^{0}}, -(\lambda_{N^{*}}-\lambda_{\psi})}^{\frac{1}{2}}\left(\theta_{\lambda_{b}^{0}}\right) d_{-\lambda_{N^{*}}, -\lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{\lambda_{\psi} - \Delta \lambda_{\mu}}\,(-1)^{\lambda_{b}^{0}- (\lambda_{N^{*}}-\lambda_{\psi})}\,(-1)^{\lambda_{N^{*}}- \lambda_{p}}.
\end{aligned}
$$
上式最后的 (-1) 因子为 $(-1)^{\lambda_{\Lambda_b}-\lambda_p-\Delta\lambda_\mu+2\lambda_\psi}$.
类似地, 对于 $P_c^+$ 链, 这个因子为$(-1)^{\lambda_{\Lambda_b}-\lambda_p - \Delta\lambda_\mu + 2\lambda_p^{P_c}}$ (?!), 对于 $Z_c^-$ 链, 这个因子为 $(-1)^{\lambda_{\Lambda_b}-\lambda_p - \Delta\lambda_\mu + 2\lambda_p^{Z_c} + 2\lambda_{\psi}^{Z_c}}$ (???!). 这两个结果实在令人惊异, 因为这意味着经过CP变换, 引入了大小为 $\pi$ 的**弱**相角!! 这个弱相角肯定是非物理的, 是错误的. 相应地, 需要修改模型, 以去除这样的非物理的弱相角.

*爲什麼我在這裏感到驚異? 請代入$P_c^+$鏈上的$\lambda_p^{P_c}=+1/2$和$\lambda_p^{P_c}=-1/2$分別試下!*

## 粒子排序

我们先写下代码里正在使用的粒子排序 (particle ordering). 这关系到在坐标变换时, 使用哪个粒子的动量方向作参考动量方向. 这些现有的设定可以符合CP计算需求, 也可以不符合, 若不符合, 则后续需要修改.
现列举如下:

|                 衰变                  | 粒子排序 |
| :-----------------------------------: | :------: |
|    $\Lambda_b^0 \to J/\psi N^{*0}$    | $N^{*0}$ |
|    $N_{n}^{*} \rightarrow p \pi^-$    |   $p$    |
| $\Lambda_b^0 \rightarrow P_c^+ \pi^-$ | $P_c^+$  |
|     $P_c^+ \rightarrow J/\psi p$      | $J/\psi$ |
|   $\Lambda_b^0 \rightarrow Z_c^- p$   | $Z_c^-$  |
|   $Z_c^- \rightarrow J/\psi \pi^-$    | $\pi$ |

移步到第一章开头的振幅公式, 未被选中为参考的粒子, 其螺旋度指标前有一负号.

## 对振幅模型的修正

此前的振幅模型产生 $\pi$ 的弱相角差, 不够好, 这个原因可以简单做如下理解: 如果不在螺旋度表象下写矩阵元, 而是在笛卡尔坐标或动量表象下写矩阵元, 这个问题本是不存在的. 因为所有的指标都是角动量或自旋的第三分量指标, 都被写成 $m+m'$ 的形式 (中间是个加号), 而不是螺旋度表象下 $\lambda-\lambda'$ 的形式 (中间为减号). 
但是后者又是非用不可的, 因为如果固定某个坐标轴, 这也太不灵活了, 在多次连续的洛伦兹变换 (旋转和推进) 下会导致表达式的构造过于笨重, 甚至无法直观地写下波函数表达式. 使用螺旋度表象能简洁灵活地写下波函数.

那么有没有办法既保证螺旋度表象的灵活性, 又避免出现指标中螺旋度相减带来的麻烦呢? 解决方法由论文 [(Wang, 2021)](https://iopscience.iop.org/article/10.1088/1674-1137/abf139) 提出, 参考了 [(Mikhasenko, 2020)](https://link.aps.org/doi/10.1103/PhysRevD.101.034033) 的结果. 简述如下: 

考察衰变矩阵元的每个Wigner-d函数. 如果看见Wigner-d函数的指标中, 有哪个螺旋度 $\lambda$ 的前面有负号, 则在这个衰变链的矩阵元前面乘上参考系相对于其y轴旋转180度的因子: $(-1)^{J-\lambda}$. 这因子叫 "particle 2" factor. 修正后的振幅模型如下:


$\Lambda_b^0 \to J/\psi N^{*0}$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta \lambda_{\mu}}^{N^{*}} = & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \mathcal{H}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \mathcal{H}_{\lambda_{N^{*}}, \lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi - \lambda_\psi},
\end{aligned}
$$

$\Lambda_b^0 \to P_c^+ \pi^-$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}^{P_{c}}}^{P_{c}}= & e^{i\Delta\lambda_{\mu} \alpha_{\mu}} \sum_{\lambda_p^{P_c}} d_{\lambda_{p}^{P_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}) \\
& \times e^{i\lambda_{\Lambda_{b}^{0}}\phi_{P_{c}}}\sum_{j}R_{P_{cj}}(M_{\psi p})\sum_{\lambda_{\psi}^{P_{c}}}e^{i\lambda_{\psi}^{P_{c}}\phi_{\mu}^{P_{c}}}d_{\lambda_{\psi}^{P_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{P_{c}}) \\
& \times \sum_{\lambda_{P_{c}}}\mathcal{H}_{\lambda_{P_{c}}}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}e^{i\lambda_{P_{c}}\phi_{\psi}^{P_{c}}}d_{\lambda_{\Lambda_{b}^{0}},\lambda_{P_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{P_{c}})\,\mathcal{H}_{\lambda_{\psi}^{P_{c}},\lambda_{p}^{P_{c}}}^{P_{cj}\rightarrow\psi p}d_{\lambda_{P_{c}},\lambda_{\psi}^{P_{c}}-\lambda_{p}^{P_{c}}}^{J_{P_{cj}}}\big(\theta_{P_{c}}\big)\\
& \times (-1)^{J_p - \lambda_p^{P_c}},
\end{aligned}
$$

$\Lambda_b^0 \to Z_c^- p$:
$$
\begin{aligned}
\mathcal{M}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}^{Z_{c}} = & e^{i\Delta\lambda_{\mu} \alpha_{\mu}^{Z_{c}}} \sum_{\lambda_p^{Z_c}} d_{\lambda_{p}^{Z_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}^{Z_{c}})\\
&\times e^{i\lambda_{\Lambda_{b}^{0}}\phi_{Z_{c}}} e^{i\lambda_{p}^{Z_{c}}(-\phi_{\pi}^{Z_{c}})} \sum_{f} R_{Z_{cf}}(M_{\psi\pi}) \sum_{\lambda_{\psi}^{Z_{c}}} e^{i\lambda_{\psi}^{Z_{c}}\phi_{\mu}^{Z_{c}}} d_{\lambda_{\psi}^{Z_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{Z_{c}}) \\
& \times \sum_{\lambda_{Z_{c}}} \mathcal{H}_{\lambda_{Z_{c}},\lambda_{p}^{Z_{c}}}^{\Lambda_{b}^{0}\rightarrow Z_{cf}p} e^{i\lambda_{Z_{c}}\phi_{\pi}^{Z_{c}}} d_{\lambda_{\Lambda_{b}^{0}},\lambda_{Z_{c}}-\lambda_{p}^{Z_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{Z_{c}}) \,\mathcal{H}_{\lambda_{\psi}^{Z_{c}}}^{Z_{cf}\rightarrow\psi\pi} d_{\lambda_{Z_{c}},-\lambda_{\psi}^{Z_{c}}}^{J_{Z_{cf}}}(\theta_{Z_{c}}) \\
& \times (-1)^{J_p - \lambda_p^{Z_c} + J_\psi - \lambda_\psi^{Z_c}}.
\end{aligned}
$$

这个因子在代码中通过开关 `#ifdef Misha` 实现.

对修正后的矩阵元再做CP变换, 就像这样:

$\overline{\Lambda}_b^0 \to J/\psi \overline{N}^{*0}$:
$$
\begin{aligned}
\overline{\mathcal{M}}_{-\lambda_{\lambda_{b}^{0}}, -\lambda_{p}, -\Delta \lambda_{\mu}}^{N^{*}} = & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{-\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{-\lambda_{\psi}, -\Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \overline{\mathcal{H}}_{-\Lambda_{N^{*}}, -\lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{-\lambda_{\Lambda_{b}^{0}}, -(\lambda_{N^{*}}-\lambda_{\psi})}^{\frac{1}{2}}\left(\theta_{\lambda_{b}^{0}}\right) d_{-\lambda_{N^{*}}, -\lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{\lambda_{\Lambda_b}-\lambda_p-\Delta\lambda_\mu+J_\psi+3\lambda_\psi}.
\end{aligned}
$$

另外两个衰变链不再赘述, 总结下来, 对这三个衰变链, 可以析出因子如下:

|衰变链 | CP变换前 | CP变换后 |
|----|----|----|
| $N^{*0}$链| $(-1)^{J_\psi - \lambda_\psi}$ | $(-1)^{\lambda_{\Lambda_b}-\lambda_p-\Delta\lambda_\mu+J_\psi+3\lambda_\psi}$|
|$P_c^+$ 链|$(-1)^{J_p - \lambda_p^{P_c}}$ |$(-1)^{\lambda_{\Lambda_b}-\lambda_p - \Delta\lambda_\mu + J_p + 3\lambda_p^{P_c}}$|
|$Z_c^-$ 链|$(-1)^{J_p - \lambda_p^{Z_c} + J_\psi - \lambda_\psi^{Z_c}}$ |$(-1)^{\lambda_{\Lambda_b}-\lambda_p - \Delta\lambda_\mu + J_p +J_\psi + 3\lambda_p^{Z_c} + 3\lambda_{\psi}^{Z_c}}$|

这样的话, CP变换前后 (-1) 因子之比一律为中间态的螺旋度的四次方, 不论是整数自旋还是半整数自旋, 都是正1. 弱相位差只能由 $\mathcal{H}$ 带来.

***需注意***:  $\overline{\Lambda}_b^0$ 衰变事例中的 $\Delta \lambda_\mu$ 为 $\lambda_{\mu^+} - \lambda_{\mu^-}$, 恰与$\Lambda_b^0$ 衰变事例相反; 对于$\Lambda_b^0$ 衰变事例, 这个关系为$\Delta \lambda_\mu=\lambda_{\mu^-} - \lambda_{\mu^+}$.

## 极大似然算的是什么

构造似然函数后, 似然函数取极大值时, 对参数的偏导为零. 此处的参数取值为参数的估计值.

## 似然函数的推导

基于[Dai, 2023](https://doi.org/10.3390/sym15020522) 上的推导. 该论文中的式 (8) 形式如下:
$$
\mathcal{P}\left(\Phi_{n} ;a_{i},\bar{a}_{i}\right)=\frac{\epsilon\left[(1+q)|\mathcal{A}|^{2}+(1-q)|\overline{\mathcal{A}}|^{2}\right]}{\int\epsilon\left[(1+q)|\mathcal{A}|^{2}+(1-q)|\overline{\mathcal{A}}|^{2}\right] d\Phi_{n}}, \tag{sym.8}
$$
这个描述的是一个含有CP破坏的分布函数. 式中的 q 是描述CP破坏的一个相空间坐标, 是离散的, 取值为 $\pm1$. 这个其实没什么特殊性, 只不过就像 $\Lambda_b^0$ 的螺旋度取 $\pm\frac{1}{2}$ 一般处理. 不过本分析假定 $\Lambda_b^0$ 衰变 和 $\overline{\Lambda}_b^0$ 的衰变参数 (分别写作 $\vec{\omega}_{\Lambda_b}$ 和 $\vec{\omega}_{\overline{\Lambda}_b}$) 是不同的两组参数. 

考虑2016年分析使用的PDF形式:
$$
\mathcal{P}_{\text{sig}}\left(m_{p\pi}, \Omega \mid \vec{\omega}\right) = 
\frac{1}{I(\vec{\omega})} 
\left|\mathcal{M}\left(m_{p\pi}, \Omega \mid \vec{\omega}\right)\right|^{2} 
\Phi\left(m_{p\pi}\right) 
\epsilon\left(m_{p\pi}, \Omega\right), \tag{note.3}
$$
式中的$\Phi\left(m_{p\pi}\right)$是相空间体积系数, $\Phi\left(m_{p\pi}\right)\,dm_{p\pi}d\Omega$ 是式 (8) 中的体积元 $d\Phi$.

我们想把上式引入CP破坏, 进一步在代码中引入CP破坏. 将 $\vec{\omega}$ 写成两个向量接起来的更长的向量: $\vec{\omega} = (\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})$, (3) 式变为
$$
\mathcal{P}_{\text{sig}}\left(m_{p\pi}, \Omega, q \mid \vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b}\right) = 
\frac{1}{I(\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})} 
\left|\mathcal{M}\left(m_{p\pi}, \Omega, q \mid \vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b}\right)\right|^{2} 
\Phi\left(m_{p\pi}\right) 
\epsilon\left(m_{p\pi}, \Omega, q\right), 
$$

构造sFit似然函数 (note中4式):
$$
\begin{aligned}
-2\ln\mathcal{L}(\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})&=-2s_{W}\sum_{i}W_{i}\ln\mathcal{P}_{\text{sig}}(m_{p\pi\ i},\Omega_{i}, q_i |\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})\\
&=-2s_{W}\sum_{i}W_{i}\ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}, q_i|\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})\right|^{2}+2s_{W}\ln I(\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})\sum_{i}W_{i}\\
&\quad -2s_{W}\sum_{i}W_{i}\ln\left[\Phi(m_{p\pi\ i})\epsilon(m_{p\pi\ i},\Omega_{i},q_i)\right].
\end{aligned} 
$$

和note中类似的处理方法, 最后一项与 "极小化" 过程无关, 不要.
第一项展开如下:
$$
\begin{aligned}
&-2s_{W}\sum_{i}W_{i}\ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}, q_i|\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})\right|^{2}\\
= & -2s_W \sum_{i=1}^{N_{\Lambda_b}}W_{i} \ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}|\vec{\omega}_{\Lambda_b})\right|^{2}\\
& \quad  -2s_W \sum_{i=N_{\Lambda_b}+1}^{N_{\Lambda_b}+N_{\overline{\Lambda}_b}}W_{i} \ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}|\vec{\omega}_{\overline{\Lambda}_b})\right|^{2},
\end{aligned}
$$
展开后拆成两项, 第一项只含有 $\Lambda_b^0$ 特有参数, 第二项只含有 $\overline{\Lambda}_b^0$ 特有参数. 类似地, 将 $I(\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})$ 也展开, 得到

$$
I(\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})\propto \sum_{j=1}^{N^\mathrm{MC}_{\Lambda_b}} w_j^\mathrm{MC} \left|\mathcal{M}(m_{p\pi\ j},\Omega_{j}|\vec{\omega}_{\Lambda_b})\right|^{2}  + \sum_{j=N^\mathrm{MC}_{\Lambda_b}+1}^{N^\mathrm{MC}_{\Lambda_b}+N^\mathrm{MC}_{\overline{\Lambda}_b}} w_j^\mathrm{MC} \left|\mathcal{M}(m_{p\pi\ j},\Omega_{j}|\vec{\omega}_{\overline{\Lambda}_b})\right|^{2}.
$$

这样的话, 对数似然函数写作:
$$
\begin{aligned}
-2\ln\mathcal{L} &= -2s_W \sum_{i=1}^{N_{\Lambda_b}} W_{i}\ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}|\vec{\omega}_{\Lambda_b})\right|^{2}   -   2s_W \sum_{i=N_{\Lambda_b}+1}^{N_{\Lambda_b}+N_{\overline{\Lambda}_b}} W_{i} \ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}|\vec{\omega}_{\overline{\Lambda}_b})\right|^{2} \\& \quad +\big(2s_{W}\sum_{i =1}^{N_{\Lambda_b}+N_{\overline{\Lambda}_b}}W_{i} \big) \ln I(\vec{\omega}_{\Lambda_b}, \vec{\omega}_{\overline{\Lambda}_b})
\end{aligned}
$$
这样是三项, 前两项是data的, 第三项是MC的. 虽然第三项也是两项相加的形式, 但是是先相加再取对数. 第三项的参数个数相当于前两项的并集.

无CP情形:

$$
\begin{aligned}
-2\ln\mathcal{L} &= -2s_W \sum  W_{i}\ln\left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}|\vec{\omega}_{\Lambda_b})\right|^{2}   \\& \quad +\big(2s_{W}\sum W_{i} \big) \ln ( \sum_{i=1}^{N^\mathrm{MC}_{\Lambda_b}} w_j^\mathrm{MC} \left|\mathcal{M}(m_{p\pi\ i},\Omega_{i}|\vec{\omega}_{\Lambda_b})\right|^{2} )
\end{aligned}
$$


## 反粒子耦合系数和正粒子耦合系数怎么对应?


上面这个涉及一个反粒子分波振幅构建的问题.
为了解决这个问题, 我们必须假定自己是不知道反粒子分波振幅的, 忘记刚才的所有推导, 不能有任何先验的成见 (因为$\langle \vec{p}, \lambda_f |\left( \mathcal{U}_{CP} \hat{T} \mathcal{U}_{CP}^{-1} \right)  | i , \lambda_i \rangle$ 即CP变换后的$\mathcal{M}_{\lambda_f,\lambda_i}(\vec{p})$, 不能和$\langle \vec{p}, \lambda_f, \text{anti}  | \hat{T} | i^{CP}, \lambda_i \rangle$即$\overline{\mathcal{M}}_{\lambda_f,\lambda_i}(\vec{p})$之间划等号!).

我们能用到的式子只有:
$$\langle \vec{p}, \lambda_{\overline{f}}, \text{anti}  | \hat{T} | i^{CP}, \lambda_{\overline{i}} \rangle = \langle -\vec{p}, -\lambda_f | \left( \mathcal{U}_{CP} \hat{T} \mathcal{U}_{CP}^{-1} \right) | i , -\lambda_i \rangle, $$
<!-- 或更严谨地, $|\langle \vec{p}, \lambda_f, \text{anti}  | \hat{T} | i^{CP}, \lambda_i \rangle|^2 = |\langle -\vec{p}, -\lambda_f | \left( \mathcal{U}_{CP} \hat{T} \mathcal{U}_{CP}^{-1} \right) | i , -\lambda_i \rangle|^2$. -->

上式左边表征反粒子的衰变矩阵元$\overline{\mathcal{M}}$, 和概率分布直接挂钩; 右边所表征的是把 "螺旋度为$-\lambda_i$的初态, 衰变到螺旋度为$-\lambda_f$且动量为$-\vec{p}$的末态" 的这个矩阵元$\mathcal{M}$整体作CP变换.

我们还有一组式子可以使用, 它是微分概率和衰变矩阵元的关系:
$$
\mathrm{d}\overline{P}\left(\vec{p} \right) = \left|\overline{\mathcal{M}}\left(\vec{p} \right)\right|^{2} 
\Phi\left(\vec{p}\right) 
\overline{\epsilon}\left(\vec{p}\right)\,\mathrm{d}^{(n)}\vec{p}.
$$
程序能处理的只有经典的概率, 所以我们还是得从概率的式子入手. 
>(这里补个遗, 正粒子的微分衰变概率写作
$
\mathrm{d}P\left(\vec{p} \right) = \left|\mathcal{M}\left(\vec{p} \right)\right|^{2} 
\Phi\left(\vec{p}\right) 
\epsilon\left(\vec{p}\right)\,\mathrm{d}^{(n)}\vec{p},
$
这式子和式 (note.3) 的区别是$P$表示概率而不是分布函数, 所以不用乘归一化因子.)

开始推导一下, 上式中的矩阵元模方

$$\left|\overline{\mathcal{M}}\left(\vec{p} \right)\right|^{2} = \frac{1+\mathrm{P}^{\overline{\Lambda}_{b}^{0}}}{2}  \sum_{\lambda_{p}}  \sum_{\Delta\lambda_{\mu}} \left| \overline{\mathcal{M}}_{(\lambda_{\Lambda_{b}^{0}}=+1/2),\lambda_{p},\Delta\lambda_{\mu}} \right|^{2}  +  \frac{1-\mathrm{P}^{\overline{\Lambda}_{b}^{0}}}{2}  \sum_{\lambda_{p}} \sum_{\Delta\lambda_{\mu}} \left| \overline{\mathcal{M}}_{(\lambda_{\Lambda_{b}^{0}}=-1/2),\lambda_{p},\Delta\lambda_{\mu}} \right|^{2},$$
首先考察单个的$\overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(\vec{p})$. 依据本节第一个式子, 它可由 $\mathcal{M}_{-\lambda_{\Lambda_{b}^{0}},-\lambda_{p},-\Delta\lambda_{\mu}}(-\vec{p})$作CP变换得来. 写下未作CP变换的后一矩阵元:
$$
\begin{aligned}
\mathcal{M}_{-\lambda_{\Lambda_{b}^{0}},-\lambda_{p},-\Delta\lambda_{\mu}}(-\vec{p}) 
&= \mathcal{M}_{-\lambda_{\Lambda_{b}^{0}},-\lambda_{p},-\Delta\lambda_{\mu}}(m,\theta,-\phi)
\end{aligned} 
$$

从最简单的衰变链开始, 我们先不急着CP变换, 先将反转了动量和螺旋度, 但未CP共轭的式子写对:

$\Lambda_b^0 \to J/\psi N^{*0}$:

$$
\begin{aligned}
&\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta \lambda_{\mu}}^{N^{*}} (m,\theta,\phi)\\= & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \mathcal{H}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \phi_{\mu}} d_{\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \mathcal{H}_{\lambda_{N^{*}}, \lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi - \lambda_\psi},
\end{aligned}
$$
则
$$
\begin{aligned}
&\mathcal{M}_{-\lambda_{\Lambda_{b}^{0}}, -\lambda_{p}, -\Delta \lambda_{\mu}}^{N^{*}} (m,\theta,-\phi)\\= & \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \mathcal{H}_{(-\lambda_{p})}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} (-\phi_{\mu})} d_{\lambda_{\psi}, (-\Delta \lambda_{\mu})}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \mathcal{H}_{\lambda_{N^{*}}, \lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} (-\phi_{p})} d_{(-\lambda_{\Lambda_{b}^{0}}), \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, (-\lambda_{p})}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi - \lambda_\psi}.
\end{aligned}
$$
对上式作CP变换, 得到
$$
\begin{aligned}
&\overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(\vec{p})\\
=& \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i (-\lambda_{\psi}) \phi_{\mu}} d_{-\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \overline{\mathcal{H}}_{-\lambda_{N^{*}}, -\lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i (-\lambda_{N^{*}}) \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, -(\lambda_{N^{*}}-\lambda_{\psi})}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{-\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi + \lambda_\psi}. \tag{cp*}
\end{aligned}
$$
下面作一个换元操作. 对于上式螺旋度指标中被求和的哑指标, 作替换 $\zeta = -\lambda$, 相应地, 求和符号作如下替换:
$$
\sum_{\lambda = \lambda_\mathrm{min}}^{\lambda_\mathrm{max}} \rightarrow \sum_{\zeta = -\lambda_\mathrm{max}}^{\lambda_\mathrm{min}} ,
$$ 
又发现对于每一个螺旋度指标, 都有 $-\lambda_\mathrm{max} = \lambda_\mathrm{min}$, 
因此
$$
\begin{aligned}
&\overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(\vec{p})\\
=& \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\zeta_{\psi}} e^{i \zeta_{\psi} \phi_{\mu}} d_{\zeta_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\zeta_{N^{*}}} \overline{\mathcal{H}}_{\zeta_{N^{*}}, \zeta_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \zeta_{N^{*}} \phi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, \zeta_{N^{*}}-\zeta_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\zeta_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi -\zeta_\psi}.
\end{aligned}
$$
这一形式与$\mathcal{M}_{\lambda_{\Lambda_{b}^{0}}, \lambda_{p}, \Delta \lambda_{\mu}}^{N^{*}} (m,\theta,\phi)$一一对应. 将这一结果中的$\zeta$ 替换回$\lambda$, 代回到微分衰变概率的计算式, 反粒子的微分衰变概率的每一项都与正粒子一一对应, 指标无需替换, 仅将 $\mathcal{H}$ 上加一横杠变为 $\overline{\mathcal{H}}$.

这一形式是不利于分波分析计算的. 因为若将正粒子和反粒子合并为同一个数据集来进行极大似然拟合, 在假定CP守恒的情况下, $\mathcal{H}_\lambda$能和$\overline{\mathcal{H}}_{-\lambda}$合并为同一个参数, 但$\mathcal{H}_\lambda$和$\overline{\mathcal{H}}_{\lambda}$不能合并.

为了解决这一问题, 需对反粒子的动量数据作特殊处理. 反粒子的质心动量一律反转:
$$ \vec{p} \rightarrow -\vec{p}, $$
相当于
$$(m, \theta, \phi, \alpha) \rightarrow (m, \theta, -\phi, -\alpha),$$
接下来对$\overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(\vec{p})$ 作换元 $\chi = -\phi,\,\beta = -\alpha$, 代入(cp*)式, 得到

$$
\begin{aligned}
&\overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(m,\theta,\chi, \beta)\\
=& \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \chi_{\mu}} d_{-\lambda_{\psi}, \Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \overline{\mathcal{H}}_{-\lambda_{N^{*}}, -\lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \chi_{p}} d_{\lambda_{\Lambda_{b}^{0}}, -(\lambda_{N^{*}}-\lambda_{\psi})}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{-\lambda_{N^{*}}, \lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi + \lambda_\psi}. 
\end{aligned}
$$
我们的目标是为了与正粒子的矩阵元对应. 利用$d^J_{-\lambda_1,-\lambda_2}(\theta) = (-1)^{\lambda_1-\lambda_2} d^J_{\lambda_1,\lambda_2}(\theta)$这个关系, 上式化为
$$
\begin{aligned}
&\overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(m,\theta,\chi, \beta)\\
=& \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{\lambda_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \chi_{\mu}} d_{\lambda_{\psi}, -\Delta \lambda_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \overline{\mathcal{H}}_{-\lambda_{N^{*}}, -\lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \chi_{p}} d_{-\lambda_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, -\lambda_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi + \lambda_\psi} \times (-1)^{-\lambda_\psi-\Delta\lambda_\mu} \times(-1)^{\lambda_{\Lambda_b}+\lambda_{N^*}-\lambda_\psi}\times(-1)^{-\lambda_{N^*}-\lambda_p},
\end{aligned}
$$
式中的(-1)因子合并后为$(-1)^{J_\psi - \lambda_\psi}$.

上式的角标有点混乱. 在忽略$\overline{\Lambda}_b^0$极化的情况下, 总的衰变矩阵元模方为
$$\left|\overline{\mathcal{M}}(m,\theta,\chi, \beta) \right|^{2} =  \sum_{\lambda_{\Lambda_b}}\sum_{\lambda_{p}}  \sum_{\Delta\lambda_{\mu}} \left| \overline{\mathcal{M}}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}} (m,\theta,\chi, \beta) \right|^{2},$$

此时初末态螺旋度指标也成了哑指标. 作换元操作 $(\zeta_{\Lambda_b},\zeta_p, \Delta\zeta_\mu) = (-\lambda_{\Lambda_b}, -\lambda_{p}, -\Delta\lambda_{\mu})$ 并利用$-\lambda_\mathrm{max} = \lambda_\mathrm{min}$即得
$$
\begin{aligned}
&\left|\overline{\mathcal{M}}(m,\theta,\chi, \beta) \right|^{2}  \\
=& \sum_{\zeta_{\Lambda_b}}\sum_{\zeta_{p}}  \sum_{\Delta\zeta_{\mu}}  \\
&\Big| \sum_{n} R_{N_{n}^{*}}\left(m_{p \pi}\right) \overline{\mathcal{H}}_{-\zeta_{p}}^{N_{n}^{*} \rightarrow p \pi} \sum_{\lambda_{\psi}} e^{i \lambda_{\psi} \chi_{\mu}} d_{\lambda_{\psi}, \Delta \zeta_{\mu}}^{1}\left(\theta_{\psi}\right) \\
& \times \sum_{\lambda_{N^{*}}} \overline{\mathcal{H}}_{-\lambda_{N^{*}}, -\lambda_{\psi}}^{\Lambda_{b}^{0} \rightarrow N_{n}^{*} \psi} e^{i \lambda_{N^{*}} \chi_{p}} d_{\zeta_{\Lambda_{b}^{0}}, \lambda_{N^{*}}-\lambda_{\psi}}^{\frac{1}{2}}\left(\theta_{\Lambda_{b}^{0}}\right) d_{\lambda_{N^{*}}, \zeta_{p}}^{J_{N_{n}^{*}}}\left(\theta_{N^{*}}\right) \\
& \times (-1)^{J_\psi - \lambda_\psi} \Big|^2,
\end{aligned}
$$
将哑指标$\zeta$替换为$\lambda$, 上述式子与正粒子的形式相同, 仅自变量由 $(m, \theta, \phi, \alpha)$ 变换为 $(m, \theta, \chi, \beta) = (m, \theta, -\phi, -\alpha)$.


接下来为了验证这套的正确性, 以$Z_c^-$衰变链为例, 这个链最为复杂.

$\Lambda_b^0 \to Z_c^- p$:
$$
\begin{aligned}
&\mathcal{M}_{\lambda_{\Lambda_{b}^{0}},\lambda_{p},\Delta\lambda_{\mu}}(m,\theta,\phi) \\
= & \,e^{i\Delta\lambda_{\mu} \alpha_{\mu}^{Z_{c}}} \sum_{\lambda_p^{Z_c}} d_{\lambda_{p}^{Z_{c}}, \lambda_{p}}^{\frac{1}{2}} (\theta_{p}^{Z_{c}})\\
&\times e^{i\lambda_{\Lambda_{b}^{0}}\phi_{Z_{c}}} e^{i\lambda_{p}^{Z_{c}}(-\phi_{\pi}^{Z_{c}})} \sum_{f} R_{Z_{cf}}(M_{\psi\pi}) \sum_{\lambda_{\psi}^{Z_{c}}} e^{i\lambda_{\psi}^{Z_{c}}\phi_{\mu}^{Z_{c}}} d_{\lambda_{\psi}^{Z_{c}},\Delta\lambda_{\mu}}^{1}(\theta_{\psi}^{Z_{c}}) \\
& \times \sum_{\lambda_{Z_{c}}} \mathcal{H}_{\lambda_{Z_{c}},\lambda_{p}^{Z_{c}}}^{\Lambda_{b}^{0}\rightarrow Z_{cf}p} e^{i\lambda_{Z_{c}}\phi_{\pi}^{Z_{c}}} d_{\lambda_{\Lambda_{b}^{0}},\lambda_{Z_{c}}-\lambda_{p}^{Z_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{Z_{c}}) \,\mathcal{H}_{\lambda_{\psi}^{Z_{c}}}^{Z_{cf}\rightarrow\psi\pi} d_{\lambda_{Z_{c}},-\lambda_{\psi}^{Z_{c}}}^{J_{Z_{cf}}}(\theta_{Z_{c}}) \\
& \times (-1)^{J_p - \lambda_p^{Z_c} + J_\psi - \lambda_\psi^{Z_c}}.
\end{aligned}
$$

则
$$
\begin{aligned}
&\mathcal{M}_{-\lambda_{\Lambda_{b}^{0}},-\lambda_{p},-\Delta\lambda_{\mu}}(m,\theta,-\phi) \\
= & \,e^{i(-\Delta\lambda_{\mu}) (-\alpha_{\mu}^{Z_{c}})} \sum_{\lambda_p^{Z_c}} d_{\lambda_{p}^{Z_{c}}, (-\lambda_{p})}^{\frac{1}{2}} (\theta_{p}^{Z_{c}})\\
&\times e^{i(-\lambda_{\Lambda_{b}^{0}})(-\phi_{Z_{c}})} e^{i\lambda_{p}^{Z_{c}}(+\phi_{\pi}^{Z_{c}})} \sum_{f} R_{Z_{cf}}(M_{\psi\pi}) \sum_{\lambda_{\psi}^{Z_{c}}} e^{i\lambda_{\psi}^{Z_{c}}(-\phi_{\mu}^{Z_{c}})} d_{\lambda_{\psi}^{Z_{c}},(-\Delta\lambda_{\mu})}^{1}(\theta_{\psi}^{Z_{c}}) \\
& \times \sum_{\lambda_{Z_{c}}} \mathcal{H}_{\lambda_{Z_{c}},\lambda_{p}^{Z_{c}}}^{\Lambda_{b}^{0}\rightarrow Z_{cf}p} e^{i\lambda_{Z_{c}}(-\phi_{\pi}^{Z_{c}})} d_{(-\lambda_{\Lambda_{b}^{0}}),\lambda_{Z_{c}}-\lambda_{p}^{Z_{c}}}^{\frac{1}{2}}(\theta_{\Lambda_{b}^{0}}^{Z_{c}}) \,\mathcal{H}_{\lambda_{\psi}^{Z_{c}}}^{Z_{cf}\rightarrow\psi\pi} d_{\lambda_{Z_{c}},-\lambda_{\psi}^{Z_{c}}}^{J_{Z_{cf}}}(\theta_{Z_{c}}) \\
& \times (-1)^{J_p - \lambda_p^{Z_c} + J_\psi - \lambda_\psi^{Z_c}}.
\end{aligned} 
$$

我在上式中保留了模方里的相角和(-1)因子, 因为要将同一初末态的衰变链 $P_c$ 和 $Z_c$ 矩阵元先加进来, 再一起求模方.
