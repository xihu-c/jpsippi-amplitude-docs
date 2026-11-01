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