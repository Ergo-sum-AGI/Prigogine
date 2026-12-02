import numpy as np

# Check complex conjugate leading subleading eigenvalue lambda_1 with unequal expansion rates:
# Suppose M = [[1, 1, 0], [0, 1, 1], [1, 0, 1]] (cyclic Markov) with p = [0.30, 0.35, 0.35]:
# Let's check eigenvalues and exact L^2(mu) decay rate!
M_spiral = np.array([
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1]
])

def run_detailed_spiral(p):
    p = np.array(p, dtype=float)
    L_img = M_spiral @ p
    exp_rates = L_img / p
    A0 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M_spiral[i, k] > 0:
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
                if M_spiral[i, k] > 0:
                    Wq[k, i] = (p[i] / L_img[i]) ** (1.0 + q)
        return float(np.log(np.max(np.abs(np.linalg.eigvals(Wq)))))

    dq = 1e-6
    psi_pp = (psi(dq) - 2 * psi(0.0) + psi(-dq)) / (dq ** 2)

    A1 = np.zeros((3, 3))
    for k in range(3):
        for i in range(3):
            if M_spiral[i, k] > 0:
                A1[k, i] = (p[i] / L_img[i]) ** 2
    eigvals1 = np.linalg.eigvals(A1)
    all_eigs = np.concatenate([eigvals0, eigvals1])
    all_eigs = all_eigs[np.argsort(-np.abs(all_eigs))]
    lam1 = all_eigs[1]
    kappa = float(-np.log(np.abs(lam1)))

    # Exact L^2(mu) trajectory on piecewise constants
    G0 = np.diag(p / pi)
    v_inv = pi.copy()
    one_cov = p.copy()
    rng = np.random.default_rng(7)
    v0 = rng.normal(size=3) + 1j * rng.normal(size=3)
    v0 = v0 - (one_cov @ v0) * v_inv

    omega = []
    vn = v0.copy()
    for n in range(40):
        omega.append(float(np.real(np.conj(vn) @ G0 @ vn)))
        vn = A0 @ vn
    omega = np.array(omega)
    ns = np.arange(10, 35)
    slope, _ = np.polyfit(ns, np.log(omega[ns]), 1)
    return {
        "p": p,
        "exp_rates": np.round(exp_rates, 5),
        "lam1": lam1,
        "arg_lam1_deg": float(np.degrees(np.angle(lam1))),
        "kappa": kappa,
        "h_KS": h_KS,
        "psi_pp": psi_pp,
        "fitted_decay": float(-slope),
        "2kappa": 2 * kappa,
        "ratio": float(-slope) / (2 * kappa),
        "omega_first_8": np.round(omega[:8], 6)
    }

for p_test in [[1/3, 1/3, 1/3], [0.30, 0.35, 0.35], [0.28, 0.32, 0.40], [0.25, 0.35, 0.40]]:
    r = run_detailed_spiral(p_test)
    print(f"p={r['p']}: lam1={r['lam1']:.5f} (arg={r['arg_lam1_deg']:.2f} deg), kappa={r['kappa']:.6f}, h_KS={r['h_KS']:.6f}, psi''(0)={r['psi_pp']:.6f}, decay={r['fitted_decay']:.6f}, ratio={r['ratio']:.6f}")