#!/usr/bin/env python3
"""Self-contained deterministic verifier for PC-11317 partial result.

Certifies the universal shift-invariant upper bound (Theorem 1 & Corollaries 1-3)
on the regularized-SFF scrambling-time speed limit of arXiv:2404.15403v2 Eqs. (8), (10), (24),
and verifies exact/interval-arithmetic bounds across Models 1-5 using python-flint.

All certified lower bounds are formatted with Decimal ROUND_FLOOR and all certified
upper bounds with Decimal ROUND_CEILING (never round-to-nearest).
"""

from __future__ import annotations

import json
import math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from pathlib import Path

import flint
import numpy as np
from flint import acb, acb_mat, arb, arb_mat, ctx

ctx.dps = 50


def arb_to_exact_bounds(x: arb) -> tuple[Fraction, Fraction]:
    """Return exact rationals (lo, hi) such that lo <= x <= hi for every point in ball x."""
    lo_ball = x.lower()
    hi_ball = x.upper()
    # flint.arb.mid().man_exp() returns (man, exp) with mid == man * 2**exp exactly.
    m_lo, e_lo = lo_ball.mid().man_exp()
    r_lo_m, r_lo_e = lo_ball.rad().man_exp()
    m_lo, e_lo = int(m_lo), int(e_lo)
    r_lo_m, r_lo_e = int(r_lo_m), int(r_lo_e)

    def dyadic(man: int, exp: int) -> Fraction:
        if man == 0:
            return Fraction(0)
        if exp >= 0:
            return Fraction(man << exp, 1)
        return Fraction(man, 1 << (-exp))

    # arb.lower() returns a ball whose midpoint is <= the exact lower endpoint,
    # Wait: lower() is an arb ball guaranteed to enclose <= inf(x), so inf(x) >= mid(lower) - rad(lower).
    lo_q = dyadic(m_lo, e_lo) - dyadic(r_lo_m, r_lo_e)

    m_hi, e_hi = hi_ball.mid().man_exp()
    r_hi_m, r_hi_e = hi_ball.rad().man_exp()
    hi_q = dyadic(int(m_hi), int(e_hi)) + dyadic(int(r_hi_m), int(r_hi_e))

    # Verify against direct arb containment (mid +/- rad of x itself as extra safeguard)
    mx, ex = x.mid().man_exp()
    rx, rex = x.rad().man_exp()
    lo_x = dyadic(int(mx), int(ex)) - dyadic(int(rx), int(rex))
    hi_x = dyadic(int(mx), int(ex)) + dyadic(int(rx), int(rex))
    return min(lo_q, lo_x), max(hi_q, hi_x)


def fmt_floor(x: arb, places: int = 10) -> str:
    """Format a certified lower bound <= inf(x) using exact rational + Decimal ROUND_FLOOR."""
    lo_q, _ = arb_to_exact_bounds(x)
    q = Decimal(10) ** (-places)
    with localcontext() as lc:
        lc.prec = max(80, places + 40)
        lc.rounding = ROUND_FLOOR
        d = Decimal(lo_q.numerator) / Decimal(lo_q.denominator)
        return str(d.quantize(q, rounding=ROUND_FLOOR))


def fmt_ceil(x: arb, places: int = 10) -> str:
    """Format a certified upper bound >= sup(x) using exact rational + Decimal ROUND_CEILING."""
    _, hi_q = arb_to_exact_bounds(x)
    q = Decimal(10) ** (-places)
    with localcontext() as lc:
        lc.prec = max(80, places + 40)
        lc.rounding = ROUND_CEILING
        d = Decimal(hi_q.numerator) / Decimal(hi_q.denominator)
        return str(d.quantize(q, rounding=ROUND_CEILING))


def assert_arb_gt(a: arb, b: arb, msg: str) -> None:
    if not (a > b):
        raise AssertionError(f"{msg}: failed {a} > {b}")


def assert_arb_ge(a: arb, b: arb, msg: str) -> None:
    if not (a >= b):
        raise AssertionError(f"{msg}: failed {a} >= {b}")


def assert_arb_lt(a: arb, b: arb, msg: str) -> None:
    if not (a < b):
        raise AssertionError(f"{msg}: failed {a} < {b}")


def certify_universal_constants() -> dict:
    pi = arb.pi()
    s3 = arb(3).sqrt()
    l_star = s3 - 1
    assert_arb_gt(l_star, arb(0), "l_star > 0")
    res_l = l_star**2 + 2 * l_star - 2
    assert res_l.contains(0), f"l_star root check failed: {res_l}"

    def C_of_l(ell: arb) -> arb:
        return 2 * (pi**2 + 8) * ((2 + ell) / ell) * ell.exp()

    C_star = C_of_l(l_star)
    # Check optimality of l_star against nearby and distant test values
    for ell_test in ["0.1", "0.5", "0.73", "0.734", "1.0", "2.0", "5.0"]:
        assert_arb_gt(C_of_l(arb(ell_test)), C_star, f"C_of_l({ell_test}) > C_star")

    a = 2 * pi / C_star
    assert_arb_gt(a, arb(0), "a > 0")
    assert_arb_lt(a, arb(1) / 2, "a < 1/2")

    # h(u) = u * log(a + u^-2), h'(u) = log(a + u^-2) - 2/(1 + a*u^2)
    def h(u: arb) -> arb:
        return u * (a + u ** (-2)).log()

    def hp(u: arb) -> arb:
        return (a + u ** (-2)).log() - 2 / (1 + a * u**2)

    u_max_dom = (1 - a) ** (-arb(1) / 2)
    # Verify h''(u) < 0 on (0, u_max_dom] because a*u^2 <= a/(1-a) < 1
    assert_arb_lt(a / (1 - a), arb(1), "a/(1-a) < 1 ensures h''(u) < 0 on (0, u_max_dom]")
    assert_arb_lt(hp(u_max_dom), arb(0), "h'(u_max_dom) < 0")

    lo, hi = arb("0.1"), arb("0.9")
    assert_arb_gt(hp(lo), arb(0), "h'(0.1) > 0")
    assert_arb_lt(hp(hi), arb(0), "h'(0.9) < 0")
    for _ in range(140):
        mid = (lo + hi) / 2
        if hp(mid) > 0:
            lo = mid
        else:
            hi = mid
    u_star = lo.union(hi)
    # Re-verify strict sign change on the enclosing ball endpoints
    assert_arb_gt(hp(u_star.lower()), arb(0), "h'(u_lo) > 0")
    assert_arb_lt(hp(u_star.upper()), arb(0), "h'(u_hi) < 0")
    kappa_a = h(u_star)
    prefactor = 2 * kappa_a / (pi * C_star).sqrt()
    large_w_factor = pi / (2 * (C_star - 2 * pi))

    return {
        "objs": {
            "pi": pi,
            "l_star": l_star,
            "C_star": C_star,
            "a": a,
            "u_star": u_star,
            "kappa_a": kappa_a,
            "prefactor": prefactor,
            "large_w_factor": large_w_factor,
        },
        "cert": {
            "l_star_lower": fmt_floor(l_star, 12),
            "l_star_upper": fmt_ceil(l_star, 12),
            "C_star_lower": fmt_floor(C_star, 10),
            "C_star_upper": fmt_ceil(C_star, 10),
            "a_lower": fmt_floor(a, 12),
            "a_upper": fmt_ceil(a, 12),
            "u_star_lower": fmt_floor(u_star, 12),
            "u_star_upper": fmt_ceil(u_star, 12),
            "kappa_a_lower": fmt_floor(kappa_a, 12),
            "kappa_a_upper": fmt_ceil(kappa_a, 12),
            "prefactor_2kappa_over_sqrt_piC_lower": fmt_floor(prefactor, 12),
            "prefactor_2kappa_over_sqrt_piC_upper": fmt_ceil(prefactor, 12),
            "large_w_factor_pi_over_2Cm2pi_lower": fmt_floor(large_w_factor, 12),
            "large_w_factor_pi_over_2Cm2pi_upper": fmt_ceil(large_w_factor, 12),
        },
    }


def random_theorem1_fuzz(consts: dict) -> dict:
    """Numerically verify Theorem 1 on 100 diverse random discrete spectra, strips, shifts, ell."""
    rng = np.random.default_rng(11317)
    C_star_f = float(consts["C_star"].mid())
    a_f = float(consts["a"].mid())
    pi_f = math.pi
    max_ratio = 0.0
    n_cases = 100
    n_positive_rhs = 0
    n_positive_lhs = 0
    for idx in range(n_cases):
        dim = int(rng.integers(2, 16))
        energies = rng.normal(0.0, float(rng.uniform(0.5, 4.0)), size=dim)
        weights = rng.dirichlet(np.ones(dim))
        if idx < 50:
            tau1 = -float(rng.uniform(0.0, 1.5))
            tau2 = float(rng.uniform(0.0, 1.5))
            if tau2 - tau1 < 0.05:
                tau2 += 0.2
            S = float(rng.uniform(-2.0, 12.0))
        else:
            # High-S / narrower-strip regime exercising strictly positive t_s^(24)
            tau1 = -float(rng.uniform(0.0, 0.35))
            tau2 = float(rng.uniform(0.0, 0.35))
            if tau2 - tau1 < 0.03:
                tau2 += 0.08
            S = float(rng.uniform(200.0, 5000.0))
        W = tau2 - tau1
        tm = 0.5 * (tau1 + tau2)
        c0 = float(rng.uniform(-5.0, 5.0))
        ell = float(rng.uniform(0.1, 3.0))

        def lam(t: float) -> float:
            vals = -t * (energies - c0)
            mx = np.max(vals)
            return float(mx + np.log(np.sum(weights * np.exp(vals - mx))))

        l1, l2, lm = lam(tau1), lam(tau2), lam(tm)
        M = max(l1, l2)
        dmid = 0.5 * (l1 + l2) - lm
        us = np.linspace(1e-5, 1.0 - 1e-5, 1000)
        vals = np.array([(M - lam(tau1 + u * W)) / math.sin(pi_f * u) for u in us])
        gamma_approx = float(np.min(vals))
        assert gamma_approx >= (2.0 / pi_f) * (M - lm) * (1.0 - 1e-12), (
            f"Concavity bound violated: {gamma_approx} vs {(2/pi_f)*(M-lm)}"
        )
        assert M - lm >= max(0.5 * M, dmid) - 1e-12
        C_ell = 2.0 * (pi_f**2 + 8.0) * ((2.0 + ell) / ell) * math.exp(ell)
        num = 2.0 * M + S
        if num > 0:
            ts_24 = (W / pi_f) * math.log(num / (C_ell * gamma_approx))
            if S <= 0:
                assert ts_24 < 1e-12, f"Expected trivial bound for S<=0, got {ts_24}"
            else:
                rhs = (W / pi_f) * math.log(a_f + pi_f * S / (2.0 * C_star_f * dmid))
                assert ts_24 <= rhs + 1e-11, f"Theorem 1 violated: {ts_24} > {rhs}"
                if rhs > 0:
                    n_positive_rhs += 1
                    max_ratio = max(max_ratio, ts_24 / rhs)
                if ts_24 > 0:
                    n_positive_lhs += 1
    assert n_positive_lhs >= 10, f"Expected >=10 positive lhs cases, got {n_positive_lhs}"
    # Check sharpness of 2/pi for affine Lambda(tau) = -tau * E_* (E_* = 3.0)
    E_star = arb(3)
    tau1_a, tau2_a = arb(-1) / 2, arb(1)
    W_a = tau2_a - tau1_a
    M_a = -tau1_a * E_star
    lm_a = -((tau1_a + tau2_a) / 2) * E_star
    bound_a = (arb(2) / arb.pi()) * (M_a - lm_a)
    exact_aff = W_a * E_star / arb.pi()
    assert (bound_a - exact_aff).contains(0), "Affine sharpness identity failed"
    return {
        "n_cases_checked": n_cases,
        "n_positive_rhs": n_positive_rhs,
        "n_positive_lhs": n_positive_lhs,
        "all_passed": True,
        "max_positive_lhs_over_rhs": round(max_ratio, 10),
        "affine_2_over_pi_sharp": True,
    }


def gamma_fn(x: arb) -> arb:
    """gamma(x) = ln(cosh(x) / cosh^2(x/2))."""
    return x.cosh().log() - 2 * (x / 2).cosh().log()


def certify_model1_qubits(consts: dict) -> dict:
    """Model 1: H = sum_{i=1}^N h Z_i, N_S = alpha*N, N_E = (1-alpha)*N."""
    pi = consts["pi"]
    C_star = consts["C_star"]
    pref = consts["prefactor"]
    lwf = consts["large_w_factor"]
    ln2 = arb(2).log()

    # Exact triviality threshold x_triv for alpha = 1/4 and alpha = 1/2
    def solve_x_triv(alpha_q: Fraction) -> arb:
        target = arb(alpha_q.numerator) * ln2 / (2 * arb(alpha_q.denominator - alpha_q.numerator))
        lo, hi = arb("0.1"), arb("5.0")
        assert_arb_lt(gamma_fn(lo), target, "gamma(lo) < target")
        assert_arb_gt(gamma_fn(hi), target, "gamma(hi) > target")
        for _ in range(140):
            mid = (lo + hi) / 2
            if gamma_fn(mid) < target:
                lo = mid
            else:
                hi = mid
        sol = lo.union(hi)
        assert_arb_lt(gamma_fn(sol.lower()), target, "x_triv lower")
        assert_arb_gt(gamma_fn(sol.upper()), target, "x_triv upper")
        return sol

    x_triv_14 = solve_x_triv(Fraction(1, 4))
    x_triv_12 = solve_x_triv(Fraction(1, 2))

    # Uniform-in-(alpha, beta*h, N) upper bound on h * t_s^(24) using delta_0 = 2/h
    dm_s_2 = arb(2).cosh().log() / 2 - arb(1).cosh().log()
    thresh_s = lwf * (ln2 / 2)
    assert_arb_gt(dm_s_2, thresh_s, "Model 1 uniform large-W condition")
    univ_bound = pref * arb(2).cosh() * (ln2 / 2).sqrt()

    # Specific nontrivial case: alpha = 1/4, beta*h = 0.5
    bh = arb("0.5")
    gam_05 = gamma_fn(bh)
    s_plus_rate = ln2 / 8 - arb(3) * gam_05 / 4
    assert_arb_gt(s_plus_rate, arb(0), "Model 1 (1/4, 0.5) has f_beta^2 > P_scr")

    # Use delta_- = delta_+ = 0.5/h on [-0.5/h, 0.5/h]
    d0 = arb("0.5")
    # V_min / (N * h^2) = (1/4)*sech(0.5)^2 + (3/4)*sech(0.75)^2
    v0_rate = arb(1) / (4 * d0.cosh() ** 2) + arb(3) / (4 * (bh / 2 + d0).cosh() ** 2)
    dm_left = (
        arb(1) / 4 * (d0.cosh().log() / 2 - (d0 / 2).cosh().log())
        + arb(3) / 4 * (((bh / 2 - d0).cosh().log() + (bh / 2).cosh().log()) / 2 - (bh / 2 - d0 / 2).cosh().log())
    )
    dm_right = (
        arb(1) / 4 * (d0.cosh().log() / 2 - (d0 / 2).cosh().log())
        + arb(3) / 4 * (((bh / 2).cosh().log() + (bh / 2 + d0).cosh().log()) / 2 - (bh / 2 + d0 / 2).cosh().log())
    )
    thresh_05 = lwf * s_plus_rate
    assert_arb_gt(dm_left, thresh_05, "Model 1 (1/4,0.5) left large-W")
    assert_arb_gt(dm_right, thresh_05, "Model 1 (1/4,0.5) right large-W")
    bound_05 = pref * (s_plus_rate / v0_rate).sqrt()

    # Exact direct Eq. (13) drop time h * t_K for alpha = 1/4, beta*h = 0.5:
    # K_beta(t) <= P_scr <=> f_1(t) := cos(x)^2 * ((cosh(bh) + cos(2x)) / (2*cosh(bh)))^3 <= 2^(-1/2)
    def K_per_block(x: arb) -> arb:
        return x.cos() ** 2 * ((bh.cosh() + (2 * x).cos()) / (2 * bh.cosh())) ** 3

    target_K = arb(2) ** (-arb(1) / 2)
    lo, hi = arb("0.01"), arb("1.0")
    assert_arb_gt(K_per_block(lo), target_K, "K(0.01) > 2^(-1/2)")
    assert_arb_lt(K_per_block(hi), target_K, "K(1.0) < 2^(-1/2)")
    for _ in range(140):
        mid = (lo + hi) / 2
        if K_per_block(mid) > target_K:
            lo = mid
        else:
            hi = mid
    t_K_05 = lo.union(hi)
    # Re-verify strict monotonicity bracket
    assert_arb_lt(K_per_block(t_K_05.upper()), target_K, "K(t_K_upper) < 2^(-1/2)")
    assert_arb_gt(K_per_block(t_K_05.lower()), target_K, "K(t_K_lower) > 2^(-1/2)")

    # Sub-extensive subsystem N_S = N^kappa (kappa = 1/2) at beta*h = 0.5, S_2,S = N_S * ln(2)
    kappa_sub_rows = []
    for N_val in [10**2, 10**4, 10**6, 10**8]:
        N_a = arb(N_val)
        NS_a = N_a.sqrt()
        NE_a = N_a - NS_a
        S_val = NS_a * ln2 / 2 - NE_a * gam_05
        # For N >= 100 at bh = 0.5, S_val is already < 0! Test with bh = 0.1 so f_beta^2 > P_scr at N=100,10^4
        kappa_sub_rows.append({"N": N_val, "S_bh0.5_upper": fmt_ceil(S_val, 8)})

    # Also evaluate exact symmetric-strip h*t_s^(24) (c0 = 0, tau1 = -W/2, tau2 = W/2, ell = l*)
    # at beta*h = 0.5, alpha = 1/4 for N = 16, 100, 10^4, 10^6 with W = 0.15/h (and max over grid)
    sym_rows = []
    W_grid = [0.02 * i for i in range(1, 50)]
    for N_val in [16, 100, 10**4, 10**6]:
        best = None
        for Wf in W_grid:
            W = arb(str(Wf))
            tau1, tau2 = -W / 2, W / 2
            # shift c0 = 0 => Lambda(tau) = (N/4)*log cosh(tau) + (3N/4)*log(cosh(0.25+tau)/cosh(0.25))
            def lam_n(t: arb) -> arb:
                return (arb(N_val) / 4) * t.cosh().log() + (3 * arb(N_val) / 4) * ((arb("0.25") + t).cosh() / arb("0.25").cosh()).log()
            # Choose shift c0 so lam(tau1) == lam(tau2) for tightest symmetric Gamma
            c0 = -(lam_n(tau2) - lam_n(tau1)) / W
            def lam_s(t: arb) -> arb:
                return lam_n(t) + c0 * t
            M_s = lam_s(tau1)
            # Upper bound Gamma by evaluating at midpoint tau = 0 (valid lower bound on t_s^(24)!)
            gam_upper = M_s - lam_s(arb(0))
            num = 2 * M_s + arb(N_val) * s_plus_rate
            if num > 0 and gam_upper > 0:
                val = (W / pi) * (num / (C_star * gam_upper)).log()
                if best is None or val.lower() > best.lower():
                    best = val
        assert best is not None
        assert_arb_lt(best, bound_05, f"Model 1 sym lower-bound value < Corollary 1 ceiling at N={N_val}")
        sym_rows.append({"N": N_val, "h_ts_sym_lower_bound": fmt_floor(best, 8), "h_ts_cor1_upper": fmt_ceil(bound_05, 8)})

    return {
        "x_triv_alpha_1_4_lower": fmt_floor(x_triv_14, 12),
        "x_triv_alpha_1_4_upper": fmt_ceil(x_triv_14, 12),
        "x_triv_alpha_1_2_lower": fmt_floor(x_triv_12, 12),
        "x_triv_alpha_1_2_upper": fmt_ceil(x_triv_12, 12),
        "uniform_all_alpha_bh_N_delta0_times_h": "2",
        "uniform_dm_s_lower": fmt_floor(dm_s_2, 12),
        "uniform_thresh_s_upper": fmt_ceil(thresh_s, 12),
        "uniform_h_ts_upper": fmt_ceil(univ_bound, 12),
        "case_alpha_1_4_bh_0_5": {
            "gamma_lower": fmt_floor(gam_05, 12),
            "gamma_upper": fmt_ceil(gam_05, 12),
            "s_plus_per_site_lower": fmt_floor(s_plus_rate, 12),
            "s_plus_per_site_upper": fmt_ceil(s_plus_rate, 12),
            "v0_per_site_lower": fmt_floor(v0_rate, 12),
            "dm_left_per_site_lower": fmt_floor(dm_left, 12),
            "dm_right_per_site_lower": fmt_floor(dm_right, 12),
            "large_w_thresh_per_site_upper": fmt_ceil(thresh_05, 12),
            "h_ts_cor1_upper_all_N": fmt_ceil(bound_05, 12),
            "direct_eq13_h_tK_lower": fmt_floor(t_K_05, 12),
            "direct_eq13_h_tK_upper": fmt_ceil(t_K_05, 12),
            "sym_strip_vs_ceiling": sym_rows,
        },
        "subextensive_kappa_half_bh_0_5_triviality": kappa_sub_rows,
    }


def kron(A: arb_mat, B: arb_mat) -> arb_mat:
    m, n = A.nrows(), A.ncols()
    p, q = B.nrows(), B.ncols()
    M = arb_mat(m * p, n * q)
    for i in range(m):
        for j in range(n):
            v = A[i, j]
            if v != 0:
                for r in range(p):
                    for s in range(q):
                        M[i * p + r, j * q + s] = v * B[r, s]
    return M


def kron_list(ops: list[arb_mat]) -> arb_mat:
    res = ops[0]
    for op in ops[1:]:
        res = kron(res, op)
    return res


def certify_model2_noncommuting_blocks(consts: dict) -> dict:
    """Model 2: N = 4m qubits in m identical non-commuting 2-local 4-qubit blocks (J=g=1)."""
    pref = consts["prefactor"]
    lwf = consts["large_w_factor"]
    ln2 = arb(2).log()

    I2 = arb_mat([[1, 0], [0, 1]])
    X = arb_mat([[0, 1], [1, 0]])
    Z = arb_mat([[1, 0], [0, -1]])

    h1 = -(kron_list([Z, Z, I2, I2]) + kron_list([I2, Z, Z, I2]) + kron_list([I2, I2, Z, Z])) - (
        kron_list([X, I2, I2, I2])
        + kron_list([I2, X, I2, I2])
        + kron_list([I2, I2, X, I2])
        + kron_list([I2, I2, I2, X])
    )
    hE = -(kron_list([Z, Z, I2]) + kron_list([I2, Z, Z])) - (
        kron_list([X, I2, I2]) + kron_list([I2, X, I2]) + kron_list([I2, I2, X])
    )
    h1_sq = h1 * h1
    norm_h1_ub = arb(7)  # triangle inequality on 7 Pauli terms of norm 1

    # Beta = 1.0: certify triviality (f_beta1^2 < 2^-1/2 => S < 0)
    b1 = arb(1)
    eE_h1 = (-b1 / 2 * hE).exp()
    eE_f1 = (-b1 * hE).exp()
    f_sq_b1 = eE_h1.trace() ** 2 / (8 * eE_f1.trace())
    s_plus_b1 = f_sq_b1.log() + ln2 / 2
    assert_arb_lt(s_plus_b1, arb(0), "Model 2 beta=1.0 is Eq.(18)-trivial")

    # Beta = 0.5: nontrivial (f_beta1^2 > 2^-1/2 => S > 0)
    beta = arb("0.5")
    eE_half = (-beta / 2 * hE).exp()
    eE_full = (-beta * hE).exp()
    P1 = kron(I2, eE_half) * (arb(1) / (2 * eE_half.trace()))
    f_sq = eE_half.trace() ** 2 / (8 * eE_full.trace())
    s_plus_1 = f_sq.log() + ln2 / 2
    assert_arb_gt(s_plus_1, arb(0), "Model 2 beta=0.5 has f_beta^2 > P_scr")

    def Z_moments(tau: arb) -> tuple[arb, arb, arb]:
        em = (-tau * h1).exp() * P1
        return em.trace(), -(h1 * em).trace(), (h1_sq * em).trace()

    def Lam1(tau: arb) -> arb:
        return ((-tau * h1).exp() * P1).trace().log()

    # Exact Loewner enclosure for Lambda_1''(tau) on [-0.3, 0.3] using 60 subintervals
    # For |tau - m_k| <= r: exp(-||h1|| r) Z(m_k) <= Z(tau) <= exp(+||h1|| r) Z(m_k),
    # exp(-||h1|| r) Z''(m_k) <= Z''(tau) <= exp(+||h1|| r) Z''(m_k),
    # and since Z'' > 0, Z' is strictly increasing so Z'(a_k) <= Z'(tau) <= Z'(b_k).
    d0 = arb("0.3")
    nsub = 60
    v_min_1 = None
    for k in range(nsub):
        ak = -d0 + (2 * d0) * k / nsub
        bk = -d0 + (2 * d0) * (k + 1) / nsub
        mk = (ak + bk) / 2
        r = (bk - ak) / 2
        fac_lo = (-norm_h1_ub * r).exp()
        fac_hi = (norm_h1_ub * r).exp()
        z0_m, _, z2_m = Z_moments(mk)
        _, z1_a, _ = Z_moments(ak)
        _, z1_b, _ = Z_moments(bk)
        z0_lo = fac_lo * z0_m
        z0_hi = fac_hi * z0_m
        z2_lo = fac_lo * z2_m
        # Upper bound on (Z'(tau))^2 is max(Z'(a_k)^2, Z'(b_k)^2)
        z1_sq_hi = (z1_a**2).max(z1_b**2)
        # Rigorous lower bound on (Z2*Z0 - Z1^2) / Z0^2
        lam2_lo = (z2_lo * z0_lo - z1_sq_hi) / (z0_hi**2)
        if v_min_1 is None or lam2_lo.lower() < v_min_1.lower():
            v_min_1 = lam2_lo.lower()
    assert v_min_1 is not None
    assert_arb_gt(v_min_1, arb(0), "Model 2 V_min_1 > 0")

    dm_left = (Lam1(-d0) + Lam1(arb(0))) / 2 - Lam1(-d0 / 2)
    dm_right = (Lam1(arb(0)) + Lam1(d0)) / 2 - Lam1(d0 / 2)
    thresh_1 = lwf * s_plus_1
    assert_arb_gt(dm_left, thresh_1, "Model 2 left large-W condition")
    assert_arb_gt(dm_right, thresh_1, "Model 2 right large-W condition")

    cor1_bound = pref * (s_plus_1 / v_min_1).sqrt()

    # Certify direct Eq. (13) drop time t_K via acb_mat.exp() on block characteristic function
    P1_c = acb_mat(P1)
    h1_c = acb_mat(h1)

    def K1_exact(t: arb) -> arb:
        U = (h1_c * acb(0, -1) * acb(t)).exp()
        phi = (U * P1_c).trace()
        return f_sq * (phi.real**2 + phi.imag**2)

    target_K = arb(2) ** (-arb(1) / 2)
    # Also verify exact Corollary 3 fourth-moment bound on [0, t0]
    mu1 = (h1 * P1).trace()
    I16 = arb_mat(16, 16)
    for i in range(16):
        I16[i, i] = arb(1)
    dh = h1 - mu1 * I16
    dh2 = dh * dh
    sig2 = (dh2 * P1).trace()
    m4 = (dh2 * dh2 * P1).trace()
    t0_m4 = (6 * sig2 / (m4 + 3 * sig2**2)).sqrt()
    t_K_cor3 = (2 * s_plus_1 / sig2).sqrt()
    assert_arb_lt(t_K_cor3, t0_m4, "Model 2 Corollary 3 applicability t_K_cor3 < t0")
    assert_arb_lt(K1_exact(t_K_cor3), target_K, "Model 2 direct K1(t_K_cor3) < 2^(-1/2)")

    # Tight binary search for exact K1(t) = 2^(-1/2)
    lo, hi = arb("0.01"), t_K_cor3
    assert_arb_gt(K1_exact(lo), target_K, "Model 2 K1(0.01) > 2^(-1/2)")
    for _ in range(45):
        mid = (lo + hi) / 2
        if K1_exact(mid) > target_K:
            lo = mid
        else:
            hi = mid
    t_K_exact = lo.union(hi)
    assert_arb_gt(K1_exact(t_K_exact.lower()), target_K, "Model 2 K1(t_K_lo) > 2^(-1/2)")
    assert_arb_lt(K1_exact(t_K_exact.upper()), target_K, "Model 2 K1(t_K_hi) < 2^(-1/2)")

    # Formally certify K1 is strictly decreasing on (0, t_K_exact.upper()] so t_K is the unique first crossing.
    # K1'(t) = 2*f_sq*Re(conj(phi(t))*phi'(t)), K1'(0) = 0,
    # K1''(t) = 2*f_sq*(|phi'(t)|^2 + Re(conj(phi(t))*phi''(t))).
    # Use ||h1|| <= 7 and perturbation bound on subintervals:
    # For |t - m| <= r: |phi(t) - phi(m)| <= 7*r, |phi'(t) - phi'(m)| <= 49*r, |phi''(t) - phi''(m)| <= 343*r
    # (since |exp(-i*t*E) - exp(-i*m*E)| <= |E|*r <= 7*r, and |E|^k <= 7^k).
    h1_sq_c = acb_mat(h1_sq)
    for k in range(5):
        # Certify K1''(t) < 0 on [0, 0.05] (5 subintervals of width 0.01, r = 0.005)
        mk = arb("0.005") + arb("0.01") * k
        r = arb("0.005")
        U_m = (h1_c * acb(0, -1) * acb(mk)).exp() * P1_c
        ph0 = U_m.trace()
        ph1 = (h1_c * acb(0, -1) * U_m).trace()
        ph2 = (-h1_sq_c * U_m).trace()
        err0 = arb(7) * r
        err1 = arb(49) * r
        err2 = arb(343) * r
        # Conservative interval enclosures on |phi'(t)|^2 and Re(conj(phi(t))*phi''(t))
        p0_re = ph0.real + arb(0, err0)
        p0_im = ph0.imag + arb(0, err0)
        p1_re = ph1.real + arb(0, err1)
        p1_im = ph1.imag + arb(0, err1)
        p2_re = ph2.real + arb(0, err2)
        p2_im = ph2.imag + arb(0, err2)
        k1_dd_ub = 2 * f_sq * (p1_re**2 + p1_im**2 + p0_re * p2_re + p0_im * p2_im)
        assert_arb_lt(k1_dd_ub, arb(0), f"Model 2 K1'' < 0 on subinterval {k} of [0, 0.05]")
    # Certify K1'(t) < 0 on [0.05, 0.12] (28 subintervals of width 0.0025, r = 0.00125)
    for k in range(28):
        mk = arb("0.05125") + arb("0.0025") * k
        r = arb("0.00125")
        U_m = (h1_c * acb(0, -1) * acb(mk)).exp() * P1_c
        ph0 = U_m.trace()
        ph1 = (h1_c * acb(0, -1) * U_m).trace()
        err0 = arb(7) * r
        err1 = arb(49) * r
        p0_re = ph0.real + arb(0, err0)
        p0_im = ph0.imag + arb(0, err0)
        p1_re = ph1.real + arb(0, err1)
        p1_im = ph1.imag + arb(0, err1)
        k1_d_ub = 2 * f_sq * (p0_re * p1_re + p0_im * p1_im)
        assert_arb_lt(k1_d_ub, arb(0), f"Model 2 K1' < 0 on subinterval {k} of [0.05, 0.12]")
    assert_arb_lt(t_K_exact.upper(), arb("0.12"), "Model 2 t_K_exact.upper() < 0.12")

    return {
        "beta_1_0_f_beta1_sq_upper": fmt_ceil(f_sq_b1, 10),
        "beta_1_0_s_plus_1_upper": fmt_ceil(s_plus_b1, 10),
        "beta_0_5": {
            "f_beta1_sq_lower": fmt_floor(f_sq, 10),
            "f_beta1_sq_upper": fmt_ceil(f_sq, 10),
            "s_plus_1_lower": fmt_floor(s_plus_1, 10),
            "s_plus_1_upper": fmt_ceil(s_plus_1, 10),
            "delta_0": "0.3",
            "n_subintervals": nsub,
            "V_min_1_lower": fmt_floor(v_min_1, 10),
            "dm_left_1_lower": fmt_floor(dm_left, 10),
            "dm_right_1_lower": fmt_floor(dm_right, 10),
            "large_w_thresh_1_upper": fmt_ceil(thresh_1, 10),
            "ts_cor1_upper_all_m": fmt_ceil(cor1_bound, 10),
            "sigma1_sq_lower": fmt_floor(sig2, 10),
            "m4_1_upper": fmt_ceil(m4, 10),
            "cor3_t0_lower": fmt_floor(t0_m4, 10),
            "cor3_tK_upper_all_m": fmt_ceil(t_K_cor3, 10),
            "direct_eq13_tK_lower": fmt_floor(t_K_exact, 10),
            "direct_eq13_tK_upper": fmt_ceil(t_K_exact, 10),
            "direct_eq13_monotone_certified_on": "[0, 0.12]",
        },
    }


def certify_model3_classical_ising(consts: dict) -> dict:
    """Model 3: Classical 1D periodic Ising chain with S-E boundary coupling."""
    pref = consts["prefactor"]
    lwf = consts["large_w_factor"]
    ln2 = arb(2).log()

    # Brute-force cross-check of exact transfer-matrix formula
    max_bf_err = 0.0
    test_cases = [(2, 2, 0.0, 0.4), (2, 2, 0.5, 0.4), (3, 3, 0.7, -0.2), (2, 4, 1.0, -0.3), (3, 5, 0.4, 0.6)]
    for NS, NE, beta_f, tau_f in test_cases:
        N = NS + NE
        num = 0.0
        den = 0.0
        for s in range(1 << N):
            z = [1 if (s >> i) & 1 else -1 for i in range(N)]
            H = -sum(z[i] * z[(i + 1) % N] for i in range(N))
            HE = -sum(z[i] * z[i + 1] for i in range(NS, N - 1))
            w = math.exp(-0.5 * beta_f * HE)
            num += math.exp(-tau_f * H) * w
            den += w
        bf = num / den
        tS = math.tanh(tau_f)
        tE = math.tanh(0.5 * beta_f + tau_f)
        tm = (
            (math.cosh(tau_f) ** (NS - 1))
            * ((math.cosh(0.5 * beta_f + tau_f) / math.cosh(0.5 * beta_f)) ** (NE - 1))
            * (math.cosh(tau_f) ** 2 + (tS ** (NS - 1)) * (tE ** (NE - 1)) * (math.sinh(tau_f) ** 2))
        )
        max_bf_err = max(max_bf_err, abs(bf - tm))
    assert max_bf_err < 1e-13, f"Ising TM vs BF mismatch: {max_bf_err}"

    # Uniform-in-(beta*J, N_E>=2) bound for ALL N_S >= 58 using delta_0 = 2/J:
    # Delta_mid(tau1, tau2) >= ((N_S - 1)*sech^2(2) - 4) * J^2 * W^2 / 8
    coeff_58 = arb(57) / (arb(2).cosh() ** 2) - 4
    assert_arb_gt(coeff_58, arb(0), "Model 3 N_S >= 58 curvature margin > 0")
    dm_large_58 = arb(57) * (arb(2).cosh().log() / 2 - arb(1).cosh().log()) - arb(2).cosh().log()
    thresh_58 = lwf * (arb(58) * ln2 / 2)
    assert_arb_gt(dm_large_58, thresh_58, "Model 3 N_S >= 58 large-W check")
    bound_NS58 = pref * (arb(58) * ln2 / (2 * coeff_58)).sqrt()

    # Specific N_S = N/4, N_E = 3N/4, beta*J = 0.5, for all N >= 232 (N_S >= 58):
    # Asymptotic limit as N -> inf matches Model 1's uniform bound with h=J
    bh = arb("0.5")
    gam_05 = gamma_fn(bh)
    # Using exact finite-N S_+ <= (N/8)*ln2 - (3N/4 - 1)*gam_05, and V_eff/N >= ((1/4-1/N)*sech^2(2) - 4/N)
    N_ref = arb(232)
    s_plus_232 = (N_ref / 8) * ln2 - (3 * N_ref / 4 - 1) * gam_05
    v_eff_232 = (N_ref / 4 - 1) / (arb(2).cosh() ** 2) - 4
    bound_232 = pref * (s_plus_232 / v_eff_232).sqrt()
    asymp_coeff = pref * ((ln2 / 8 - arb(3) * gam_05 / 4) / (arb(1) / (4 * arb(2).cosh() ** 2))).sqrt()

    # Direct Eq. (13) upper bound on J*t_K for alpha=1/4, beta*J=0.5, N>=232 (on J*t in [0, pi/4]):
    # Note: f_beta^2 * |cosh(J*(beta/2+i*t))/cosh(J*beta/2)|^(2(N_E-1))
    #       = ((cosh(J*beta)+cos(2*J*t))/(2*cosh(J*beta)))^(N_E-1)
    # (already includes f_beta^2; do NOT multiply by f_beta^2 again!).
    # Since |bracket| <= 1 for J*t in [0, pi/4] and P_scr = 2^(-N/8),
    # (1/N)*log(K_beta(t)/P_scr) <= (ln 2)/8
    #     + 2*(1/4 - 1/N)*log(cos(J*t))
    #     + (3/4 - 1/N)*log((cosh(J*beta)+cos(2*J*t))/(2*cosh(J*beta))).
    # Both log factors are strictly negative, so each -1/N term is positive and strictly
    # decreasing in N; hence N = 232 is the worst case for all N >= 232.
    x_test = arb("0.25")
    assert_arb_lt(x_test, arb.pi() / 4, "x_test < pi/4")
    log_cos_term = x_test.cos().log()
    log_bath_term = ((bh.cosh() + (2 * x_test).cos()) / (2 * bh.cosh())).log()
    assert_arb_lt(log_cos_term, arb(0), "log(cos(0.25)) < 0 for -1/N monotonicity")
    assert_arb_lt(log_bath_term, arb(0), "log((cosh(0.5)+cos(0.5))/(2cosh(0.5))) < 0 for -1/N monotonicity")
    log_ratio_per_N = (
        ln2 / 8
        + 2 * (arb(1) / 4 - arb(1) / 232) * log_cos_term
        + (arb(3) / 4 - arb(1) / 232) * log_bath_term
    )
    assert_arb_lt(log_ratio_per_N, arb(0), "Model 3 direct Eq.(13) K(0.25/J) < P_scr for all N>=232")

    # Cross-check against exact complex transfer-matrix K_beta(0.25/J) / P_scr at N=232 and N=512
    for N_chk in [232, 512]:
        NS_c, NE_c = N_chk // 4, 3 * N_chk // 4
        ix = acb(0, x_test)
        z_c = (
            ix.cosh() ** (NS_c - 1)
            * ((bh / 2 + ix).cosh() / (bh / 2).cosh()) ** (NE_c - 1)
            * (ix.cosh() ** 2 + ix.tanh() ** (NS_c - 1) * (bh / 2 + ix).tanh() ** (NE_c - 1) * ix.sinh() ** 2)
        )
        f_sq_c = (-(NE_c - 1) * gam_05).exp()
        K_exact_c = f_sq_c * (z_c.real**2 + z_c.imag**2)
        exact_log_ratio_per_N = (K_exact_c.log() + arb(N_chk) * ln2 / 8) / arb(N_chk)
        assert_arb_le_val = log_ratio_per_N - exact_log_ratio_per_N
        assert_arb_ge(assert_arb_le_val, arb(0), f"Model 3 exact K/P_scr <= bound at N={N_chk}")
        if N_chk == 232:
            exact_log_ratio_232 = exact_log_ratio_per_N

    return {
        "tm_vs_bruteforce_max_err": float(f"{max_bf_err:.3e}"),
        "tm_vs_bruteforce_cases": len(test_cases),
        "uniform_all_beta_NS_ge_58": {
            "coeff_58_lower": fmt_floor(coeff_58, 10),
            "dm_large_58_lower": fmt_floor(dm_large_58, 10),
            "thresh_58_upper": fmt_ceil(thresh_58, 10),
            "J_ts_cor1_upper_NS58": fmt_ceil(bound_NS58, 10),
        },
        "alpha_1_4_bh_0_5_N_ge_232": {
            "J_ts_cor1_upper_N232": fmt_ceil(bound_232, 10),
            "J_ts_cor1_asymp_limit_upper": fmt_ceil(asymp_coeff, 10),
            "direct_eq13_J_tK_upper_all_N_ge_232": "0.25",
            "log_K_over_Pscr_per_N_at_0_25_upper": fmt_ceil(log_ratio_per_N, 10),
            "exact_log_K_over_Pscr_per_N_at_0_25_N232_lower": fmt_floor(exact_log_ratio_232, 10),
            "exact_log_K_over_Pscr_per_N_at_0_25_N232_upper": fmt_ceil(exact_log_ratio_232, 10),
        },
    }


def certify_counterexample_no_midpoint_cutoffs(consts: dict) -> dict:
    """Certify the N = 8000m counterexample showing Corollary 1's midpoint cutoffs
    and uniform tilted-variance hypothesis cannot be dropped.

    N = 8000m, N_S = N/4 = 2000m, N_E = 3N/4 = 6000m, single-qubit eigenvalues {0, omega_i}
    (zero energy shift c0 = 0): m unit-gap bath qubits (omega_i = 1) and 7999m remaining
    qubits (2000m system + 5999m bath) with gap omega_i = N^-2, canonical bath at fixed beta > 0,
    P_scr = 2^(-N_S/2) = 2^(-1000m).
    """
    pi = consts["pi"]
    C_star = consts["C_star"]
    lwf = consts["large_w_factor"]
    ln2 = arb(2).log()

    asymp_slope = (arb(999) / C_star).log() / pi
    assert_arb_gt(asymp_slope, arb(0), "Counterexample asymptotic slope > 0")
    right_cutoff_in_m_ln2 = lwf * 999
    right_cutoff_abs_per_m = lwf * 999 * ln2
    assert_arb_gt(right_cutoff_in_m_ln2, arb(1) / 2, "Right midpoint cutoff exceeds unit-gap ceiling ln(2)/2")

    rows = []
    for beta_s in ["0.5", "1", "2", "5"]:
        beta = arb(beta_s)
        gam_unit = (beta / 2).cosh().log() - 2 * (beta / 4).cosh().log()
        assert_arb_lt(gam_unit, ln2, "Unit-gap gamma(beta/2) < ln 2")
        cv_per_N_lb = (beta**2 / 4) / ((beta / 2).cosh() ** 2) / 8000
        # Fixed window [-1, 1] uniform tilted-variance lower bound from unit-gap bath qubits
        v_fixed_per_N_lb = (arb(1) / 4) / (((beta / 2 + 1) / 2).cosh() ** 2) / 8000
        # Unit-gap asymptotic midpoint-defect ceilings (for all delta_+, delta_- > 0)
        dm_unit_r_sup = (1 + (-beta / 2).exp()).log() / 2
        dm_unit_l_sup = (1 + (beta / 2).exp()).log() / 2
        assert_arb_lt(dm_unit_r_sup, ln2 / 2, "Unit-gap right midpoint ceiling < ln(2)/2")

        for m in [1, 10, 100]:
            N = arb(8000 * m)
            W = beta * N.log()
            g = N ** (-2)
            xg = beta * g / 2
            gam_g = xg.cosh().log() - 2 * (xg / 2).cosh().log()
            # Check small-gap bound: -ln f_{beta,g}^2 <= beta*g/2, sum over 5999m < N gives < beta/(2N) < beta/N
            assert_arb_lt(5999 * m * gam_g, beta / N, "Small-gap bath fidelity loss < beta/N")
            S_exact = 1000 * m * ln2 - m * gam_unit - 5999 * m * gam_g
            S_lb = 999 * m * ln2 - beta / N
            assert_arb_ge(S_exact, S_lb, f"S_exact >= S_lb at beta={beta_s}, m={m}")
            assert_arb_gt(S_lb, arb(0), f"S_lb > 0 at beta={beta_s}, m={m}")

            # At c0 = 0 and eigenvalues {0, omega_i}, Lambda'(tau) <= 0 on [0, W], so M = Lambda(0) = 0.
            def neg_lam(t: arb) -> arb:
                s_term = 2000 * m * (arb(2) / (1 + (-t * g).exp())).log()
                b_small = 5999 * m * ((1 + (-beta * g / 2).exp()) / (1 + (-(beta / 2 + t) * g).exp())).log()
                b_unit = m * ((1 + (-beta / 2).exp()) / (1 + (-(beta / 2 + t)).exp())).log()
                return s_term + b_small + b_unit

            gam_at_mid = neg_lam(W / 2)
            gam_at_W = neg_lam(W)
            gam_ub = m * ln2 + W / (2 * N)
            assert_arb_le(gam_at_mid, gam_at_W, "Monotonicity -Lambda(W/2) <= -Lambda(W)")
            assert_arb_le(gam_at_W, gam_ub, f"-Lambda(W) <= m ln 2 + W/(2N) at beta={beta_s}, m={m}")

            # Lower bound on Eq. (24) at optimal ell = l_star
            ts_lb_simple = (W / pi) * (S_lb / (C_star * gam_ub)).log()
            ts_lb_mid = (W / pi) * (S_exact / (C_star * gam_at_mid)).log()
            assert_arb_gt(ts_lb_simple, arb(0), f"Simple lower bound > 0 at beta={beta_s}, m={m}")
            assert_arb_ge(ts_lb_mid, ts_lb_simple, "Exact-mid bound >= simple bound")

            row = {
                "beta": beta_s,
                "m": m,
                "N": 8000 * m,
                "S_lb_lower": fmt_floor(S_lb, 8),
                "Gamma_ub_upper": fmt_ceil(gam_ub, 8),
                "ts_over_beta_lnN_simple_lower": fmt_floor(ts_lb_simple / W, 10),
                "ts_over_beta_lnN_mid_lower": fmt_floor(ts_lb_mid / W, 10),
                "Cv_bath_over_N_lower": fmt_floor(cv_per_N_lb, 10),
                "V_fixed_pm1_over_N_lower": fmt_floor(v_fixed_per_N_lb, 10),
            }
            if m == 1:
                # Verify both midpoint cutoffs fail on [-100, 100] at m = 1 for beta in {0.5, 1, 2, 5}
                def lam(t: arb) -> arb:
                    return -neg_lam(t)
                dm_r_100 = (lam(arb(0)) + lam(arb(100))) / 2 - lam(arb(50))
                dm_l_100 = (lam(arb(-100)) + lam(arb(0))) / 2 - lam(arb(-50))
                thresh_lb = lwf * S_lb
                assert_arb_lt(dm_r_100, thresh_lb, f"Right cutoff fails on [0,100] beta={beta_s}")
                assert_arb_lt(dm_l_100, thresh_lb, f"Left cutoff fails on [-100,0] beta={beta_s}")
                assert_arb_lt(dm_unit_l_sup * m, thresh_lb, f"Unit-gap left ceiling < thresh beta={beta_s}")
                row["dm_right_0_100_upper"] = fmt_ceil(dm_r_100, 8)
                row["dm_left_m100_0_upper"] = fmt_ceil(dm_l_100, 8)
                row["cor1_thresh_lb_lower"] = fmt_floor(thresh_lb, 8)
                rows.append(row)
            elif m == 100:
                rows.append(row)

    # Also verify collapse of Lambda''(delta_+) when delta_+ = N^2 (at beta=1, m=1, N=8000):
    N_chk = arb(8000)
    dp_chk = N_chk**2
    g_chk = N_chk ** (-2)
    lam2_at_dp = (
        2000 * (g_chk**2 / 4) / ((dp_chk * g_chk / 2).cosh() ** 2)
        + 5999 * (g_chk**2 / 4) / (((arb(1) / 2 + dp_chk) * g_chk / 2).cosh() ** 2)
        + (arb(1) / 4) / (((arb(1) / 2 + dp_chk) / 2).cosh() ** 2)
    )
    assert_arb_lt(lam2_at_dp, N_chk ** (-3), "Lambda''(N^2) < N^(-3) at beta=1, m=1")

    return {
        "description": "N=8000m, N_S=N/4, m unit-gap bath qubits + 7999m qubits with gap N^-2, canonical bath, c0=0, [0, beta ln N], P_scr=2^(-N_S/2)",
        "asymptotic_ts_over_beta_lnN_lower": fmt_floor(asymp_slope, 12),
        "right_cutoff_per_m_ln2_lower": fmt_floor(right_cutoff_in_m_ln2, 6),
        "right_cutoff_abs_per_m_lower": fmt_floor(right_cutoff_abs_per_m, 6),
        "unit_gap_right_dm_sup_upper": fmt_ceil(ln2 / 2, 6),
        "lam2_at_N2_beta1_m1_upper": fmt_ceil(lam2_at_dp, 16),
        "samples": rows,
    }


def assert_arb_le(a: arb, b: arb, msg: str) -> None:
    if not (a <= b):
        raise AssertionError(f"{msg}: failed {a} <= {b}")


def certify_model4_canonical_bh_and_tfim(consts: dict) -> dict:
    """Model 4: Canonical partition-function proxy (arXiv:2404.15403v2 Eq. (20))
    Z_beta^can(tau) = Z(beta/2+tau)/Z(beta/2) under stated entropy caps (and the
    thermodynamic limit for 1D critical TFIM).

    NOTE: Eq. (20) is motivated in arXiv:2404.15403v2 as an approximation for a small
    subsystem (N_S << N_E) with a thermal matrix-element condition. These bounds do
    NOT certify the exact Eq. (16) subsystem measure; in particular, at alpha = 1
    (N_E = 0, D_E = 1, rho_{beta E} = 1), Eq. (16) gives the unweighted partition
    function Z(tau)/Z(0), not the canonical proxy Z(beta/2+tau)/Z(beta/2).
    """
    pi = consts["pi"]
    C_star = consts["C_star"]
    kappa_a = consts["kappa_a"]
    pref = consts["prefactor"]
    lwf = consts["large_w_factor"]
    ln2 = arb(2).log()

    # 4a: JT/Schwarzian AdS_2 (S_0 = 0, S_+ <= S_th / 2 = 2*pi^2*C/beta) on [-beta/4, beta/4]
    dm_jt_right = arb(1) / 15  # in units of 2*pi^2*C/beta
    assert_arb_gt(dm_jt_right, lwf, "JT S0=0 large-W right condition")
    dm_jt_left = arb(1) / 3
    assert_arb_gt(dm_jt_left, lwf, "JT S0=0 large-W left condition")
    jt_coeff = pref * (arb(27) / 128).sqrt()
    jt_s0_ratio_max = 2 * (C_star - 2 * pi) / pi - 1

    # Verify JT Laplace transform identity numerically against direct quadrature for C=1, beta'=1
    def jt_dos(E: acb, _) -> acb:
        return (2 * pi * (2 * E).sqrt()).sinh() * (-E).exp()

    # Change variable E = u^2 => 2*u*sinh(2*pi*sqrt(2)*u)*exp(-u^2), split [0, 30]
    def jt_u(u: acb, _) -> acb:
        return 2 * u * (2 * pi * arb(2).sqrt() * u).sinh() * (-(u**2)).exp()

    jt_num = acb.integral(jt_u, 0, 25).real
    jt_exact = arb(2).sqrt() * (pi ** (arb(3) / 2)) * (2 * pi**2).exp()
    jt_rel_err = abs(jt_num - jt_exact) / jt_exact
    assert_arb_lt(jt_rel_err, arb("1e-35"), "JT Laplace transform identity")

    # 4b: Large AdS_{d+1}/CFT_d black holes, p = d - 1 >= 1, ln Z(bp) = c_d * N_dof * bp^-p
    ads_rows = []
    for p in [1, 2, 3, 4]:
        # On [-beta/4, beta/4], in units of c_d * N_dof * beta^-p:
        dm_r = (arb(2) ** p) * ((1 + (arb(2) / 3) ** p) / 2 - (arb(4) / 5) ** p)
        dm_l = (arb(2) ** p) * (((arb(2)) ** p + 1) / 2 - (arb(4) / 3) ** p)
        s_unit = arb(p + 1) / 2
        th_unit = lwf * s_unit
        assert_arb_gt(dm_r, th_unit, f"AdS p={p} right large-W")
        assert_arb_gt(dm_l, th_unit, f"AdS p={p} left large-W")
        # V_min / (c_d * N_dof * beta^(-p-2)) = p*(p+1)*(4/3)^(p+2)
        c_p = (arb(2).sqrt() * kappa_a) / (pi * C_star * p).sqrt() * (arb(3) / 4) ** ((p + 2) / arb(2))
        ads_rows.append(
            {
                "p": p,
                "d_cft": p + 1,
                "ads_dim": p + 2,
                "dm_right_over_thresh_lower": fmt_floor(dm_r / th_unit, 6),
                "ts_over_beta_upper": fmt_ceil(c_p, 12),
            }
        )
    # Also check asymptotic p >= 4 lower bound: (1/2 - (4/5)^4)*2^p/(p+1) >= (1/2 - 256/625)*16/5 > lwf/2
    assert_arb_gt((arb(1) / 2 - (arb(4) / 5) ** 4) * arb(16) / 5, lwf / 2, "AdS p>=4 asymptotic large-W")

    # 4c: 1D Transverse-Field Ising Model H = -J sum (Z_i Z_{i+1} + g X_i)
    # First cross-check finite-N Jordan-Wigner formula against exact diagonalization for N=4,6,8
    max_tfim_err = 0.0
    for N_ed in [4, 6, 8]:
        dim = 1 << N_ed
        bp_f = 0.7
        for gg in [0.5, 1.0, 1.5]:
            H = np.zeros((dim, dim))
            for s in range(dim):
                diag = 0.0
                for i in range(N_ed):
                    zi = 1 if (s >> i) & 1 else -1
                    zj = 1 if (s >> ((i + 1) % N_ed)) & 1 else -1
                    diag -= zi * zj
                    H[s ^ (1 << i), s] -= gg
                H[s, s] += diag
            ev = np.linalg.eigvalsh(H)
            Z_ed = float(np.sum(np.exp(-bp_f * ev)))
            k_NS = [(2 * m + 1) * math.pi / N_ed for m in range(N_ed)]
            k_R = [2 * m * math.pi / N_ed for m in range(N_ed)]
            eps = lambda k: 2.0 * math.sqrt(1.0 + gg * gg - 2.0 * gg * math.cos(k))
            ek_R = lambda k: 2.0 * (gg - 1.0) if abs(k) < 1e-12 else eps(k)
            p1 = math.prod(2.0 * math.cosh(0.5 * bp_f * eps(k)) for k in k_NS)
            p2 = math.prod(2.0 * math.sinh(0.5 * bp_f * eps(k)) for k in k_NS)
            p3 = math.prod(2.0 * math.cosh(0.5 * bp_f * ek_R(k)) for k in k_R)
            p4 = math.prod(2.0 * math.sinh(0.5 * bp_f * ek_R(k)) for k in k_R)
            Z_jw = 0.5 * (p1 + p2 + p3 - p4)
            max_tfim_err = max(max_tfim_err, abs(Z_ed - Z_jw) / Z_ed)
    assert max_tfim_err < 1e-13, f"TFIM JW vs ED mismatch: {max_tfim_err}"

    # Thermodynamic limit at criticality g = 1, J = 1, beta = 1 (canonical Eq. 20)
    # phi(bp) = (1/pi) * int_0^pi log(2*cosh(2*bp*sin(k/2))) dk
    def phi_tfim(bp: arb) -> arb:
        def integrand(k, _):
            return (2 * (2 * bp * (k / 2).sin()).cosh()).log()
        return acb.integral(integrand, 0, pi).real / pi

    # Use [-\delta_-, \delta_+] = [-0.4, 0.4] on the thermodynamic-limit canonical Eq. (20) proxy,
    # for any entropy cap S_+ <= (N/2)*ln2 (written alpha*N*ln2/2 with alpha in (0, 1];
    # note alpha = 1 is an entropy-cap parameter for the proxy, NOT actual Eq. (16), which
    # at alpha = 1 gives the unweighted partition function Z(tau)/Z(0)).
    d_tf = arb("0.4")
    bp0 = arb("0.5")
    # Exact certified curvature lower bound: phi''(bp) >= 2 * sech^2(2*bp) on [bp0-d_tf, bp0+d_tf]
    v_tfim_lb = arb(2) / (2 * (bp0 + d_tf)).cosh() ** 2
    dm_tf_left = (phi_tfim(bp0 - d_tf) + phi_tfim(bp0)) / 2 - phi_tfim(bp0 - d_tf / 2)
    dm_tf_right = (phi_tfim(bp0) + phi_tfim(bp0 + d_tf)) / 2 - phi_tfim(bp0 + d_tf / 2)
    thresh_tf_all = lwf * (ln2 / 2)
    assert_arb_gt(dm_tf_left, thresh_tf_all, "TFIM g=1 left large-W condition (alpha=1)")
    assert_arb_gt(dm_tf_right, thresh_tf_all, "TFIM g=1 right large-W condition (alpha=1)")
    bound_tfim_all = pref * ((ln2 / 2) / v_tfim_lb).sqrt()
    bound_tfim_14 = pref * ((ln2 / 8) / v_tfim_lb).sqrt()

    return {
        "proxy_scope": "Canonical partition-function proxy Z(beta/2+tau)/Z(beta/2) (arXiv:2404.15403v2 Eq. (20)) under stated entropy caps (and thermodynamic limit for TFIM); NOT controlled bounds for the actual Eq. (16) subsystem measure.",
        "jt_schwarzian_ads2": {
            "scope": "Canonical Eq. (20) proxy; S_0 = 0, entropy cap S_{2,S} <= S_th(beta) = 4*pi^2*C/beta (S_+ <= S_th/2); 4D Schwarzschild (C_V < 0) excluded.",
            "laplace_rel_err_C1_bp1": fmt_ceil(jt_rel_err, 40),
            "dm_right_unit_lower": fmt_floor(dm_jt_right, 12),
            "dm_left_unit_lower": fmt_floor(dm_jt_left, 12),
            "lwf_thresh_unit_upper": fmt_ceil(lwf, 12),
            "ts_over_beta_upper_S0_zero": fmt_ceil(jt_coeff, 12),
            "S0_over_Sth_max_condition_lower": fmt_floor(jt_s0_ratio_max, 10),
        },
        "ads_d_plus_1_scope": "Canonical Eq. (20) proxy; S_0 = 0, entropy cap S_{2,S} <= S(beta) = (p+1)*c_d*N_dof*beta^(-p) (S_+ <= S(beta)/2), p = d - 1 >= 1.",
        "ads_d_plus_1": ads_rows,
        "tfim_1d_critical_g1_J1_beta1": {
            "scope": "Canonical Eq. (20) proxy in the thermodynamic limit, entropy cap S_{2,S} <= alpha*N*ln(2) (S_+ <= alpha*N*ln(2)/2). At alpha = 1, actual Eq. (16) gives the unweighted Z(tau)/Z(0), not this canonical proxy.",
            "jw_vs_ed_max_rel_err": float(f"{max_tfim_err:.3e}"),
            "delta_0": "0.4",
            "v_min_per_site_lower": fmt_floor(v_tfim_lb, 12),
            "dm_left_per_site_lower": fmt_floor(dm_tf_left, 12),
            "dm_right_per_site_lower": fmt_floor(dm_tf_right, 12),
            "large_w_thresh_alpha1_upper": fmt_ceil(thresh_tf_all, 12),
            "J_ts_cor1_upper_proxy_cap_half_N_ln2": fmt_ceil(bound_tfim_all, 12),
            "J_ts_cor1_upper_proxy_cap_eighth_N_ln2": fmt_ceil(bound_tfim_14, 12),
        },
    }


def certify_model5_gaussian_and_subextensive(consts: dict) -> dict:
    """Model 5: Gaussian sharpness sandwich & sub-extensive H = N^-gamma sum h Z_i benchmark."""
    pi = consts["pi"]
    C_star = consts["C_star"]
    pref = consts["prefactor"]
    ln2 = arb(2).log()

    # Exact symmetric (m=0, c0=0, ell=l*) Gaussian coefficient:
    # t_s^(24) = (W/pi) * log(2/C* + 8*S_+/(C* sigma_E^2 W^2))
    # Max over W gives 2*sqrt(2)*kappa(2/C*)/(pi*sqrt(C*)) * sqrt(S_+)/sigma_E
    a_g = 2 / C_star

    def hg_p(u: arb) -> arb:
        return (a_g + u ** (-2)).log() - 2 / (1 + a_g * u**2)

    lo, hi = arb("0.1"), arb("0.9")
    for _ in range(140):
        mid = (lo + hi) / 2
        if hg_p(mid) > 0:
            lo = mid
        else:
            hi = mid
    ug = lo.union(hi)
    kg = ug * (a_g + ug ** (-2)).log()
    gauss_sym_coeff = 2 * arb(2).sqrt() * kg / (pi * C_star.sqrt())
    ratio_thm1_to_gauss = pref / gauss_sym_coeff

    # Numerical scan over (m/W, s, u) confirming no violation of Thm 1 ceiling
    C_f = float(C_star.mid())
    max_scan = 0.0
    for m_frac in np.linspace(0.0, 0.5, 21):
        for s in [0.0, 1e-3, 1e-2, 0.05, 0.1, 0.3, 1.0, 3.0, 10.0]:
            xi = np.linspace(1e-5, 1.0 - 1e-5, 2000)
            gam_norm = float(np.min((4.0 * xi * (1.0 - xi) + 2.0 * s * (1.0 - xi)) / np.sin(np.pi * xi)))
            M_norm = (1.0 - 4.0 * m_frac * m_frac) + s * (1.0 + 4.0 * m_frac)
            aa = 2.0 * M_norm / (C_f * gam_norm)
            bb = 8.0 / (C_f * gam_norm)
            us = np.linspace(0.005, 2.5, 2500)
            arg = aa + bb / (us * us)
            vals = us * np.log(np.maximum(1e-30, arg)) / math.pi
            max_scan = max(max_scan, float(np.max(vals)))
    assert max_scan <= float(pref.upper()), f"Gaussian scan exceeded Theorem 1: {max_scan}"

    # Sub-extensive benchmark: H = N^-gamma sum h Z_i, alpha=1/4, beta*h=0.5, fixed strip [-beta/4, 0]
    # Note: for gamma > 0, shift c0 so Lambda(-beta/4) == Lambda(0), bound Gamma <= Delta_mid(-beta/4, 0)
    bh_0 = arb("0.5")
    subext_rows = []
    for gamma_s in ["0", "0.25", "0.5"]:
        gam = arb(gamma_s)
        for N_val in [10**2, 10**4, 10**6, 10**8]:
            N_a = arb(N_val)
            h_eff = N_a ** (-gam)  # in units of h=1, beta=0.5
            x = bh_0 * h_eff
            g_x = gamma_fn(x)
            S_val = (N_a / 8) * ln2 - (3 * N_a / 4) * g_x
            tau1, tau2 = -bh_0 / 4, arb(0)
            W = tau2 - tau1
            def lam_e(t: arb) -> arb:
                return (N_a / 4) * (h_eff * t).cosh().log() + (3 * N_a / 4) * ((h_eff * (bh_0 / 2 + t)).cosh() / (h_eff * bh_0 / 2).cosh()).log()
            dmid = (lam_e(tau1) + lam_e(tau2)) / 2 - lam_e((tau1 + tau2) / 2)
            # With shift c0 making Lambda(tau1)=Lambda(tau2)=0, M=0 and Gamma <= dmid,
            # so (W/pi)*log(S_val / (C_* * dmid)) is a certified lower bound on sup t_s^(24)
            arg_lb = S_val / (C_star * dmid)
            ts_lb_over_beta = (W / (pi * bh_0)) * arg_lb.log() if arg_lb > 0 else None
            # Optimized-strip Theorem 1 upper bound via Corollary 1 (delta_0 = 0.5 / h_eff)
            d0 = arb("0.5") / h_eff
            v_min = N_a * h_eff**2 * (arb(1) / (4 * (h_eff * d0).cosh() ** 2) + arb(3) / (4 * (h_eff * (bh_0 / 2 + d0)).cosh() ** 2))
            # Check large-W condition at d0:
            dm_l = (lam_e(-d0) + lam_e(arb(0))) / 2 - lam_e(-d0 / 2)
            dm_r = (lam_e(arb(0)) + lam_e(d0)) / 2 - lam_e(d0 / 2)
            lwf = consts["large_w_factor"]
            assert_arb_gt(dm_l, lwf * S_val, f"Subext large-W left g={gamma_s} N={N_val}")
            assert_arb_gt(dm_r, lwf * S_val, f"Subext large-W right g={gamma_s} N={N_val}")
            ts_ub_over_beta = pref * (S_val / v_min).sqrt() / bh_0
            subext_rows.append(
                {
                    "gamma": gamma_s,
                    "N": N_val,
                    "fixed_strip_W_beta_4_ts_over_beta_lower": fmt_floor(ts_lb_over_beta, 6) if ts_lb_over_beta is not None else "undefined",
                    "cor1_opt_strip_ts_over_beta_upper": fmt_ceil(ts_ub_over_beta, 6),
                    "fixed_strip_slope_logN": float(f"{float(gam) / (2 * math.pi):.6f}"),
                }
            )

    return {
        "gaussian_coeff_sym_lower": fmt_floor(gauss_sym_coeff, 12),
        "gaussian_coeff_sym_upper": fmt_ceil(gauss_sym_coeff, 12),
        "gaussian_coeff_thm1_upper": fmt_ceil(pref, 12),
        "ratio_thm1_over_gauss_sym_lower": fmt_floor(ratio_thm1_to_gauss, 8),
        "ratio_thm1_over_gauss_sym_upper": fmt_ceil(ratio_thm1_to_gauss, 8),
        "gaussian_grid_scan_max": round(max_scan, 10),
        "subextensive_benchmark": subext_rows,
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    u = certify_universal_constants()
    consts = u["objs"]
    fuzz = random_theorem1_fuzz(consts)
    cex = certify_counterexample_no_midpoint_cutoffs(consts)
    m1 = certify_model1_qubits(consts)
    m2 = certify_model2_noncommuting_blocks(consts)
    m3 = certify_model3_classical_ising(consts)
    m4 = certify_model4_canonical_bh_and_tfim(consts)
    m5 = certify_model5_gaussian_and_subextensive(consts)

    certificates = {
        "problem": "PC-11317",
        "flint_version": flint.__version__,
        "precision_dps": int(ctx.dps),
        "rounding_convention": "lower bounds ROUND_FLOOR, upper bounds ROUND_CEILING",
        "universal_constants": u["cert"],
        "theorem1_random_check": fuzz,
        "counterexample_no_midpoint_cutoffs": cex,
        "model1_noninteracting_qubits": m1,
        "model2_noncommuting_4qubit_blocks": m2,
        "model3_classical_1d_ising_boundary": m3,
        "model4_canonical_proxy_eq20_bh_and_tfim": m4,
        "model5_gaussian_and_subextensive": m5,
    }

    out_path = here / "certificates.json"
    out_path.write_text(json.dumps(certificates, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    # Cross-check against candidate.json if present
    cand_path = here / "candidate.json"
    cand_checked = False
    if cand_path.exists():
        cand = json.loads(cand_path.read_text(encoding="utf-8"))
        cb = cand.get("certified_bounds", {})
        assert cb["C_star_upper"] == u["cert"]["C_star_upper"], "C_star_upper mismatch"
        assert cb["prefactor_2kappa_over_sqrt_piC_upper"] == u["cert"]["prefactor_2kappa_over_sqrt_piC_upper"], "prefactor mismatch"
        assert cb["model1_uniform_h_ts_upper"] == m1["uniform_h_ts_upper"], "model1 uniform mismatch"
        assert cb["model1_x_triv_alpha_1_4_lower"] == m1["x_triv_alpha_1_4_lower"], "x_triv mismatch"
        assert cb["model2_beta_0_5_ts_cor1_upper_all_m"] == m2["beta_0_5"]["ts_cor1_upper_all_m"], "model2 mismatch"
        assert cb["model2_beta_0_5_direct_tK_upper"] == m2["beta_0_5"]["direct_eq13_tK_upper"], "model2 tK mismatch"
        assert cb["model3_NS_ge_58_J_ts_upper"] == m3["uniform_all_beta_NS_ge_58"]["J_ts_cor1_upper_NS58"], "model3 NS58 mismatch"
        assert cb["model3_alpha_1_4_bh_0_5_asymp_upper"] == m3["alpha_1_4_bh_0_5_N_ge_232"]["J_ts_cor1_asymp_limit_upper"], "model3 mismatch"
        assert cb["counterexample_asymp_slope_lower"] == cex["asymptotic_ts_over_beta_lnN_lower"], "cex slope mismatch"
        assert cb["model4_proxy_jt_S0_zero_cap_Sth_over_beta_upper"] == m4["jt_schwarzian_ads2"]["ts_over_beta_upper_S0_zero"], "jt mismatch"
        assert cb["model4_proxy_ads5_cap_Sth_over_beta_upper"] == m4["ads_d_plus_1"][2]["ts_over_beta_upper"], "ads5 mismatch"
        assert cb["model4_proxy_tfim_thermo_cap_half_N_ln2_upper"] == m4["tfim_1d_critical_g1_J1_beta1"]["J_ts_cor1_upper_proxy_cap_half_N_ln2"], "tfim mismatch"
        assert cb["model5_gauss_sym_lower"] == m5["gaussian_coeff_sym_lower"], "gauss lower mismatch"
        assert cb["model5_gauss_sym_upper"] == m5["gaussian_coeff_sym_upper"], "gauss sym upper mismatch"
        assert cb["model5_gauss_thm1_upper"] == m5["gaussian_coeff_thm1_upper"], "gauss thm1 upper mismatch"
        cand_checked = True

    summary = {
        "status": "ok",
        "problem": "PC-11317",
        "C_star_upper": u["cert"]["C_star_upper"],
        "prefactor_upper": u["cert"]["prefactor_2kappa_over_sqrt_piC_upper"],
        "counterexample_asymp_slope_lower": cex["asymptotic_ts_over_beta_lnN_lower"],
        "model1_univ_h_ts_upper": m1["uniform_h_ts_upper"],
        "model1_bh05_cor1_upper": m1["case_alpha_1_4_bh_0_5"]["h_ts_cor1_upper_all_N"],
        "model1_bh05_direct_h_tK_upper": m1["case_alpha_1_4_bh_0_5"]["direct_eq13_h_tK_upper"],
        "model2_b05_cor1_upper": m2["beta_0_5"]["ts_cor1_upper_all_m"],
        "model2_b05_direct_tK_upper": m2["beta_0_5"]["direct_eq13_tK_upper"],
        "model3_NS58_J_ts_upper": m3["uniform_all_beta_NS_ge_58"]["J_ts_cor1_upper_NS58"],
        "model4_scope": "canonical_Eq20_proxy_stated_entropy_caps_TFIM_thermodynamic_limit",
        "model4_proxy_jt_S0_zero_cap_Sth_over_beta_upper": m4["jt_schwarzian_ads2"]["ts_over_beta_upper_S0_zero"],
        "model4_proxy_ads5_cap_Sth_over_beta_upper": m4["ads_d_plus_1"][2]["ts_over_beta_upper"],
        "model4_proxy_tfim_thermo_cap_half_N_ln2_upper": m4["tfim_1d_critical_g1_J1_beta1"]["J_ts_cor1_upper_proxy_cap_half_N_ln2"],
        "model5_gauss_sandwich": [m5["gaussian_coeff_sym_lower"], m5["gaussian_coeff_thm1_upper"]],
        "fuzz_passed": fuzz["all_passed"],
        "candidate_json_checked": cand_checked,
    }
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
