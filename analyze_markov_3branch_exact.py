import numpy as np

def analyze_markov_3branch_exact(p, M, signs=None, n_steps=40):
    p = np.array(p, dtype=float)
    M = np.array(M, dtype=float)
    signs = np.ones(3) if signs is None else np.array(signs, dtype=float)

    L_img = M @ p
    exp_rates = L_img / p
    assert np.all(exp_rates > 1.0)

    # 3x3 PF matrix on piecewise constants: A0[k, i] = M[i, k] * p[i] / L_img[i]
    A0 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M[i, k] > 0:
                A0[k, i] = p[i] / L_img[i]

    eigvals0, eigvecs0 = np.linalg.eig(A0)
    idx1 = np.argmin(np.abs(eigvals0 - 1.0))
    pi = np.real(eigvecs0[:, idx1])
    pi = pi / np.sum(pi * p) # invariant density rho_*(x) = sum_k pi_k 1_{I_k}(x), integral = 1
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

    dq = 1e-6
    psi_0 = psi(0.0)
    psi_p = (psi(dq) - psi(-dq)) / (2 * dq)
    psi_pp = (psi(dq) - 2 * psi_0 + psi(-dq)) / (dq ** 2)

    # Full 6x6 transfer matrix on basis {1_{I_k}, (x - left[k]) 1_{I_k}}
    left = np.concatenate([[0.0], np.cumsum(p)[:-1]])
    T6 = np.zeros((6, 6))
    T6[:3, :3] = A0
    for i in range(3):
        targets = [k for k in range(3) if M[i, k] > 0]
        cum = 0.0
        for k in targets:
            jac = p[i] / L_img[i]
            if signs[i] > 0:
                T6[k, 3 + i] = jac * (cum / exp_rates[i])
                T6[3 + k, 3 + i] = jac / exp_rates[i]
            else:
                T6[k, 3 + i] = jac * ((L_img[i] - cum) / exp_rates[i])
                T6[3 + k, 3 + i] = -jac / exp_rates[i]
            cum += p[k]

    eigvals_full = np.linalg.eigvals(T6)
    order = np.argsort(-np.abs(eigvals_full))
    eigvals_full = eigvals_full[order]
    lam1 = eigvals_full[1]
    kappa = float(-np.log(np.abs(lam1)))

    # Exact L^2(dx) inner product matrix G_dx on 6-dim piecewise-linear space
    # Since invariant measure dmu = rho_*(x) dx, for f = phi * rho_*, ||phi||_{L^2(mu)}^2 = int |f|^2 / rho_* dx!
    # Wait: on I_k, rho_*(x) = pi_k (constant!), so int_{I_k} |f|^2 / pi_k dx = (1/pi_k) int_{I_k} |f|^2 dx!
    G_weighted = np.zeros((6, 6))
    for k in range(3):
        G_weighted[k, k] = p[k] / pi[k]
        G_weighted[k, 3 + k] = (p[k] ** 2 / 2.0) / pi[k]
        G_weighted[3 + k, k] = (p[k] ** 2 / 2.0) / pi[k]
        G_weighted[3 + k, 3 + k] = (p[k] ** 3 / 3.0) / pi[k]

    # Exact invariant density vector v_inv = [pi_1, pi_2, pi_3, 0, 0, 0]^T
    v_inv = np.array([pi[0], pi[1], pi[2], 0.0, 0.0, 0.0])
    # Functional <1, f> = int_0^1 f(x) dx = sum_k (p_k f_k + (p_k^2 / 2) g_k)
    one_covec = np.array([p[0], p[1], p[2], p[0]**2/2, p[1]**2/2, p[2]**2/2])

    rng = np.random.default_rng(123)
    v0 = rng.normal(size=6) + 1j * rng.normal(size=6)
    # Subtract <1, v0> * v_inv so <1, v0_perp> = 0
    v0 = v0 - (one_covec @ v0) * v_inv

    omega_L2 = []
    vn = v0.copy()
    for n in range(n_steps):
        val = float(np.real(np.conj(vn) @ G_weighted @ vn))
        omega_L2.append(max(val, 1e-300))
        vn = T6 @ vn
    omega_L2 = np.array(omega_L2)

    valid = np.where(omega_L2 > 1e-250)[0]
    ns = valid[len(valid)//3 : 2*len(valid)//3]
    slope, _ = np.polyfit(ns, np.log(omega_L2[ns]), 1)
    decay_rate = float(-slope)

    return {
        "p": p,
        "pi": pi,
        "exp_rates": exp_rates,
        "eigvals_full": eigvals_full,
        "lam1": lam1,
        "is_complex_lam1": bool(np.abs(np.imag(lam1)) > 1e-10),
        "kappa": kappa,
        "h_KS": h_KS,
        "psi_prime_0": psi_p,
        "psi_double_prime_0": psi_pp,
        "decay_rate_Omega": decay_rate,
        "ratio_decay_to_2kappa": decay_rate / (2 * kappa),
        "kappa_gt_hKS": bool(kappa > h_KS)
    }

M_spiral = np.array([
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1]
])

# Test A: Full-branch 3-branch map p=[0.2, 0.3, 0.5]
r_full = analyze_markov_3branch_exact([0.2, 0.3, 0.5], np.ones((3, 3)))
print("=== A. Full-branch 3-branch map p=[0.2, 0.3, 0.5] ===")
print("  lam1:", r_full["lam1"], "complex?", r_full["is_complex_lam1"])
print("  kappa:", r_full["kappa"], "h_KS:", r_full["h_KS"], "psi''(0):", r_full["psi_double_prime_0"])
print("  decay_rate_Omega:", r_full["decay_rate_Omega"], "2*kappa:", 2*r_full["kappa"], "ratio:", r_full["ratio_decay_to_2kappa"])

# Test B: Asymmetric spiral Markov map p=[0.15, 0.25, 0.60] -> check if lam1 is complex conjugate!
r_asym_spiral = analyze_markov_3branch_exact([0.15, 0.25, 0.60], M_spiral)
print("\n=== B. Asymmetric Spiral Markov map p=[0.15, 0.25, 0.60] ===")
print("  eigvals0:", r_asym_spiral["eigvals_full"][:3])
print("  lam1:", r_asym_spiral["lam1"], "complex?", r_asym_spiral["is_complex_lam1"])
print("  kappa:", r_asym_spiral["kappa"], "h_KS:", r_asym_spiral["h_KS"], "psi''(0):", r_asym_spiral["psi_double_prime_0"])
print("  decay_rate_Omega:", r_asym_spiral["decay_rate_Omega"], "2*kappa:", 2*r_asym_spiral["kappa"], "ratio:", r_asym_spiral["ratio_decay_to_2kappa"])

# Test C: Another asymmetric spiral p=[0.10, 0.45, 0.45] -> complex lam1!
r_complex_asym = analyze_markov_3branch_exact([0.10, 0.45, 0.45], M_spiral)
print("\n=== C. Asymmetric Complex-Spiral Markov map p=[0.10, 0.45, 0.45] ===")
print("  eigvals_full:", np.round(r_complex_asym["eigvals_full"], 5))
print("  lam1:", r_complex_asym["lam1"], "complex?", r_complex_asym["is_complex_lam1"])
print("  kappa:", r_complex_asym["kappa"], "h_KS:", r_complex_asym["h_KS"], "psi''(0):", r_complex_asym["psi_double_prime_0"])
print("  decay_rate_Omega:", r_complex_asym["decay_rate_Omega"], "2*kappa:", 2*r_complex_asym["kappa"], "ratio:", r_complex_asym["ratio_decay_to_2kappa"])

# Test D: Can ANY 3-branch Markov transition matrix M (with positive topological entropy) give kappa > h_KS?
# Let's check ALL 2^9 = 512 binary 3x3 matrices M that are primitive/irreducible and expanding!
import itertools
kappa_gt_hKS_examples = []
for bits in itertools.product([0, 1], repeat=9):
    M_cand = np.array(bits).reshape(3, 3)
    # Check irreducible (M + M^2 + M^3 > 0) and no zero rows/cols
    if np.any(M_cand.sum(axis=0) == 0) or np.any(M_cand.sum(axis=1) == 0):
        continue
    reach = M_cand + M_cand @ M_cand + M_cand @ M_cand @ M_cand
    if np.any(reach == 0):
        continue
    # Test on a grid of p
    for p1, p2 in [(0.2, 0.3), (0.1, 0.2), (0.15, 0.35), (0.33, 0.33), (0.05, 0.15)]:
        p3 = 1.0 - p1 - p2
        p_vec = np.array([p1, p2, p3])
        L_img = M_cand @ p_vec
        if np.all(L_img / p_vec > 1.001):
            res = analyze_markov_3branch_exact(p_vec, M_cand, n_steps=25)
            if res["kappa"] > res["h_KS"] + 1e-6:
                kappa_gt_hKS_examples.append((M_cand.tolist(), p_vec.tolist(), res["kappa"], res["h_KS"], res["lam1"]))
                break

print("\n=== D. Search over ALL irreducible 3x3 Markov matrices for kappa > h_KS ===")
print("Number of M topologies with kappa > h_KS:", len(kappa_gt_hKS_examples))
for ex in kappa_gt_hKS_examples[:5]:
    print("  M:", ex[0], "p:", ex[1], "kappa:", round(ex[2], 6), "h_KS:", round(ex[3], 6), "lam1:", ex[4])