# Research and Verification Log — PC-11317

## 1. Problem Intake and Duplicate Checks
- Read problem record `PC-011317` (*"Do thermal black holes attain the fastest scrambling time?"*).
- GitHub search for `PC-11317` and `PC-011317` found one existing open issue: `#3498` (`type:challenge`, absolute distinguishability needs an $N$-independent initial margin above $\epsilon$). No solution submission exists for PC-11317.
- Checked `commons_contributions.json` (`0` hits for `11317`) and Round 6 `accepted.json` (`0` hits for `11317`).
- Opened and inspected live primary sources directly:
  - `arXiv:0808.2096` (abstract)
  - `arXiv:1111.6580` (abstract and HTML)
  - `arXiv:2212.14021` (abstract)
  - `arXiv:2404.15403v2` (PRL 136, 150401, 2026; HTML revised 8 October 2026, Eqs. (4)–(10), (13)–(24), (25)–(33), (47)–(60), (77)–(86))
  - `arXiv:2611.20958v1` (16 November 2026; HTML Theorems 1–3, Proposition 1, Sec. VI, Appendices A.1, A.4, A.5, B, C, D.1–D.2, D.7; confirmed it cites `2404.15403` only in passing as `[48]`).
  - OpenAlex listing for `arXiv:2404.15403` (`W7127119958`, 17 citing records retrieved; none address the extensivity obstruction).

## 2. Derivation and Edge Cases Checked
- Derived shift-invariant midpoint convexity defect $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) = \frac{1}{2}[\Lambda(\tau_1)+\Lambda(\tau_2)] - \Lambda(\tau_{\mathrm{mid}})$ and proved $\Lambda(\tau_{\mathrm{mid}}) \le M/2$ for all convex $\Lambda$ with $\Lambda(0)=0$ and $0 \in [\tau_1,\tau_2]$ (checking negative $\Lambda(\tau_1)$ and $\tau_{\mathrm{mid}}=0$ edge cases).
- Proved sharp concavity bound $\Gamma(\tau_1,\tau_2) \ge \frac{2}{\pi}(M - \Lambda(\tau_{\mathrm{mid}}))$, with equality for affine $\Lambda(\tau) = -\tau E_*$.
- Accounted explicitly for:
  - Degenerate spectrum $\operatorname{Var}_{\mathcal{N}_\beta}(E) = 0$ (constant $K_\beta(t) \equiv f_\beta^2$, excluded cleanly from strict convexity).
  - Sign of $S = \ln(f_\beta^2/P_{\mathrm{scr}})$ (strictly negative $t_s^{(24)}$ when $S \le 0$).
  - Non-universal energy shifts $\hat{H} \mapsto \hat{H} - c_0\hat{\mathds{1}}$ and arbitrary $\ell > 0$.
  - Large-$W$ strips via monotonicity of $\Delta_{\mathrm{mid}}$ (Lemma 1) on asymmetric intervals $[-\delta_-,\delta_+]$.
  - Extremal zero-temperature entropy $S_0$ in JT gravity (exact threshold $S_0/S_{\mathrm{th}} < 2(C_*-2\pi)/\pi - 1 \approx 171.56$; note earlier factor-of-4 scratch typo caught and corrected to factor of 2 by re-checking $\Delta_{\mathrm{mid}}(0,\infty) = S_{\mathrm{th}}/2$ and $S_+ \le (S_0+S_{\mathrm{th}})/2$).
  - Divergent canonical partition function for negative-heat-capacity 4D Schwarzschild black holes.
  - Non-commutativity pitfall in bounding $\operatorname{Tr}(e^{-\tau H} P)$ for interacting $S$–$E$ coupling: avoided naïve Golden–Thompson, instead proved Model 2 directly via exact Loewner ordering on 4-qubit blocks (`arb_mat.exp()`), Model 3 via exact closed-form $S$–$E$ boundary transfer matrix (cross-checked against brute-force $2^N$ sums), and Model 4 via canonical Eq. (20) (with finite-$N$ TFIM Jordan–Wigner cross-checked against exact $2^N\times 2^N$ diagonalization).
  - Exact $\mathrm{AdS}_{d+1}/\mathrm{CFT}_d$ exponent check ($F \propto -N^2 T^d \implies \ln\mathcal{Z} \propto N^2 \beta^{-(d-1)}$, i.e. $p = d-1 \ge 1$).
  - Exact fourth-moment bound on $|\varphi(t)|^2$ for Corollary 3 ($\mathbb{E}[(E-E')^4] = 2m_4 + 6\sigma_1^4$).

## 3. Verification
- Implemented deterministic self-contained `verify.py` using `python-flint` 0.9.0 (`ctx.dps = 50`), exact dyadic-to-rational extraction, and `Decimal` `ROUND_FLOOR` / `ROUND_CEILING`.
- Verified universal constants, 100 random Theorem 1 fuzz cases (49 with strictly positive $t_s^{(24)} > 0$, 56 with positive RHS, max ratio $0.9165819197$, 0 violations), affine sharpness, Model 1–5 certified bounds, Model 3 transfer matrix vs brute-force (5 cases, max error $1.066\times 10^{-14}$), Model 4a JT Laplace transform vs `acb.integral` (rel error $\le 10^{-40}$), Model 4c finite-$N$ TFIM Jordan–Wigner vs exact diagonalization ($N=4,6,8$, $g=0.5,1.0,1.5$, max rel error $5.586\times 10^{-15}$), Model 5 Gaussian scan, and exact match against `candidate.json`.
- Captured full output in `check_output.txt`.

## 4. Audit Fixes (post-review)
- Removed double-counted `f_beta^2` factor in Model 3 direct Eq. (13) (`log_ratio_per_N` and deleted dead helper `K_ub_ratio` in `verify.py`); updated `proof.md` with the exact identity $[(\cosh(\beta J)+\cos(2Jt))/(2\cosh(\beta J))]^{N_E-1}$ (which already includes $f_\beta^2$), explicit $-1/N$ monotonicity note showing $N=232$ is worst case for $N\ge 232$, certified upper bound `-0.0165035748` per site, and direct complex transfer-matrix cross-checks at $N=232$ (`[-0.0170480758, -0.0170480757]`) and $N=512$.
- Fixed `verify.py` `random_theorem1_fuzz` docstring (`60` -> `100`) and Model 3 comment (`N>=16` -> `N>=232`).
- Formally certified strict decrease of Model 2 $K_1(t)$ on $(0, 0.12]$ ($K_1'(0)=0$, $K_1''<0$ on $[0,0.05]$, $K_1'<0$ on $[0.05,0.12]$ via `acb_mat.exp()` with $\|\hat{h}_1\|\le 7$ perturbation bounds) and updated `proof.md`.
- Re-ran `python3 -B verify.py` (exit 0, deterministic, sanitized, `candidate_json_checked=true`).
