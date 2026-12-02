# Deliverable 2I / Task 3I — Explicit Trace Correction $\Delta_{\varepsilon,\delta}(s)$, Fredholm Determinant Structure, and Divisor-Perturbation Criterion

**Status:** Explicit Computational Execution (Step 3 / Sub-problem (iii-a), Coupled to Steps 1–2 and Setting Up Step 4 / (iii-b))

**Builds on:**
* `deliverable_2h_task3h_explicit_harish_chandra_calculation.md` (Near-threshold kernel scaling $K(s,\omega) \sim c_K(s)\,\omega^{-1/2}$ and effective exponent $\delta' = \delta - \frac{1}{2}$)
* `task_3g_harish_chandra_transfer_and_divisor_audit.md` (Coupled ordering of Steps 1–4)
* `deliverable_2f_task3d_condition_iii_subproblems.md` (Trace-pairing definition of $\mathcal{S}_{\varepsilon,\delta}$ and $\delta_{\max}(\varepsilon,\gamma)$ window)
* `deliverable_2e_patterson_selberg_constructive_spec.md` (Partial threshold cutoff $\chi_{\varepsilon,\delta}(\omega)$)
* `broader_program_stage3_task3a_mayer_parity_decomposition.md` ($\pm 1$ parity decomposition of $Z_{\mathrm{Sel}}(s)$)

**Purpose:** Compute the explicit trace correction $\Delta_{\varepsilon,\delta}(s)$ introduced by $\mathcal{L}_s^{\mathrm{sub}} = \mathcal{L}_s - \mathcal{S}_{\varepsilon,\delta}$ in the Selberg / Mayer trace pairing, derive its leading $(\varepsilon,\delta)$-asymptotic formula near threshold $\omega \in [0,\varepsilon)$, classify its behavior on the strip (Meaning 1 vs. Meaning 2 vs. Meaning 3), and isolate the exact numerical/analytical criterion governing divisor invariance at $s = \rho/2$ in Step 4 (**iii-b**).

---

## 1. Trace-Pairing Representation of the Threshold Subtraction $\mathcal{S}_{\varepsilon,\delta}$

Recall from Deliverable 2F (§0) and Deliverable 2H (§1–2) that $\mathcal{S}_{\varepsilon,\delta}$ is defined on the rigged test space $\mathcal{D}_X$ as the $\mathrm{PSL}(2,\mathbb{Z})$-invariant, parity-commuting operator ($[\mathcal{S}_{\varepsilon,\delta}, \mathcal{P}] = 0$) whose trace pairing reproduces the threshold-attenuated Eisenstein spectral density:
$$
1 - \chi_{\varepsilon,\delta}(\omega) =
\begin{cases}
0, & \omega \ge \varepsilon, \\
1 - \left(\dfrac{\omega}{\varepsilon}\right)^\delta \eta_\varepsilon(\omega), & 0 \le \omega < \varepsilon,
\end{cases}
\qquad \delta > \frac{1}{4},
\tag{1.1}
$$
where $\eta_\varepsilon \in C^\infty([0,\varepsilon])$ satisfies $\eta_\varepsilon(0^+) = 1$, $\eta_\varepsilon(\varepsilon) = 1$, and $\eta_\varepsilon > 0$.

In the Selberg / Mayer trace pairing at spectral parameter $s$, the continuous-spectrum / scattering contribution pairs a test weight $h_s(\omega)$ (derived from the resolvent / Mayer kernel at parameter $s$) against the Eisenstein density of states / scattering kernel $K(s,\omega)$ over $\omega \in [0,\infty)$. Subtracting $\mathcal{S}_{\varepsilon,\delta}$ replaces $\chi \equiv 1$ with $\chi_{\varepsilon,\delta}(\omega)$, yielding the explicit trace correction:
$$
\Delta_{\varepsilon,\delta}(s) := \operatorname{Tr}\!\left(\mathcal{S}_{\varepsilon,\delta}\, R_s\right) = \int_0^\varepsilon \left[1 - \left(\frac{\omega}{\varepsilon}\right)^\delta \eta_\varepsilon(\omega)\right] K_{\mathrm{tr}}(s,\omega)\, d\omega,
\tag{1.2}
$$
where $K_{\mathrm{tr}}(s,\omega)$ denotes the trace-pairing kernel of the continuous/Eisenstein sector at spectral parameter $s$ (incorporating the resolvent/Mayer test weight and the scattering density).

---

## 2. Explicit Near-Threshold Evaluation of $\Delta_{\varepsilon,\delta}(s)$

From Deliverable 2H (§1.1, Eq. (1.5)), near the threshold $\omega = \lambda - \frac{1}{4} \downarrow 0$ (corresponding to $s \to \frac{1}{2}$, $r = \sqrt{\omega} \downarrow 0$), the threshold kernel scales as
$$
K_{\mathrm{tr}}(s,\omega) = c_{\mathrm{tr}}(s)\, \omega^{-1/2} \left(1 + \mathcal{O}(\omega)\right) \qquad (\omega \downarrow 0),
\tag{2.1}
$$
where $c_{\mathrm{tr}}(s)$ is the meromorphic spectral prefactor determined by the resolvent weight at $s$ and the regularized scattering factor $\varphi(\frac{1}{2}+ir)$ at $r = 0$.

### 2.1 Rescaling and Exact Leading $\varepsilon$-Asymptotics

Substitute $\omega = \varepsilon u$ ($d\omega = \varepsilon\,du$, $u \in [0,1]$) into (1.2) using (2.1):
$$
\Delta_{\varepsilon,\delta}(s) = \int_0^1 \left[1 - u^\delta \eta_\varepsilon(\varepsilon u)\right] c_{\mathrm{tr}}(s)\, (\varepsilon u)^{-1/2} \left(1 + \mathcal{O}(\varepsilon u)\right) \varepsilon\, du.
\tag{2.2}
$$
Factoring out $\varepsilon^{1/2}$ and expanding for small $\varepsilon > 0$ (with $\eta_\varepsilon(\varepsilon u) = \eta_0(u) + \mathcal{O}(\varepsilon)$ smooth on $[0,1]$, $\eta_0(0^+) = \eta_0(1) = 1$):
$$
\Delta_{\varepsilon,\delta}(s) = \varepsilon^{1/2}\, c_{\mathrm{tr}}(s) \left[ \int_0^1 u^{-1/2}\, du - \int_0^1 u^{\delta - 1/2}\, \eta_0(u)\, du + \mathcal{O}(\varepsilon) \right].
\tag{2.3}
$$
Evaluating the first integral explicitly gives $\int_0^1 u^{-1/2}\,du = 2$. Defining the dimensionless cutoff form factor
$$
\mathcal{I}(\delta; \eta_0) := 2 - \int_0^1 u^{\delta - 1/2}\, \eta_0(u)\, du,
\tag{2.4}
$$
we obtain the explicit leading-order trace correction:
$$
\Delta_{\varepsilon,\delta}(s) = \varepsilon^{1/2}\, c_{\mathrm{tr}}(s)\, \mathcal{I}(\delta; \eta_0) + \mathcal{O}\!\left(\varepsilon^{3/2}\, c_{\mathrm{tr}}(s)\right).
\tag{2.5}
$$

### 2.2 Explicit Evaluation in the Sharp-Power Limit ($\eta_0 \equiv 1$)

In the canonical power-law limit $\eta_0(u) \equiv 1$ on $[0,1]$ (smoothed only in an arbitrarily thin boundary layer near $u = 1$), (2.4) evaluates in closed form for all $\delta > -\frac{1}{2}$ (and in particular for $\delta > \frac{1}{4}$):
$$
\mathcal{I}(\delta; 1) = 2 - \frac{1}{\delta + \frac{1}{2}} = \frac{2\delta}{\delta + \frac{1}{2}}.
\tag{2.6}
$$
Substituting (2.6) into (2.5) yields the explicit closed-form leading trace correction:
$$
\Delta_{\varepsilon,\delta}(s) = \varepsilon^{1/2}\, \frac{2\delta}{\delta + \frac{1}{2}}\, c_{\mathrm{tr}}(s) + \mathcal{O}\!\left(\varepsilon^{3/2}\, c_{\mathrm{tr}}(s)\right).
\tag{2.7}
$$

**Key structural observations from (2.7):**
1. **Vanishing as $\varepsilon \to 0^+$ away from poles of $c_{\mathrm{tr}}(s)$:** Because $\mathcal{I}(\delta; 1) = \frac{2\delta}{\delta + 1/2} \in \left(\frac{2}{3}, 2\right)$ is bounded and strictly positive for all $\delta \in (\frac{1}{4}, \infty)$, the amplitude of $\Delta_{\varepsilon,\delta}(s)$ scales as $\mathcal{O}(\varepsilon^{1/2})$ uniformly on any compact subset of the strip where $c_{\mathrm{tr}}(s)$ is holomorphic.
2. **Where singularities can arise:** Any pole of $\Delta_{\varepsilon,\delta}(s)$ on the physical strip comes **exclusively** from the spectral prefactor $c_{\mathrm{tr}}(s)$ (i.e., from the resolvent/Selberg test kernel at $s$ or scattering poles of $\varphi$), **not** from the $\omega$-integration at $\omega = 0$, which converges cleanly with $\delta' = \delta - \frac{1}{2} > -\frac{1}{4}$.

---

## 3. Fredholm Determinant Decomposition and Meaning 1 vs. Meaning 2 Classification

Using the logarithmic derivative identity $\frac{d}{ds}\ln\det(I - \mathcal{L}_s^{\mathrm{sub}}) = -\operatorname{Tr}\!\left((I - \mathcal{L}_s^{\mathrm{sub}})^{-1}\frac{d}{ds}\mathcal{L}_s^{\mathrm{sub}}\right)$ and perturbative expansion in $\mathcal{S}_{\varepsilon,\delta}$ on compact subsets $K \subset \{0 < \operatorname{Re} s < 1\}$ away from the unperturbed divisor of $Z_{\mathrm{Sel}}(s)$:
$$
\det\!\left(I - \mathcal{L}_s^{\mathrm{sub}}\right) = \det\!\left(I - \mathcal{L}_s\right) \cdot \exp\!\left(\widetilde{\Delta}_{\varepsilon,\delta}(s)\right),
\tag{3.1}
$$
where $\widetilde{\Delta}_{\varepsilon,\delta}(s) = \mathcal{O}\!\left(\varepsilon^{1/2} \frac{2\delta}{\delta + 1/2}\right)$ is obtained by integrating the trace correction $\Delta_{\varepsilon,\delta}(s)$ in (2.7) along $s$.

This yields a concrete classification of **Meaning 1 vs. Meaning 2 vs. Meaning 3** at the trace/determinant stage:
* **Meaning 1 (Entire, zero-free factor on the strip):** Holds on any strip domain where $c_{\mathrm{tr}}(s)$ (and its $s$-primitive) has no poles; then $\exp(\widetilde{\Delta}_{\varepsilon,\delta}(s))$ is holomorphic and non-vanishing there, so $\det(I - \mathcal{L}_s^{\mathrm{sub}})$ and $\det(I - \mathcal{L}_s)$ have the exact same zero divisor on that domain.
* **Meaning 2 (Bounded modified trace perturbation):** Holds if $c_{\mathrm{tr}}(s)$ introduces boundary/threshold poles (for instance at $s = \frac{1}{2}$ from the threshold factor $(s - \frac{1}{2})^{-1}$) that are isolated away from the arithmetic zero locus $s = \rho/2$ ($\operatorname{Re} s = \frac{1}{4}$ under RH, with $\operatorname{Im} s = \gamma/2 \neq 0$). On any compact neighborhood of $s = \rho/2$ bounded away from $s = \frac{1}{2}$, $\widetilde{\Delta}_{\varepsilon,\delta}(s)$ is holomorphic and bounded by $\mathcal{O}(\varepsilon^{1/2})$, so $\exp(\widetilde{\Delta}_{\varepsilon,\delta}(s))$ is non-vanishing near $s = \rho/2$.
* **Meaning 3 (Obstruction):** Triggered **only if** $c_{\mathrm{tr}}(s)$ possesses a pole coinciding with $s = \rho/2$ that is not canceled by the parity-projected Selberg scattering structure.

---

## 4. Resulting Divisor-Perturbation Criterion for Step 4 (**iii-b**)

Because $[\mathcal{S}_{\varepsilon,\delta}, \mathcal{P}] = 0$ preserves the $+1$ (even) parity eigenspace (Task 3A), let $D_\rho \subset \{0 < \operatorname{Re} s < \frac{1}{2}\}$ be a small closed disk centered at a scattering-related zero $s_0 = \rho/2$ ($\rho = \beta + i\gamma$, $\gamma \neq 0$) containing no other zeros of $Z_{\mathrm{Sel}}(s)$ and excluding the threshold point $s = \frac{1}{2}$.

By Rouché's theorem applied to (3.1) on $\partial D_\rho$:
$$
\left| \det\!\left(I - \mathcal{L}_s^{\mathrm{sub}}\right) - \det\!\left(I - \mathcal{L}_s\right) \right| = \left|\det(I - \mathcal{L}_s)\right| \cdot \left|e^{\widetilde{\Delta}_{\varepsilon,\delta}(s)} - 1\right| < \left|\det(I - \mathcal{L}_s)\right| \quad \text{on } \partial D_\rho
\tag{4.1}
$$
whenever $\sup_{s \in \partial D_\rho} \left|\widetilde{\Delta}_{\varepsilon,\delta}(s)\right| < \ln 2$.

Using the explicit bound $\left|\widetilde{\Delta}_{\varepsilon,\delta}(s)\right| \le C_{\mathrm{tr}}(\gamma)\, \varepsilon^{1/2} \frac{2\delta}{\delta + 1/2}$ from (2.7), Rouché's stability condition (4.1) holds whenever
$$
\varepsilon^{1/2} \, \frac{2\delta}{\delta + \frac{1}{2}} \, C_{\mathrm{tr}}(\gamma) < \ln 2,
\tag{4.2}
$$
which gives an explicit joint $(\varepsilon, \delta, \gamma)$ stability region:
* For any fixed $\delta > \frac{1}{4}$ and height $\gamma$, choosing $\varepsilon > 0$ small enough so that $\varepsilon^{1/2} < \frac{(\delta + 1/2)\ln 2}{2\delta\, C_{\mathrm{tr}}(\gamma)}$ guarantees zero-count preservation inside $D_\rho$;
* Equivalently, for fixed $\varepsilon > 0$ with $\varepsilon^{1/2} C_{\mathrm{tr}}(\gamma) < \frac{5}{2}\ln 2$, (4.2) defines an explicit upper bound $\delta_{\max}(\varepsilon, \gamma) > \frac{1}{4}$ on which the divisor multiplicity inside $D_\rho$ cannot change.

*(Important caveat for Step 4 / **(iii-b)**: Rouché's theorem on $\partial D_\rho$ guarantees preservation of **total zero multiplicity** inside $D_\rho$ once $c_{\mathrm{tr}}(s)$ is shown to be holomorphic on $D_\rho$; proving that the zero stays pinned at the **exact point** $s = \rho/2$ rather than shifting by $\mathcal{O}(\varepsilon^{1/2})$ inside $D_\rho$ requires verifying that $\mathcal{S}_{\varepsilon,\delta}\psi_\rho = 0$ on the resonant/scattering eigenstate $\psi_\rho$ at $s = \rho/2$—which is the exact remaining check for Step 4.)*

---

## 5. Summary of Computational Progress Through Task 3I

| Sub-Problem / Step | Computation Performed | Explicit Result | What Remains for Step 4 (**iii-b**) |
|---|---|---|---|
| **Step 1 & 2 — (iii-c)** (`Task 3H`) | Near-threshold kernel expansion & $\omega$-exponent shift | $K(s,\omega) \sim c_K(s)\,\omega^{-1/2}$, $\delta' = \delta - \frac{1}{2}$ | — |
| **Step 3 — (iii-a)** (`Task 3I`, §2–3) | Rescaled threshold integral $\Delta_{\varepsilon,\delta}(s)$ and determinant factor $\exp(\widetilde{\Delta}_{\varepsilon,\delta}(s))$ | $\Delta_{\varepsilon,\delta}(s) = \varepsilon^{1/2}\frac{2\delta}{\delta+1/2}c_{\mathrm{tr}}(s) + \mathcal{O}(\varepsilon^{3/2})$ | Verify holomorphy of $c_{\mathrm{tr}}(s)$ on $D_\rho$ (excluding $s = \frac{1}{2}$) |
| **Step 4 — (iii-b)** (`Task 3I`, §4) | Rouché stability criterion on $\partial D_\rho$ | Multiplicity preserved when $\varepsilon^{1/2}\frac{2\delta}{\delta+1/2}C_{\mathrm{tr}}(\gamma) < \ln 2$ | Check exact pinning $\mathcal{S}_{\varepsilon,\delta}\psi_\rho = 0$ at $s = \rho/2$ so zero does not shift by $\mathcal{O}(\varepsilon^{1/2})$ |