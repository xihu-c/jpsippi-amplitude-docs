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

First, the function `cuda_configure_Pc_KMatrix` in `kernel_calEva.cu` classifies and indexes each resonance and non-resonant contribution according to $J^P$. Only states with the same $J^P$ can appear in the same K-matrix. If two resonances share the same $J^P$, a double-peak structure naturally emerges in the mass spectrum — this is to be expected. An internal variable `ik` labels the $J^P$ assignment (in the new code this is computed by `KMatrix::get_spin_parity_index(spin2, parity)`):

| `ik` value | $J^P$ |
|:----------:|:-------:|
| 0         | ${\frac{1}{2}}^{-}$|
| 1         | ${\frac{3}{2}}^{-}$|
| 2         | ${\frac{1}{2}}^{+}$|
| 3         | ${\frac{3}{2}}^{+}$|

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

**This section can be skipped — the function is not the default in any version of the code; it is only a supplement to the default implementation.**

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


The Flatté near-threshold mass correction is no longer performed inside the K-matrix function itself for the default path. In `Default_KMatrix`, `Epsilon_KMatrix`, and `Equilibration_KMatrix`, the pole mass $m_0$ is read directly from the parameter object; it is assumed to have been corrected upstream. Only `Isospin_KMatrix` retains the in-situ Flatté correction.


The execution flow below describes `Equilibration_KMatrix`, the currently active default. Differences in the other variants are noted as we go.

**Step 1 — Initialisation.** Masses and half-widths are taken from the centralised constants `Constant::Mass::Float` and `Constant::HalfWidth::Float`. The orbital angular momentum is set to $L = 1$ for positive-parity states ($P$-wave) and $L = 0$ for negative-parity states ($S$-wave).

**Step 2 — Compute the phase space factors $\rho$.** The phase space factor $\rho$ (multiplied by the angular-momentum barrier factor squared, $n^2$) is computed for each decay channel and stored in the array `rho` of length 4. The channel-to-$\rho$ mapping is the same as in the old code:

| $J^P$ | $\rho[0]$ | $\rho[1]$ | $\rho[2]$ | $\rho[3]$ |
|:--|:--|:--|:--|:--|
| $1/2^-$ | $J/\psi p$ (with barrier) | $\Sigma_c \bar{D}^*$ (complex) | $\Sigma_c^* \bar{D}^*$ (complex) | $\Sigma_c \bar{D}$ (complex) |
| $3/2^-$ | $J/\psi p$ (with barrier) | $\Sigma_c \bar{D}^*$ (complex) | $\Sigma_c^* \bar{D}^*$ (complex) | $\Sigma_c^* \bar{D}$ (complex) |
| $1/2^+$, $3/2^+$ | $J/\psi p$ (with barrier) | $\Sigma_c \bar{D}^*$ (real, with barrier) | $\Sigma_c \bar{D}$ (real, with barrier) | $\Sigma_c^* \bar{D}$ (real, with barrier) |

For the $S$-wave channels ($\rho[1]$–$\rho[3]$ under $1/2^-$ and $3/2^-$), the daughter masses are complex ($M - i\Gamma/2$) and the barrier factor is unity. For the $P$-wave channels, real masses are used and the barrier factor $n^2 = (q/q_0)^{2L} \cdot F_L^2(q r) / F_L^2(q_0 r)$ is included.

**Step 3 — Configure couplings $g_a^\mathrm{r}$ and compute denominator $m^2 - s$.**

`coupled_to_channel()` determines which channels a given pole (resonance) couples to. Every pole couples to `Jpsip`; additionally each pole couples to at most one extra channel (e.g. `SigmacDst` for $P_c(4457)^+$ and $P_c(4440)^+$, `SigmacD` for $P_c(4312)^+$ under $1/2^-$). `SigmacstDst` and `SigmacstD` have no pole. The coupling values are read from `Kmatrix_alpha`.

To avoid explicit division by $(m^2 - s)$, the code accumulates products of these denominators. For each channel $i$, a running product `product_delta_s` tracks poles coupled to that channel. When a pole is processed, its K-matrix contribution is multiplied by `factor` — the product of $(m_k^2 - s)$ for all *other* coupled poles — so that after matrix inversion and output the denominators cancel. The final product is saved in `ScalingDiagonal[i]`. If $|m_0^2 - s| < 10^{-4}$, it is clipped to `KMatrix::Epsilon`.

**Step 4 — Building the K-matrix.** 

This is done in the same per-channel loop as Step 3. For each channel $i$, the K-matrix elements are accumulated in `KMatrixElements[i][j]` as resonant contributions $g_i^\mathrm{r} g_j^\mathrm{r}$ times the factor described in Step 3. After the pole contributions for that channel, the non-resonant (scattering) term is added — but only for $S$-wave ($1/2^-$ and $3/2^-$):

$$\texttt{KMatrixElements}[i][j] \;\; +\!\!= \;\; \texttt{product\_delta\_s} \;\cdot\; \texttt{Kmatrix\_scatter}(i_{JP}, i, j).$$



**Step 5 — Constructing $I - i\mathcal{K}\rho n^2$.** The $\rho$ array already includes the barrier factor squared ($n^2$). `KMatrixElements[i][j]` built in Step 4 is the true K-matrix multiplied by the per-channel scaling factor: $\texttt{KMatrixElements}[i][j] = \texttt{ScalingDiagonal}[i] \cdot \mathcal{K}_{ij}$. The matrix to be inverted is therefore

$$\texttt{I\_minus\_iKrho}[i][j] = \delta_{ij} \cdot \texttt{ScalingDiagonal}[i] \;-\; i \cdot \texttt{KMatrixElements}[i][j] \cdot \rho[j].$$

**Step 6 — Solving for the first row of the inverse.** The 4×4 system is solved by LU decomposition (`symbolic_solve_4x4`), yielding the first row of $(I - i\mathcal{K}\rho n^2)^{-1}$ in the complex vector `T[0..3]`. Only the first row is needed because only the $J/\psi\,p$ final state (channel 0) is of interest.

**Step 7 — Output the amplitudes.** Resonant (P-vector) and non-resonant amplitudes are formed from `T` and the couplings. For each term, factors of $(m^2 - s)$ are multiplied to cancel the `ScalingDiagonal` that was divided out in the inversion. Finally, all results are multiplied by the $J/\psi\,p$ barrier factor `na` (unity for $S$-wave, $n_{J/\psi p}$ for $P$-wave).
