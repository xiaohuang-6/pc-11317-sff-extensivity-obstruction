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

## 5. Revision 1 Fixes (addressing `#4108` review)
- Re-fetched `arXiv:2404.15403v2` HTML directly to confirm verbatim wording of Eqs. (16), (20) (motivated for a small subsystem $N_S \ll N_E$ whose energy eigenbasis matrix elements behave as $e^{-\beta E_n}$), and (24).
- Retained **both** hypotheses of Corollary 1 — the **uniform tilted-variance hypothesis** $V_{\min} = \inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) > 0$ and **both midpoint cutoffs** $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ — explicitly in the title, summary, scope claims, `README.md`, `proof.md`, `candidate.json`, and `#4108` title/body, making Corollary 2(1),(2),(4) (including the optimized variance threshold $V_{\min} = O(N/(\beta\ln N)^2)$) explicitly conditional on them (while keeping Theorem 1 and the fixed-strip condition Corollary 2(3) unconditional).
- Independently proved and certified the $N = 8000m$ counterexample (`certify_counterexample_no_midpoint_cutoffs` in `verify.py`, remark after Corollary 2 in `proof.md`): $N_S = N/4$, $m$ unit-gap bath qubits and $7999m$ qubits with gap $N^{-2}$, eigenvalues $\{0, \omega_i\}$, $c_0 = 0$, canonical bath at fixed $\beta > 0$, $P_{\mathrm{scr}} = 2^{-N_S/2}$, $[0, \beta\ln N]$; verified Gibbs $C_{V,E} = \Theta(N)$, fixed-window $\Lambda'' = \Theta(N)$, $M = 0$, $S \ge 999m\ln 2 - \beta/N$, $\Gamma(0,W) \le m\ln 2 + W/(2N)$, asymptotic slope $\frac{1}{\pi}\ln(999/C_*) \ge 0.407913387753 > 0$, failure of the right midpoint cutoff for all $\delta_+ = o(N^2)$ (and both cutoffs on $[-100,100]$ at $m=1$, $\beta\in\{0.5,1,2,5\}$), and collapse of $\Lambda''(N^2) < N^{-3}$ (upper bound $3.840\times 10^{-13}$ at $\beta=1, m=1$).
- Explicitly scoped all Model 4 constants (JT/Schwarzian $\mathrm{AdS}_2$, $\mathrm{AdS}_{d+1}/\mathrm{CFT}_d$, and 1D critical TFIM) across `proof.md`, `README.md`, `verify.py`, `certificates.json`, `candidate.json`, `check_output.txt`, and `#4108` as applying solely to the **canonical partition-function proxy** $\mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$ (`arXiv:2404.15403v2` Eq. (20)) under the stated entropy caps and the thermodynamic limit for TFIM — not to the actual Eq. (16) subsystem measure (explicitly noting that at $\alpha = 1$, Eq. (16) yields the unweighted partition function $\mathcal{Z}(\tau)/\mathcal{Z}(0)$).
- Preserved `trace/events.jsonl` untouched and exported redacted UTC `trace/revision_1_events.jsonl`.
- Re-ran `sh verify.sh` (exit 0, deterministic, `candidate_json_checked=true`).

## 6. Post-Decision Archival Erratum (Addressing Remaining Minor Note in `#4108` / `#4463`)
- Updated `proof.md` (Summary, Corollary 3, §4 Scope, Model 1 wording) and `README.md` to state explicitly that Corollary 3 is a **first-crossing** result for $t_K := \inf\{t \ge 0 : K_\beta(t) \le P_{\mathrm{scr}}\}$ (with $t_K = 0$ if $S \le 0$, window $S_+ \le \frac{1}{2}m\sigma_1^2 t_0^2$), saying nothing about later times $t > t_0$ and not ruling out later revivals $K_\beta(t) > P_{\mathrm{scr}}$ violating sustained scrambling on $t_s < t < T_D$ (noting the review `#4463` 2-spin block example with fields $1, \sqrt{2}$ and $P_{\mathrm{scr}} = e^{-m/10}$: $-0.20382695 < -0.1$ at $t_c = \sqrt{0.2/3}$, rising to $-0.05026748 > -0.1$ at $t = 5\pi$).
- Theorem 1, Corollaries 1–2, and all certified numerical bounds remain completely unchanged; re-verified cleanly with `bash verify.sh`.
