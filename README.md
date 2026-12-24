# PC-11317: Shift-Invariant Ceiling and Extensivity Obstruction under Uniform Tilted Variance and Both Midpoint Cutoffs for the Regularized-SFF Speed Limit

Self-contained partial result on Physics Commons problem **PC-11317** (*"Do thermal black holes attain the fastest scrambling time?"*).

## Main Result

We prove an unconditional, energy-shift-invariant upper bound (**Theorem 1** in [proof.md](proof.md)) on the sustained-scrambling-time lower bound $t_s^{(24)}$ of Vikram, Shou, and Galitski (*Phys. Rev. Lett.* **136**, 150401 (2026); `arXiv:2404.15403v2`, Eqs. (8), (10), and (24)), valid for every non-degenerate regularized energy distribution $\mathcal{N}_\beta$, every Euclidean strip $[\tau_1,\tau_2] \ni 0$, every shift $\hat{H} \mapsto \hat{H} - c_0\hat{\mathds{1}}$, and every exceptional-set parameter $\ell > 0$.

**Conditionally on both hypotheses of Corollary 1** — (i) a **uniform tilted-variance lower bound** $V_{\min} = \inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) > 0$ on a window $[-\delta_-,\delta_+] \ni 0$ and (ii) **both midpoint cutoffs** $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ — the speed limit satisfies
$$\sup_{\tau_1,\tau_2,c_0,\ell} t_s^{(24)} \le P_*\sqrt{\frac{S_+}{V_{\min}}}, \qquad P_* \le 0.049928713839.$$
When $V_{\min} \ge v_0 N$ and both midpoint cutoffs hold, this collapses to $O(1)$ for extensive subsystems ($S_{2,S} = \Theta(N)$) and $O(N^{-(1-\kappa)/2}) \to 0$ for sub-extensive subsystems ($S_{2,S} = \Theta(N^\kappa)$, $0 < \kappa < 1$). Achieving $\Omega(\beta\ln N)$ requires $\Delta_{\mathrm{mid}} = O(N^{1-\eta})$ at fixed strip width $W = c\beta$ (unconditionally from Theorem 1), and $V_{\min} = O(N/(\beta\ln N)^2)$ over all strip widths $W > 0$ **conditionally on Corollary 1's uniform tilted-variance hypothesis and both midpoint cutoffs**. A certified **$N = 8000m$ counterexample** ($N_S = N/4$, $m$ unit-gap bath qubits and $7999m$ qubits of gap $N^{-2}$, canonical bath, $P_{\mathrm{scr}} = 2^{-N_S/2}$, $[0, \beta\ln N]$, $c_0 = 0$) shows Gibbs $C_V = \Theta(N)$ and fixed-window tilted variance $\Theta(N)$ alone do **not** suffice: $t_s^{(24)} \ge (0.407913387753 - o(1))\,\beta\ln N = \Omega(\beta\ln N)$ at optimal $\ell_*$, while the right midpoint cutoff fails on every window with $\delta_+ = o(N^2)$ (and taking $\delta_+ = \Omega(N^2)$ drops $V_{\min}$ to $O(N^{-3})$). **Corollary 3** further certifies a **first-crossing** upper bound on $t_K := \inf\{t \ge 0 : K_\beta(t) \le P_{\mathrm{scr}}\}$ for the underlying inequality $P_S(t) \ge K_\beta(t)$ (`arXiv:2404.15403v2` Eq. (13)) on block-product families (when $S_+ \le \frac{1}{2}m\sigma_1^2 t_0^2$; it says nothing about later times and does not rule out revivals $K_\beta(t) > P_{\mathrm{scr}}$).

## Certified Highlights

All lower bounds use `Decimal` `ROUND_FLOOR` and all upper bounds use `Decimal` `ROUND_CEILING` via exact dyadic-to-rational conversion from 50-digit `python-flint` balls.

| Quantity | Certified Bound | Scope |
|---|---|---|
| $C_* = 2(\pi^2+8)(2+\sqrt{3})e^{\sqrt{3}-1}$ | $\le 277.3435738414$ | Universal (`arXiv:2404.15403v2` Eq. (8)) |
| $P_* = 2\kappa(a)/\sqrt{\pi C_*}$ | $\le 0.049928713839$ | Universal (Corollary 1, given uniform $\Lambda''$ & both cutoffs) |
| $N=8000m$ counterexample $t_s^{(24)}/(\beta\ln N)$ | $\ge 0.407913387753 - o(1)$ | $C_V,\Lambda''_{\mathrm{fixed}}=\Theta(N)$; right cutoff fails for $\delta_+=o(N^2)$ |
| Model 1 (qubits, uniform) $h\,t_s^{(24)}$ | $\le 0.110583286572$ | Eq. (16), all $\alpha\in(0,1)$, $\beta h > 0$, $N \ge 1$ |
| Model 1 ($\alpha=1/4$, $\beta h=0.5$) $h\,t_K$ | $\le 0.211386611952$ | Direct Eq. (13), all $N = 4m \ge 4$ |
| Model 2 (4-qubit non-commuting blocks, $\beta=0.5$) $t_s^{(24)}$ | $\le 0.0085968071$ | Eq. (16), all $N = 4m \ge 4$ |
| Model 2 ($\beta=0.5$) $t_K$ | $\le 0.1147500408$ | Direct Eq. (13), all $N = 4m \ge 4$ |
| Model 3 (1D Ising w/ $S$–$E$ boundary) $J\,t_s^{(24)}$ | $\le 1.3598824510$ ($\to 0.0778600321$) | Eq. (16), all $N_S \ge 58$, $\beta J > 0$ (asymp. at $\alpha=1/4,\beta J=0.5$) |
| Model 4a (JT/Schwarzian $\mathrm{AdS}_2$, $S_0=0$) $t_s^{(24)}/\beta$ | $\le 0.022931226079$ | **Canonical Eq. (20) proxy only**, cap $S_{2,S}\le S_{\mathrm{th}}(\beta)$, all $C,\beta>0$ |
| Model 4b ($\mathrm{AdS}_5$, $p=3$, $S_0=0$) $t_s^{(24)}/\beta$ | $\le 0.009929512162$ | **Canonical Eq. (20) proxy only**, cap $S_{2,S}\le S(\beta)$, all $c_4,N_{\mathrm{dof}},\beta>0$ |
| Model 4c (1D critical TFIM, $J=g=1,\beta=1$) $J\,t_s^{(24)}$ | $\le 0.064586314371$ | **Canonical Eq. (20) proxy only**, thermo. limit, cap $S_{2,S}\le\alpha N\ln 2$ ($\alpha\in(0,1]$; Eq. (16) at $\alpha=1$ gives $Z(\tau)/Z(0)$) |
| Model 5 (Gaussian $\mathcal{N}(0,\sigma_E^2)$) coeff. of $\sqrt{S_+}/\sigma_E$ | $[0.039795486135,\; 0.049928713839]$ | Exact symmetric value vs Theorem 1 |

## Files

- `proof.md` — Complete self-contained mathematical proof, certified models, scope, and verified references.
- `verify.py` — Deterministic verifier (`python-flint` 0.9.0 + `numpy` + stdlib; relative paths only).
- `certificates.json` — Full certified interval bounds generated by `verify.py`.
- `candidate.json` — Structured claim, prior-issue check, certified summary, and scope metadata.
- `check_output.txt` — Captured output of `python3 -B verify.py`.
- `log.md` — Concise research, duplicate-check, and verification log.

## Reproduction

```bash
python3 -B verify.py
```

Exits `0` and prints a single JSON summary line with `"status": "ok"` and `"candidate_json_checked": true`.

## Scope

Theorem 1 characterizes the unconditional shift-invariant ceiling on `arXiv:2404.15403v2` Eqs. (8), (10), and (24); Corollaries 1–2 (including the $O(1)$ collapse and optimized-strip variance threshold $V_{\min} = O(N/(\beta\ln N)^2)$) are conditional on Corollary 1's uniform tilted-variance lower bound and both midpoint cutoffs (demonstrated necessary by the certified $N=8000m$ counterexample). Model 4 constants for JT, $\mathrm{AdS}_{d+1}$, and critical TFIM apply solely to the canonical Eq. (20) partition-function proxy $\mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$ (motivated for a small subsystem $N_S \ll N_E$ with a thermal matrix-element condition) under the stated entropy caps and the thermodynamic limit for TFIM — not to the actual Eq. (16) subsystem measure (at $\alpha=1$, Eq. (16) gives the unweighted partition function $\mathcal{Z}(\tau)/\mathcal{Z}(0)$). This result does not settle whether thermal black holes attain the fastest scrambling time, does not prove a general $(\beta/2\pi)\log N$ trace-distance lower bound, and is independent of GitHub challenge `#3498`.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable original research tool calls, their outputs and original verification, and [Revision 1 trajectory](trace/revision_1_events.jsonl) records the revision addressing the review comments (including primary-source checks of Eqs. (16), (20), and (24), certified verification of the $N=8000m$ counterexample, scope tightening, and fresh verification). Each row is one pair. Timestamps are in UTC. Earlier screening results need not be part of the proof. Event names beginning with A refer to Antigravity and C to Codex. The last row of `trace/revision_1_events.jsonl` records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
