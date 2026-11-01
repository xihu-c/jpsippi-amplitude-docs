$P_c^+ \to J/\psi p$ 的耦合系数是强耦合系数. 它使用L0, L1, L2 来命名, 但是实际表示的是 $B_{S, L=S-1/2}$, $B_{S, L=S+1/2}$, ... 按照 $S$ 从小到大一字排开对应的有物理意义的耦合系数. 不符合物理约束的耦合系数 (宇称不对, 或$| \vec{J}_{J/\psi} +  \vec{J}_{p} |<|\lambda_{J/\psi}-\lambda_p|$) 将不占用参数存储空间. 总的耦合系数的数量不多于螺旋度组合的个数: $(+1,+1/2)$, $(0,+1/2)$, $(+1,-1/2)$ (仅$J_{P_c^+}=3/2$时有最后一种组合).

| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
|`Bp_re` |  $\mathrm{Re}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的实部.   |
|`Bp_im` |  $\mathrm{Im}(B_{L=J+1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}/B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi})$  | 耦合系数之比的虚部.   |
| `1.0`     |  $B_{L=J-1/2, \,S=J}^{\Lambda_{b}^{0}\rightarrow P_{cj}\pi}$  |  实数. 它的相角吸收进其他的耦合系数.  |
|`L0_re` | $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$   | 耦合系数的实部. 最低阶. |
|`L0_im` | $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的虚部. 最低阶. |
|`L1_re` |  $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$     | 耦合系数的实部. 次低阶.   |
|`L1_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次低阶.   |
|`L2_re` |   $\mathrm{Re}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的实部. 次次低阶.   |
|`L2_im` |   $\mathrm{Im}\,B_{LS}^{P_{cj}\to J/\psi p}$    | 耦合系数的虚部. 次次低阶.   |



| 变量名  | 物理量 | 备注 |
|:-------:| ------ | :--- |
| `1XXX_m0` | $m_\mathrm{BW}$   | $N^{*0}(\mathrm{1XXX})$ 的质量. 若为非共振态, 该值为 `-1`.  |
|`width` | $\Gamma_{0}$    | PDG宽度.|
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
|`p1p1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的实部. |
|`p1p1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +0,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ | 耦合系数的虚部. |
|`p100_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +0,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p100_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +0,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`m100_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +1,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`m100_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +1,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`m1m1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +1,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`m1m1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +1,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p3p1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +2,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`p3p1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +2,\,L=S-1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`m3m1_re`| $\mathrm{Re}(B_{S=\vert J_N-1\vert +2,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
|`m3m1_im`| $\mathrm{Im}(B_{S=\vert J_N-1\vert +2,\,L=S+1/2}^{\Lambda_{b}^{0}\rightarrow N_{n}^{*} \psi})$ |   |
| `1.0` | $\mathcal{H}_{\lambda_{p}=+1/2}^{N_{n}^{*} \rightarrow p \pi}$ | 实数. 它的相角吸收进上面的耦合系数.|
| `--` | $\mathcal{H}_{\lambda_{p}=-1/2}^{N_{n}^{*} \rightarrow p \pi}$ | 等于 $(-1)^{J_{N^{*}_{n}}-\frac{3}{2}} P_{N^{*}_{n}} \mathcal{H}_{+1/2}^{N_{n}^{*} \rightarrow p \pi}$. |
| `TYPE` | 质量函数选择 | `RooArgList` 中的倒数第三个参数. |
| `SPIN` | $2\times J_{N^{*}_{n}}$ | 自旋的两倍. 倒数第二个参数.|
 `PARITY` | $P_{N^{*}_{n}}$ | 宇称.  倒数第一个参数.|
