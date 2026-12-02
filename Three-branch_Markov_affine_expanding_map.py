import numpy as np

# Three-branch Markov affine expanding map on [0, 1]
# Note on orientations:
# For an orientation-preserving 3-branch Markov map with branch lengths p1, p2, p3 (sum = 1)
# and expansion rates 1/p_i:
#   Branch 1: [0, p1] -> [0, 1], T_1(x) = x / p1, inverse branch psi_1(y) = p1 * y
#   Branch 2: [p1, p1+p2] -> [0, 1], T_2(x) = (x - p1) / p2, inverse branch psi_2(y) = p1 + p2 * y
#   Branch 3: [p1+p2, 1] -> [0, 1], T_3(x) = (x - p1 - p2) / p3, inverse branch psi_3(y) = p1 + p2 + p3 * y
#
# Transfer operator: (L f)(y) = sum_{i=1}^3 p_i * f(psi_i(y))
# On polynomial basis {1, y, y^2, y^3, ...}, L is upper-triangular!
# Why? Because psi_i(y) = a_i + p_i * y, so
#   L(y^k) = sum_{i=1}^3 p_i * (a_i + p_i * y)^k = (sum_{i=1}^3 p_i^{k+1}) y^k + lower degree terms!
#
# Wait! What if some branches are orientation-reversing (e.g., tent-like or alternating signs s_i in {+1, -1})?
# Let's check BOTH:
# Case A: All orientation-preserving (s_i = +1):
#   Eigenvalues on C^infty([0,1]) are STILL lambda_k = p1^{k+1} + p2^{k+1} + p3^{k+1} (all real, positive!).
# Case B: Alternating / mixed orientations s_i in {+1, -1}:
#   psi_i(y) = a_i + s_i * p_i * y  (with a_i chosen so psi_i([0,1]) = I_i)
#   Then L(y^k) = (sum_{i=1}^3 s_i^k * p_i^{k+1}) y^k + lower degree terms!
#   Wait: even with s_i in {+1, -1}, s_i^k * p_i^{k+1} is REAL!
#
# How do COMPLEX roots of a cubic arise in a 3-branch affine map?
# When the 3 branches DO NOT all map onto [0, 1], i.e., a subshift of finite type / Markov transition matrix M (3x3)!
# Specifically, if I_1, I_2, I_3 partition [0, 1] with lengths p_1, p_2, p_3, and branch i maps affinely onto
# a union of intervals sum_j M_{ij} I_j (with expansion rate |T'_i| = (sum_j M_{ij} p_j) / p_i):
#   On piecewise-constant functions (step 0): L_0 is represented by the 3x3 stochastic matrix P_{ij} = M_{ij} p_j / (sum_l M_{il} p_l)
#   (or transposed depending on left/right convention), whose eigenvalues are 1 and two roots lambda_1, lambda_2 of a CUBIC!
#   Those roots lambda_1, lambda_2 CAN BE A COMPLEX CONJUGATE PAIR!

def analyze_markov_3branch(p, M, signs=None, n_steps=40):
    """
    p: array of branch lengths [p1, p2, p3], sum(p) = 1
    M: 3x3 binary Markov transition matrix (M[i,j] = 1 if T(I_i) covers I_j)
    signs: [+1/-1, +1/-1, +1/-1] orientation of each branch
    """
    p = np.array(p, dtype=float)
    M = np.array(M, dtype=float)
    if signs is None:
        signs = np.ones(3)
    else:
        signs = np.array(signs, dtype=float)
    
    # Image lengths L_i = sum_j M_{ij} p_j
    L_img = M @ p
    # Expansion rate on branch i: e_i = L_i / p_i
    exp_rates = L_img / p
    assert np.all(exp_rates > 1.0), f"Not expanding: {exp_rates}"
    
    # Action of Perron-Frobenius operator L on piecewise constant functions on {I_1, I_2, I_3}:
    # If f = sum_j c_j 1_{I_j}, then for y in I_k:
    # (L f)(y) = sum_{i: M_{ik}=1} (1 / e_i) c_i = sum_i (M_{ik} p_i / L_i) c_i.
    # So the matrix A_{ki} = M_{ik} p_i / L_i acts on column vector c = (c_1, c_2, c_3)^T!
    A0 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M[i, k] > 0:
                A0[k, i] = p[i] / L_img[i]
                
    # Invariant density pi = (pi_1, pi_2, pi_3)^T satisfies A0 @ pi = pi, with sum_i pi_i * p_i = 1
    eigvals0, eigvecs0 = np.linalg.eig(A0)
    idx1 = np.argmin(np.abs(eigvals0 - 1.0))
    pi = np.real(eigvecs0[:, idx1])
    pi = pi / np.sum(pi * p)
    
    # Exact KS entropy: h_KS = sum_i (pi_i * p_i) * ln(e_i)
    mu_atoms = pi * p
    h_KS = np.sum(mu_atoms * np.log(exp_rates))
    
    # Cumulant generating function psi(q) for observable phi(x) = ln|T'(x)|:
    # Tilted operator L_q on piecewise constants: (A_q)_{ki} = M_{ik} (p_i / L_i)^{1 - q}
    # Check: at q=0, (p_i / L_i)^1 = A0. At q=1, (p_i / L_i)^0 = M_{ik} (topological pressure P(0) = h_top).
    # Wait: standard Ruelle pressure P(q) for -q ln|T'| has weight |T'|^{-q} = (p_i / L_i)^q, so
    # tilted Markov matrix is (W_q)_{ki} = M_{ik} (p_i / L_i)^q!
    # At q=1: (W_1)_{ki} = M_{ik} p_i / L_i = A0 (leading eigenvalue e^{P(1)} = 1, P(1) = 0).
    # Wait: let's match Deliverable 2A/2B convention: psi(q) = ln lambda_max(L_q) with weight |T'|^{-(1+q)} or |T'|^{-q}:
    # If weight is |T'|^{-(1+q)} = (p_i/L_i)^{1+q}, then at q=0 weight is |T'|^{-1} (standard PF), psi(0)=0,
    # psi'(0) = -h_KS, and psi''(0) = asymptotic variance sigma^2 >= 0!
    def psi(q):
        Wq = np.zeros((3, 3))
        for k in range(3):
            for i in range(3):
                if M[i, k] > 0:
                    Wq[k, i] = (p[i] / L_img[i]) ** (1.0 + q)
        ev = np.linalg.eigvals(Wq)
        return np.log(np.max(np.abs(ev)))
    
    dq = 1e-5
    psi_0 = psi(0.0)
    psi_p = (psi(dq) - psi(-dq)) / (2 * dq)
    psi_pp = (psi(dq) - 2 * psi_0 + psi(-dq)) / (dq ** 2)
    
    # Full Ruelle spectrum on piecewise-linear (degree <= 1) functions (6x6 block upper triangular):
    # Diagonal blocks are A0 (on constants) and A1 (on linear coordinates, scaled by signs * (p_i/L_i))
    A1 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M[i, k] > 0:
                A1[k, i] = signs[i] * (p[i] / L_img[i]) ** 2
    eigvals1 = np.linalg.eigvals(A1)
    all_eigs = np.concatenate([eigvals0, eigvals1])
    # Sort by modulus descending
    order = np.argsort(-np.abs(all_eigs))
    all_eigs = all_eigs[order]
    lam0 = all_eigs[0]
    lam1 = all_eigs[1]
    kappa = -np.log(np.abs(lam1))
    
    # Check Lyapunov functional Omega_n = ||Pi_{!=0} L^n f_0||_{L^2(mu)}^2 on piecewise constants
    # Inner product <f, g>_mu = sum_i f_i^* g_i mu_atoms[i]
    # Note: in Deliverable 2B, Lambda^{-1} maps spectral eigenmodes cleanly; let's check both
    # plain L^2(mu) norm squared AND Prigogine spectral-basis norm squared!
    rng = np.random.default_rng(42)
    c0 = rng.normal(size=3) + 1j * rng.normal(size=3)
    # Subtract invariant expectation <1, c0>_mu
    c0 = c0 - np.sum(mu_atoms * c0) * np.ones(3)
    
    omega_L2 = []
    cn = c0.copy()
    for n in range(n_steps):
        omega_L2.append(np.real(np.sum(mu_atoms * np.abs(cn) ** 2)))
        cn = A0 @ cn
    omega_L2 = np.array(omega_L2)
    
    # Fit asymptotic decay rate of omega_L2 over second half of trajectory
    ns = np.arange(n_steps // 2, n_steps)
    slope, _ = np.polyfit(ns, np.log(omega_L2[ns]), 1)
    decay_rate = -slope
    
    return {
        "p": p,
        "exp_rates": exp_rates,
        "eigvals0": eigvals0,
        "eigvals1": eigvals1,
        "lam1": lam1,
        "is_complex_lam1": np.abs(np.imag(lam1)) > 1e-10,
        "kappa": kappa,
        "h_KS": h_KS,
        "psi_prime_0": psi_p,
        "psi_double_prime_0": psi_pp,
        "decay_rate_Omega": decay_rate,
        "ratio_decay_to_2kappa": decay_rate / (2 * kappa),
        "kappa_gt_hKS": kappa > h_KS
    }

# Test 1: Full-branch 3-branch affine map (M = all ones)
res_full = analyze_markov_3branch([0.2, 0.3, 0.5], np.ones((3, 3)))
print("=== Test 1: Full-branch 3-branch map p=[0.2, 0.3, 0.5] ===")
for k, v in res_full.items():
    print(f"  {k}: {v}")

# Test 2: Cyclic/spiral 3-branch Markov map (subshift of finite type -> complex conjugate cubic roots!)
# I_1 -> I_1 U I_2, I_2 -> I_2 U I_3, I_3 -> I_3 U I_1
M_spiral = np.array([
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1]
])
res_spiral = analyze_markov_3branch([0.2, 0.3, 0.5], M_spiral)
print("\n=== Test 2: Spiral 3-branch Markov map p=[0.2, 0.3, 0.5] ===")
for k, v in res_spiral.items():
    print(f"  {k}: {v}")

# Test 3: Symmetric spiral 3-branch Markov map p=[1/3, 1/3, 1/3]
res_sym_spiral = analyze_markov_3branch([1/3, 1/3, 1/3], M_spiral)
print("\n=== Test 3: Symmetric Spiral 3-branch Markov map p=[1/3, 1/3, 1/3] ===")
for k, v in res_sym_spiral.items():
    print(f"  {k}: {v}")

# Test 4: Scan simplex to check if kappa > h_KS can occur for full-branch OR Markov 3-branch maps!
max_diff_full = -1e9
best_p_full = None
max_diff_markov = -1e9
best_p_markov = None

grid = np.linspace(0.05, 0.90, 40)
for p1 in grid:
    for p2 in grid:
        p3 = 1.0 - p1 - p2
        if p3 <= 0.05:
            continue
        r1 = analyze_markov_3branch([p1, p2, p3], np.ones((3, 3)), n_steps=20)
        if r1["kappa"] - r1["h_KS"] > max_diff_full:
            max_diff_full = r1["kappa"] - r1["h_KS"]
            best_p_full = (p1, p2, p3, r1["kappa"], r1["h_KS"])
        r2 = analyze_markov_3branch([p1, p2, p3], M_spiral, n_steps=20)
        if r2["kappa"] - r2["h_KS"] > max_diff_markov:
            max_diff_markov = r2["kappa"] - r2["h_KS"]
            best_p_markov = (p1, p2, p3, r2["kappa"], r2["h_KS"])

print("\n=== Simplex Scan Results ===")
print("Full-branch max(kappa - h_KS):", max_diff_full, "at (p1,p2,p3,kappa,h_KS) =", best_p_full)
print("Spiral Markov max(kappa - h_KS):", max_diff_markov, "at (p1,p2,p3,kappa,h_KS) =", best_p_markov)