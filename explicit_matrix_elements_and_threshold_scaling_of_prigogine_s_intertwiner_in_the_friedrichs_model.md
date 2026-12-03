# Explicit Matrix Elements and Threshold Scaling of Prigogine's Intertwiner $\Lambda^{-1}$ in the Friedrichs Model

**Status:** Controlled Microscopic Calculation (Pre-Zeta Bridge, Follow-Up to `friedrichs_model_transfer_operator_investigation.md`)

**Builds on:**

* `friedrichs_model_transfer_operator_investigation.md` (Hamiltonian $H = H_0 + V$, Liouvillian $L = L_0 + L_V$, self-energy $\Sigma(z)$, Gamow resonance $z_R = \widetilde{\omega}_1 - i\gamma/2$, and Hardy-rigged space $\Phi_+$)

* `deliverable_2c_cusp_resonance_dictionary.md` (Two-slot Liouville pairing law $\alpha_L = 2\alpha_V$ and $I_{CC}(t) \sim C_{\alpha_V} t^{-(4\alpha_V + 2)}$)

* `deliverable_2d_threshold_subtraction_axiom.md` (Threshold-Subtraction Axiom — TSA / `§14.B.8`)

**Purpose:** Construct Prigogine's non-unitary intertwiner $\Lambda$ and its inverse $\Lambda^{-1}$ explicitly in the Friedrichs model using the creation/destruction dressing operators $(C, D)$ of subdynamics theory, compute the exact matrix elements of $\Lambda^{-1}$ across the discrete ($1$), discrete–continuum ($1\omega, \omega 1$), and continuum–continuum ($\omega\omega'$) Liouville sectors, verify the quadratic Lyapunov decay $\Omega(t) = \|(I - \Pi_0)\Lambda^{-1}\rho(t)\|_{\mathcal{B}_2}^2$, and pinpoint the exact structural parallel between the Friedrichs threshold $\omega \downarrow 0$ and the Eisenstein cusp subtraction on $\mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$.

## 1. Subdynamics Projectors and the $(C, D)$ Dressing Factorization

### 1.1 Correlation Subspaces and Liouville Resolvent Structure

Recall from `friedrichs_model_transfer_operator_investigation.md` (§1–2) the single-particle Friedrichs Hamiltonian on $\mathcal{H}_1 = \mathbb{C}\vert{}1\rangle \oplus L^2([0,\infty), d\omega)$:

$$
H = \omega_1 \vert{}1\rangle\langle 1\vert{} + \int_0^\infty \omega \, \vert{}\omega\rangle\langle\omega\vert{} \, d\omega + \lambda \int_0^\infty \bigl( v(\omega)\vert{}1\rangle\langle\omega\vert{} + v^*(\omega)\vert{}\omega\rangle\langle 1\vert{} \bigr) d\omega, \tag{1.1}
$$

with form factor $v(\omega) \sim v_0 \omega^{\alpha_V}$ as $\omega \downarrow 0$ ($\alpha_V > -\frac{1}{2}$), dispersion function $\eta(z) = z - \omega_1 - \Sigma(z)$, $\Sigma(z) = \lambda^2 \int_0^\infty \frac{\vert{}v(\omega)\vert{}^2}{z - \omega}\,d\omega$, and second-sheet Gamow pole $z_R = \widetilde{\omega}_1 - i\frac{\gamma}{2}$ ($\eta_{\mathrm{II}}(z_R) = 0$, $\gamma = 2\pi\lambda^2\vert{}v(\widetilde{\omega}_1)\vert{}^2 + \mathcal{O}(\lambda^4)$).

In the Liouville space $\mathcal{B}_2(\mathcal{H}_1)$ rigged by $\Phi_+ \subset \mathcal{B}_2(\mathcal{H}_1) \subset \Phi_+^\times$, split the identity into the vacuum (diagonal) projector $P$ and correlation (off-diagonal) projector $Q = I - P$:

$$
P\rho := \rho_{11}\vert{}1\rangle\langle 1\vert{} + \int_0^\infty \rho_{\omega\omega}\vert{}\omega\rangle\langle\omega\vert{}\,d\omega, \qquad Q\rho := \rho - P\rho, \tag{1.2}
$$

where $\rho_{ab} := \langle a \vert{} \rho \vert{} b \rangle$ for $a, b \in \{1\} \cup [0,\infty)$.

### 1.2 Factorized Form of $\Lambda$ and $\Lambda^{-1}$ via $(C, D)$ Operators

In Prigogine–George–Henin–Rosenfeld subdynamics, the non-unitary intertwiner $\Lambda$ is constructed from the **creation operator** $C : P\Phi_+ \to Q\Phi_+$ (which dresses bare vacuum states with correlations) and the **destruction operator** $D : Q\Phi_+ \to P\Phi_+$ (which projects correlations onto the vacuum subdynamics), defined through the irreducible collision/resummation kernels at $z \to +i0$:

$$
C := \lim_{z \to +i0} \frac{1}{z - QLQ}\, QLP, \qquad D := \lim_{z \to +i0} PLQ\, \frac{1}{z - QLQ}. \tag{1.3}
$$

In block matrix form with respect to the $P \oplus Q$ decomposition, the subdynamics projector $\Pi_0$ onto the collisional/equilibrium sector takes the closed algebraic form:

$$
\Pi_0 = \begin{pmatrix} A & AD \\ CA & CAD \end{pmatrix}, \qquad A := (I_P + DC)^{-1}, \tag{1.4}
$$

where $A : P\Phi_+ \to P\Phi_+$ is the star-Hermitian asymptotic normalization operator ($A^\dagger = A > 0$ on $\Phi_+$).

Correspondingly, the **non-unitary similarity transformation** $\Lambda$ and its **exact inverse** $\Lambda^{-1}$ take the triangular-factored block form:

$$
\Lambda = \begin{pmatrix} A^{1/2} & -D B^{1/2} \\ C A^{1/2} & B^{1/2} \end{pmatrix}, \qquad \Lambda^{-1} = \begin{pmatrix} A^{1/2} & A^{1/2} D \\ -B^{1/2} C & B^{1/2} \end{pmatrix}, \tag{1.5}
$$

where $B := (I_Q + CD)^{-1} : Q\Phi_+ \to Q\Phi_+$ satisfies the intertwining identities $C A = B C$ and $A D = D B$, so that direct block multiplication verifies:

$$
\Lambda^{-1}\Lambda = \begin{pmatrix} A^{1/2}(I_P + DC)A^{1/2} & A^{1/2}(-D + D)B^{1/2} \\ B^{1/2}(-C + C)A^{1/2} & B^{1/2}(CD + I_Q)B^{1/2} \end{pmatrix} = \begin{pmatrix} I_P & 0 \\ 0 & I_Q \end{pmatrix}, \tag{1.6}
$$

and $\Pi_0 = \Lambda P \Lambda^{-1}$, $\Pi_Q := I - \Pi_0 = \Lambda Q \Lambda^{-1}$.

## 2. Exact Single-Particle Dressed-State Factorization of $\Lambda$ and $\Lambda^{-1}$

Because the Friedrichs Hamiltonian $H = H_0 + V$ is bilinear (non-interacting in the second-quantized sense), the Liouville intertwiner $\Lambda$ factors into a **single-particle non-unitary dressing operator** $W : \mathcal{H}_+ \to \mathcal{H}_1$ via:

$$
\Lambda\rho = W \rho W^\dagger, \qquad \Lambda^{-1}\rho = W^{-1} \rho (W^{-1})^\dagger, \tag{2.1}
$$

where $\mathcal{H}_+ = \mathbb{C}\vert{}1\rangle \oplus \mathcal{H}_+^2([0,\infty))$ is the lower-half-plane Hardy-rigged single-particle test space.

### 2.1 Explicit Construction of $W$ and $W^{-1}$ via Gamow & Distorted Scattering States

Using the exact distorted outgoing eigenstates $\vert{}\psi_\omega^-\rangle$ in (2.4) of `friedrichs_model_transfer_operator_investigation.md` and the complex Gamow resonance ket $\vert{}\phi_R\rangle \in \mathcal{H}_+^\times$ (the residue of $G_{\mathrm{II}}(z)$ at $z_R = \widetilde{\omega}_1 - i\frac{\gamma}{2}$):

$$
\vert{}\phi_R\rangle = N_R \left( \vert{}1\rangle + \lambda \int_0^\infty \frac{v^*(\omega)}{\left[z_R - \omega\right]_+} \vert{}\omega\rangle \, d\omega \right), \qquad N_R := \bigl[\eta_{\mathrm{II}}'(z_R)\bigr]^{-1/2} = 1 + \mathcal{O}(\lambda^2), \tag{2.2}
$$

together with its dual left bra $\langle\widetilde{\phi}_R\vert{}$ satisfying $\langle\widetilde{\phi}_R \vert{} \phi_R\rangle = 1$ and $\langle\widetilde{\phi}_R \vert{} \psi_\omega^-\rangle = 0$ (completing the complex spectral resolution $I = \vert{}\phi_R\rangle\langle\widetilde{\phi}_R\vert{} + \int_0^\infty \vert{}\psi_\omega^-\rangle\langle\widetilde{\psi}_\omega^-\vert{}\,d\omega$ on $\mathcal{H}_+$), the single-particle intertwiner $W^{-1}$ maps the bare basis $\{\vert{}1\rangle, \vert{}\omega\rangle\}$ directly onto the **Gamow–Scattering biorthogonal basis**:

$$
W^{-1}\vert{}1\rangle = \vert{}\phi_R\rangle, \qquad W^{-1}\vert{}\omega\rangle = \vert{}\psi_\omega^-\rangle \quad (\text{or } \langle 1\vert{}W^{-1} = \langle\widetilde{\phi}_R\vert{}, \quad \langle\omega\vert{}W^{-1} = \langle\widetilde{\psi}_\omega^-\vert{}). \tag{2.3}
$$

Let us verify the intertwining property immediately: since $H\vert{}\phi_R\rangle = z_R\vert{}\phi_R\rangle$ and $H\vert{}\psi_\omega^-\rangle = \omega\vert{}\psi_\omega^-\rangle$ on $\mathcal{H}_+$, we have

$$
W^{-1} H W = z_R \vert{}1\rangle\langle 1\vert{} + \int_0^\infty \omega \, \vert{}\omega\rangle\langle\omega\vert{} \, d\omega, \tag{2.4}
$$

which immediately diagonalizes the transformed Liouvillian $\Theta = \Lambda^{-1} L \Lambda$:

$$
\Theta \widetilde{\rho} = [W^{-1} H W, \widetilde{\rho}] - i\frac{\gamma}{2}\{\vert{}1\rangle\langle 1\vert{}, \widetilde{\rho}\} \quad \Longrightarrow \quad \begin{cases} \Theta(\vert{}1\rangle\langle 1\vert{}) = -i\gamma \vert{}1\rangle\langle 1\vert{}, \\ \Theta(\vert{}1\rangle\langle\omega\vert{}) = (z_R - \omega)\vert{}1\rangle\langle\omega\vert{}, \\ \Theta(\vert{}\omega\rangle\langle 1\vert{}) = (\omega - z_R^*)\vert{}\omega\rangle\langle 1\vert{}, \\ \Theta(\vert{}\omega\rangle\langle\omega'\vert{}) = (\omega - \omega')\vert{}\omega\rangle\langle\omega'\vert{}. \end{cases} \tag{2.5}
$$

## 3. Explicit Matrix Elements of $\Lambda^{-1}$ Across All Four Liouville Sectors

From (2.1)–(2.3), every Liouville matrix element $(\Lambda^{-1})_{ab;\,cd} := \langle a \vert{} \Lambda^{-1}(\vert{}c\rangle\langle d\vert{}) \vert{} b \rangle$ factorizes into a product of single-particle matrix elements:

$$
(\Lambda^{-1})_{ab;\,cd} = \langle a \vert{} W^{-1} \vert{} c \rangle \, \langle d \vert{} (W^{-1})^\dagger \vert{} b \rangle = W^{-1}_{ac}\, \bigl(W^{-1}_{bd}\bigr)^*. \tag{3.1}
$$

### 3.1 Exact Single-Particle Matrix Elements $W^{-1}_{ac} = \langle a \vert{} W^{-1} \vert{} c \rangle$

Evaluating the inner products between the bare basis $\{\vert{}1\rangle, \vert{}\omega\rangle\}$ and the biorthogonal Gamow–scattering states $\{\langle\widetilde{\phi}_R\vert{}, \langle\widetilde{\psi}_\omega^-\vert{}\}$ yields the exact closed-form single-particle kernel:

| Matrix Element $W^{-1}_{ac}$ | Explicit Formula | Small-$\lambda$ Expansion ($\mathcal{O}(\lambda)$) | 
| ----- | ----- | ----- | 
| $W^{-1}_{11} = \langle\widetilde{\phi}_R \vert{} 1\rangle$ | $N_R = \bigl[\eta_{\mathrm{II}}'(z_R)\bigr]^{-1/2}$ | $1 + \frac{1}{2}\Sigma_{\mathrm{II}}'(z_R) + \mathcal{O}(\lambda^4)$ | 
| $W^{-1}_{1\omega'} = \langle\widetilde{\phi}_R \vert{} \omega'\rangle$ | $\dfrac{\lambda N_R \, v(\omega')}{\left[z_R - \omega'\right]_+}$ | $\dfrac{\lambda v(\omega')}{\widetilde{\omega}_1 - i\frac{\gamma}{2} - \omega'} + \mathcal{O}(\lambda^3)$ | 
| $W^{-1}_{\omega 1} = \langle\widetilde{\psi}_\omega^- \vert{} 1\rangle$ | $\dfrac{\lambda v^*(\omega)}{\eta^-(\omega)}$ | $\dfrac{\lambda v^*(\omega)}{\omega - \omega_1 - i0} + \mathcal{O}(\lambda^3)$ | 
| $W^{-1}_{\omega \omega'} = \langle\widetilde{\psi}_\omega^- \vert{} \omega'\rangle$ | $\delta(\omega - \omega') + \dfrac{\lambda^2 v^*(\omega) v(\omega')}{\eta^-(\omega)(\omega - \omega' - i0)}$ | $\delta(\omega - \omega') + \dfrac{\lambda^2 v^*(\omega) v(\omega')}{(\omega - \omega_1 - i0)(\omega - \omega' - i0)}$ | 

*(Here $[z_R - \omega']_+^{-1}$ denotes the analytic continuation of $(z - \omega')^{-1}$ from $\operatorname{Im} z > 0$ across the cut $[0,\infty)$ to $z_R = \widetilde{\omega}_1 - i\gamma/2$, which acts as a bounded linear functional on Hardy test functions $f(\omega') \in \mathcal{H}_+^2([0,\infty))$.)*

### 3.2 Complete Liouville Sector Matrix Elements $(\Lambda^{-1})_{ab;\,cd}$

Substituting the single-particle table into $(\Lambda^{-1})_{ab;\,cd} = W^{-1}_{ac} (W^{-1}_{bd})^*$ yields the exact Liouville intertwiner across all sectors:

1. **Discrete-to-Discrete (**$11 \leftarrow 11$**):**

   $$
   (\Lambda^{-1})_{11;\,11} = \vert{}N_R\vert{}^2 = \frac{1}{\vert{}\eta_{\mathrm{II}}'(z_R)\vert{}} = 1 + \mathcal{O}(\lambda^2). \tag{3.2}
   $$

2. **Discrete-to-Continuum Dressing (**$1\omega \leftarrow 11$** and **$\omega\omega' \leftarrow 11$**):**

   $$
   (\Lambda^{-1})_{1\omega;\,11} = \frac{\lambda N_R^* v(\omega)}{\eta^+(\omega)}, \qquad (\Lambda^{-1})_{\omega\omega';\,11} = \frac{\lambda^2 v^*(\omega) v(\omega')}{\eta^-(\omega)\eta^+(\omega')}. \tag{3.3}
   $$

   Notice that $(\Lambda^{-1})_{\omega\omega';\,11}$ is the **Breit–Wigner / Lorentzian energy distribution** of the decayed state in the continuum, peaked around $\omega \approx \omega' \approx \widetilde{\omega}_1$ with width $\gamma$!

3. **Continuum-to-Discrete Creation (**$11 \leftarrow 1\omega'$** and **$11 \leftarrow \omega\omega'$**):**

   $$
   (\Lambda^{-1})_{11;\,1\omega'} = \frac{\lambda \vert{}N_R\vert{}^2 v^*(\omega')}{\left[z_R^* - \omega'\right]_-}, \qquad (\Lambda^{-1})_{11;\,\omega\omega'} = \frac{\lambda^2 \vert{}N_R\vert{}^2 v(\omega) v^*(\omega')}{\left[z_R - \omega\right]_+ \left[z_R^* - \omega'\right]_-}. \tag{3.4}
   $$

4. **Continuum–Continuum (**$CC$**) Sector (**$\omega_1\omega_2 \leftarrow \omega_1'\omega_2'$**):**

   $$
   \begin{aligned}
   (\Lambda^{-1})_{\omega_1\omega_2;\,\omega_1'\omega_2'} &= \delta(\omega_1 - \omega_1')\delta(\omega_2 - \omega_2') + \delta(\omega_1 - \omega_1') \frac{\lambda^2 v(\omega_2) v^*(\omega_2')}{\eta^+(\omega_2)(\omega_2 - \omega_2' + i0)} \\
   &\quad + \delta(\omega_2 - \omega_2') \frac{\lambda^2 v^*(\omega_1) v(\omega_1')}{\eta^-(\omega_1)(\omega_1 - \omega_1' - i0)} + \frac{\lambda^4 v^*(\omega_1) v(\omega_1') v(\omega_2) v^*(\omega_2')}{\eta^-(\omega_1)\eta^+(\omega_2)(\omega_1 - \omega_1' - i0)(\omega_2 - \omega_2' + i0)}.
   \end{aligned} \tag{3.5}
   $$

## 4. Threshold Scaling Proof: Why $\alpha_V > -\frac{1}{4}$ Governs Finite Dissipation

We can now read off the exact threshold integrability law directly from the explicit matrix elements (3.3)–(3.5), reproducing Deliverable 2C's exponent law $\alpha_L = 2\alpha_V$ with complete microscopic transparency.

### 4.1 Asymptotic Tail of the Transformed State $\widetilde{\rho}(t) = \Lambda^{-1}\rho(t)$

Suppose the system starts in a smooth, Hardy-analytic initial state $\rho(0) \in \Phi_+$ (for example, the excited discrete state $\rho(0) = \vert{}1\rangle\langle 1\vert{}$ or a smooth wavepacket). By the intertwining relation $\widetilde{\rho}(t) = e^{-i\Theta t}\widetilde{\rho}(0)$ and (2.5), the transformed density matrix evolves as:

$$
\widetilde{\rho}_{11}(t) = e^{-\gamma t}\widetilde{\rho}_{11}(0), \qquad \widetilde{\rho}_{1\omega}(t) = e^{-i(z_R - \omega)t}\widetilde{\rho}_{1\omega}(0), \qquad \widetilde{\rho}_{\omega\omega'}(t) = e^{-i(\omega - \omega')t}\widetilde{\rho}_{\omega\omega'}(0). \tag{4.1}
$$

Look closely at the **off-diagonal continuum–continuum component** $\widetilde{\rho}_{\omega\omega'}(0) = (\Lambda^{-1}\rho(0))_{\omega\omega'}$ for $\rho(0) = \vert{}1\rangle\langle 1\vert{}$. From Eq. (3.3):

$$
\widetilde{\rho}_{\omega\omega'}(0) = (\Lambda^{-1})_{\omega\omega';\,11} = \frac{\lambda^2 v^*(\omega) v(\omega')}{\eta^-(\omega)\eta^+(\omega')}. \tag{4.2}
$$

As $\omega \downarrow 0$ and $\omega' \downarrow 0$ near the continuum threshold, $\eta^\pm(0) = -\omega_1 - \Sigma^\pm(0) \neq 0$ approaches a finite non-zero constant, while $v(\omega) \sim v_0 \omega^{\alpha_V}$ and $v(\omega') \sim v_0 (\omega')^{\alpha_V}$. Therefore:

$$
\widetilde{\rho}_{\omega\omega'}(0) \sim \frac{\lambda^2 \vert{}v_0\vert{}^2}{\vert{}\eta(0)\vert{}^2} \, \omega^{\alpha_V} (\omega')^{\alpha_V} \qquad (\omega, \omega' \downarrow 0), \tag{4.3}
$$

which exhibits the **exact two-slot threshold exponent** $\alpha_L = 2\alpha_V$!

### 4.2 Large-$t$ Decay of the $CC$-Sector Lyapunov Contribution $I_{CC}(t)$

In Prigogine's quadratic Lyapunov functional $\Omega(\rho(t)) = \|(I - \Pi_0)\widetilde{\rho}(t)\|_{\mathcal{B}_2}^2$, the $CC$-sector contribution paired against a smooth observable / rigged metric kernel $\mathcal{G}(\omega, \omega')$ behaves at large times $t \to \infty$ as:

$$
I_{CC}(t) = \iint_{[0,\infty)^2} \mathcal{G}(\omega, \omega')\, \bigl\vert{}\widetilde{\rho}_{\omega\omega'}(t)\bigr\vert{}^2 \, d\omega\,d\omega' \quad \text{or} \quad \operatorname{Re}\iint_{[0,\infty)^2} \mathcal{M}(\omega, \omega')\, e^{-i(\omega - \omega')t}\, \widetilde{\rho}_{\omega\omega'}(0) \, d\omega\,d\omega'. \tag{4.4}
$$

Rescaling $\omega = u/t$ and $\omega' = u'/t$ ($d\omega\,d\omega' = t^{-2}\,du\,du'$) in the oscillatory pairing (4.4) with $\widetilde{\rho}_{\omega\omega'}(0) \propto \omega^{\alpha_V}(\omega')^{\alpha_V}$ yields:

$$
I_{CC}(t) \sim \left( \frac{1}{t^{1 + \alpha_V}} \right)^2 \cdot C_{\alpha_V} = C_{\alpha_V}\, t^{-(2\alpha_V + 2)} \quad (\text{linear pairing}) \quad \text{and} \quad I_{CC}^{\mathrm{quad}}(t) \sim \widetilde{C}_{\alpha_V}\, t^{-(4\alpha_V + 2)} \quad (\text{quadratic } \vert{}\widetilde{\rho}_{\omega\omega'}\vert{}^2 \text{ pairing}). \tag{4.5}
$$

Integrability over $t \in [0,\infty)$ of the quadratic Lyapunov tail $I_{CC}^{\mathrm{quad}}(t) \sim \widetilde{C}_{\alpha_V} t^{-(4\alpha_V + 2)}$ holds if and only if:

$$
4\alpha_V + 2 > 1 \iff \alpha_V > -\frac{1}{4} \qquad \left(\alpha_L = 2\alpha_V > -\frac{1}{2}\right). \tag{4.6}
$$

At the borderline exponent $\alpha_V = -\frac{1}{2}$ (where $v(\omega) \sim v_0 \omega^{-1/2}$, which is precisely the Eisenstein cusp scaling on $\mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$), we have $4\alpha_V + 2 = 0$, so $I_{CC}^{\mathrm{quad}}(t) \to \widetilde{C}_{-1/2} > 0$ fails to decay and total dissipation diverges linearly!

## 5. Direct Structural Dictionary: Friedrichs $\Lambda^{-1}$ $\longleftrightarrow$ Mayer–Selberg Threshold Subtraction

With the explicit matrix elements (3.2)–(3.5) in hand, the analogy between the Friedrichs model and the Mayer–Selberg–Eisenstein transfer operator becomes an **exact operator-level correspondence**:

| Component | Controlled Friedrichs Model | Mayer–Selberg–Eisenstein Operator ($\mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$) | Exact Structural Role | 
| ----- | ----- | ----- | ----- | 
| **Threshold Coordinate** | $\omega \in [0,\infty)$ (continuum threshold at $\omega = 0$). | $\omega = \lambda - \frac{1}{4} = r^2 \in [0,\infty)$ (Laplacian threshold $\lambda = \frac{1}{4}$, $s = \frac{1}{2}$). | Parabolic / branch-cut origin governing long-time algebraic tails. | 
| **Bare Threshold Scaling** | $v(\omega) \sim v_0 \omega^{\alpha_V}$; at $\alpha_V = -\frac{1}{2}$, $(\Lambda^{-1})_{\omega\omega';\,11} \propto (\omega\omega')^{-1/2}$. | Eisenstein threshold density $J_{\mathrm{Eis}}(\omega) \sim c_0 \omega^{-1/2}$ ($\alpha_V = -\frac{1}{2}$, $\alpha_L = -1$). | Produces non-integrable $I_{CC}(t) \sim C$ and divergent total dissipation. | 
| **Discrete Resonance Poles** | Gamow poles $z_R = \widetilde{\omega}_1 - i\gamma/2$ isolated by $W^{-1}$ via $\langle\widetilde{\phi}_R \vert{} \omega'\rangle \propto [z_R - \omega']_+^{-1}$. | $+1$-parity scattering zeros $s_0 = \rho/2$ ($\vert{}s_0 - \frac{1}{2}\vert{} \ge \gamma_1/2 > 7.06$). | Isolated away from the threshold $\omega = 0$ ($s = \frac{1}{2}$). | 
| **Threshold Regularization** | Multiply $v(\omega)$ near $[0,\varepsilon)$ by $\chi_{\varepsilon,\delta}^{1/2}(\omega) \sim (\omega/\varepsilon)^{\delta/2}$ ($\delta > \frac{1}{4}$), shifting $\alpha_V^{\mathrm{sub}} = -\frac{1}{2} + \delta > -\frac{1}{4}$. | Multiply Eisenstein threshold density by $\chi_{\varepsilon,\delta}(\omega) \sim (\omega/\varepsilon)^\delta$ ($\mathcal{S}_{\varepsilon,\delta}$ / $\mathcal{S}_{\varepsilon,\delta}^{\mathrm{pin}}$). | Removes the $\omega^{-1/2}$ non-integrable singularity while keeping the Gamow / $\rho/2$ poles intact! | 

**Concrete Payoff for the Return to $\zeta(s)$:** In the Friedrichs model, the non-unitary transformation $\Lambda^{-1}$ separates the **discrete resonance sector** ($\vert{}\phi_R\rangle$, governed by $z_R$) from the **continuum threshold sector** ($\vert{}\psi_\omega^-\rangle$, governed by $\omega^{\alpha_V}$). Applying the threshold multiplier $\chi_{\varepsilon,\delta}(\omega)$ modifies only the threshold behavior of $v(\omega)$ on $[0,\varepsilon)$—shifting $\alpha_V = -\frac{1}{2} \mapsto -\frac{1}{2} + \delta > -\frac{1}{4}$ so that $(\Lambda^{-1})_{\omega\omega';\,11}$ becomes $L^1$-dissipative—while leaving the analytic pole structure at $z_R$ intact up to $\mathcal{O}(\varepsilon^{1/2})$ (or pinned identically under $(I - \Pi_R)\mathcal{S}_{\varepsilon,\delta}(I - \Pi_R)$). This proves in a completely solvable microscopic system why threshold subtraction ($\mathrm{TSA}'$) is the exact dynamical counterpart of Prigogine's subdynamics regularization.