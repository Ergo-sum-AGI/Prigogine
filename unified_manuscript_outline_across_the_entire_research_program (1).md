# Unified Manuscript Outline: Ruelle Transfer Operators, Prigogine Subdynamics, Threshold Regularization, and the Spectral Organization of Zeta Zeros

**Working Title:** *Spectral Relaxation, Threshold Regularization, and Microscopic Irreversibility: From Ruelle–Mayer Transfer Operators and Prigogine Subdynamics to the Riemann Zeta Function*

**Scope:** Complete synthesis of the research chain covering expanding circle and three-branch Markov affine maps (Route C), Liouville $CC$-sector dissipation bounds, the Threshold-Subtraction Axiom ($\mathrm{TSA}$ and $\mathrm{TSA}'$), the Harish–Chandra transfer and Rouché/divisor audit on $\mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$, explicit matrix elements of Prigogine's intertwiner $\Lambda^{-1}$ in the Friedrichs model, the return bridge to $\zeta(s)$, and the star-Hermitian inner product on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$.

## Part I: Foundational Architecture — Ruelle Transfer Operators, Prigogine Subdynamics, and Multi-Branch Dynamics

### Chapter 1: Central Question, Rigged Spaces, and the Transfer–Subdynamics Bridge

* **1.1** The central research question: common spectral formulation of dynamical complexity ($h_{KS}$, $\kappa$) and microscopic irreversibility ($\Lambda^{-1}$, Lyapunov dissipation $\Omega_t$).

* **1.2** Rigged test spaces, non-unitary similarity transformations $\Theta = \Lambda^{-1} L \Lambda$, and quadratic Lyapunov functionals $\Omega(\rho) = \Vert{}(I - \Pi_0)\Lambda^{-1}\rho\Vert{}^2$.

* **1.3** The three pillars of correspondence: (i) spectral mapping $\mu_k = e^{-i z_k \tau}$, (ii) dynamical entropy vs. entropy production, and (iii) emergence of macroscopic irreversibility from microscopic reversibility.

* **1.4** Roadmap of the manuscript and strict epistemic boundary separating well-posedness/regularization results from the Riemann Hypothesis.

### Chapter 2: Expanding Maps, Cumulant Generating Functions, and the $\kappa \le h_{KS}$ Bound

* **2.1** Benchmark discrete-gap construction on expanding maps (`Stages 1–3`, `Deliverables 2A–2B`): Ruelle–Pollicott resonances, pressure/cumulant function $\psi(q)$, and Lyapunov decay $\Omega_n \sim e^{-2\kappa n}$.

* **2.2** Three-branch piecewise-affine expanding maps (`Route C`): full-branch maps vs. proper primitive Markov subshifts ($M_{\mathrm{spiral}}$ with complex conjugate spiral eigenvalues $\lambda_\pm = \frac{1}{4} \pm i\frac{\sqrt{3}}{4}$).

* **2.3** Survival of $\Omega_n \sim e^{-2\kappa n}$ under complex subleading eigenvalues and oscillatory modulation on generic $L^2(\mu)$ states.

* **2.4** Cumulant convexity and curvature $\psi''(0) \ge 0$ (vanishing iff expansion rates $e_i = L_i/p_i$ are uniform on recurrent support) and universal verification of $\kappa \le h_{KS}$ across the simplex and all 512 irreducible $3\times 3$ Markov topologies.

## Part II: The Cusp Obstruction on $\mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$ and the Threshold-Subtraction Axiom ($\mathrm{TSA}$ / $\mathrm{TSA}'$)

### Chapter 3: Two-Slot Liouville Scaling and the Cusp Threshold No-Go (`Deliverable 2C`)

* **3.1** Geometry and spectral parameterization on $X = \mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$: $\lambda = s(1-s)$, unitary axis $s = \frac{1}{2} + ir$, threshold variable $\omega = \lambda - \frac{1}{4} = r^2$, and the non-compact cusp ($y \to \infty$).

* **3.2** Two-slot factorization of the Liouville $CC$-sector pairing ($\alpha_L = 2\alpha_V$) for form factor scaling $V(\omega) \sim v_0 \omega^{\alpha_V}$ as $\omega \downarrow 0$.

* **3.3** Large-$t$ dissipation law $I_{CC}(t) \sim C_{\alpha_V} t^{-(4\alpha_V + 2)}$ and the integrability threshold $\int_0^\infty I_{CC}(t)\,dt < \infty \iff \alpha_V > -\frac{1}{4}$ ($\alpha_L > -\frac{1}{2}$).

* **3.4** The unsubtracted Eisenstein cusp no-go ($\alpha_V = -\frac{1}{2}$, $\alpha_L = -1$): persistent tail $I_{CC}(t) \sim C$ and linearly divergent total dissipation $\int^T I_{CC}(t)\,dt \sim C T$ (an RH-independent dynamical/thermodynamic obstruction).

### Chapter 4: The Threshold-Subtraction Axiom ($\mathrm{TSA}$) and Partial Patterson–Selberg Cutoff (`Deliverables 2D–2F`, `Task 3D`)

* **4.1** Statement of $\mathrm{TSA}$ (`§14.B.8`): $\mathrm{PSL}(2,\mathbb{Z})$-invariance, parity commutation $[\mathcal{S}, \mathcal{P}] = 0$, and conditions (i)–(iii) for $\mathcal{L}_s^{\mathrm{sub}} = \mathcal{L}_s - \mathcal{S}$ on $\mathcal{D}_X$.

* **4.2** Constructive specification of the partial cutoff $\chi_{\varepsilon,\delta}(\omega)$ acting on the threshold density of states ($\chi_{\varepsilon,\delta}(\omega) = 1$ for $\omega \ge \varepsilon$ and $(\omega/\varepsilon)^\delta \eta_\varepsilon(\omega)$ on $[0,\varepsilon)$ with $\delta > \frac{1}{4}$).

* **4.3** Audit of failure modes: over-subtraction, automorphy breaking, and domain restriction.

* **4.4** Decomposition of Condition (iii) into sub-problems `(iii-c)` (holomorphy of transferred cutoff), `(iii-a)` (trace/determinant correction), and `(iii-b)` (divisor preservation at $s = \rho/2$), with coordinate-dependent window $\delta \in \left(\frac{1}{4}, \delta_{\max}(\varepsilon,\gamma)\right)$.

## Part III: Explicit Execution of Condition (iii) on the Mayer–Selberg Operator (`Tasks 3G–3J`)

### Chapter 5: Harish–Chandra Transfer and Effective Exponent Mapping (`Task 3G`, `Task 3H`)

* **5.1** Modular scattering coefficient $\varphi(s)$ and near-threshold kernel scaling $K(s,\omega) \sim c_K(s)\,\omega^{-1/2}$ as $\omega \downarrow 0$ ($\Gamma(ir) \sim (ir)^{-1}$, $dr = \frac{d\omega}{2\sqrt{\omega}}$).

* **5.2** Effective exponent shift $\delta' = \delta - \frac{1}{2}$ and explicit $(\varepsilon, \gamma)$ sensitivity as $\varepsilon \to 0^+$ and $\gamma = \operatorname{Im}\rho$ varies.

* **5.3** Strip holomorphy vs. pole structure of $K(s,\omega)$ and separation of derived bounds from deferred determinant/divisor steps.

### Chapter 6: Trace Correction $\Delta_{\varepsilon,\delta}(s)$, Determinant Factor, and Divisor Audit (`Task 3I`, `Task 3J`)

* **6.1** Explicit rescaled trace correction $\Delta_{\varepsilon,\delta}(s) = \varepsilon^{1/2}\frac{2\delta}{\delta + \frac{1}{2}} c_{\mathrm{tr}}(s) + \mathcal{O}(\varepsilon^{3/2})$ and Fredholm determinant factor $\exp(\widetilde{\Delta}_{\varepsilon,\delta}(s))$.

* **6.2** Classification into Meaning 1 (zero-free entire factor), Meaning 2 (bounded modified trace perturbation), and Meaning 3 (pole/divisor obstruction).

* **6.3** Holomorphy of $c_{\mathrm{tr}}(s) \propto \left(s - \frac{1}{2}\right)^{-2}$ on isolating disks $D_\rho$ around $s_0 = \rho/2$ ($\vert{}s_0 - \frac{1}{2}\vert{} \ge \gamma_1/2 > 7.06$, $\sup_{D_\rho}\vert{}c_{\mathrm{tr}}\vert{} = \mathcal{O}(\gamma^{-2})$) and Rouché zero-multiplicity bound $\varepsilon^{1/2}\frac{2\delta}{\delta + \frac{1}{2}} C_{\mathrm{tr}}(\gamma) < \ln 2$.

* **6.4** Exact zero pinning vs. $\mathcal{O}(\varepsilon^{1/2})$ displacement, leading to the resonant-orthogonalized pinning operator $\mathcal{S}_{\varepsilon,\delta}^{\mathrm{pin}} = (I - \Pi_{\mathrm{res}})\mathcal{S}_{\varepsilon,\delta}(I - \Pi_{\mathrm{res}})$ ($\mathrm{TSA}'$) and the Final Conditional Theorem on $\mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}$.

## Part IV: The Controlled Friedrichs Laboratory and Explicit $\Lambda^{-1}$ Matrix Elements

### Chapter 7: Hamiltonian, Liouville Spectrum, and Stroboscopic Ruelle Transfer Operator

* **7.1** Friedrichs Hamiltonian $H = H_0 + V$ on $\mathbb{C}\vert{}1\rangle \oplus L^2([0,\infty), d\omega)$, self-energy $\Sigma(z)$, and Gamow pole $z_R = \widetilde{\omega}_1 - i\gamma/2$.

* **7.2** Liouvillian decomposition across $P$ and $Q$ sectors, subdynamics projectors $\{\Pi_\nu\}$, and non-unitary intertwiner $\Theta = \Lambda^{-1} L \Lambda$.

* **7.3** Stroboscopic Ruelle-type transfer operator $\widetilde{\mathcal{L}}_\tau$ (via scattering transition kernels and Cayley frequency-shift compactification) and exact resonance mapping $\mu_k = e^{-i z_k \tau}$.

* **7.4** Recovery of entropy production and Lyapunov dissipation: exponential Gamow decay vs. algebraic threshold tail ($t^{-(4\alpha_V + 3)}$ in $-\dot{\Omega}_{CC}(t)$) and the distinction between radiative decay ($h_{KS} = 0$) and hyperbolic chaos ($h_{KS} > 0$).

### Chapter 8: Explicit Matrix Elements of $\Lambda^{-1}$ Across All Liouville Sectors

* **8.1** $(C, D)$ dressing operators, metric $A = (I_P + DC)^{-1}$, and single-particle biorthogonal factorization $\Lambda^{-1}\rho = W^{-1}\rho(W^{-1})^\dagger$ on the Gamow–scattering basis $\{\vert{}\phi_R\rangle, \vert{}\psi_\omega^-\rangle\}$.

* **8.2** Closed-form matrix elements $W^{-1}_{ac}$ and $(\Lambda^{-1})_{ab;\,cd}$ across discrete ($11$), discrete–continuum ($1\omega, \omega 1$), and continuum–continuum ($\omega_1\omega_2 \leftarrow \omega_1'\omega_2'$) sectors.

* **8.3** Direct derivation of $\alpha_L = 2\alpha_V$ and finite dissipation iff $\alpha_V > -\frac{1}{4}$ from $(\Lambda^{-1})_{\omega\omega';\,11} \propto v^*(\omega)v(\omega')$.

* **8.4** Exact operator dictionary mapping Friedrichs $\Lambda^{-1}$ and $\chi_{\varepsilon,\delta}^{1/2}(\omega)$ onto the Mayer–Selberg cusp regularization.

## Part V: Return Bridge to $\zeta(s)$, Star-Hermitian Metric on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$, and Open Frontiers

### Chapter 9: The Arithmetic Intertwiner $\Lambda_{\mathrm{Sel};\varepsilon,\delta}^{-1}$ and Spectral Organization of Zeta Zeros

* **9.1** Construction of $\Lambda_{\mathrm{Sel};\varepsilon,\delta}^{-1}$ on the $+1$-parity space $\mathcal{D}_X^+$ combining resonant modes at $s_\rho = \rho/2$ with $\chi_{\varepsilon,\delta}^{1/2}(\omega)$-regularized Eisenstein waves.

* **9.2** Coexistence of hyperbolic periodic-orbit chaos ($h_{KS} > 0$) and regularized parabolic cusp dissipation ($\alpha_V^{\mathrm{sub}} > -\frac{1}{4}$) in the statistical organization of non-trivial zeros $\rho$.

### Chapter 10: Star-Hermitian Inner Product on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$ and Equivalence to Weil Positivity

* **10.1** Unified Mayer parameter $s = \rho/2$, critical-line reflection $s \mapsto \frac{1}{2} - s^*$ ($\rho \mapsto 1 - \bar{\rho}$), and decomposition of the antilinear star-involution $\mathcal{J}_* = \mathcal{C} \circ \mathcal{S}_{\mathrm{scat}}$ from the $\mathbb{C}$-linear scattering reflection $\mathcal{S}_{\mathrm{scat}}$ ($s \mapsto \frac{1}{2} - s$) and pointwise conjugation $\mathcal{C}$ ($s \mapsto s^*$).

* **10.2** Explicit derivation of $\langle\langle f, g \rangle\rangle_* = \sum_{\zeta(\rho)=0} m_\rho \overline{c_{1-\bar{\rho}}(f)}\,c_\rho(g)$ on $\Pi_{\mathrm{res}}\mathcal{D}_X^+$ from the Riesz projector, dual basis, and intertwiner $W_{\mathrm{Sel};\varepsilon,\delta}^{-1}$, including the symmetric weight condition $m_{1-\bar{\rho}} = m_\rho > 0$ and quartet phase gauge $\alpha_{1-\bar{\rho}} = \overline{\alpha_\rho}$.

* **10.3** Conditional equivalence of positive-definiteness $\langle\langle f, f \rangle\rangle_* > 0$ on $\Pi_{\mathrm{res}}\mathcal{D}_X^+ \setminus \{0\}$ with $\operatorname{Re}\rho = \frac{1}{2}$ (RH), and Lorentzian $(+1,-1)$ signature $G_\rho = \begin{psmallmatrix} 0 & m_\rho \\ m_\rho & 0 \end{psmallmatrix}$ of off-line zero quartets.

* **10.4** Translation to Weil positivity and why positive-definiteness of $\langle\langle \cdot, \cdot \rangle\rangle_*$ remains a conditional algebraic/spectral equivalence rather than an unconditional proof of RH.