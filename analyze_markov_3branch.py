import numpy as np

def analyze_markov_3branch(p, M, signs=None, n_steps=40):
    p = np.array(p, dtype=float)
    M = np.array(M, dtype=float)
    signs = np.ones(3) if signs is None else np.array(signs, dtype=float)

    L_img = M @ p
    exp_rates = L_img / p
    assert np.all(exp_rates > 1.0), f"Not expanding: {exp_rates}"

    # Transfer operator on piecewise-constant functions: A0[k, i] = M[i, k] * p[i] / L_img[i]
    A0 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M[i, k] > 0:
                A0[k, i] = p[i] / L_img[i]

    eigvals0, eigvecs0 = np.linalg.eig(A0)
    idx1 = np.argmin(np.abs(eigvals0 - 1.0))
    pi = np.real(eigvecs0[:, idx1])
    pi = pi / np.sum(pi * p)

    mu_atoms = pi * p
    h_KS = float(np.sum(mu_atoms * np.log(exp_rates)))

    def psi(q):
        Wq = np.zeros((3, 3))
        for k in range(3):
            for i in range(3):
                if M[i, k] > 0:
                    Wq[k, i] = (p[i] / L_img[i]) ** (1.0 + q)
        ev = np.linalg.eigvals(Wq)
        return float(np.log(np.max(np.abs(ev))))

    dq = 1e-5
    psi_0 = psi(0.0)
    psi_p = (psi(dq) - psi(-dq)) / (2 * dq)
    psi_pp = (psi(dq) - 2 * psi_0 + psi(-dq)) / (dq ** 2)

    # Full Ruelle spectrum on piecewise-linear (degree <= 1) functions (6x6 block upper-triangular)
    # On piecewise constants: A0; on linear coordinates: A1[k, i] = signs[i] * (p[i] / L_img[i])^2
    A1 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M[i, k] > 0:
                A1[k, i] = signs[i] * (p[i] / L_img[i]) ** 2
    eigvals1 = np.linalg.eigvals(A1)

    all_eigs = np.concatenate([eigvals0, eigvals1])
    order = np.argsort(-np.abs(all_eigs))
    all_eigs = all_eigs[order]
    lam1 = all_eigs[1]
    kappa = float(-np.log(np.abs(lam1)))

    # Construct full 6x6 transfer matrix on basis {1_{I_k}, (x - m_k) 1_{I_k}}
    # Here m_k = left endpoint of I_k; interval I_k has length p_k
    left = np.concatenate([[0.0], np.cumsum(p)[:-1]])
    # Branch i maps [left[i], left[i]+p[i]] affinely onto the union of I_k with M[i,k]=1
    # Specifically, for each i, order the target intervals k with M[i,k]=1 in ascending order:
    T6 = np.zeros((6, 6))
    T6[:3, :3] = A0
    for i in range(3):
        targets = [k for k in range(3) if M[i, k] > 0]
        # Cumulative offset inside image of I_i
        cum = 0.0
        for k in targets:
            # On I_k, if signs[i] == +1, local coord y = x - left[k] maps to
            # preimage local coord u = (cum + y) / exp_rates[i] on I_i
            # So f_i(left[i] + u) = c0_i + c1_i * u
            # = (c0_i + c1_i * cum / exp_rates[i]) + (c1_i / exp_rates[i]) * y
            # multiplied by Jacobian 1 / exp_rates[i] = p[i] / L_img[i]:
            jac = p[i] / L_img[i]
            if signs[i] > 0:
                T6[k, 3 + i] = jac * (cum / exp_rates[i])
                T6[3 + k, 3 + i] = jac / exp_rates[i]
            else:
                # Reversed orientation: u = (L_img[i] - cum - y) / exp_rates[i]
                T6[k, 3 + i] = jac * ((L_img[i] - cum) / exp_rates[i])
                T6[3 + k, 3 + i] = -jac / exp_rates[i]
            cum += p[k]

    # Exact L^2(mu) inner product matrix G on the 6-dim piecewise-linear space:
    # Basis: e_k = 1_{I_k}, g_k = (x - left[k]) 1_{I_k}
    G = np.zeros((6, 6))
    for k in range(3):
        G[k, k] = mu_atoms[k]
        G[k, 3 + k] = mu_atoms[k] * (p[k] / 2.0)
        G[3 + k, k] = mu_atoms[k] * (p[k] / 2.0)
        G[3 + k, 3 + k] = mu_atoms[k] * (p[k] ** 2 / 3.0)

    # Project out invariant density (which is constant 1 on [0,1], i.e., v_inv = [1, 1, 1, 0, 0, 0]^T)
    v_inv = np.array([1.0, 1.0, 1.0, 0.0, 0.0, 0.0])
    rng = np.random.default_rng(123)
    v0 = rng.normal(size=6) + 1j * rng.normal(size=6)
    # Remove <v_inv, v0>_G
    v0 = v0 - (v_inv @ G @ v0) * v_inv

    omega_L2 = []
    vn = v0.copy()
    for n in range(n_steps):
        val = float(np.real(np.conj(vn) @ G @ vn))
        omega_L2.append(max(val, 1e-300))
        vn = T6 @ vn
    omega_L2 = np.array(omega_L2)

    # Fit decay rate over n in [10, 35] where floating-point floor isn't hit
    valid = np.where(omega_L2 > 1e-250)[0]
    ns = valid[len(valid)//3 : 2*len(valid)//3]
    slope, _ = np.polyfit(ns, np.log(omega_L2[ns]), 1)
    decay_rate = float(-slope)

    return {
        "p": p,
        "exp_rates": exp_rates,
        "eigvals0": eigvals0,
        "eigvals1": eigvals1,
        "lam1": lam1,
        "is_complex_lam1": bool(np.abs(np.imag(lam1)) > 1e-10),
        "kappa": kappa,
        "h_KS": h_KS,
        "psi_prime_0": psi_p,
        "psi_double_prime_0": psi_pp,
        "decay_rate_Omega": decay_rate,
        "ratio_decay_to_2kappa": decay_rate / (2 * kappa),
        "kappa_gt_hKS": bool(kappa > h_KS),
        "omega_sample": omega_L2[:10]
    }

# 1. Full-branch 3-branch map (M = all ones)
res_full = analyze_markov_3branch([0.2, 0.3, 0.5], np.ones((3, 3)))
print("=== 1. Full-branch 3-branch map p=[0.2, 0.3, 0.5] ===")
for k, v in res_full.items():
    if k != "omega_sample":
        print(f"  {k}: {v}")

# 2. Cyclic/spiral 3-branch Markov map (complex conjugate cubic roots!)
M_spiral = np.array([
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1]
])
res_spiral = analyze_markov_3branch([0.2, 0.3, 0.5], M_spiral)
print("\n=== 2. Spiral 3-branch Markov map p=[0.2, 0.3, 0.5] ===")
for k, v in res_spiral.items():
    if k != "omega_sample":
        print(f"  {k}: {v}")
print("  omega_L2[0..9]:", np.round(res_spiral["omega_sample"], 6))

# 3. Symmetric spiral 3-branch Markov map p=[1/3, 1/3, 1/3]
res_sym_spiral = analyze_markov_3branch([1/3, 1/3, 1/3], M_spiral)
print("\n=== 3. Symmetric Spiral 3-branch Markov map p=[1/3, 1/3, 1/3] ===")
for k, v in res_sym_spiral.items():
    if k != "omega_sample":
        print(f"  {k}: {v}")

# 4. Simplex scan for kappa > h_KS and min(psi''(0))
max_diff_full = -1e9
best_p_full = None
max_diff_markov = -1e9
best_p_markov = None
min_psi_pp = 1e9
min_psi_pp_info = None

grid = np.linspace(0.05, 0.90, 45)
for p1 in grid:
    for p2 in grid:
        p3 = 1.0 - p1 - p2
        if p3 <= 0.05:
            continue
        r1 = analyze_markov_3branch([p1, p2, p3], np.ones((3, 3)), n_steps=25)
        if r1["kappa"] - r1["h_KS"] > max_diff_full:
            max_diff_full = r1["kappa"] - r1["h_KS"]
            best_p_full = (round(p1,4), round(p2,4), round(p3,4), round(r1["kappa"],6), round(r1["h_KS"],6))
        if r1["psi_double_prime_0"] < min_psi_pp:
            min_psi_pp = r1["psi_double_prime_0"]
            min_psi_pp_info = ("full", round(p1,4), round(p2,4), round(p3,4), r1["psi_double_prime_0"])

        r2 = analyze_markov_3branch([p1, p2, p3], M_spiral, n_steps=25)
        if r2["kappa"] - r2["h_KS"] > max_diff_markov:
            max_diff_markov = r2["kappa"] - r2["h_KS"]
            best_p_markov = (round(p1,4), round(p2,4), round(p3,4), round(r2["kappa"],6), round(r2["h_KS"],6))
        if r2["psi_double_prime_0"] < min_psi_pp:
            min_psi_pp = r2["psi_double_prime_0"]
            min_psi_pp_info = ("spiral", round(p1,4), round(p2,4), round(p3,4), r2["psi_double_prime_0"])

print("\n=== 4. Simplex Scan Summary ===")
print("Full-branch max(kappa - h_KS):", round(max_diff_full, 6), "at", best_p_full)
print("Spiral Markov max(kappa - h_KS):", round(max_diff_markov, 6), "at", best_p_markov)
print("Min psi''(0) across simplex:", min_psi_pp_info)