# K-matrix topical discussion
### Mass distribution: general description of the K-matrix

![A typical Feynman diagram for a resonance decay](feynman-bw.png)

**Notation.** The following symbols appear throughout the formulae that follow.

- **$s$** — the invariant mass squared of the two-body system: $s = m_{ab}^2 = (p_1 + p_2)^2$. In the $\Lambda_b^0 \to J/\psi \, p \, K^-$ analysis, $s = m_{J/\psi p}^2$.
- **$q_a(\sqrt{s}, m_{1a}, m_{2a})$** — the centre-of-mass (breakup) momentum for channel $a$ with daughter masses $m_{1a}, m_{2a}$:
  $$q_a = \frac{\sqrt{\big(s - (m_{1a}+m_{2a})^2\big)\big(s - (m_{1a}-m_{2a})^2\big)}}{2\sqrt{s}}.$$
  Below threshold ($s < (m_{1a}+m_{2a})^2$), $q_a = i\sqrt{-q_a^2}$.
- **$\rho_a(s)$** — the two-body phase space factor for channel $a$:
  $$\rho_a(s) = \frac{2q_a}{\sqrt{s}}.$$
  It is purely imaginary below threshold.
- **$n_a$** — the Blatt-Weisskopf angular-momentum barrier factor for channel $a$, with orbital angular momentum $L_a$, interaction radius $r$ (fixed at $3.0\ \mathrm{GeV}^{-1}$ in the code), and reference momentum $q_{a0}$ (evaluated at a reference mass; $5.0\ \mathrm{GeV}$ for $J/\psi p$):
  $$n_a = \left(\frac{q_a}{q_{a0}}\right)^{L_a} \cdot \frac{F_{L_a}(q_a r)}{F_{L_a}(q_{a0} r)},$$
  where $F_L$ is the Blatt-Weisskopf form factor. The $F_L^2$ values for the first few $L$ (with $z \equiv qr$) are:
  $$F_{0}^{2}(z)=1, \qquad F_{1}^{2}(z)=\frac{1}{1+z^{2}}, \qquad F_{2}^{2}(z)=\frac{1}{9+3z^{2}+z^{4}}.$$
  For $S$-wave ($L=0$), $n_a = 1$. In the code the barrier factor appears squared ($n_a^2$) inside $\rho$ and the output normalisation.

A typical decay matrix element corresponds to diagram (a) above. It describes the decay of a resonance $\mathrm{r}$ into the two-body final state $b_1 b_2$. The specific decay process can be quite complicated. For instance, the initial state $\mathrm{r}$ can decay into $c_1 c_2$, which then re-scatters into the final state $b_1 b_2$, as shown in diagrams (b) and (c). The K-matrix model can handle such complicated decay patterns. We first write down the $S$-operator for the decay:

$$S = I + 2i\mathcal{T},$$

The factor 2 in the formula is chosen for convenience of calculation. The operator $\mathcal{T}$ is what we usually call the "transition operator".

Introduce the $K$-operator, satisfying

$$K^{-1} = \mathcal{T}^{-1} + iI.$$

Since the $S$-operator is unitary, the $K$-operator is a Hermitian operator; since the $S$-operator is invariant under time reversal, the $K$-operator is a symmetric operator. That is to say, it can be represented as a real, symmetric matrix.

Solving for the $\mathcal{T}$-operator from the $K$-operator gives

$$\mathcal{T} = K(I-iK)^{-1} = (I-iK)^{-1}K.$$

From the unitarity of the $S$-operator we have

$$ S S^\dagger = S^\dagger S= I,$$

that is,

$$ I + 2i\mathcal{T} -2i \mathcal{T}^\dagger + 4 \mathcal{T} \mathcal{T}^\dagger = I. $$

Cancel the identity operator $I$ on both sides, and rearrange to obtain

$$ 2\mathcal{T} \mathcal{T}^\dagger = i\mathcal{T}^\dagger - i\mathcal{T},$$

multiplying both sides by 2 yields

$$ 2i\mathcal{T} \mathcal{T}^\dagger = \mathcal{T} - \mathcal{T}^\dagger.$$

Left-multiply both sides by $\mathcal{T}^{-1}$, and right-multiply by $(\mathcal{T}^\dagger)^{-1}= (\mathcal{T}^{-1})^\dagger$, to obtain

$$(\mathcal{T}^{-1})^\dagger - \mathcal{T}^{-1} = 2iI.$$

Rearranging gives

$$\mathcal{T}^{-1} + iI = (\mathcal{T}^{-1})^\dagger - iI,$$

i.e.

$$\mathcal{T}^{-1} + iI = (\mathcal{T}^{-1} + iI)^\dagger.$$

Both sides of this expression are Hermitian. This proves the Hermiticity of the $K$-operator.

$\Box$

Let us examine the relationship between $K$-matrix elements and Feynman diagrams. We continue to use the $S$-matrix element $\mathcal{M}_{ba}$ for the decay from initial state $a$ to final state $b$. It differs from the transition matrix $\mathcal{T}_{ba}$ by a phase space factor. Accordingly, we write the relation between $\mathcal{M}_{ba}$ and the $K$-matrix elements:

$$ n_{b}[\mathcal{M}^{-1}]_{b a}n_{a}=[\mathcal{K}^{-1}]_{b a}-i\delta_{b a}\rho_{a} n_{a}^{2}. $$

Right-multiply both sides by $n^{-1} \mathcal{M}$, and left-multiply by $\mathcal{K}$, to obtain

$$\sum_{c,d} \mathcal{K}_{bd} n_d [\mathcal{M}^{-1}]_{dc}n_c n_c^{-1} \mathcal{M}_{ca} = \sum_{c,d} \big( \mathcal{K}_{bd} [\mathcal{K}^{-1}]_{dc} n_c^{-1} - i \mathcal{K}_{bd}\delta_{dc}\rho_c n_c^2 n_c^{-1} \big)\mathcal{M}_{ca}.$$

Rearranging yields

$$\mathcal{K}_{ba} n_a = \sum_c (\delta_{bc}  - i\rho_c n_c^2 \mathcal{K}_{bc} )n_c^{-1} \mathcal{M}_{ca}.$$

Define the matrix $[I - i \mathcal{K}\rho n^2]_{bc} = \delta_{bc} - i\rho_c n_c^2 \mathcal{K}_{bc}$. Left-multiplying both sides by the inverse of this matrix gives

$$\sum_d [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} \mathcal{K}_{da} n_a = \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc} n_c^{-1} \mathcal{M}_{ca},$$

The right-hand side equals

$$
\begin{aligned}
& \sum_{c,d} [(I - i \mathcal{K}\rho n^2)^{-1}]_{bd} [I - i \mathcal{K}\rho n^2]_{dc} n_c^{-1} \mathcal{M}_{ca}\\
= & \sum_c \delta_{bc} n_c^{-1} \mathcal{M}_{ca} \\
= & n_b^{-1}\mathcal{M}_{ba}.
\end{aligned}
$$

We finally obtain

$$\mathcal{M}_{ba} = n_b \sum_c [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} \mathcal{K}_{ca} n_a,$$

i.e., the form that appears in the PDG:

$$\mathcal{M} = n \sum_c (I - i \mathcal{K}\rho n^2)^{-1} \mathcal{K} n.$$

$\Box$

This is the formula we use to compute amplitudes and probabilities. The $K$-matrix is a function of $s$, the square of the two-body centre-of-mass energy, and is generally written as:

$$\mathcal{K}_{ba}(s) = \sum_{\mathrm{r}} \frac{g^\mathrm{r}_b g^\mathrm{r}_a}{m_\mathrm{r}^2 - s} + f_{ba}(s),$$

where $g$ denotes the coupling coefficients, which may be positive or negative. The sum over $\mathrm{r}$ represents the sum of all processes in diagram (c) where $c_1 c_2 \to b_1 b_2$ proceeds via a resonance $\mathrm{r}$ (a prime is added to the initial-state resonance $\mathrm{r}$ in the diagram to distinguish it); the final term $f_{ba}(s)$ represents a smooth non-resonant contribution, corresponding to the process in diagram (b) where $c_1 c_2$ reaches $b_1 b_2$ via a non-resonant process. Hence a single $K$-matrix element represents the sum of two-body scattering via all resonant and non-resonant contributions. The factor $(I - i \mathcal{K}\rho n^2)^{-1}$, when Taylor-expanded, is approximately $I + i\mathcal{K}\rho n^2 + (i\mathcal{K}\rho n^2)^2 + \cdots$, which corresponds to the sum of an unlimited chain of such loop diagrams, where the intermediate state can go through any permutation of resonant and non-resonant contributions.

In diagrams (b) and (c), the part from the initial state $\mathrm{r}$ to $c_1 c_2$ is described by the $P$-vector. The form of a $P$-vector component resembles that of a $K$-matrix element, but it may be complex. The full production amplitude is written as

$$\mathcal{A}_b = n_b \sum_c  [(I - i \mathcal{K}\rho n^2)^{-1}]_{bc} \mathcal{P}_c,$$

where

$$\mathcal{P}_c = \sum_\mathrm{r} \frac{\alpha^\mathrm{r} g^\mathrm{r}_c}{m_\mathrm{r}^2 - s} + \mathcal{F}_c.$$

If the initial state is a definite resonance $\mathrm{r}$, the sum over $\mathrm{r}$ in the above expression is unnecessary, and

$$\mathcal{P}^\mathrm{r}_c =  \frac{\alpha^\mathrm{r} g^\mathrm{r}_c}{m_\mathrm{r}^2 - s}.$$

When the $K$-matrix is a one-dimensional matrix (a single number), the above expression for $\mathcal{A}_b$ reduces to the Breit-Wigner form. One can see that the imaginary part of the Breit-Wigner model originates from the repeated re-scattering in the higher-order terms.

It is worth noting that the series of formulae above involve the calculation of the centre-of-mass momentum $q$. If $q^2<0$, i.e., the mass of the decaying mother particle is smaller than the sum of the two decay products, one takes the branch

$$q = i\sqrt{-q^2}.$$

$P_c^+$ may decay to $\Sigma_c \overline{D}$, $\Sigma_c \overline{D}^{*}$, and $\Sigma_c^{*} \overline{D}$ states. Among them, $\Sigma_c^{*}$ has spin-parity ${\frac32}^+$, and $\overline{D}^{*}$ has spin-parity $1^-$.

### Mass distribution: code implementation of the K-matrix

**The old code's default function is `Default_KMatrix`; the new code's default function is `Equilibration_KMatrix`.**

In this set of code, the K-matrix model is implemented largely as described in the preceding introduction. However, there are two minor differences:

1. For the $S$-wave, when a resonance mass lies near a decay channel threshold, the code applies a Flatté-inspired pole mass correction. This correction is a resummation of higher-order K-matrix rescattering terms into the pole definition; using the bare fitted mass $m_{\text{fit}}$ directly is mathematically equivalent. The correction only accelerates the convergence of the $(I - i\mathcal{K}\rho)^{-1}$ series, thereby improving numerical precision at finite truncation. Concretely, the code computes the real part of $i g^2 \rho_{\text{channel}}$ and absorbs it into the pole mass $m_0$, i.e.
   $$ m_0^2 = m_{\text{fit}}^2 + \operatorname{Re} \big( i g^2 \rho_{\text{channel}}(m_{\text{fit}}) \big), $$
   where $\rho_{\text{channel}}$ is evaluated using complex masses with widths $M - i\Gamma/2$ (see point 2). The corrected denominator remains of the standard $1/(m_0^2 - s)$ form, **not** the full Flatté propagator $1/(M_0^2 - s - i M_0 \Gamma(s))$.
2. For the $S$-wave, when computing the phase space factor $\rho$, i.e., when calculating the centre-of-mass momentum $q(\sqrt{s}, m_1, m_2)$, the daughter masses $m_1$, $m_2$ are allowed to have widths. The masses are written in complex form $M - i\Gamma/2$.

The execution proceeds as follows.

First, the function `cuda_configure_Pc_KMatrix` in `kernel_calEva.cu` classifies and indexes each resonance and non-resonant contribution according to $J^P$. Only states with the same $J^P$ can appear in the same K-matrix. If two resonances share the same $J^P$, a double-peak structure naturally emerges in the mass spectrum — this is to be expected. An internal variable `ik` labels the $J^P$ assignment:

| `ik` value | $J^P$ |
|:----------:|:-------:|
| 0         | ${\frac{1}{2}}^{-}$|
| 1         | ${\frac{3}{2}}^{-}$|
| 2         | ${\frac{1}{2}}^{+}$|
| 3         | ${\frac{3}{2}}^{+}$|

**Note: when writing the main script in the `script` folder, you must place the resonant $P_c$ parameters before the non-resonant parameters in `listZ`. Reversing this ordering will lead to incorrect indexing!**

The K-matrix calculation is carried out in the function `Default_KMatrix` within `cu_DPFPropogator.cu`. This function is fairly long; its flow is summarised below:

1. Initialise internal variables. The required masses are hard-coded inside the function.
2. Define which decay corresponds to each row of the 4×4 K-matrix, and compute the associated phase space factor $\rho$ (multiplied by the angular-momentum barrier factor and stored in the array `rho` of length 4). The mapping is as follows ($\Sigma_c^{*}\overline{D}^{*}$ is not included for the $P$-wave):

   | $J^P$    | Decay channel 0 | Decay channel 1 | Decay channel 2 | Decay channel 3 |
   |:--------:|:-------:|:-------:|:-------:|:-------:|
   | ${\frac{1}{2}}^{-}$| $J/\psi p$ | $\Sigma_c^{}\overline{D}^{*}$ | $\Sigma_c^{*}\overline{D}^{*}$ |$\Sigma_c^{}\overline{D}^{}$ |
   | ${\frac{3}{2}}^{-}$| $J/\psi p$ | $\Sigma_c^{}\overline{D}^{*}$ | $\Sigma_c^{*}\overline{D}^{*}$ |$\Sigma_c^{*}\overline{D}^{}$ |
   | ${\frac{1}{2}}^{+}$, ${\frac{3}{2}}^{+}$| $J/\psi p$ | $\Sigma_c^{}\overline{D}^{*}$ | $\Sigma_c^{}\overline{D}^{}$ |$\Sigma_c^{*}\overline{D}^{}$ |

3. Read in the fit parameters (the coupling factors $g$ are stored in `g_alpha`, the non-resonant parameters $f$ in `f_scat`).
4. Count the number of resonances into the internal variable `Npole`. For each $S$-wave resonance, specify its Flatté threshold decay channel and correct its pole mass. The threshold channel is labelled by `iChannel`; this numbering is independent of the channel indexing in step 2. The assignment rules are:

   | Resonance | Flatté threshold decay channel | `iChannel` |
   |:---:|----|----|
   |$P_c(4457)^+$|$\Sigma_c^{}\overline{D}^{*}$|1|
   |$P_c(4500)^+$|no correction|0|
   |$P_c(4312)^+$|$\Sigma_c^{}\overline{D}^{}$|3|
   |$P_c(4440)^+$|$\Sigma_c^{}\overline{D}^{*}$|1|
   |N/A|$\Sigma_c^{*}\overline{D}^{}$|2|

5. Construct the P-vector, stored in the 4-dimensional array `mg`. Construct the K-matrix and store it in the 4×4 array `kma`.
6. Compute $(I - i \mathcal{K}\rho n^2)$, stored in `KK`.
7. Compute the first row of its inverse, $[(I - i \mathcal{K}\rho n^2)^{-1}]_{0b}$, and store it in `T`. We only need the first row because we are interested exclusively in the production amplitude $\mathcal{A}_0$ for the final state $J/\psi p$; we do not need the other rows.
8. Output the production amplitude for the pentaquark resonance $\mathrm{r} \to J/\psi p$, namely $n_b\times \sum_c [(I - i \mathcal{K}\rho n^2)^{-1}]_{0c}\mathcal{P}^\mathrm{r}_c$, and the production amplitude for the non-resonant process $c_1c_2 \to J/\psi p$, namely $[(I - i \mathcal{K}\rho n^2)^{-1}]_{0c}$. Store them in the complex array `Mtr`.

   Note that there is a subtle difference between the code implementation and the formula above. When constructing $I - i\mathcal{K}\rho$, the code absorbs $\mathrm{ms[0]} = \prod_{k} (m_{0,k}^2 - s)$ — the product of all pole denominators — into the diagonal entries (see step 6), so that the matrix inversion naturally carries a global factor. At the output stage, the non-resonant term is multiplied by an extra factor of $\mathrm{ms[0]}$, while the resonant term is automatically compensated by the `ms[i+1]` factor already embedded in `mg`. The $\alpha^\mathrm{r}$ in the P-vector is effectively taken as 1.

   $n_b$ is recorded as `na` in the code — the Blatt-Weisskopf angular-momentum barrier factor for the $J/\psi p$ channel, enabled only for non-$S$-waves.

### Isospin-distinguished variant: `Isospin_KMatrix`

**This function is not the default in any version of the code; it is only a supplement to the default implementation.**

When the `ISOSPIN_SIGMACD` flag is enabled, the dispatcher `KMatrix()` at line 958 calls `Isospin_KMatrix` rather than `Default_KMatrix`. This variant expands the K-matrix from 4×4 to **7×7** by distinguishing the isospin components of the $\Sigma_c^{(*)}$ and $D^{(*)}$ states. Its structure parallels `Default_KMatrix`; only the differences are highlighted here.

`Default_KMatrix` uses isospin-averaged masses and half-widths for the $\Sigma_c^{(*)}$ and $D^{(*)}$ states. The isospin variant separates them: for example, $\Sigma_c^{++}$ and $\Sigma_c^{+}$ have slightly different masses and widths, and the $P_c^{+}$ state couples to these components with Clebsch-Gordan coefficients.

The 7 channels and their relationship to the underlying 4×4 parameterisation are:

| 7-ch index | Physical channel | Isospin factor | Maps to 4×4 index |
|:--:|:--|:--:|:--:|
| 0 | $J/\psi \, p$ | $1$ | 0 |
| 1 | $D^{*-}\,\Sigma_c^{++}$ | $+\sqrt{2/3}$ | 1 |
| 2 | $D^{*0}\,\Sigma_c^{+}$ | $-\sqrt{1/3}$ | 1 |
| 3 | $D^{*-}\,\Sigma_c^{*++}$ (or $\Sigma_c^{++}$)| $+\sqrt{2/3}$ | 2 |
| 4 | $D^{*0}\,\Sigma_c^{*+}$ (or $\Sigma_c^{+}$)| $-\sqrt{1/3}$ | 2 |
| 5 | $D^{-}\,\Sigma_c^{++}$ (or $\Sigma_c^{*++}$)| $+\sqrt{2/3}$ | 3 |
| 6 | $D^{0}\,\Sigma_c^{+}$ (or $\Sigma_c^{*+}$)| $-\sqrt{1/3}$ | 3 |

The precise physical channel for indices 3–6 depends on $J^P$, following the same channel pattern as `Default_KMatrix`. The mapping from 7-channel index $i$ to 4-channel index ("prime index") is $i' = \lfloor (i+1)/2 \rfloor$: $i=0$ goes to 0, $i=1,2$ go to 1, $i=3,4$ go to 2, and $i=5,6$ go to 3.

The isospin factors are Clebsch-Gordan coefficients for coupling the isospin-1/2 states ($\Sigma_c^{(*)}$, $D^{(*)}$) into the $I=1/2$ $P_c^{+}$ system:

$$ \langle \tfrac{1}{2}, +\tfrac{1}{2} | 1,0; \tfrac{1}{2},0 \rangle = +\sqrt{2/3} \approx 0.8165, \qquad
   \langle \tfrac{1}{2}, -\tfrac{1}{2} | 1,1; \tfrac{1}{2},0 \rangle = -\sqrt{1/3} \approx -0.5774. $$

The odd-index channels $(1,3,5)$ carry the $+\sqrt{2/3}$ factor — these are the $D^{(*)-}\Sigma_c^{(*++)}$ components. The even-index channels $(2,4,6)$ carry the $-\sqrt{1/3}$ factor — these are the $D^{(*)0}\Sigma_c^{(*)+}$ components. Channel 0 is unaffected.

**Construction of the 7×7 $\rho$ array.** For each $J^P$, six channels (1–6) are populated using the isospin-specific masses and half-widths. For the $S$-wave, all channels 1–6 use complex masses with the appropriate half-widths. For the $P$-wave, real masses with barrier factors are used.

**Flatté near-threshold correction with isospin.** The mass correction differs from `Default_KMatrix`. For a pole coupling to `iChannel == 1` or `3`, the two isospin components of the threshold channel are evaluated separately and combined with isospin weighting:

$$ m_0^2 = m_{\text{fit}}^2 + \operatorname{Re}\!\Big( i\,\frac{g^2}{3}\,\big(2\cdot\rho_{\text{ch},D^{(*)-}\Sigma_c^{++}} + 1\cdot\rho_{\text{ch},D^{(*)0}\Sigma_c^{+}}\big) \Big). $$

The factors $2$ and $1$ in the numerator come from the squared isospin coefficients $(2/3)$ and $(1/3)$ for the two components. The common $1/3$ is factored into $g^2$.

**K-matrix construction and isospin reduction.** The 7×7 K-matrix is built from the 4×4 underlying parameters $(g_\alpha, f_{\text{scat}})$ by multiplying each entry with the appropriate isospin factor product:

$$ K_{ij} = \mathrm{iso}_i \cdot \mathrm{iso}_j \cdot \Big( f'_{i' j'} \cdot ms[0] + \sum_k g_{k,i'} \, mg_{k,j'} \Big), $$

where $i', j'$ are the 4×4 prime indices, $\mathrm{iso}_0 = 1$, and $\mathrm{iso}_{i>0} = \text{isospin\_factors}[(i+1)\%2]$.

After solving the 7×7 linear system for $T_j = [(I - i\mathcal{K}\rho)^{-1}]_{0j}$, the solution is reduced back to 4 channels by summing over the isospin pairs:

$$ T^{\text{4ch}}_0 = T_0, \qquad
   T^{\text{4ch}}_1 = +\sqrt{\tfrac{2}{3}}\,T_1 - \sqrt{\tfrac{1}{3}}\,T_2, \qquad
   T^{\text{4ch}}_2 = +\sqrt{\tfrac{2}{3}}\,T_3 - \sqrt{\tfrac{1}{3}}\,T_4, \qquad
   T^{\text{4ch}}_3 = +\sqrt{\tfrac{2}{3}}\,T_5 - \sqrt{\tfrac{1}{3}}\,T_6. $$

This reduction is mathematically equivalent to applying the isospin factors to the couplings before inversion; the code applies them to $T$ instead, so as not to modify the parameter arrays.

The remaining steps — P-vector multiplication, global factor handling, and the $n_b$ barrier factor — are identical to `Default_KMatrix`.

### The new code: `include/device/lineshapes.cuh`

The K-matrix has been rewritten in `include/device/lineshapes.cuh`, under the namespace `Device::Lineshapes`. The code is templated C++. Parameter access goes through `Parameters::AmplitudeParameters` rather than raw `float*` arrays. Masses and widths are centralised in `Constant::Mass::Float` and `Constant::HalfWidth::Float`.

Four K-matrix variants are provided. One is active at any time, selected at compile time by the dispatcher `KMatrix<...>()` at line 1346:

| Variant | Status | Description |
|:--|:--|:--|
| `Isospin_KMatrix` | Active when `ISOSPIN_SIGMACD == true` | 7 channels with isospin-distinguished $\Sigma_c$/$\Sigma_c^{++}$ and $D^0$/$D^-$ masses. Retains the in-situ Flatté correction. |
| `Equilibration_KMatrix` | Active when `ISOSPIN_SIGMACD == false` (**current default**) | 4 channels with averaged masses. Each pole couples only to its own decay channel. No Flatté correction. |
| `Default_KMatrix` | Commented out | 4 channels, closest analog of the old `Default_KMatrix`, but without the Flatté correction. |
| `Epsilon_KMatrix` | Commented out | Like `Default_KMatrix` but uses $1/(\Delta s + \epsilon)$ regularisation rather than $1/\Delta s$ for each pole. |

We describe all four variants below, with emphasis on `Equilibration_KMatrix` — the one currently active by default — and `Isospin_KMatrix` — active when the isospin flag is on.

**Common structural changes from the old code.** Several things have been unified or simplified.

The phase space factor is now computed by the single function `mJpsip_2body_phase_space`, which replaces the old `getrho` / `getrho_complexMass`. For the $J/\psi p$ channel it calls `mJpsip_barrier_factor` for the P-wave barrier factor. For S-wave channels it has a two-argument overload accepting `float2` complex masses — complex masses for the S-wave are always active; the old `#ifdef ComplexMassSwave` compile-time toggle has been removed.

The Flatté near-threshold mass correction is no longer performed inside the K-matrix function itself for the default path. In `Default_KMatrix`, `Epsilon_KMatrix`, and `Equilibration_KMatrix`, the pole mass $m_0$ is read directly from the parameter object; it is assumed to have been corrected upstream. Only `Isospin_KMatrix` retains the in-situ Flatté correction.

The denominator products are handled through `delta_s_products[0..MAX_POLE_PER_JP]` with the same semantics as the old `ms[0..Npmax]`: index 0 holds the product over all poles, index $i+1$ holds the product over all poles *except* pole $i$.

Coupling factors $g$ are accessed via `parameters.Kmatrix_alpha(iPc, channel)`. Non-resonant scattering terms $f$ are accessed via `parameters.Kmatrix_scatter(i_JP, channel_i, channel_j)`. This replaces the old flat arrays `g_alpha` and `f_scat`.

In the old code, a separate non-resonant amplitude was output for each channel (`Mtr[Npole + i]` for $i=0..3$). In the new code, non-resonant amplitudes are summed over channels into a single number (`result[MAX_POLE_PER_JP]`), and only for the S-wave ($1/2^-$ and $3/2^-$). The P-wave K-matrix has no scattering term at all — its `KMatrixElements` are zeroed out before pole contributions are added.

The execution flow below describes `Equilibration_KMatrix`, the currently active default. Differences in the other variants are noted as we go.

**Step 1 — Initialisation and $\rho$ factors.** Masses and half-widths are taken from the centralised constants. The complex-mass representations of the daughter particles are constructed once. The orbital angular momentum for the resonance decay is $L = 1$ for positive parity (P-wave), $L = 0$ for negative parity (S-wave). The $\rho$ array is filled as follows (identical for `Default_KMatrix`, `Epsilon_KMatrix`, and `Equilibration_KMatrix`):

| $J^P$ | $\rho[0]$ | $\rho[1]$ | $\rho[2]$ | $\rho[3]$ |
|:--|:--|:--|:--|:--|
| $1/2^-$ | $J/\psi p$ (w/ barrier) | $\Sigma_c \bar{D}^*$ (complex) | $\Sigma_c^* \bar{D}^*$ (complex) | $\Sigma_c \bar{D}$ (complex) |
| $3/2^-$ | $J/\psi p$ (w/ barrier) | $\Sigma_c \bar{D}^*$ (complex) | $\Sigma_c^* \bar{D}^*$ (complex) | $\Sigma_c^* \bar{D}$ (complex) |
| $1/2^+$, $3/2^+$ | $J/\psi p$ (w/ barrier) | $\Sigma_c \bar{D}^*$ (real) | $\Sigma_c \bar{D}$ (real) | $\Sigma_c^* \bar{D}$ (real) |

For the S-wave, channels 1–3 use the two-argument `mJpsip_2body_phase_space(s, m1_complex, m2_complex)`, which always evaluates $\rho$ with complex daughter masses. For the P-wave, the five-argument overload with real masses and the barrier factor is used. `Isospin_KMatrix` uses a 7-channel $\rho$ array, distinguishing $D^0/D^-$ and $\Sigma_c^+/\Sigma_c^{++}$ with individual masses and half-widths, as described in the preceding section for the old `Isospin_KMatrix`.

**Step 2 — Counting poles and building denominator products.** Poles are iterated via `same_JP_pole(parameters, iPc, S2, parity)`. This checks that the $P_c$ candidate has the correct $J$, $P$, and is of type `KMATRIX_POLE`. For each pole, the denominator $\Delta_k = m_{0,k}^2 - s$ is computed, with a safety clip: if $|\Delta_k| < \varepsilon$, it is set to $\varepsilon$.

`Equilibration_KMatrix` differs fundamentally here. It does not build a global `delta_s_products` array shared by all channels. Rather, denominator products are built on the fly, per channel row, because different poles couple to different channels. This is governed by the helper `coupled_to_channel`: a pole always couples to **channel 0** ($J/\psi p$) and to **exactly one additional channel**. The additional channel is determined by `width_to_channel(parameters.width<Pc>(iPc))`. The mapping is: width → 1 means $\Sigma_c \bar{D}^*$, and width → 3 means $\Sigma_c \bar{D}$. Channel 2 ($\Sigma_c^* \bar{D}^{(*)}$) is never directly coupled to a pole — it only participates through the $\rho$ factor in the unitarity term $I - i\mathcal{K}\rho n^2$. This explains why all known $P_c$ states lie near $\Sigma_c \bar{D}^{(*)}$ thresholds: the K-matrix only allows each pole to open one specific rescattering channel besides $J/\psi p$.

**Step 3 — Building the K-matrix.** In `Equilibration_KMatrix`, the K-matrix is constructed row by row. For each channel row $i$:

1. Start with `product_delta_s = 1`. For each pole (in order) that couples to channel $i$:
   - Compute `factor` = `product_delta_s` (the product of $\Delta_k$ for all *previous* poles that coupled to channel $i$), multiplied by $\Delta_k$ for all *later* poles that couple to channel $i$. The net result is the product of $\Delta_k$ for **all** poles coupling to channel $i$, *except* the current pole itself.
   - For each channel $j$ that this pole couples to, add `factor × α(iPc,i) × α(iPc,j)` to $K_{ij}$.
   - Multiply `product_delta_s` by $\Delta_k$ (the current pole's denominator) to prepare for the next pole in the loop.
2. (S-wave only) Add the scattering term: $K_{ij}$ += `product_delta_s × scatter(i_JP, i, j)`.
3. Store `ScalingDiagonal[i] = product_delta_s`.

Schematically, suppose we have two poles: A couples to channels $\{0, 1\}$ and B couples to $\{0, 3\}$. Then:

```
Row 0 (J/ψp, both poles couple):
  Pole A: factor = Δ_B   → K[0][0,1] += Δ_B · α_A0 · α_A[0,1]
  Pole B: factor = Δ_A   → K[0][0,3] += Δ_A · α_B0 · α_B[0,3]
  scatter:                  K[0][*]   += Δ_A·Δ_B · scatter(0, *)
  ScalingDiagonal[0] = Δ_A·Δ_B

Row 1 (ΣcD*, only pole A couples):
  Pole A: factor = 1     → K[1][0,1] += 1   · α_A1 · α_A[0,1]
  scatter:                  K[1][*]   += Δ_A · scatter(1, *)
  ScalingDiagonal[1] = Δ_A

Row 3 (ΣcD, only pole B couples):
  analogously, with Δ_B as the only denominator factor.
```

By contrast, the old code coupled all poles to all channels and pre-computed the denominator products $ms[k]$ globally. The new per-channel construction is equivalent when a pole genuinely decouples from a channel (its coupling there is zero), but it saves the unnecessary factors and naturally handles the case where different channels "see" different subsets of poles.

`Default_KMatrix` (commented out) is simpler: all poles couple to all channels. `delta_s_products` is pre-computed globally, exactly like the old `ms`. The K-matrix is

$$K_{ij} = \text{scatter}(i,j) \cdot \Delta_{\text{all}} \;+\; \sum_k \alpha_{ki}\,\alpha_{kj}\, \Delta_{\text{all except }k},$$

where the scattering term is present only for S-wave.

`Epsilon_KMatrix` (also commented out) uses $1/(\Delta_k + \epsilon)$ instead of $1/\Delta_k$ for each pole, with $\epsilon$ a small regularisation constant. There is no global `delta_s_products`. It is equivalent to `Default_KMatrix` with $\Delta_k$ replaced by $\Delta_k + \epsilon$ inside each pole term.

`Isospin_KMatrix` (active when `ISOSPIN_SIGMACD` is on) uses 7 isospin-distinguished channels with Clebsch-Gordan coefficients, following the same logic as the old `Isospin_KMatrix`. It is the only variant that still performs the Flatté mass correction in situ.

**Step 4 — Constructing $I - i\mathcal{K}\rho n^2$.** The code's $\rho$ array already includes the barrier factor squared ($n^2$), so what enters the matrix is $I - i\mathcal{K}\rho n^2$. For all variants the form is

$$M_{ij} = \delta_{ij} \cdot D_i \;-\; i \, K_{ij} \, \rho_j,$$

where $\rho_j$ on the right-hand side is understood as $\rho_j n_j^2$, and $D_i$ is the diagonal scaling factor:

| Variant | $D_i$ |
|:--|:--|
| `Default_KMatrix` | `delta_s_products[0]` (same for all channels) |
| `Epsilon_KMatrix` | $1$ |
| `Equilibration_KMatrix` | `ScalingDiagonal[i]` (per-channel) |
| `Isospin_KMatrix` | `delta_s_products[0]` (same for all channels) |

**Step 5 — Solving for the first row of the inverse.** The linear system $(I - i\mathcal{K}\rho n^2) \, \mathbf{T} = \mathbf{e}_0$ is solved (where $\mathbf{e}_0 = [1, 0, 0, \ldots]^\top$), yielding $T_j = [(I - i\mathcal{K}\rho n^2)^{-1}]_{0j}$. Only the first row is needed, because we are interested in the production amplitude for the $J/\psi p$ final state. For the 4-channel variants, a compile-time unrolled LU solver `symbolic_solve_4x4` is used. For the 7-channel `Isospin_KMatrix`, `solve_7x7` is used.

**Step 6 — Output: pole amplitudes and non-resonant amplitude.** For each pole $k$, the pole amplitude is

$$\mathcal{A}^{\text{pole}}_k = n_b \times \sum_{c} T_c \; \alpha_{kc} \; \Delta_{\text{except }k,c},$$

where $T_c = [(I - i\mathcal{K}\rho n^2)^{-1}]_{0c}$, $\alpha_{kc}$ is the coupling of pole $k$ to channel $c$, and $\Delta_{\text{except }k,c}$ is the product of denominator factors for all poles *other than $k$* that couple to channel $c$. In `Default_KMatrix` and `Isospin_KMatrix` this is simply `delta_s_products[k+1]`, independent of $c$; in `Equilibration_KMatrix` it is computed per-channel on the fly. $n_b$ is the $J/\psi p$ barrier factor (`na` in the code), active only for P-wave.

For the non-resonant amplitude, `Default_KMatrix` and `Isospin_KMatrix` output separate terms per channel $c$:

$$\mathcal{A}^{\text{NR}}_c = n_b \times T_c \times \Delta_{\text{all}}.$$

`Equilibration_KMatrix` and `Epsilon_KMatrix` sum over channels (S-wave only; there is no non-resonant contribution for P-wave):

$$\mathcal{A}^{\text{NR}} = n_b \times \sum_c T_c \times \Delta_{\text{all},c},$$

where $\Delta_{\text{all},c}$ is the product of denominators for all poles coupling to channel $c$. In `Epsilon_KMatrix` there is no denominator product — the output is simply $n_b \times \sum_c T_c$.

**Summary of differences from the old `Default_KMatrix`.**

| Aspect | Old `Default_KMatrix` | New `Equilibration_KMatrix` (active) |
|:--|:--|:--|
| Flatté correction | In-situ: $m_0^2 = m_{\text{fit}}^2 + \operatorname{Re}(i g^2 \rho)$ | Absent (masses pre-corrected upstream) |
| Complex mass for S-wave $\rho$ | `#ifdef ComplexMassSwave` toggle | Always on |
| Pole–channel coupling | All poles → all 4 channels | Each pole → $J/\psi p$ + one specific channel |
| Denominator products | Global `ms[0..Npmax]` | Per-channel `ScalingDiagonal[i]` + on-the-fly factors |
| Scattering term | Present for all $J^P$ | S-wave only |
| Non-resonant output | Separate per channel | Summed into one number per $J^P$ |
| Parameter source | Raw `float*` arrays | `AmplitudeParameters` object |
| $\rho$ computation | `getrho` / `getrho_complexMass` | `mJpsip_2body_phase_space` (unified) |
