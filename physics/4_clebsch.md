# CG系数
note里面
$$\left(
    \begin{array}{cc|c}
    j_1 & j_2 &j\\ m_1& m_2&m
    \end{array}
\right)$$
并不是$3j$符号。它就是常见的C-G系数
$$S^{j_1 j_2}_{m_1 m_2 j m} = \langle j_1 j_2 jm|j_1m_1j_2m_2\rangle.$$


C-G系数的Racah形式如下：

$$
\begin{aligned}
S^{j_1 j_2}_{m_1 m_2 j m} &= \delta(m_1+m_2,m) \sqrt{(2j+1)\frac{(j_1+j_2-j)!(j+j_2-j_1)!(j+j_1-j_2)!}{(j+j_1+j_2+1)!}} \\
&\quad \times \sqrt{(j+m)!(j-m)!(j_1+m_1)!(j_1-m_1)!(j_2+m_2)!(j_2-m_2)!} \\
&\quad \times \sum_z (-1)^z \frac{1}{z!(j_1+j_2-j-z)!(j_1-m_1-z)!(j_2+m_2-z)!} \\
&\quad \times \frac{1}{(j-j_2+m_1+z)!(j-j_1-m_2+z)!}
\end{aligned}
$$

作变换$m \to -n$:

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


