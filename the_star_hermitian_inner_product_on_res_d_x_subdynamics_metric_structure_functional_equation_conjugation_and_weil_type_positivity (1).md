# The Star-Hermitian Inner Product on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$: Subdynamics Metric Structure, Functional-Equation Conjugation, and Weil-Type Positivity

**Status:** Revised Analytical Investigation with Explicit Resolvent-to-Coefficient Derivation and Conditional Status Audit

**Builds on:**

* `return_bridge_to_riemann_zeta.md` (Arithmetic intertwiner $\Lambda_{\mathrm{Sel};\varepsilon,\delta}^{-1}$, decomposition $\mathcal{D}_X^+ = \Pi_{\mathrm{res}}\mathcal{D}_X^+ \oplus \Pi_{\mathrm{Eis}}^{\mathrm{sub}}\mathcal{D}_X^+$, and the three structural pillars for RH)

* `friedrichs_lambda_inverse_matrix_elements.md` (Star-Hermitian projectors $\Pi_\nu^* = \Pi_\nu$, metric operator $A = (I_P + DC)^{-1}$, and single-particle dressing $W^{-1}$)

* `deliverable_2j_task3j_divisor_audit_and_conditional_theorem.md` (Resonant-orthogonalized pinning operator $\mathcal{S}_{\varepsilon,\delta}^{\mathrm{pin}}$ / $\mathrm{TSA}'$)

* `broader_program_stage3_task3a_mayer_parity_decomposition.md` ($+1$-parity Mayer eigenspace $\mathcal{D}_X^+$ housing $s_\rho = \rho/2$)

* `broader_program_stage3_task3c_positivity_quadratic_forms.md` (Rigged Hilbert / Liouville quadratic form positivity)

**Purpose:** Construct and audit the **star-Hermitian sesquilinear form** $\langle\langle \cdot, \cdot \rangle\rangle_*$ induced by the threshold-regularized intertwiner $\Lambda_{\mathrm{Sel};\varepsilon,\delta}^{-1}$ on the $+1$-parity arithmetic resonant subspace $\Pi_{\mathrm{res}}\mathcal{D}_X^+$; resolve the distinction between the $\mathbb{C}$-linear scattering reflection and the antilinear functional-equation star-involution $\mathcal{J}_* = \mathcal{C} \circ \mathcal{S}_{\mathrm{scat}}$; derive the resonant coefficient expansion explicitly from the Riesz projector and dual basis; and state the conditional equivalence between positive-definiteness of $\langle\langle \cdot, \cdot \rangle\rangle_*$ and the Riemann Hypothesis.

## 1. Spectral Parameter Standardization and Involution Decomposition on $\mathcal{D}_X^+$

### 1.1 Unified Spectral Parameter $s$ and Critical-Line Reflection

To avoid parameter ambiguity, let $s \in \mathbb{C}$ denote the unified Mayer–Selberg spectral coordinate on $X = \mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$, so that the even-parity Selberg/Mayer Fredholm determinant $\det(I - \mathcal{L}_s^{\mathrm{sub}})$ vanishes at:

$$
s_\rho := \frac{\rho}{2} = \frac{\beta}{2} + i\frac{\gamma}{2}, \qquad \zeta(\rho) = 0. \tag{1.1}
$$

Under the completed Riemann zeta functional equation $\xi(\rho) = \xi(1 - \rho)$ and Schwarz reflection $\xi(\bar{\rho}) = \overline{\xi(\rho)}$, the non-trivial zeros are invariant under $\rho \mapsto 1 - \bar{\rho}$. In the $s$-coordinate, this induces the **critical-line reflection**:

$$
s \longmapsto s^\sharp := \frac{1}{2} - s^*, \qquad \left(\frac{\rho}{2}\right)^\sharp = \frac{1 - \bar{\rho}}{2}, \tag{1.2}
$$

whose fixed-point locus is precisely the shifted critical line:

$$
s = s^\sharp \iff s = \frac{1}{2} - s^* \iff \operatorname{Re} s = \frac{1}{4} \iff \operatorname{Re}\rho = \frac{1}{2}. \tag{1.3}
$$

### 1.2 Distinguishing $\mathbb{C}$-Linear Scattering Reflection from the Antilinear Star-Involution $\mathcal{J}_*$

Two distinct involutions act on functions/distributions over $X$ and must not be conflated:

1. **Holomorphic (**$\mathbb{C}$-linear**) Scattering / Functional-Equation Reflection (**$\mathcal{S}_{\mathrm{scat}}$**):**
   Induced by the Eisenstein scattering relation and functional equation $\det(I - \mathcal{L}_{1/2 - s}^{\mathrm{sub}}) = \det(I - \mathcal{L}_s^{\mathrm{sub}})$ (paired with parity $x \mapsto -x$ on $\mathcal{D}_X^+$). On the spectral parameter $s$, $\mathcal{S}_{\mathrm{scat}}$ acts **$\mathbb{C}$-linearly**:

   $$
   \mathcal{S}_{\mathrm{scat}} : s \longmapsto \frac{1}{2} - s \qquad (\rho \longmapsto 1 - \rho). \tag{1.4}
   $$

   Because $\mathcal{S}_{\mathrm{scat}}$ is $\mathbb{C}$-linear, composing it with a sesquilinear pairing produces a **bilinear** form rather than a Hermitian inner product.

2. **Antilinear Pointwise Complex Conjugation (**$\mathcal{C}$**):**
   Defined on test functions and distributions by $(\mathcal{C}f)(z) := \overline{f(z)}$ (with conjugate-linear extension to dual functionals). Under Schwarz reflection, $\mathcal{C}$ acts **antilinearly** on the spectral parameter:

   $$
   \mathcal{C} : s \longmapsto s^* \qquad (\rho \longmapsto \bar{\rho}). \tag{1.5}
   $$

3. **Composed Antilinear Star-Involution (**$\mathcal{J}_* := \mathcal{C} \circ \mathcal{S}_{\mathrm{scat}} = \mathcal{S}_{\mathrm{scat}} \circ \mathcal{C}$**):**
   Composing the $\mathbb{C}$-linear reflection $\mathcal{S}_{\mathrm{scat}}$ with pointwise complex conjugation $\mathcal{C}$ yields an **antilinear** involution whose action on the spectral parameter is:

   $$
   \mathcal{J}_* : s \longmapsto \frac{1}{2} - s^* \qquad (\rho \longmapsto 1 - \bar{\rho}). \tag{1.6}
   $$

   Accordingly, Prigogine star-conjugation of a spectral operator family $\mathcal{A}(s)$ on the rigged space $\mathcal{D}_X^+$ is defined by:

   $$
   \mathcal{A}^*(s) := \mathcal{J}_* \, \bigl[\mathcal{A}\!\left(\tfrac{1}{2} - s^*\right)\bigr]^\dagger \, \mathcal{J}_*^{-1}. \tag{1.7}
   $$

   On the four-fold zero quartet $\{\rho, 1-\rho, \bar{\rho}, 1-\bar{\rho}\}$: $\mathcal{S}_{\mathrm{scat}}$ maps $\psi_\rho \mapsto \psi_{1-\rho}$ ($\mathbb{C}$-linearly), $\mathcal{C}$ maps $\psi_\rho \mapsto \psi_{\bar{\rho}}$ (antilinearly), and $\mathcal{J}_* = \mathcal{C}\mathcal{S}_{\mathrm{scat}}$ maps $\psi_\rho \mapsto \alpha_\rho \psi_{1-\bar{\rho}}$ (antilinearly), where $\alpha_\rho \in \mathbb{C}^\times$ is the normalization/phase factor of the reflected eigenvector.

## 2. Explicit Derivation of the Resonant Pairing from the Resolvent and $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}$

### 2.1 Biorthogonal Riesz Basis from the Regularized Resolvent

Let $\mathcal{R}_{\varepsilon,\delta}(s) := (I - \mathcal{L}_s^{\mathrm{sub}})^{-1}$ denote the resolvent of the threshold-regularized Mayer operator (with $\mathcal{S}_{\varepsilon,\delta}^{\mathrm{pin}}$ from `deliverable_2j_task3j_divisor_audit_and_conditional_theorem.md`). Around each non-trivial zero $s_\rho = \rho/2$ on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$, the Riesz projector is given by the contour integral around an isolating disk $D_\rho$:

$$
\Pi_\rho := \frac{1}{2\pi i} \oint_{\partial D_\rho} (I - \mathcal{L}_s^{\mathrm{sub}})^{-1}\, ds, \qquad \Pi_\rho^2 = \Pi_\rho, \quad \Pi_\rho \Pi_{\rho'} = \delta_{\rho\rho'}\Pi_\rho. \tag{2.1}
$$

For a simple zero $s_\rho$, $\Pi_\rho$ has rank one and factors into a right Mayer eigenstate $\psi_\rho \in (\mathcal{D}_X^+)^\times$ and a dual left eigenfunctional $\widetilde{\psi}_\rho$:

$$
\Pi_\rho = \frac{\vert{}\psi_\rho\rangle \langle\langle \widetilde{\psi}_\rho \vert{}}{\langle\langle \widetilde{\psi}_\rho \vert{} \psi_\rho \rangle\rangle}, \qquad \mathcal{L}_{s_\rho}^{\mathrm{sub}}\psi_\rho = \psi_\rho, \qquad (\mathcal{L}_{s_\rho}^{\mathrm{sub}})^\dagger \widetilde{\psi}_\rho = \widetilde{\psi}_\rho, \tag{2.2}
$$

where $\langle\langle \cdot \vert{} \cdot \rangle\rangle$ denotes the canonical rigged-space duality pairing and $\langle\langle \widetilde{\psi}_\rho \vert{} \psi_\rho \rangle\rangle = \left.\frac{d}{ds}\det(I - \mathcal{L}_s^{\mathrm{sub}})\right|_{s = s_\rho} \neq 0$ by the Gohberg–Sigal trace-residue identity. (If a zero $\rho$ had multiplicity $k_\rho > 1$, $\Pi_\rho$ would carry a finite Jordan block, which we exclude here by working on the simple-zero resonant subspace or taking $k_\rho = 1$.)

Any resonant vector $f \in \Pi_{\mathrm{res}}\mathcal{D}_X^+$ expands in this biorthogonal basis as:

$$
f = \sum_{\zeta(\rho)=0} c_\rho(f)\,\psi_\rho, \qquad c_\rho(f) := \frac{\langle\langle \widetilde{\psi}_\rho \vert{} f \rangle\rangle}{\langle\langle \widetilde{\psi}_\rho \vert{} \psi_\rho \rangle\rangle}, \qquad \langle\langle \widetilde{\psi}_{\rho'} \vert{} \psi_\rho \rangle\rangle = \delta_{\rho'\rho}\,\langle\langle \widetilde{\psi}_\rho \vert{} \psi_\rho \rangle\rangle. \tag{2.3}
$$

### 2.2 Action of $\mathcal{J}_*$ on the Basis and Definition of $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}$

Because $\mathcal{J}_*$ is antilinear and intertwines $\mathcal{L}_s^{\mathrm{sub}}$ with $\mathcal{L}_{1/2 - s^*}^{\mathrm{sub}}$, applying $\mathcal{J}_*$ to $\mathcal{L}_{s_\rho}^{\mathrm{sub}}\psi_\rho = \psi_\rho$ shows that $\mathcal{J}_*\psi_\rho$ is an eigenstate of $\mathcal{L}_{s_{1-\bar{\rho}}}^{\mathrm{sub}}$ with eigenvalue $1$, so:

$$
\mathcal{J}_*\psi_\rho = \alpha_\rho \,\psi_{1-\bar{\rho}}, \qquad \alpha_\rho \in \mathbb{C}^\times. \tag{2.4}
$$

Now define the resonant action of the intertwiner $W_{\mathrm{Sel};\varepsilon,\delta}^{-1} : \Pi_{\mathrm{res}}\mathcal{D}_X^+ \to (\Pi_{\mathrm{res}}\mathcal{D}_X^+)^\times$ explicitly on the dual basis by:

$$
W_{\mathrm{Sel};\varepsilon,\delta}^{-1} f := \sum_{\zeta(\rho)=0} m_\rho \, c_\rho(f) \, \widetilde{\psi}_\rho, \qquad m_\rho > 0, \tag{2.5}
$$

where the positive weights $m_\rho > 0$ are chosen symmetrically under the functional equation, e.g.:

$$
m_\rho := \left\vert{}\left.\frac{d}{ds}\det\!\left(I - \mathcal{L}_s^{\mathrm{sub}}\right)\right|_{s = \rho/2}\right\vert{}^{-1} > 0, \tag{2.6}
$$

which satisfies $m_{1-\bar{\rho}} = m_\rho$ by the functional equation and Schwarz reflection of $\det(I - \mathcal{L}_s^{\mathrm{sub}})$.

### 2.3 Step-by-Step Evaluation of $\langle\langle f, g \rangle\rangle_*$ and Symmetry Conditions

Define the induced sesquilinear form on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$ by pairing $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}(\mathcal{J}_* f)$ against $g$ in the rigged duality bracket:

$$
\langle\langle f, g \rangle\rangle_* := \Bigl\langle\Bigl\langle W_{\mathrm{Sel};\varepsilon,\delta}^{-1}(\mathcal{J}_* f) \;\Big\vert{}\; g \Bigr\rangle\Bigr\rangle. \tag{2.7}
$$

Using antilinearity of $\mathcal{J}_*$ on $f = \sum_{\rho'} c_{\rho'}(f)\,\psi_{\rho'}$ and relabeling the dummy index $\rho' \mapsto 1 - \bar{\rho}$ in $\mathcal{J}_* f = \sum_{\rho'} \overline{c_{\rho'}(f)}\,\alpha_{\rho'}\,\psi_{1-\bar{\rho}'} = \sum_{\rho} \alpha_{1-\bar{\rho}}\,\overline{c_{1-\bar{\rho}}(f)}\,\psi_\rho$:

1. Apply $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}$ from (2.5) (noting $c_{\rho''}(\psi_\rho) = \delta_{\rho''\rho}$):

   $$
   W_{\mathrm{Sel};\varepsilon,\delta}^{-1}(\mathcal{J}_* f) = \sum_{\rho} m_\rho \, \alpha_{1-\bar{\rho}} \, \overline{c_{1-\bar{\rho}}(f)} \, \widetilde{\psi}_\rho. \tag{2.8}
   $$

2. Pair with $g = \sum_{\rho'} c_{\rho'}(g)\,\psi_{\rho'}$ using biorthogonality $\langle\langle \widetilde{\psi}_\rho \vert{} \psi_{\rho'} \rangle\rangle = \delta_{\rho\rho'}\,\langle\langle \widetilde{\psi}_\rho \vert{} \psi_\rho \rangle\rangle$:

   $$
   \langle\langle f, g \rangle\rangle_* = \sum_{\rho, \rho'} m_\rho \, \alpha_{1-\bar{\rho}} \, \overline{c_{1-\bar{\rho}}(f)} \, c_{\rho'}(g) \, \frac{\langle\langle \widetilde{\psi}_\rho \vert{} \psi_{\rho'} \rangle\rangle}{\langle\langle \widetilde{\psi}_\rho \vert{} \psi_\rho \rangle\rangle} = \sum_{\zeta(\rho)=0} m_\rho \, \alpha_{1-\bar{\rho}} \, \overline{c_{1-\bar{\rho}}(f)} \, c_\rho(g). \tag{2.9}
   $$

**Explicit Hermiticity / Gauge Condition:**
Taking the complex conjugate of $\langle\langle g, f \rangle\rangle_*$ and relabeling $\rho \mapsto 1 - \bar{\rho}$ gives:

$$
\overline{\langle\langle g, f \rangle\rangle_*} = \sum_{\zeta(\rho)=0} \overline{m_\rho \, \alpha_{1-\bar{\rho}}} \, \overline{c_{1-\bar{\rho}}(f)} \, c_\rho(g) = \sum_{\zeta(\rho)=0} \overline{m_{1-\bar{\rho}} \, \alpha_\rho} \, \overline{c_{1-\bar{\rho}}(f)} \, c_\rho(g). \tag{2.10}
$$

Thus $\langle\langle f, g \rangle\rangle_* = \overline{\langle\langle g, f \rangle\rangle_*}$ holds for all $f, g \in \Pi_{\mathrm{res}}\mathcal{D}_X^+$ **if and only if** the quartet normalization/phase satisfies:

$$
m_\rho \, \alpha_{1-\bar{\rho}} = \overline{m_{1-\bar{\rho}} \, \alpha_\rho} \qquad \forall \rho. \tag{2.11}
$$

With $m_{1-\bar{\rho}} = m_\rho > 0$ from (2.6), imposing the **quartet phase gauge** $\alpha_{1-\bar{\rho}} = \overline{\alpha_\rho}$ (and absorbing $\alpha_{1-\bar{\rho}}$ into the normalization of $\psi_\rho$ so that the effective pairing weight is real and positive, or normalizing $\alpha_\rho = 1$ on $\operatorname{Re}\rho = \frac{1}{2}$ and $\alpha_\rho \overline{\alpha_{1-\bar{\rho}}} = 1$ on off-line pairs) yields the canonical form:

$$
\langle\langle f, g \rangle\rangle_* = \sum_{\zeta(\rho)=0} m_\rho \, \overline{c_{1-\bar{\rho}}(f)} \, c_\rho(g), \qquad m_\rho > 0. \tag{2.12}
$$

## 3. Shifted Generator Symmetry and Conditional Equivalence to RH

### 3.1 Skew-Star-Hermiticity of the Shifted Generator

Define the shifted resonance generator $\widehat{\Theta}_{\mathrm{res}} := \Theta_{\mathrm{Sel}}\big\vert{}_{\Pi_{\mathrm{res}}} - \frac{1}{4} I$, acting on $\psi_\rho$ with eigenvalue:

$$
\widehat{\Theta}_{\mathrm{res}}\psi_\rho = \mu_\rho \psi_\rho, \qquad \mu_\rho := s_\rho - \frac{1}{4} = \frac{\rho - \frac{1}{2}}{2} = \frac{\beta - \frac{1}{2}}{2} + i\frac{\gamma}{2}. \tag{3.1}
$$

Under $\rho \mapsto 1 - \bar{\rho}$, we have $\mu_{1 - \bar{\rho}} = -\overline{\mu_\rho}$. Under the Hermitian gauge (2.11)–(2.12), evaluating $\langle\langle \widehat{\Theta}_{\mathrm{res}} f, g \rangle\rangle_* + \langle\langle f, \widehat{\Theta}_{\mathrm{res}} g \rangle\rangle_*$ gives:

$$
\bigl\langle\bigl\langle \widehat{\Theta}_{\mathrm{res}} f, g \bigr\rangle\bigr\rangle_* + \bigl\langle\bigl\langle f, \widehat{\Theta}_{\mathrm{res}} g \bigr\rangle\bigr\rangle_* = \sum_{\zeta(\rho)=0} m_\rho \left( \overline{\mu_{1-\bar{\rho}}} + \mu_\rho \right) \overline{c_{1-\bar{\rho}}(f)}\, c_\rho(g) = 0, \tag{3.2}
$$

so $-i\widehat{\Theta}_{\mathrm{res}}$ is formally symmetric with respect to $\langle\langle \cdot, \cdot \rangle\rangle_*$ on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$.

### 3.2 Conditional Proposition: Positive-Definiteness of $\langle\langle \cdot, \cdot \rangle\rangle_*$ vs. RH

> **Conditional Proposition (Subdynamics Metric Positivity and RH):**
> Assume the biorthogonal expansion (2.3) converges on a dense subspace of $\Pi_{\mathrm{res}}\mathcal{D}_X^+$, the weights $m_\rho > 0$ satisfy $m_{1-\bar{\rho}} = m_\rho$, and the quartet phase gauge (2.11) holds so that $\langle\langle \cdot, \cdot \rangle\rangle_*$ in (2.12) is Hermitian.
>
> 1. **If RH holds (**$\operatorname{Re}\rho = \frac{1}{2}$ **for all non-trivial zeros):** Then $1 - \bar{\rho} = \rho$, $c_{1-\bar{\rho}}(f) = c_\rho(f)$, and $\langle\langle f, f \rangle\rangle_* = \sum_{\zeta(\rho)=0} m_\rho \vert{}c_\rho(f)\vert{}^2 > 0$ for all $f \neq 0$.
>
> 2. **Conversely, if** $\langle\langle f, f \rangle\rangle_* > 0$ **for all non-zero** $f \in \Pi_{\mathrm{res}}\mathcal{D}_X^+$**:** Then $\langle\langle \cdot, \cdot \rangle\rangle_*$ is a genuine inner product on which $-i\widehat{\Theta}_{\mathrm{res}}$ is symmetric (by (3.2)), forcing every eigenvalue $-i\mu_\rho = \frac{\gamma}{2} - i\frac{\beta - \frac{1}{2}}{2}$ to be real, hence $\beta = \operatorname{Re}\rho = \frac{1}{2}$.
>
> 3. **Off-Line Quartet Signature (**$\beta \neq \frac{1}{2}$**):** If an off-line zero $\rho_0 = \beta_0 + i\gamma_0$ ($\beta_0 \neq \frac{1}{2}$) exists, the pair $\{\psi_{\rho_0}, \psi_{1-\bar{\rho}_0}\}$ has $2\times 2$ Gram matrix $G_{\rho_0} = \begin{psmallmatrix} 0 & m_{\rho_0} \\ m_{\rho_0} & 0 \end{psmallmatrix}$ with eigenvalues $\pm m_{\rho_0}$ (Lorentzian signature $(+1, -1)$), so $\langle\langle \psi_{\rho_0} - \psi_{1-\bar{\rho}_0}, \psi_{\rho_0} - \psi_{1-\bar{\rho}_0} \rangle\rangle_* = -2m_{\rho_0} < 0$.

## 4. Connection to Weil Positivity and Explicit Open Boundary

### 4.1 Correspondence with Weil's Explicit Formula Pairing

In Weil's explicit formula, the spectral side pairs $\widehat{h}(\rho)$ against $\overline{\widehat{h}(1 - \bar{\rho})}$, mirroring $\overline{c_{1-\bar{\rho}}(f)}\,c_\rho(g)$ in (2.12) once the threshold-regularized intertwiner $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}$ has tamed the $\alpha_V = -\frac{1}{2}$ cusp divergence ($\alpha_V^{\mathrm{sub}} > -\frac{1}{4}$).

### 4.2 Why This Remains Conditional Rather Than an Unconditional Proof of RH

* Unlike the Friedrichs model—where Hamiltonian self-adjointness $H = H^\dagger$ directly implies positivity of the dressing metric $A = (I_P + DC)^{-1} > 0$—the weights $m_\rho > 0$ and quartet phase gauge (2.11) in (2.12) are constructed *spectrally* from the Riesz residues of $(I - \mathcal{L}_s^{\mathrm{sub}})^{-1}$ across the strip.

* Proving **independently** (without assuming $\operatorname{Re}\rho = \frac{1}{2}$) that $\langle\langle f, f \rangle\rangle_* \ge 0$ for all $f \in \Pi_{\mathrm{res}}\mathcal{D}_X^+$ is therefore **equivalent** to establishing Weil-type positivity for the regularized subdynamics metric across the strip. Accordingly, the equivalence above is a **conditional structural theorem** rather than a proof of RH.

## 5. Summary Audit Table

| Component / Claim | Exact Status After Revision | Remaining Requirement for Full Rigor / RH | 
| ----- | ----- | ----- | 
| **Involution** $\mathcal{J}_* = \mathcal{C} \circ \mathcal{S}_{\mathrm{scat}}$ | **Resolved:** $\mathcal{S}_{\mathrm{scat}}$ ($s \mapsto \frac{1}{2}-s$, $\mathbb{C}$-linear) composed with $\mathcal{C}$ ($s \mapsto s^*$, antilinear) gives $\mathcal{J}_*$ ($s \mapsto \frac{1}{2}-s^*$, antilinear). | — | 
| **Resonant Pairing (2.12)** | **Derived from Riesz Projector &** $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}$ | Verify expansion convergence on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$ and impose quartet phase gauge $\alpha_{1-\bar{\rho}} = \overline{\alpha_\rho}$ ($m_{1-\bar{\rho}} = m_\rho$). | 
| **Signature on Off-Line Pair** | **Algebraically Sound:** $G_\rho = \begin{psmallmatrix} 0 & m_\rho \\ m_\rho & 0 \end{psmallmatrix}$ has eigenvalues $\pm m_\rho$ when $m_\rho > 0$ and gauge holds. | — | 
| **Equivalence to RH** | **Conditional Theorem:** $\langle\langle \cdot, \cdot \rangle\rangle_* > 0 \iff \operatorname{Re}\rho = \frac{1}{2}$ under the stated gauge and expansion hypotheses. | Independent proof of positivity of $\langle\langle \cdot, \cdot \rangle\rangle_*$ (equivalent to Weil positivity). | 