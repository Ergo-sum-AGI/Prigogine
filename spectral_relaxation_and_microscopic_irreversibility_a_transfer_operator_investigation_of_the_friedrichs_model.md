# Spectral Relaxation and Microscopic Irreversibility: A Transfer-Operator Investigation of the Friedrichs Model

**Status:** Controlled Microscopic Experiment & Spectral Bridge (Pre-Zeta Synthesis)

**Purpose:** Reconstruct the full Hamiltonian and Liouville spectrum of the Friedrichs model, formulate Prigogine's non-unitary intertwiner $\Lambda^{-1}$ and its structural assumptions, construct a stroboscopic Ruelle-type transfer operator $\widetilde{\mathcal{L}}_\tau$ on the exact same microscopic equations, compare their spectra, and determine how microscopic entropy production and Lyapunov dissipation are recovered from spectral quantities before returning to the Riemann zeta function.

## 1. Complete Hamiltonian and Liouville Formulation

### 1.1 Single-Particle Hilbert Space and Friedrichs Hamiltonian

Let the single-particle Hilbert space be $\mathcal{H}_1 = \mathbb{C}\vert{}1\rangle \oplus L^2([\omega_0, \infty), d\omega)$, where $\vert{}1\rangle$ is a normalized discrete state ($\langle 1 \vert{} 1 \rangle = 1$) and $\{\vert{}\omega\rangle\}_{\omega \ge \omega_0}$ is a generalized continuous-spectrum basis ($\langle \omega \vert{} \omega' \rangle = \delta(\omega - \omega')$, $\langle 1 \vert{} \omega \rangle = 0$). Without loss of generality, set the continuum threshold at $\omega_0 = 0$.

The unperturbed Hamiltonian $H_0$ and rank-two interaction $V$ are:

$$
H_0 = \omega_1 \vert{}1\rangle\langle 1\vert{} + \int_0^\infty \omega \, \vert{}\omega\rangle\langle \omega\vert{} \, d\omega, \tag{1.1}
$$

$$
V = \lambda \int_0^\infty \bigl( v(\omega) \vert{}1\rangle\langle \omega\vert{} + v^*(\omega) \vert{}\omega\rangle\langle 1\vert{} \bigr) d\omega, \tag{1.2}
$$

where $\omega_1 > 0$ is the bare discrete energy, $\lambda \in \mathbb{R}$ is the coupling constant, and $v(\omega) \in L^2([0,\infty))$ is a smooth form factor satisfying the threshold scaling $v(\omega) \sim v_0 \omega^{\alpha_V}$ as $\omega \downarrow 0$ with $\alpha_V > -\frac{1}{2}$ (so $\int_0^\infty \vert{}v(\omega)\vert{}^2 d\omega < \infty$). The full Hamiltonian is $H = H_0 + V$.

### 1.2 Liouvillian Formulation on Density Operators

On the space of Hilbert–Schmidt operators $\mathcal{B}_2(\mathcal{H}_1)$ (extended to a rigged Liouville space $\Phi \subset \mathcal{B}_2(\mathcal{H}_1) \subset \Phi^\times$), the von Neumann equation $i\partial_t \rho = [H, \rho] = L\rho$ is governed by the Liouvillian superoperator $L = L_0 + L_V$:

$$
L_0 \rho = [H_0, \rho], \qquad L_V \rho = [V, \rho]. \tag{1.3}
$$

Decomposing $\mathcal{B}_2(\mathcal{H}_1)$ into Prigogine's vacuum ($P$) and correlation ($Q$) subspaces:

* **Vacuum / Diagonal subspace ($P$-sector):** spanned by $\vert{}1\rangle\langle 1\vert{}$ and $\vert{}\omega\rangle\langle \omega\vert{}$ (eigenvalue $0$ of $L_0$),

* **Correlation / Off-diagonal subspace ($Q$-sector):**

  * discrete–continuum sectors $\vert{}1\rangle\langle\omega\vert{}$ (eigenvalue $\omega_1 - \omega$ of $L_0$) and $\vert{}\omega\rangle\langle 1\vert{}$ (eigenvalue $\omega - \omega_1$),

  * continuum–continuum ($CC$) sector $\vert{}\omega\rangle\langle\omega'\vert{}$ (eigenvalue $\omega - \omega'$ of $L_0$).

In the correlation basis $\{\vert{}1\rangle\langle 1\vert{}, \vert{}\omega\rangle\langle\omega\vert{}, \vert{}1\rangle\langle\omega\vert{}, \vert{}\omega\rangle\langle 1\vert{}, \vert{}\omega\rangle\langle\omega'\vert{}\}$, $L_V$ couples diagonal populations to discrete–continuum coherences at $\mathcal{O}(\lambda)$, and couples discrete–continuum coherences to the $CC$-sector $\vert{}\omega\rangle\langle\omega'\vert{}$ at $\mathcal{O}(\lambda)$ (yielding $\mathcal{O}(\lambda^2)$ transitions across $P \leftrightarrow Q$).

## 2. Spectral Decomposition and Resolvent

### 2.1 Single-Particle Resolvent and Self-Energy

Let $G(z) = (z - H)^{-1}$ for $z \in \mathbb{C} \setminus \mathbb{R}$. By Schur complement / Feshbach projection onto $\vert{}1\rangle$, the discrete matrix element is:

$$
\langle 1 \vert{} G(z) \vert{} 1 \rangle = \frac{1}{\eta(z)}, \qquad \eta(z) := z - \omega_1 - \Sigma(z), \tag{2.1}
$$

where the self-energy $\Sigma(z)$ is the Cauchy–Stieltjes integral:

$$
\Sigma(z) = \lambda^2 \int_0^\infty \frac{\vert{}v(\omega)\vert{}^2}{z - \omega} \, d\omega. \tag{2.2}
$$

Across the branch cut $[0,\infty)$, the boundary values $\Sigma^\pm(\omega) = \Sigma(\omega \pm i0)$ satisfy:

$$
\Sigma^\pm(\omega) = \lambda^2 \mathcal{P}\!\int_0^\infty \frac{\vert{}v(\omega')\vert{}^2}{\omega - \omega'} \, d\omega' \mp i\pi \lambda^2 \vert{}v(\omega)\vert{}^2. \tag{2.3}
$$

For sufficiently small $\lambda^2$ and $\omega_1 > 0$, $\eta(z)$ has **no real zeros** on $(-\infty, 0)$: the discrete state dissolves into the continuum, leaving purely continuous spectrum $\sigma(H) = [0,\infty)$ with distorted incoming/outgoing scattering eigenstates:

$$
\vert{}\psi_\omega^\pm\rangle = \vert{}\omega\rangle + \frac{\lambda v(\omega)}{\eta^\pm(\omega)} \left( \vert{}1\rangle + \lambda \int_0^\infty \frac{v^*(\omega')}{\omega - \omega' \pm i0} \vert{}\omega'\rangle \, d\omega' \right). \tag{2.4}
$$

### 2.2 Complex Resonance Pole and Liouville Resolvent

If $\vert{}v(\omega)\vert{}^2$ admits analytic continuation across $[0,\infty)$ into the lower half-plane ($\operatorname{Im} z < 0$), the analytically continued dispersion function $\eta_{\mathrm{II}}(z)$ acquires a **Gamow resonance pole** at:

$$
z_R = \widetilde{\omega}_1 - i \frac{\gamma}{2}, \qquad \gamma = 2\pi \lambda^2 \vert{}v(\widetilde{\omega}_1)\vert{}^2 + \mathcal{O}(\lambda^4) > 0. \tag{2.5}
$$

In the Liouville space, the resolvent $\mathcal{R}(z) = (z - L)^{-1}$ is expressed via convolution of single-particle resolvents:

$$
\mathcal{R}(z) = \frac{1}{2\pi i} \oint_\Gamma G(\zeta) \odot G(\zeta - z) \, d\zeta, \tag{2.6}
$$

where $(A \odot B)\rho := A \rho B$. Deforming the contour onto the second Riemann sheet exposes the **Liouville resonance spectrum**:

* $z_0 = 0$ (invariant equilibrium / stationary states),

* $z_{1\pm} = \pm \widetilde{\omega}_1 - i \frac{\gamma}{2}$ (decaying discrete–continuum coherences),

* $z_{11} = -i\gamma$ (exponential population relaxation of the unstable state at rate $\gamma$),

* continuous branches along $\mathbb{R} - i0$ (and branch-point threshold cuts starting at $z = 0$ and $z = \pm \widetilde{\omega}_1 - i\gamma/2$).

## 3. Prigogine's Non-Unitary Transformation and Its Assumptions

### 3.1 Subdynamics Projectors and the $\Lambda$ Intertwiner

Prigogine's subdynamics formalism constructs a complete set of non-orthogonal, star-Hermitian projectors $\{\Pi_\nu\}$ ($\Pi_\nu^2 = \Pi_\nu$, $\Pi_\nu \Pi_\mu = \delta_{\nu\mu}\Pi_\nu$, $\sum_\nu \Pi_\nu = I$, $\Pi_\nu^* = \Pi_\nu$ under Liouville star-conjugation $A^*(z) = [A(-z^*)]^\dagger$) isolating each spectral sector $\nu$ (specifically $\Pi_0$ for the collisional/equilibrium subdynamics and $\Pi_R$ for the resonance sector).

On a rigged Liouville space $\Phi \subset \mathcal{B}_2(\mathcal{H}_1) \subset \Phi^\times$, Prigogine defines an invertible, **non-unitary similarity transformation** $\Lambda$ intertwining the exact dynamics $L$ with a dissipative Markovian generator $\Theta$:

$$
\Theta = \Lambda^{-1} L \Lambda, \qquad e^{-iLt} = \Lambda e^{-i\Theta t} \Lambda^{-1}, \tag{3.1}
$$

such that in the transformed representation $\widetilde{\rho} = \Lambda^{-1}\rho$:

1. The vacuum subdynamics $\Pi_0 \Theta \Pi_0 = i \Psi(0)$ reproduces the Pauli/Master collision operator with strictly negative semi-definite spectrum;

2. The quadratic functional

   $$
   \Omega(\rho) := \bigl\Vert{} (I - \Pi_0) \Lambda^{-1} \rho \bigr\Vert{}_{\mathcal{B}_2}^2 \tag{3.2}
   $$

   is a strict **microscopic Lyapunov functional** ($\Omega(\rho(t)) \ge 0$, $\frac{d}{dt}\Omega(\rho(t)) \le 0$ for $t > 0$), breaking time-reversal symmetry by selecting the forward semigroup $t \ge 0$ (where $\Lambda^{-1}$ is bounded on $\Phi_+$ while unbounded on $\Phi_-$).

### 3.2 Explicit Structural Assumptions Required for $\Lambda^{-1}$

For $\Lambda^{-1}$ and $\Omega(\rho(t))$ to exist with **finite total dissipation** $\int_0^\infty \vert{}\dot{\Omega}(t)\vert{}\,dt < \infty$, four concrete assumptions are required:

1. **Analyticity of the Form Factor:** $\vert{}v(\omega)\vert{}^2$ extends meromorphically/analytically into a strip below $[0,\infty)$ containing $z_R = \widetilde{\omega}_1 - i\gamma/2$ (Hardy-class test space $\Phi_+ = \mathcal{H}_-^2 \otimes \mathcal{H}_+^2$).

2. **Absence of Bound States ($\eta(z) \neq 0$ for $z < 0$):** Ensures $\Pi_0$ contains no oscillatory discrete–discrete bound-state coherences.

3. **Weak-Coupling Pole Isolation:** $\lambda^2$ is small enough that $z_R$ remains separated from the branch cut $[0,\infty)$ ($\gamma / 2 \ll \widetilde{\omega}_1$).

4. **Threshold Integrability ($\alpha_V > -\frac{1}{4}$):** As established in Deliverable 2C, the $CC$-sector pairing $I_{CC}(t) \sim C_{\alpha_V} t^{-(4\alpha_V + 2)}$ is integrable over $t \in [0,\infty)$ if and only if $\alpha_V > -\frac{1}{4}$. At the borderline $\alpha_V = -\frac{1}{2}$ (Eisenstein/cusp scaling), $\Lambda^{-1}$ fails to produce finite integrated dissipation without threshold subtraction.

## 4. Proposed Transfer-Operator Construction for the Friedrichs Model

To construct a Ruelle-type transfer operator on the *same* microscopic Friedrichs equations, we pass from the continuous-time Liouville flow $e^{-iLt}$ to a **stroboscopic Poincaré / resolvent-weighted transfer map** on the energy-frequency manifold $[0,\infty)$ (or its compactified Cayley image).

### 4.1 Energy-Space Markov / Ruelle Kernel via Stroboscopic Transition Amplitude

Consider the exact single-particle unitary evolution $U(\tau) = e^{-iH\tau}$ for fixed time step $\tau > 0$. On diagonal / coarse-grained energy densities $f(\omega)$ supported on $\omega \in [0,\infty)$, define the **Friedrichs–Ruelle transfer operator** $\mathcal{L}_\tau$ by:

$$
(\mathcal{L}_\tau f)(\omega) := \int_0^\infty K_\tau(\omega, \omega') f(\omega') \, d\omega' + w_1(\omega; \tau) f_1, \tag{4.1}
$$

where the continuum–continuum transition kernel is given by the squared scattering matrix element:

$$
K_\tau(\omega, \omega') := \bigl\vert{} \langle \omega \vert{} e^{-iH\tau} \vert{} \omega' \rangle \bigr\vert{}^2, \tag{4.2}
$$

and the discrete-state feeding term is $w_1(\omega; \tau) := \vert{}\langle \omega \vert{} e^{-iH\tau} \vert{} 1 \rangle\vert{}^2$, paired with the discrete survival probability $p_{11}(\tau) := \vert{}\langle 1 \vert{} e^{-iH\tau} \vert{} 1 \rangle\vert{}^2$.

Using the exact Lippmann–Schwinger representation $\vert{}\omega\rangle = \int_0^\infty \langle \psi_{\omega''}^- \vert{} \omega \rangle \vert{}\psi_{\omega''}^-\rangle \, d\omega''$, the kernel splits into a singular ballistic (free-streaming) delta component and a smooth, rank-structured resonance-scattering kernel:

$$
K_\tau(\omega, \omega') = \delta(\omega - \omega') + \lambda^2 \mathcal{K}_{\tau,\mathrm{scatt}}(\omega, \omega'), \tag{4.3}
$$

where for $\tau > 0$ and Hardy-analytic test functions $f \in \mathcal{H}_+^2([0,\infty))$, contour deformation through $z_R = \widetilde{\omega}_1 - i\gamma/2$ yields the pole-dominated decay:

$$
p_{11}(\tau) = e^{-\gamma \tau} + \mathcal{O}(\lambda^2 \tau^{-(2\alpha_V + 2)}), \qquad w_1(\omega; \tau) = \frac{\lambda^2 \vert{}v(\omega)\vert{}^2}{\vert{}\eta^+(\omega)\vert{}^2} \bigl(1 - 2\operatorname{Re}[e^{-i(\omega - z_R)\tau}] + e^{-\gamma\tau}\bigr) + \text{branch}. \tag{4.4}
$$

### 4.2 Compactified Cayley-Shift Representation (True Expanding-Branch Analogue)

Because $K_\tau(\omega, \omega')$ retains $\delta(\omega - \omega')$ on $L^1([0,\infty))$ (reflecting conservation of energy on continuous shells), $\mathcal{L}_\tau$ is only quasi-compact after **removing the ballistic $\delta(\omega - \omega')$ identity** or passing to the **frequency-difference / correlation coordinate** $\nu = \omega - \omega' \in \mathbb{R}$.

Specifically, on correlation profiles $g(\nu) = \int_0^\infty \rho(\omega + \nu/2, \omega - \nu/2)\,d\omega$ in the $Q$-sector, the free Liouvillian acts as multiplication by $e^{-i\nu \tau}$, while the interaction induces transitions across $\nu$ via the Cauchy kernel $(\nu \pm i0)^{-1}$. Under the Cayley map $x = \frac{1}{\pi}\arctan(\nu / \gamma_0) + \frac{1}{2} \in (0,1)$ (which maps $\mathbb{R}$ onto $(0,1)$ and sends $\nu = \pm \infty$ to the parabolic endpoints $0, 1$), the stroboscopic correlation evolution defines a **Ruelle-type integral transfer operator** on analytic functions on the disk $D_\rho \supset [0,1]$:

$$
(\widetilde{\mathcal{L}}_\tau g)(x) = \int_0^1 \mathcal{M}_\tau(x, y) g(y) \, dy, \tag{4.5}
$$

with a trace-class / nuclear kernel $\mathcal{M}_\tau(x, y)$ on Hardy/Bergman spaces whenever $v(\omega)$ is analytic across $[0,\infty)$.

## 5. Rigorous Comparison of Their Spectra

Comparing the Liouville–Prigogine spectrum $\sigma(\Theta)$ (on $\Phi_+$) with the stroboscopic Friedrichs–Ruelle transfer spectrum $\sigma(\widetilde{\mathcal{L}}_\tau)$ reveals a sharp **structural correspondence** alongside two critical **obstructions**:

| Spectral Feature | Prigogine Generator $\Theta = \Lambda^{-1} L \Lambda$ | Stroboscopic Transfer Operator $\widetilde{\mathcal{L}}_\tau$ | Correspondence Status |
| :--- | :--- | :--- | :--- |
| **Invariant / Equilibrium Mode** | Eigenvalue $0$ ($\Pi_0$ subspace: stationary microcanonical densities $\delta(H - E)$). | Eigenvalue $\mu_0 = 1 = e^{-i(0)\tau}$ (invariant shell measures). | **Exact match** ($\mu_0 = e^{-i z_0 \tau}$). |
| **Leading Resonance Decay** | Eigenvalues $z_{1\pm} = \pm \widetilde{\omega}_1 - i\gamma/2$ (coherences) and $z_{11} = -i\gamma$ (population). | Subleading Ruelle–Pollicott resonances $\mu_{1\pm} = e^{\mp i\widetilde{\omega}_1 \tau - \gamma\tau/2}$ and $\mu_{11} = e^{-\gamma\tau}$. | **Exact spectral mapping** ($\mu_k = e^{-i z_k \tau}$) on Hardy test spaces. |
| **Essential / Continuous Spectrum** | Continuous spectrum along $\mathbb{R} - i0$ (neutral $CC$ phase oscillations $e^{-i(\omega-\omega')t}$). | Unit-circle essential spectrum $\{\vert{}\mu\vert{} = 1\}$ on $L^2$, pushed inside $\{\vert{}\mu\vert{} < 1\}$ only on Hardy spaces $\Phi_+$. | **Requires identical Hardy rigging** ($\Phi_+$); neither operator is quasi-compact on $L^2$. |
| **Threshold Branch Cut ($\omega = 0$)** | Branch point at $z = 0$ producing algebraic tail $t^{-(4\alpha_V + 2)}$ in $I_{CC}(t)$. | Accumulation of continuous spectrum at $\mu = 1$ (intermittent / parabolic fixed-point behavior at $x \in \{0,1\}$). | **Exact structural equivalence:** the quantum threshold $\omega = 0$ is the direct analogue of a **parabolic (Manneville–Pomeau) fixed point** in Ruelle dynamics. |

**Core Mathematical Verdict on Spectral Correspondence:** On the Hardy-rigged space $\Phi_+$, the discrete Ruelle–Pollicott eigenvalues of $\widetilde{\mathcal{L}}_\tau$ and the complex Liouville eigenvalues of $\Theta$ are in **exact exponential correspondence** $\mu_k = e^{-i z_k \tau}$. However, unlike uniformly hyperbolic chaotic maps (which have a strict spectral gap $\vert{}\mu_1\vert{} < 1$), the Friedrichs transfer operator possesses a **parabolic neutral point at $\mu = 1$** generated by the continuum threshold $\omega = 0$. Consequently, $\Lambda^{-1}$ and $\widetilde{\mathcal{L}}_\tau$ agree on the resonance poles, while the threshold $\omega = 0$ governs the sub-exponential algebraic tail.

## 6. Recovery of Entropy Production from Spectral Quantities

We now test whether microscopic entropy production (or Lyapunov dissipation) can be recovered from the spectral invariants of $\widetilde{\mathcal{L}}_\tau$ and $\Theta$:

1. **Exponential Resonance Regime (Intermediate Times $\widetilde{\omega}_1^{-1} \ll t \ll t_{\mathrm{tail}}$):**

   * The discrete state's survival probability decays as $p_{11}(t) \sim e^{-\gamma t}$, where $\gamma = -2\ln\vert{}\mu_{1\pm}\vert{}/\tau = -\ln\vert{}\mu_{11}\vert{}/\tau$ is the **leading Ruelle spectral gap** of the discrete sector.

   * For a coarse-grained two-channel partition (discrete state $1$ vs. continuum $C$), the Shannon/von Neumann mixing entropy $S_{\mathrm{cg}}(t) = -p_{11}(t)\ln p_{11}(t) - (1-p_{11}(t))\ln(1-p_{11}(t))$ satisfies:

     $$
     \dot{S}_{\mathrm{cg}}(t) = \gamma e^{-\gamma t} \ln\!\left(\frac{1 - e^{-\gamma t}}{e^{-\gamma t}}\right) \sim \gamma^2 t e^{-\gamma t}, \tag{6.1}
     $$

     and Prigogine's quadratic Lyapunov functional satisfies:

     $$
     \Omega(t) \sim c_1 e^{-\gamma t} + c_2 e^{-2\gamma t}, \qquad -\dot{\Omega}(t) \ge 0. \tag{6.2}
     $$

   * **Distinction from Chaotic Maps:** In uniformly hyperbolic Ruelle systems (Deliverables 2A–2B), $\kappa = -\ln\vert{}\mu_1\vert{} \le h_{KS}$, and $h_{KS}$ is positive because trajectories stretch phase space exponentially. In the single-particle Friedrichs model, the Hamiltonian dynamics is **integrable** ($h_{KS} = 0$ in the classical/dynamical sense): the spectral gap $\gamma > 0$ measures **radiative decay / phase-space dispersion into an infinite reservoir**, not chaotic trajectory folding.

2. **Asymptotic Threshold Regime ($t \to \infty$):**

   * Because $\mu = 1$ is embedded in the continuous threshold branch ($\omega = 0$), the asymptotic dissipation rate is **not** controlled by the Gamow pole $\gamma$, but by the **threshold exponent $\alpha_V$**:

     $$
     -\dot{\Omega}_{CC}(t) \sim \widetilde{C}_{\alpha_V} t^{-(4\alpha_V + 3)}, \qquad \int_0^\infty \vert{}\dot{\Omega}(t)\vert{}\,dt < \infty \iff \alpha_V > -\frac{1}{4}. \tag{6.3}
     $$

   * Thus, **spectral eigenvalues alone ($\gamma$) do not determine total entropy production** unless supplemented by the **threshold spectral-measure exponent $\alpha_V$** (the local density of states near $\mu = 1$).

3. **Synthesis for the Next Step (Return to $\zeta(s)$):**

   The Friedrichs experiment isolates the exact structural bridge needed when returning to the Riemann zeta function:

   * A viable spectral model of $\zeta(s)$ cannot be purely hyperbolic (which gives a strict gap and no continuous scattering tail) nor purely free-threshold (which gives $\alpha_V = -\frac{1}{2}$ and infinite dissipation).

   * Instead, it must combine **hyperbolic mixing** ($h_{KS} > 0$, generating discrete Ruelle–Pollicott resonances) with a **regularized parabolic threshold** ($\alpha_V^{\mathrm{sub}} > -\frac{1}{4}$), where Prigogine's $\Lambda^{-1}$ intertwiner acts as the **scattering-to-resonance similarity map** removing the non-integrable threshold singularity while preserving the discrete resonance poles.