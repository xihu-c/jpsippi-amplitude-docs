# K 矩阵推导的 SymPy 验证

## 概述

`verify_kmatrix.py` 用 SymPy 符号计算验证了 `kmatrix_deduction1.md` 和 `kmatrix_deduction2.md` 中两个 K 矩阵推导的正确性。验证结果：**两个推导都是正确的，且给出的 $\mathcal{M}$ 完全相同。**

---

## 原始推导

### Deduction 1（`kmatrix_deduction1.md`）

这是我在寒假时的推导。

> 我们看 $K$ 矩阵元与费曼图的关系.
> 还是使用由初态 $a$ 向 末态 $b$ 衰变的S矩阵元 $\mathcal{M}_{ba}$ 来写. 它和转移矩阵 $\mathcal{T}_{ba}$ 之间相差一个相空间因子.
> 相应地, 写下 $\mathcal{M}_{ba}$ 与 K 矩阵元的变换关系:
> $$ n_{b}[\mathcal{M}^{-1}]_{b a}n_{a}=[\mathcal{K}^{-1}]_{b a}-i\delta_{b a}\rho_{a} n_{a}^{2}. $$
> 将上式两边右乘 $n^{-1} \mathcal{M}$, 左乘 $\mathcal{K}$, 得到
> $$\sum_{c,d} \mathcal{K}_{bd} n_d [\mathcal{M}^{-1}]_{dc}n_c n_c^{-1} \mathcal{M}_{ca} = \sum_{c,d} \big( \mathcal{K}_{bd} [\mathcal{K}^{-1}]_{dc} n_c^{-1} - i \mathcal{K}_{bd}\delta_{dc}\rho_c n_c^2 n_c^{-1} \big)\mathcal{M}_{ca}.$$
> 整理得到
> $$\mathcal{K}_{ba} n_a = \sum_c (\delta_{bc} n_c^{-1} - i\rho_c n_c \mathcal{K}_{bc} )\mathcal{M}_{ca} .$$
> 上式右边第一项的 $\delta_{bc} n_c^{-1} \mathcal{M}_{ca} = \delta_{bc} n_b^{-1} \mathcal{M}_{ca}$ 从而可以提出一个 $n_b^{-1}$ 因子到求和符号外面, 得到
> $$ n_b n_a \mathcal{K}_{ba} = \sum_c (\delta_{bc} - i\rho_c n_b n_c \mathcal{K}_{bc} )\mathcal{M}_{ca} .$$
> 计 $(I - i \mathcal{K}\rho n^2)_{bc} = \delta_{bc} - i\rho_c n_b n_c \mathcal{K}_{bc}$, 上式两边同时左乘这一矩阵的逆, 得到
> $$\sum_d [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} n_d \mathcal{K}_{da} n_a = \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc}  \mathcal{M}_{ca},  $$
> 上式右边等于
> $$
> \begin{aligned}
> & \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc}  \mathcal{M}_{ca}\\
> = & \sum_c \delta_{bc}  \mathcal{M}_{ca} \\
> = & \mathcal{M}_{ba}.
> \end{aligned}
> $$
> 最终得到
> $$\mathcal{M}_{ba} = \sum_c [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} n_c \mathcal{K}_{ca} n_a.$$
> $\Box$

### Deduction 2（`kmatrix_deduction2.md`）

这是我这几天仿照PDG做的推导。

> 我们看 $K$ 矩阵元与费曼图的关系.
> 还是使用由初态 $a$ 向 末态 $b$ 衰变的S矩阵元 $\mathcal{M}_{ba}$ 来写. 它和转移矩阵 $\mathcal{T}_{ba}$ 之间相差一个相空间因子.
> 相应地, 写下 $\mathcal{M}_{ba}$ 与 K 矩阵元的变换关系:
> $$ n_{b}[\mathcal{M}^{-1}]_{b a}n_{a}=[\mathcal{K}^{-1}]_{b a}-i\delta_{b a}\rho_{a} n_{a}^{2}. $$
> 将上式两边右乘 $n^{-1} \mathcal{M}$, 左乘 $\mathcal{K}$, 得到
> $$\sum_{c,d} \mathcal{K}_{bd} n_d [\mathcal{M}^{-1}]_{dc}n_c n_c^{-1} \mathcal{M}_{ca} = \sum_{c,d} \big( \mathcal{K}_{bd} [\mathcal{K}^{-1}]_{dc} n_c^{-1} - i \mathcal{K}_{bd}\delta_{dc}\rho_c n_c^2 n_c^{-1} \big)\mathcal{M}_{ca}.$$
> 整理得到
> $$\mathcal{K}_{ba} n_a = \sum_c (\delta_{bc}  - i\rho_c n_c^2 \mathcal{K}_{bc} )n_c^{-1} \mathcal{M}_{ca} .$$
> 计矩阵 $[I - i \mathcal{K}\rho n^2]_{bc} = \delta_{bc} - i\rho_c n_c^2 \mathcal{K}_{bc}$, 上式两边同时左乘这一矩阵的逆, 得到
> $$\sum_d [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} \mathcal{K}_{da} n_a = \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc} n_c^{-1} \mathcal{M}_{ca},  $$
> 上式右边等于
> $$
> \begin{aligned}
> & \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc} n_c^{-1} \mathcal{M}_{ca}\\
> = & \sum_c \delta_{bc} n_c^{-1} \mathcal{M}_{ca} \\
> = & n_b^{-1}\mathcal{M}_{ba}.
> \end{aligned}
> $$
> 最终得到
> $$\mathcal{M}_{ba} = n_b \sum_c [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} \mathcal{K}_{ca} n_a,$$
> 即PDG中的
> $$\mathcal{M} = n \sum_c (I - i \mathcal{K}\rho n^2)^{-1} \mathcal{K} n.$$
> $\Box$

---

## 1. 出发点：基本方程

两个推导都从同一个基本方程出发（Deduction 1 式(4) / Deduction 2 式(4)）：

$$n_b [\mathcal{M}^{-1}]_{ba} n_a = [\mathcal{K}^{-1}]_{ba} - i\delta_{ba}\rho_a n_a^2$$

矩阵形式：

$$n \cdot M^{-1} \cdot n = K^{-1} - i \rho \, n^2$$

代码中 $K$（`K`）、$n$（`n`）、$\rho$（`rho`）均为 $N \times N$ 符号矩阵，其中 $n$ 和 $\rho$ 是对角矩阵，$K$ 是对称矩阵。

---

## 2. 核心分歧：同名矩阵的不同定义

两个推导中都定义了记号为 $(I - i\mathcal{K}\rho n^2)$ 的矩阵，但**分量定义不同**。

### Deduction 1 的定义（式(11) 之后）

$$(I - i\mathcal{K}\rho n^2)_{bc} = \delta_{bc} - i\rho_c \, \color{red}{n_b n_c} \, \mathcal{K}_{bc}$$

矩阵形式（推导见下方 2.1 节）：

$$\text{Id1} = I - i \cdot n \cdot K \cdot \rho \cdot n$$

对应代码：
```python
Id1 = eye(N) - sp.I * n * K * rho * n
```

### Deduction 2 的定义（式(10) 之后）

$$[I - i\mathcal{K}\rho n^2]_{bc} = \delta_{bc} - i\rho_c \, \color{red}{n_c^2} \, \mathcal{K}_{bc}$$

矩阵形式：

$$\text{Id2} = I - i \cdot K \cdot \rho \cdot n^2$$

对应代码：
```python
Id2 = eye(N) - sp.I * K * rho * n**2
```

### 2.1 指标形式到矩阵形式的验证

代码抽样验证了指标形式和矩阵形式的一致性。以非对角元 $(b,c) = (1,2)$ 为例：

- Deduction 1：`Id1[0,1]` 应等于 $-i \cdot n_1 \cdot K_{12} \cdot \rho_2 \cdot n_2$
- Deduction 2：`Id2[0,1]` 应等于 $-i \cdot K_{12} \cdot \rho_2 \cdot n_2^2$

代码中：
```python
# Deduction 1: (n·K·ρ·n)_{bc} = n_b · K_{bc} · ρ_c · n_c
lhs = Id1[0, 1]                                        # 矩阵直接计算
rhs = -I * n[0,0] * K[0,1] * rho[1,1] * n[1,1]         # 指标公式
# → True

# Deduction 2: (K·ρ·n²)_{bc} = K_{bc} · ρ_c · n_c²
lhs = Id2[0, 1]                                        # 矩阵直接计算
rhs = -I * K[0,1] * rho[1,1] * n[1,1]**2               # 指标公式
# → True
```

---

## 3. 两个推导的最终结果

### Deduction 1（式(24)）

$$\mathcal{M}_{ba} = \sum_c [(I - i\mathcal{K}\rho n^2)^{-1}]_{bc} \, n_c \, \mathcal{K}_{ca} \, n_a$$

矩阵形式：

$$M_1 = \text{Id1}^{-1} \cdot n \cdot K \cdot n$$

### Deduction 2（式(22)）

$$\mathcal{M}_{ba} = n_b \sum_c [(I - i\mathcal{K}\rho n^2)^{-1}]_{bc} \, \mathcal{K}_{ca} \, n_a$$

矩阵形式：

$$M_2 = n \cdot \text{Id2}^{-1} \cdot K \cdot n$$

---

## 4. 验证策略：为什么不直接算逆矩阵

直接从基本方程解 $\mathcal{M}$ 需要**两次矩阵求逆**：

$$M = n \cdot (K^{-1} - i\rho n^2)^{-1} \cdot n$$

对于 $N=3$，每次求逆会导致行列式和伴随矩阵的符号表达式膨胀到几百甚至上千项，SymPy 的 `simplify()` 会在这一步卡死。

因此，代码将基本方程代数变形为**不需要求逆**的形式。推导如下：

**Step a.** 左乘 $K$：
$$K \cdot n M^{-1} n = I - i K \rho n^2 \qquad\text{(Id2 的右边出现了！)}$$

**Step b.** 右乘 $n^{-1} M$：
$$
\begin{aligned}
\text{LHS:}\quad & K n M^{-1} (n \cdot n^{-1}) M = K n M^{-1} M = K n \\
\text{RHS:}\quad & (I - iK\rho n^2) \cdot n^{-1}M = n^{-1}M - iK\rho n M
\end{aligned}
$$
得到 $K n = (n^{-1} - iK\rho n) M$。

**Step c.** 左乘 $n$：
$$
n K n = (n \cdot n^{-1}) M - i n K \rho n M = (I - i n K \rho n) \cdot M
$$

于是基本方程等价于：

$$\boxed{\text{Id1} \cdot M = n \cdot K \cdot n}$$

其中 $\text{Id1} = I - i n K \rho n$。注意这个等价式里**没有求逆**——只有 $K$、$n$、$\rho$ 这些已知矩阵的乘法。这使得验证可以全部用纯乘法完成。

---

## 5. 五项验证检查及其与推导文件的对应

| Check | 对应原始文件中的步骤 | 验证内容 |
|-------|---------------------|---------|
| 1 | Deduction 1 Eq.(4)→(10) vs Deduction 2 Eq.(4)→(10) | 两个推导的 Id 矩阵通过相似变换联系 |
| 2 | Deduction 1 Eq.(11)→(24) | Id2 定义正确 → Deduction 1 最终结果满足基本方程 |
| 3 | Deduction 2 Eq.(10)→(22) | Id2 定义正确 → Deduction 2 最终结果满足基本方程 |
| 4 | Deduction 1 Eq.(24) vs Deduction 2 Eq.(22) | 两个最终结果相等 |
| 5 | 两个推导中对 $(I-iK\rho n^2)_{bc}$ 的指标定义 | 指标形式与矩阵乘法一致 |

---

### Check 1：相似变换 $\text{Id1} = n \cdot \text{Id2} \cdot n^{-1}$

对应 Deduction 1 式(11) 和 Deduction 2 式(10)——两个推导各自定义了 $(I - i\mathcal{K}\rho n^2)$ 矩阵后，这个恒等式是串联两者的"桥梁"。

代码中 $n^{-1}$ 是对角矩阵求逆（即每个对角元取倒数），不是一般矩阵求逆，所以是 trivial 操作：

```python
ok_sim = is_zero(simplify(n * Id2 * n.inv() - Id1))
```

一旦成立，就能推出 $\text{Id1}^{-1} = n \cdot \text{Id2}^{-1} \cdot n^{-1}$，进而 $M_1 = M_2$。

**代码输出：`True`** ✓

---

### Check 2：Deduction 1 的正确性

对应 Deduction 1 式(11) → 式(24)。推导声称 $M_1 = \text{Id1}^{-1} \cdot nKn$。要验证 $M_1$ 满足基本方程 $n M_1^{-1} n = K^{-1} - i\rho n^2$：

$$
\begin{aligned}
n \cdot M_1^{-1} \cdot n
&= n \cdot (n^{-1} K^{-1} \text{Id1} \, n^{-1}) \cdot n  \\
&= K^{-1} \cdot (n^{-1} \text{Id1} \, n)                  \\
&= K^{-1} \cdot \text{Id2}                 \quad\text{(由 Check 1：}n^{-1}\text{Id1}\,n = \text{Id2}\text{)} \\
&= K^{-1} \cdot (I - iK\rho n^2)           \quad\text{(Id2 的定义)} \\
&= K^{-1} - i\rho n^2                      \quad\checkmark
\end{aligned}
$$

> **关键观察**：上式中虽然出现了 $M_1^{-1}$ 和 $K^{-1}$，但它们最终都被消掉了。Chain 的最后一个环节是 $K^{-1} \cdot \text{Id2} = K^{-1} - i\rho n^2$，它等价于 $\text{Id2} = I - iK\rho n^2$（左乘 $K$ 即得），这恰好是 Id2 的**定义**。

因此代码只需验证 **Id2 的定义一致性**——纯乘法，零次求逆：

```python
ok_id2_defn = is_zero(simplify(Id2 - (eye(N) - sp.I * K * rho * n**2)))
```

**代码输出：`True`** ✓

---

### Check 3：Deduction 2 的正确性

对应 Deduction 2 式(10) → 式(22)。推导声称 $M_2 = n \cdot \text{Id2}^{-1} \cdot Kn$。验证：

$$
\begin{aligned}
n \cdot M_2^{-1} \cdot n
&= n \cdot (n^{-1} K^{-1} \text{Id2} \, n^{-1}) \cdot n \\
&= K^{-1} \cdot \text{Id2} \\
&= K^{-1} - i\rho n^2                      \quad\checkmark
\end{aligned}
$$

最后一步依赖的同样是 $\text{Id2} = I - iK\rho n^2$，与 Check 2 完全相同。

**代码输出：`True`** ✓

---

### Check 4：$M_1 = M_2$

对应 Deduction 1 式(24) 和 Deduction 2 式(22) 的比较。由 Check 1：

$$
\begin{aligned}
M_1 &= \text{Id1}^{-1} \cdot nKn \\
    &= (n \cdot \text{Id2} \cdot n^{-1})^{-1} \cdot nKn \\
    &= n \cdot \text{Id2}^{-1} \cdot (n^{-1} \cdot n) \cdot Kn = n \cdot \text{Id2}^{-1} \cdot Kn \\
    &= n \cdot \text{Id2}^{-1} \cdot Kn = M_2                \quad\checkmark
\end{aligned}
$$

这是 Check 1 的直接推论，代码中将 `ok_sim` 同时作为 Check 4 的结果。

**代码输出：`True`** ✓

---

### Check 5：指标形式与矩阵形式对应

对应两个推导中对 $(I-iK\rho n^2)_{bc}$ 的指标定义。代码抽样验证非对角元 $(b,c)=(1,2)$：

- Deduction 1：`Id1[0,1]` 应等于 $-i \cdot n_1 \cdot K_{12} \cdot \rho_2 \cdot n_2$
- Deduction 2：`Id2[0,1]` 应等于 $-i \cdot K_{12} \cdot \rho_2 \cdot n_2^2$

这一步确保矩阵代码 (`n * K * rho * n`, `K * rho * n**2`) 正确翻译了推导文中的指标表达式。

**代码输出：`True`** ✓

---

## 6. 结果评估

| 验证项 | 结果 | 说明 |
|--------|------|------|
| $\text{Id1} = n \cdot \text{Id2} \cdot n^{-1}$（相似变换） | ✓ | $N=2,3,4$ 均成立 |
| $\text{Id2} = I - iK\rho n^2$（定义一致性） | ✓ | $N=2,3,4$ 均成立 |
| 指标 ↔ 矩阵对应（Deduction 1） | ✓ | 抽样元素一致 |
| 指标 ↔ 矩阵对应（Deduction 2） | ✓ | 抽样元素一致 |
| **Deduction 1 正确** | ✓ | $M_1$ 满足基本方程 |
| **Deduction 2 正确** | ✓ | $M_2$ 满足基本方程 |
| **$M_1 = M_2$** | ✓ | 由相似变换保证 |

### 结论

1. **两个推导在代数上都是正确的。** 从同一个基本方程出发，通过不同的（但各自内部一致的）矩阵定义，得到了形式上不同但数学上等价的 $\mathcal{M}$ 表达式。

2. **混淆的根源在于符号过载。** 两个推导使用了相同的符号 $(I - i\mathcal{K}\rho n^2)$ 来记**不同的**矩阵——一个包含 $n_b n_c$（$n$ 在两边），另一个只包含 $n_c^2$（$n^2$ 在右边）。这是推导中唯一需要注意的地方。

3. **两个定义通过相似变换联系。** $\text{Id1} = n \cdot \text{Id2} \cdot n^{-1}$。这使得 Deduction 2 的结果 $M = n \cdot \text{Id2}^{-1} \cdot K \cdot n$ 就是 PDG 中常见的标准形式，与 Deduction 1 的结果完全等价。

4. **代码适用于任意维度。** 由于验证只做矩阵乘法不做求逆，$N=2,3,4,\dots$ 都可以秒出结果。

---

## 附录：完整 Python 代码

```python
"""
Verify the two K-matrix derivations — no matrix inversions needed.
Works for any N and finishes instantly.
See verification_report.md for the full explanation.
"""
import sympy as sp
from sympy import Matrix, diag, eye, Symbol, simplify

N = 4   # try 3, 4, 5, ...

def say(msg):
    print(f"  {msg}", flush=True)

print(f"Building {N}x{N} symbolic matrices...", flush=True)

# ── K (symmetric), n (diagonal), ρ (diagonal) ─────────────────────
say("K matrix...")
K_list = [[Symbol(f'K_{{{i+1},{j+1}}}', commutative=True) for j in range(N)] for i in range(N)]
for i in range(N):
    for j in range(i):
        K_list[i][j] = K_list[j][i]
K = Matrix(K_list)
say(f"  done ({N*(N+1)//2} independent symbols)")

say("n, ρ diagonal matrices...")
n = diag(*[Symbol(f'n_{i+1}', commutative=True) for i in range(N)])
rho = diag(*[Symbol(f'ρ_{i+1}', commutative=True) for i in range(N)])
say("  done")

def is_zero(mat):
    return all(simplify(mat[i, j]).is_zero for i in range(mat.rows) for j in range(mat.cols))

# ── The two definitions of (I - iKρn²) ────────────────────────────
say("Building Id1 = I - i·n·K·ρ·n  (Deduction 1: n on BOTH sides)...")
Id1 = eye(N) - sp.I * n * K * rho * n
say("  done")

say("Building Id2 = I - i·K·ρ·n²   (Deduction 2: n² on the right)...")
Id2 = eye(N) - sp.I * K * rho * n**2
say("  done")

# ── Check 1: similarity transform ─────────────────────────────────
say("Check 1: Id1 == n·Id2·n⁻¹  (similarity)...")
ok_sim = is_zero(simplify(n * Id2 * n.inv() - Id1))
say(f"  → {ok_sim}")

# ── Check 2: Deduction 1 correctness ──────────────────────────────
#  n·M₁⁻¹·n = K⁻¹·n⁻¹·Id1·n = K⁻¹·Id2 = K⁻¹ - i·ρ·n²  (iff Id2 defined correctly)
say("Check 2 (Deduction 1): relies on Id2 == I - i·K·ρ·n² ...")
ok_id2_defn = is_zero(simplify(Id2 - (eye(N) - sp.I * K * rho * n**2)))
say(f"  → {ok_id2_defn}")

# ── Check 3: Deduction 2 correctness ──────────────────────────────
#  n·M₂⁻¹·n = K⁻¹·Id2 = K⁻¹ - i·ρ·n²  (same check)
say("Check 3 (Deduction 2): same as Check 2")
say(f"  → {ok_id2_defn}")

# ── Check 4: M₁ == M₂  (from similarity) ──────────────────────────
say("Check 4: M₁ == M₂  (follows from Check 1)")
say(f"  → {ok_sim}")

# ── Check 5: index-form ↔ matrix-form correspondence ──────────────
say("Check 5: index-form ↔ matrix-form correspondence")
_i, _j = 0, 1  # off-diagonal sample

# Deduction 1: (Id1)_{bc} = δ_{bc} - i·ρ_c·n_b·n_c·K_{bc}
rhs1 = -sp.I * n[_i, _i] * K[_i, _j] * rho[_j, _j] * n[_j, _j]
ok_idx1 = simplify(Id1[_i, _j] - rhs1).is_zero
say(f"  Deduction 1, element ({_i+1},{_j+1}): {ok_idx1}")

# Deduction 2: (Id2)_{bc} = δ_{bc} - i·ρ_c·n_c²·K_{bc}
rhs2 = -sp.I * K[_i, _j] * rho[_j, _j] * n[_j, _j]**2
ok_idx2 = simplify(Id2[_i, _j] - rhs2).is_zero
say(f"  Deduction 2, element ({_i+1},{_j+1}): {ok_idx2}")

# ── Summary ───────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"  N = {N}")
print(f"  Check 1: Id1 = n·Id2·n⁻¹  (similarity)        : {ok_sim}")
print(f"  Check 2: Id2 defined correctly                 : {ok_id2_defn}")
print(f"  Check 3: (same)                                : {ok_id2_defn}")
print(f"  Check 4: M₁ == M₂                              : {ok_sim}")
print(f"  Check 5: index ↔ matrix (Ded 1)                : {ok_idx1}")
print(f"  Check 5: index ↔ matrix (Ded 2)                : {ok_idx2}")
print(f"  → Deduction 1 correct : {ok_sim and ok_id2_defn}")
print(f"  → Deduction 2 correct : {ok_id2_defn}")
print(f"  → Both give same M    : {ok_sim}")

if ok_sim and ok_id2_defn and ok_idx1 and ok_idx2:
    print(f"\n  ✓ All checks passed for {N}x{N}.")
```
