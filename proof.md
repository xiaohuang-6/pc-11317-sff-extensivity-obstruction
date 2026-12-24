# Shift-Invariant Ceiling and Extensivity Obstruction under Uniform Tilted Variance and Both Midpoint Cutoffs for the Regularized-SFF Speed Limit (PC-11317)

## Summary

One of the two primary rigorous results cited on Physics Commons problem PC-11317 is the universal speed limit of Vikram, Shou, and Galitski (*Phys. Rev. Lett.* **136**, 150401 (2026); `arXiv:2404.15403v2`, revised 8 October 2026), whose Eqs. (8), (10), and (24) bound the sustained subsystem scrambling time $t_s$ in terms of a regularized spectral form factor (SFF) $K_\beta(t)$ and its Euclidean partition function $Z_\beta(\tau)$. That work derives $t_s \gtrsim (c\beta/\pi)\ln S_{2,S}$ under the assumption $Z_\beta(\tau) = O(1)$ on a strip $[\tau_1,\tau_2]$ of width $c\beta$, and states after Eq. (10) that canonical thermal states typically admit $c = (1-\epsilon)/2$, giving $t_s = \Omega(\beta\ln N)$ for subsystems of size $N_S \sim N^\kappa$ ($0 < \kappa \lesssim 1$).

Here we prove an **unconditional shift-invariant ceiling** (**Theorem 1**) on $t_s^{(24)}$ in terms of the midpoint convexity defect $\Delta_{\mathrm{mid}}(\tau_1,\tau_2)$, together with a **conditional global extensivity obstruction and optimized variance threshold** (**Corollaries 1–2**) holding under **both hypotheses of Corollary 1** — (i) a **uniform tilted-variance lower bound** $V_{\min} = \inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) > 0$ on a window $[-\delta_-,\delta_+] \ni 0$ and (ii) **both midpoint cutoffs** $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ — regardless of the choice of Euclidean strip $[\tau_1, \tau_2] \ni 0$, additive energy shift $\hat{H} \mapsto \hat{H} - c_0\hat{\mathds{1}}$, or exceptional-set parameter $\ell > 0$:

1. **Theorem 1 (Unconditional Shift-Invariant Ceiling):** For every non-degenerate regularized energy distribution $\mathcal{N}_\beta$ with finite exponential moments on $[\tau_1,\tau_2] \ni 0$ ($W = \tau_2 - \tau_1 > 0$), every energy shift $c_0 \in \mathbb{R}$, and every $\ell > 0$, letting $S = \ln(f_\beta^2/P_{\mathrm{scr}})$ and $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) = \frac{1}{2}[\Lambda(\tau_1)+\Lambda(\tau_2)] - \Lambda((\tau_1+\tau_2)/2) > 0$ with $\Lambda(\tau) = \ln Z_\beta(\tau)$, the lower bound $t_s^{(24)}$ of `arXiv:2404.15403v2` Eqs. (8)/(24) is strictly negative when $S \le 0$ and satisfies
   $$t_s^{(24)} \le \frac{W}{\pi}\ln\!\left(a + \frac{\pi S}{2 C_*\,\Delta_{\mathrm{mid}}(\tau_1,\tau_2)}\right), \qquad a := \frac{2\pi}{C_*} \in (0,1),$$
   when $S > 0$, where $C_* = 2(\pi^2+8)(2+\sqrt{3})e^{\sqrt{3}-1} \le 277.3435738414$. At fixed strip width $W = c\beta$ and $S_+ \le s_+ N$, achieving $t_s^{(24)} \ge \gamma\beta\ln N$ unconditionally requires $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) = O(N^{1-\pi\gamma/c})$.
2. **Corollaries 1–2 (Conditional Global Ceiling, Variance Threshold, and $N = 8000m$ Counterexample):** Under **both** hypotheses of Corollary 1 — (i) a **uniform tilted-variance lower bound** $V_{\min} = \inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) > 0$ on $[-\delta_-,\delta_+]$ and (ii) **both midpoint cutoffs** $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ (where $S_+ = \max(S,0)$) — the global supremum over all admissible $(\tau_1,\tau_2,c_0,\ell)$ obeys
   $$\sup_{\tau_1,\tau_2,c_0,\ell} t_s^{(24)} \le P_*\sqrt{\frac{S_+}{V_{\min}}}, \qquad P_* := \frac{2\kappa(a)}{\sqrt{\pi C_*}} \le 0.049928713839,$$
   with $\kappa(a) = \sup_{u>0} u\ln(a+u^{-2})$. Thus, **conditionally on both hypotheses of Corollary 1** with $V_{\min} \ge v_0 N$:
   - Sub-extensive subsystems ($S_{2,S} = \Theta(N^\kappa)$, $0 < \kappa < 1$) satisfy $\sup t_s^{(24)} = O(N^{-(1-\kappa)/2}) \to 0$.
   - Extensive subsystems ($S_{2,S} = \Theta(N)$) satisfy $\sup t_s^{(24)} = O(1)$, never $\Omega(\beta\ln N)$.
   - **Conditional optimized-strip variance threshold:** Achieving $t_s^{(24)} \ge \gamma\beta\ln N$ for $S_+ = O(N)$ over all strip widths $W > 0$ requires $V_{\min} = O(N/(\beta\ln N)^2)$ **conditional on Corollary 1's uniform tilted-variance hypothesis and both midpoint cutoffs**.
   - **Necessity ($N = 8000m$ counterexample):** Gibbs heat capacity $C_V = \Theta(N)$ and fixed-window tilted variance $\Theta(N)$ alone do **not** suffice. For $N = 8000m$, $N_S = N/4$, $m$ unit-gap bath qubits and $7999m$ qubits of gap $N^{-2}$ with a canonical bath at fixed $\beta > 0$ and $P_{\mathrm{scr}} = 2^{-N_S/2}$, both $C_V$ and fixed-window $\Lambda''$ are $\Theta(N)$, yet on $[0, W]$ with $W = \beta\ln N$ and $c_0 = 0$ one obtains $M = 0$, $S \ge 999m\ln 2 - \beta/N$, $\Gamma(0, W) \le m\ln 2 + W/(2N)$, and $t_s^{(24)} \ge (0.407913387753 - o(1))\,\beta\ln N = \Omega(\beta\ln N)$ at optimal $\ell_*$ (because the right midpoint cutoff fails on every window with $\delta_+ = o(N^2)$, while taking $\delta_+ = \Omega(N^2)$ collapses $V_{\min}$ to $O(N^{-3})$).
3. **Corollary 3 (Direct First-Crossing Collapse of Eq. (13)):** On block-product families of $m$ identical non-degenerate blocks, the underlying inequality $P_S(t) \ge K_\beta(t)$ (`arXiv:2404.15403v2` Eq. (13)) reaches or crosses below $P_{\mathrm{scr}}$ for the **first time** at $t_K := \inf\{t \ge 0 : K_\beta(t) \le P_{\mathrm{scr}}\} \le \sqrt{2S_+/(m\sigma_1^2)}$ whenever $S_+ \le \frac{1}{2}m\sigma_1^2 t_0^2$ (with $t_K = 0$ if $S \le 0$). This is a **first-crossing result only** and does not rule out later revivals $K_\beta(t) > P_{\mathrm{scr}}$ violating sustained scrambling $K_\beta(t) \le P_{\mathrm{scr}}$ on $t_s < t < T_D$ (e.g. for independent 2-spin blocks with fields $1, \sqrt{2}$ and $P_{\mathrm{scr}} = e^{-m/10}$, the per-block log drops to $-0.20382695 < -0.1$ at $t_c = \sqrt{0.2/3}$ but rises back to $-0.05026748 > -0.1$ at $t = 5\pi$).
4. **Certified Models (Models 1–5):** We certify explicit, $N$-independent upper bounds via `python-flint` interval arithmetic (`arb`, `acb`, `arb_mat`, `acb_mat`, 50-digit precision, `Decimal` `ROUND_FLOOR`/`ROUND_CEILING`) for:
   - the **exact Eq. (16) subsystem measure** on non-interacting qubits (Model 1, uniform over all $\alpha \in (0,1)$, $\beta h > 0$, $N \ge 1$), a genuinely interacting non-commuting 2-local 4-qubit block chain (Model 2), and a classical interacting 1D Ising chain with exact $S$–$E$ boundary transfer matrix (Model 3);
   - the **canonical partition-function proxy** $Z_\beta^{\mathrm{can}}(\tau) = \mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$ of `arXiv:2404.15403v2` Eq. (20) — **not** the actual Eq. (16) subsystem measure — under the stated entropy caps for JT/Schwarzian $\mathrm{AdS}_2$ and $\mathrm{AdS}_{d+1}$ ($d \ge 2$) black holes and in the thermodynamic limit for the 1D critical TFIM (Model 4; note Eq. (20) is motivated as a small-subsystem approximation with a thermal matrix-element condition, and at $\alpha = 1$ Eq. (16) gives the unweighted partition function $\mathcal{Z}(\tau)/\mathcal{Z}(0)$);
   - a Gaussian/sub-extensive sharpness benchmark ($H = N^{-\gamma}\sum h Z_i$, Model 5), plus the certified $N = 8000m$ counterexample.

All numerical certificates are reproduced deterministically by `sh verify.sh`.

**Relation to open question and prior issues:** This result does **not** settle whether thermal black holes attain the fastest scrambling time, nor does it prove a universal $(\beta/2\pi)\log N$ lower bound for subsystem trace-distance scrambling. It rigorously characterizes an unconditional shift-invariant ceiling (Theorem 1) and conditional extensivity obstruction under Corollary 1's uniform tilted-variance hypothesis and both midpoint cutoffs for the regularized-SFF approach (`arXiv:2404.15403v2`), complementing `arXiv:2611.20958v1` (which avoids this obstruction by working on the MSS chaos strip of OTOCs rather than the regularized SFF). It is completely orthogonal to GitHub challenge `#3498`, which addresses the initial-margin ambiguity of the absolute distinguishability threshold in PC-11317.

---

## 1. Setup and Exact Definitions from `arXiv:2404.15403v2`

Let $\mathcal{H} = \mathcal{H}_S \otimes \mathcal{H}_E$ be a finite-dimensional Hilbert space with $D_S = \dim\mathcal{H}_S$, $D_E = \dim\mathcal{H}_E$, and $D = D_S D_E$. Initial states $\hat{\rho}_k(0) = |k\rangle_S\langle k| \otimes \hat{\rho}_{\beta E}$ evolve under a time-independent Hamiltonian $\hat{H}$. Following `arXiv:2404.15403v2` Eqs. (4)–(9) and (13)–(17):

- The mean return probability is $P_S(t) = D_S^{-1}\sum_{k=1}^{D_S}\operatorname{Tr}[\hat{\rho}_k(t)\hat{\Pi}_k]$, where $\hat{\Pi}_k = |k\rangle_S\langle k| \otimes \hat{\mathds{1}}_E$. A state is deemed scrambled past $t_s$ if $P_S(t > t_s) \le P_{\mathrm{scr}}$, or (via Eq. (4), $D_S^{-1}\sum_k \operatorname{Tr}[\hat{\rho}_{k,S}^2(t)] \ge P_S(t)^2$) if the 2nd Rényi entanglement entropy satisfies $S_2[\hat{\rho}_{k,S}(t > t_s)] \ge S_{2,S}$, permitting $P_{\mathrm{scr}} = e^{-S_{2,S}/2}$.
- The fidelity between $\hat{\rho}_{\beta E}$ and $\hat{\mathds{1}}_E/D_E$ is
  $$f_\beta := D_E^{-1/2}\operatorname{Tr}_E\bigl[\hat{\rho}_{\beta E}^{1/2}\bigr] \in (0, 1].$$
  (By Cauchy–Schwarz, $\operatorname{Tr}_E[\hat{\rho}_{\beta E}^{1/2}] \le \sqrt{D_E\,\operatorname{Tr}_E[\hat{\rho}_{\beta E}]} = D_E^{1/2}$.)
- The regularized density of states (Eq. (16), writing $\hat{\mathds{1}}_S \otimes \hat{\rho}_{\beta E}^{1/2}$ explicitly where Eq. (16) uses the shorthand $\hat{\rho}_{\beta E}^{1/2}$) is the probability measure
  $$\mathcal{N}_\beta(E) = \frac{D_E^{1/2}}{f_\beta D}\sum_{n=1}^{D} \langle E_n|(\hat{\mathds{1}}_S \otimes \hat{\rho}_{\beta E}^{1/2})|E_n\rangle\,\delta(E - E_n) \ge 0, \qquad \int_{\mathbb{R}} \mathcal{N}_\beta(E)\,dE = 1.$$
  Check normalization: $\frac{D_E^{1/2}}{f_\beta D_S D_E} \cdot D_S \operatorname{Tr}_E[\hat{\rho}_{\beta E}^{1/2}] = \frac{D_E^{1/2}}{f_\beta D_E}(D_E^{1/2} f_\beta) = 1$.
- The regularized SFF satisfies $P_S(t) \ge K_\beta(t) = f_\beta^2|\widetilde{\mathcal{N}}_\beta(t)|^2$ (Eqs. (13), (17)), where $\widetilde{\mathcal{N}}_\beta(t) = \int_{\mathbb{R}} e^{-iEt}\mathcal{N}_\beta(E)\,dE$.
- The regularized partition function and cumulant generating function (CGF) are
  $$Z_\beta(\tau) := \widetilde{\mathcal{N}}_\beta(-i\tau) = \int_{\mathbb{R}} e^{-\tau E}\mathcal{N}_\beta(E)\,dE, \qquad \Lambda(\tau) := \ln Z_\beta(\tau).$$
  On the interior of $\mathrm{dom}(Z_\beta) = \{\tau \in \mathbb{R} : Z_\beta(\tau) < \infty\}$ (all of $\mathbb{R}$ in finite dimension), $\Lambda$ is $C^\infty$ and convex, with $\Lambda(0) = 0$, $\Lambda'(\tau) = -\mathbb{E}_{p_\tau}[E]$, and $\Lambda''(\tau) = \operatorname{Var}_{p_\tau}(E) \ge 0$ for the tilted probability measure $dp_\tau(E) = Z_\beta(\tau)^{-1} e^{-\tau E}\mathcal{N}_\beta(E)\,dE$. Moreover, shifting $\hat{H} \mapsto \hat{H} - c_0\hat{\mathds{1}}$ leaves all dynamics, $P_S(t)$, and $K_\beta(t)$ unchanged while sending $\Lambda(\tau) \mapsto \Lambda(\tau) + c_0\tau$.

For any admissible Euclidean strip $[\tau_1, \tau_2] \subset \mathrm{dom}(Z_\beta)$ containing $0$ ($\tau_1 \le 0 \le \tau_2$) of width $W := \tau_2 - \tau_1 = c\beta > 0$, let $\tau_{\mathrm{mid}} := (\tau_1+\tau_2)/2$,
$$M := \ln Z_{\max} = \max_{\tau\in[\tau_1,\tau_2]}\Lambda(\tau) = \max\bigl(\Lambda(\tau_1),\Lambda(\tau_2)\bigr) \ge \Lambda(0) = 0,$$
and
$$\Gamma(\tau_1,\tau_2) := \inf_{\tau\in(\tau_1,\tau_2)} \frac{M - \Lambda(\tau)}{\cos\!\left[\frac{\pi}{W}(\tau - \tau_{\mathrm{mid}})\right]}.$$
Note that $\ln(Z_{\max}/Z_\beta(\tau)) = M - \Lambda(\tau)$. In `arXiv:2404.15403v2` Eqs. (23)–(24) and (49), (58)–(60), for any $\ell > 0$,
$$\Lambda_\ell = 2(\pi^2+8)\frac{2+\ell}{\ell}\Gamma(\tau_1,\tau_2),$$
and the resulting lower bound on the sustained scrambling time is
$$t_s^{(24)}(\tau_1,\tau_2,c_0,\ell) := \frac{W}{\pi}\left\{\ln\!\left[\frac{1}{\Lambda_\ell}\ln\!\left(\frac{f_\beta^2 Z_{\max}^2}{P_{\mathrm{scr}}}\right)\right] - \ell\right\} = \frac{W}{\pi}\ln\!\left[\frac{2M + S}{C_\ell\,\Gamma(\tau_1,\tau_2)}\right],$$
where $S := \ln(f_\beta^2/P_{\mathrm{scr}})$ and $C_\ell := 2(\pi^2+8)\frac{2+\ell}{\ell}e^\ell$. (When $2M + S \le 0$, Eq. (24) yields no finite bound and we set $t_s^{(24)} := -\infty$.)

The derivative of $\ln C_\ell$ is $\frac{1}{2+\ell} - \frac{1}{\ell} + 1 = \frac{\ell^2 + 2\ell - 2}{\ell(2+\ell)}$, which is strictly negative on $(0,\ell_*)$ and strictly positive on $(\ell_*,\infty)$ where $\ell_* = \sqrt{3}-1$ (matching `arXiv:2404.15403v2` Eq. (60)). Hence $C_\ell \ge C_*$ for all $\ell > 0$, with
$$C_* := C_{\ell_*} = 2(\pi^2+8)\frac{\sqrt{3}+1}{\sqrt{3}-1}e^{\sqrt{3}-1} = 2(\pi^2+8)(2+\sqrt{3})e^{\sqrt{3}-1} \in [277.3435738413,\; 277.3435738414],$$
recovering Eq. (8) of `arXiv:2404.15403v2` as the optimum over $\ell > 0$.

---

## 2. Main Theorem and Corollaries

Define the **shift-invariant midpoint convexity defect**:
$$\Delta_{\mathrm{mid}}(\tau_1,\tau_2) := \frac{\Lambda(\tau_1) + \Lambda(\tau_2)}{2} - \Lambda(\tau_{\mathrm{mid}}) \ge 0.$$
Adding $c_0\tau$ to $\Lambda(\tau)$ adds $c_0\tau_{\mathrm{mid}}$ to both terms, so $\Delta_{\mathrm{mid}}$ is identically invariant under $\hat{H} \mapsto \hat{H} - c_0\hat{\mathds{1}}$.

### Theorem 1 (Universal Shift-Invariant Ceiling on Eqs. (8) and (24))

Let $\mathcal{N}_\beta$ be any probability measure on $\mathbb{R}$ with $\operatorname{Var}_{\mathcal{N}_\beta}(E) > 0$ and finite exponential moments on $[\tau_1,\tau_2]$, where $\tau_1 \le 0 \le \tau_2$ and $W = \tau_2 - \tau_1 > 0$. Then for every additive energy shift $c_0 \in \mathbb{R}$ and every $\ell > 0$:

1. **Sharp concavity lower bound on $\Gamma$:**
   $$\Gamma(\tau_1,\tau_2) \ge \frac{2}{\pi}\bigl(M - \Lambda(\tau_{\mathrm{mid}})\bigr) \ge \frac{2}{\pi}\max\!\left(\frac{M}{2},\; \Delta_{\mathrm{mid}}(\tau_1,\tau_2)\right) > 0.$$
   The factor $2/\pi$ is sharp: for an affine $\Lambda(\tau) = -\tau E_*$ ($E_* \neq 0$), equality $\Gamma = \frac{2}{\pi}(M - \Lambda(\tau_{\mathrm{mid}})) = W|E_*|/\pi$ holds identically.
2. **Triviality when $f_\beta^2 \le P_{\mathrm{scr}}$:** If $S = \ln(f_\beta^2/P_{\mathrm{scr}}) \le 0$, then $t_s^{(24)}(\tau_1,\tau_2,c_0,\ell) < 0$ (in fact either $-\infty$ or $\le \frac{W}{\pi}\ln a < 0$, where $a := 2\pi/C_* \in [0.022654879722, 0.022654879723]$).
3. **Shift-invariant upper bound when $S > 0$:**
   $$t_s^{(24)}(\tau_1,\tau_2,c_0,\ell) \le \frac{W}{\pi}\ln\!\left(a + \frac{\pi S}{2 C_*\,\Delta_{\mathrm{mid}}(\tau_1,\tau_2)}\right).$$
   In particular, $t_s^{(24)} > 0$ requires
   $$\Delta_{\mathrm{mid}}(\tau_1,\tau_2) < \frac{\pi S}{2(C_* - 2\pi)}, \qquad \frac{\pi}{2(C_*-2\pi)} \le 0.005795005074.$$

*(Degenerate edge case: if $\operatorname{Var}_{\mathcal{N}_\beta}(E) = 0$, then $\mathcal{N}_\beta = \delta_{E_*}$, $|\widetilde{\mathcal{N}}_\beta(t)| \equiv 1$, and $K_\beta(t) \equiv f_\beta^2$; then $t_s = \infty$ genuinely holds whenever $f_\beta^2 > P_{\mathrm{scr}}$.)*

**Proof.**
Because $\operatorname{Var}_{\mathcal{N}_\beta}(E) > 0$, $\Lambda$ is strictly convex on $[\tau_1,\tau_2]$ (indeed, $\Lambda''(\tau) = \operatorname{Var}_{p_\tau}(E) > 0$ on $(\tau_1,\tau_2)$ since $p_\tau$ is mutually absolutely continuous with $\mathcal{N}_\beta$). Therefore $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) > 0$ and $M = \max(\Lambda(\tau_1),\Lambda(\tau_2)) \ge \Lambda(0) = 0$.

*Step 1a: $\Lambda(\tau_{\mathrm{mid}}) \le M/2$.*
If $\tau_{\mathrm{mid}} = 0$, then $\Lambda(\tau_{\mathrm{mid}}) = 0 \le M/2$. If $\tau_{\mathrm{mid}} < 0$, then $\tau_1 < \tau_{\mathrm{mid}} < 0 \le \tau_2$. Write $\tau_{\mathrm{mid}} = \theta\tau_1 + (1-\theta)\cdot 0$ with $\theta = (-\tau_{\mathrm{mid}})/(-\tau_1) \in (0,1)$. Since $\tau_2 \ge 0$, we have $-\tau_{\mathrm{mid}} = W/2 - \tau_2 \le W/2$, so $-\tau_1 = W/2 + (-\tau_{\mathrm{mid}}) \ge 2(-\tau_{\mathrm{mid}})$ and hence $\theta \le 1/2$. By convexity, $\Lambda(0) = 0$, $\Lambda(\tau_1) \le M$, and $M \ge 0$:
$$\Lambda(\tau_{\mathrm{mid}}) \le \theta\Lambda(\tau_1) + (1-\theta)\Lambda(0) = \theta\Lambda(\tau_1) \le \theta M \le \frac{M}{2}.$$
The case $\tau_{\mathrm{mid}} > 0$ is identical with $\tau_2$ replacing $\tau_1$ and $\theta = \tau_{\mathrm{mid}}/\tau_2 \le 1/2$. Hence $M - \Lambda(\tau_{\mathrm{mid}}) \ge M/2$. Also $M \ge \frac{1}{2}(\Lambda(\tau_1)+\Lambda(\tau_2))$ implies $M - \Lambda(\tau_{\mathrm{mid}}) \ge \Delta_{\mathrm{mid}}(\tau_1,\tau_2) > 0$.

*Step 1b: $\Gamma(\tau_1,\tau_2) \ge \frac{2}{\pi}(M - \Lambda(\tau_{\mathrm{mid}}))$.*
Set $f(u) := M - \Lambda(\tau_1 + u)$ for $u \in [0,W]$. Then $f$ is concave and nonnegative on $[0,W]$, with $f(W/2) = M - \Lambda(\tau_{\mathrm{mid}})$, and $\cos[\frac{\pi}{W}(\tau_1 + u - \tau_{\mathrm{mid}})] = \cos(\frac{\pi u}{W} - \frac{\pi}{2}) = \sin(\frac{\pi u}{W})$.
- For $u \in (0, W/2]$, concavity with $f(0) \ge 0$ gives $f(u) \ge (1 - \frac{2u}{W})f(0) + \frac{2u}{W}f(W/2) \ge \frac{2u}{W}f(W/2)$, while $\sin(\frac{\pi u}{W}) \le \frac{\pi u}{W}$. Thus $f(u)/\sin(\frac{\pi u}{W}) \ge \frac{2}{\pi}f(W/2)$.
- For $u \in [W/2, W)$, put $v = W - u \in (0, W/2]$. Concavity with $f(W) \ge 0$ gives $f(u) \ge \frac{2v}{W}f(W/2)$, while $\sin(\frac{\pi u}{W}) = \sin(\frac{\pi v}{W}) \le \frac{\pi v}{W}$. Thus $f(u)/\sin(\frac{\pi u}{W}) \ge \frac{2}{\pi}f(W/2)$.

Taking the infimum over $u \in (0,W)$ completes (1). For affine $\Lambda(\tau) = -\tau E_*$ with $E_* > 0$, $f(u) = uE_*$, $\inf_{u\in(0,W)} uE_*/\sin(\pi u/W) = WE_*/\pi = \frac{2}{\pi}(WE_*/2) = \frac{2}{\pi}(M - \Lambda(\tau_{\mathrm{mid}}))$ (and symmetrically as $u \to W^-$ for $E_* < 0$).

*Steps 2 and 3.*
Since $C_\ell \ge C_*$ and $\Gamma > 0$:
- If $S \le 0$ and $2M + S > 0$, then $0 < 2M + S \le 2M$ (hence $M > 0$) and $\Gamma \ge M/\pi$, so $\frac{2M+S}{C_\ell\Gamma} \le \frac{2M}{C_* M/\pi} = \frac{2\pi}{C_*} = a < 1$, giving $t_s^{(24)} \le \frac{W}{\pi}\ln a < 0$. (If $2M + S \le 0$, $t_s^{(24)} = -\infty$.)
- If $S > 0$, then $2M + S > 0$ and
  $$\frac{2M + S}{C_\ell\,\Gamma} \le \frac{2M}{C_*(M/\pi)} + \frac{S}{C_*\bigl(\frac{2}{\pi}\Delta_{\mathrm{mid}}(\tau_1,\tau_2)\bigr)} = a + \frac{\pi S}{2 C_*\,\Delta_{\mathrm{mid}}(\tau_1,\tau_2)},$$
  where if $M = 0$ the first term is $0 < a$. Taking $\frac{W}{\pi}\ln(\cdot)$ gives (3). The positivity condition follows from $a + \frac{\pi S}{2C_*\Delta_{\mathrm{mid}}} > 1 \iff \Delta_{\mathrm{mid}} < \frac{\pi S}{2C_*(1-a)} = \frac{\pi S}{2(C_*-2\pi)}$. $\square$

*(Remark: `verify.py` fuzz-tests Theorem 1 on 100 random discrete measures, strips, shifts, and $\ell$ values, including 49 cases with strictly positive $t_s^{(24)} > 0$; all 100 pass with maximum positive ratio $t_s^{(24)}/\mathrm{RHS} = 0.9165819197$.)*

---

### Lemmas 1–2 and Corollary 1 (Global Supremum Ceiling)

**Lemma 1 (Monotonicity of $\Delta_{\mathrm{mid}}$).** For convex $\Lambda$ on $[\tau_1,\tau_2]$ and any subinterval $[\tau_1',\tau_2'] \subseteq [\tau_1,\tau_2]$, $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) \ge \Delta_{\mathrm{mid}}(\tau_1',\tau_2')$.

*Proof.* On $(\tau_1,\tau_2)$, $\frac{\partial}{\partial\tau_2}\Delta_{\mathrm{mid}}(\tau_1,\tau_2) = \frac{1}{2}[\Lambda'(\tau_2) - \Lambda'(\tau_{\mathrm{mid}})] \ge 0$ and $\frac{\partial}{\partial\tau_1}\Delta_{\mathrm{mid}}(\tau_1,\tau_2) = \frac{1}{2}[\Lambda'(\tau_1) - \Lambda'(\tau_{\mathrm{mid}})] \le 0$ because $\Lambda'$ is nondecreasing and $\tau_1 \le \tau_{\mathrm{mid}} \le \tau_2$. (By continuity, the inequality extends to boundary points of $[\tau_1,\tau_2] \subset \mathrm{dom}(Z_\beta)$.) $\square$

**Lemma 2 (Curvature lower bound).** If $\Lambda''(\tau) \ge V_{\min} > 0$ on $[\tau_1,\tau_2]$, then $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) \ge \frac{1}{8}V_{\min} W^2$.

*Proof.* Set $g(s) := \frac{1}{2}[\Lambda(\tau_{\mathrm{mid}}+s) + \Lambda(\tau_{\mathrm{mid}}-s)] - \Lambda(\tau_{\mathrm{mid}})$ for $s \in [0, W/2]$. Then $g(0)=0$ and $g'(s) = \frac{1}{2}[\Lambda'(\tau_{\mathrm{mid}}+s) - \Lambda'(\tau_{\mathrm{mid}}-s)] = \frac{1}{2}\int_{-s}^s \Lambda''(\tau_{\mathrm{mid}}+u)\,du \ge s V_{\min}$. Integrating from $0$ to $W/2$ yields $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) = g(W/2) \ge \frac{1}{8}V_{\min}W^2$. $\square$

**Corollary 1 (Global Supremum Ceiling under Uniform Tilted Variance and Both Midpoint Cutoffs).** Let $S_+ := \max(S, 0)$. Suppose there exist $\delta_- > 0$ and $\delta_+ > 0$ with $[-\delta_-, \delta_+] \subset \mathrm{dom}(Z_\beta)$ such that **both** of the following hold:
1. *(Uniform tilted-variance hypothesis)* $V_{\min} := \inf_{\tau\in[-\delta_-,\delta_+]} \Lambda''(\tau) > 0$, and
2. *(Both midpoint cutoffs)* $\Delta_{\mathrm{mid}}(-\delta_-, 0) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ and $\Delta_{\mathrm{mid}}(0, \delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$.

Then for **every** admissible strip $[\tau_1,\tau_2] \subset \mathrm{dom}(Z_\beta)$ containing $0$ ($W > 0$), **every** shift $c_0 \in \mathbb{R}$, and **every** $\ell > 0$:
$$t_s^{(24)}(\tau_1,\tau_2,c_0,\ell) \le P_*\sqrt{\frac{S_+}{V_{\min}}}, \qquad P_* := \frac{2\kappa(a)}{\sqrt{\pi C_*}},$$
where $\kappa(a) := \sup_{u>0} u\ln(a + u^{-2})$ is attained at the unique root $u_* \in (0, (1-a)^{-1/2})$ of $\ln(a+u^{-2}) - \frac{2}{1+au^2} = 0$.

*Certified constants (`verify.py`):*
- $u_* \in [0.369586618375,\; 0.369586618376]$,
- $\kappa(a) \in [0.736892901972,\; 0.736892901973]$,
- $P_* = 2\kappa(a)/\sqrt{\pi C_*} \in [0.049928713838,\; 0.049928713839]$.

*Proof.* If $S_+ = 0$, Theorem 1(2) gives $t_s^{(24)} < 0 = P_*\sqrt{0}$. Assume $S_+ = S > 0$. Let $[\tau_1,\tau_2] \subset \mathrm{dom}(Z_\beta)$ contain $0$.
- If $[\tau_1,\tau_2] \not\subseteq [-\delta_-,\delta_+]$, then either $\tau_1 < -\delta_-$ (so $[-\delta_-,0] \subseteq [\tau_1,\tau_2]$) or $\tau_2 > \delta_+$ (so $[0,\delta_+] \subseteq [\tau_1,\tau_2]$). By Lemma 1 and assumption (2), $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) \ge \frac{\pi S}{2(C_*-2\pi)}$, so Theorem 1(3) yields $t_s^{(24)} \le 0 < P_*\sqrt{S/V_{\min}}$.
- If $[\tau_1,\tau_2] \subseteq [-\delta_-,\delta_+]$, then Lemma 2 gives $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) \ge \frac{1}{8}V_{\min} W^2$. Putting $b := \frac{4\pi S}{C_* V_{\min}}$ and $u := W/\sqrt{b} > 0$, Theorem 1(3) yields
  $$t_s^{(24)} \le \frac{W}{\pi}\ln\!\left(a + \frac{b}{W^2}\right) = \frac{\sqrt{b}}{\pi}\,h(u), \qquad h(u) := u\ln(a + u^{-2}).$$
  Note $h(u) \le 0$ for $u \ge (1-a)^{-1/2}$. On $(0, (1-a)^{-1/2}]$,
  $$h'(u) = \ln(a + u^{-2}) - \frac{2}{1 + au^2}, \qquad h''(u) = \frac{2(au^2 - 1)}{u(1+au^2)^2} < 0,$$
  since $au^2 \le \frac{a}{1-a} < 1$ (as $a < 1/2$). Since $h'(0^+) = +\infty$ and $h'((1-a)^{-1/2}) = -2(1-a) < 0$, $h$ has a unique global maximizer $u_* \in (0,(1-a)^{-1/2})$. Hence $t_s^{(24)} \le \frac{\sqrt{b}}{\pi}\kappa(a) = \frac{2\kappa(a)}{\sqrt{\pi C_*}}\sqrt{\frac{S}{V_{\min}}}$. $\square$

---

### Corollary 2 (Conditional Extensivity Collapse and Variance Threshold)

Suppose a family of systems parameterized by $N$ degrees of freedom satisfies **both** hypotheses of Corollary 1 on some window $[-\delta_-, \delta_+] \subset \mathrm{dom}(Z_\beta)$ — namely, (i) the uniform tilted-variance lower bound $V_{\min} = \inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) \ge v_0 N$ ($v_0 > 0$ fixed) and (ii) both midpoint cutoffs $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ — with $S_+ \le s_+ N$ ($s_+ > 0$ fixed), and note that $f_\beta \le 1$ gives $S_+ \le \ln(1/P_{\mathrm{scr}}) = S_{2,S}/2$. Then:

1. **Sub-extensive subsystem ($S_{2,S} = \Theta(N^\kappa)$, $0 < \kappa < 1$):** Conditionally on (i)–(ii), $\sup_{\tau_1,\tau_2,c_0,\ell} t_s^{(24)} \le O(N^{-(1-\kappa)/2}) \to 0$.
2. **Extensive subsystem ($S_{2,S} = \Theta(N)$):** Conditionally on (i)–(ii), $\sup_{\tau_1,\tau_2,c_0,\ell} t_s^{(24)} \le P_*\sqrt{s_+/v_0} = O(1)$, never $\Omega(\beta\ln N)$.
3. **Fixed-strip variance threshold (unconditional, from Theorem 1(3) alone):** For fixed $W = c\beta$ and $S_+ \le s_+ N$, achieving $t_s^{(24)} \ge \gamma\beta\ln N$ ($\gamma > 0$) requires $\Delta_{\mathrm{mid}}(\tau_1,\tau_2) \le \frac{\pi s_+ N}{2C_*(N^{\pi\gamma/c} - a)} = O(N^{1-\pi\gamma/c})$ (a power-law deficit below extensive scaling), without needing (i) or (ii).
4. **Optimized-strip variance threshold (conditional on Corollary 1):** **Conditionally on both hypotheses of Corollary 1** — the uniform tilted-variance lower bound $V_{\min} = \inf_{[-\delta_-,\delta_+]}\Lambda''(\tau) > 0$ and both midpoint cutoffs $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$ — even maximizing over all admissible strip widths $W > 0$, achieving $t_s^{(24)} \ge \gamma\beta\ln N$ requires
   $$V_{\min} \le \frac{P_*^2 S_+}{\gamma^2\beta^2(\ln N)^2} = O\!\left(\frac{N}{\beta^2(\ln N)^2}\right).$$

*(Note: replacing $C_*$ by any strictly smaller complex-analysis constant $C > 2\pi$ leaves parts (1)–(4) unchanged up to the $N$-independent numerical factor $P_*$; the obstruction stems from the scaling of $\Delta_{\mathrm{mid}}$ and $V_{\min}$ under the stated hypotheses, not from the numerical value of $C_*$.)*

**Remark (Necessity of Corollary 1's uniform tilted-variance hypothesis and both midpoint cutoffs: $N = 8000m$ counterexample).**
Having extensive Gibbs heat capacity $C_V = \Theta(N)$ and extensive tilted variance $\Lambda''(\tau) = \Theta(N)$ on any fixed window $[-\delta_-,\delta_+]$ does **not** by itself force $t_s^{(24)} = O(1)$ when optimizing over all strip widths $W > 0$. Consider $N = 8000m$ ($m \ge 1$) non-interacting qubits with $N_S = N/4 = 2000m$, $N_E = 3N/4 = 6000m$, and single-qubit Hamiltonians $\hat{h}_i = \frac{\omega_i}{2}(\hat{\mathds{1}} - Z_i)$ (eigenvalues $\{0, \omega_i\}$, exact gap $\omega_i$, zero energy shift $c_0 = 0$): $m$ **unit-gap bath qubits** ($\omega_i = 1$) and $7999m$ remaining qubits ($2000m$ system qubits and $5999m$ bath qubits) with gap $\omega_i = N^{-2}$, a canonical bath at fixed $\beta > 0$, and $P_{\mathrm{scr}} = 2^{-N_S/2} = 2^{-1000m}$.

- **Extensive Gibbs $C_V$ and fixed-window tilted variance:** Each unit-gap bath qubit contributes $\frac{\beta^2}{4}\operatorname{sech}^2(\beta/2)$ to $C_{V,E}$ (and $C_V \ge C_{V,E}$) and $\frac{1}{4}\operatorname{sech}^2((\beta/2+\tau)/2)$ to $\Lambda''(\tau)$. Thus $C_{V,E} \ge \frac{\beta^2\operatorname{sech}^2(\beta/2)}{32000} N = \Theta(N)$, and on every fixed window $[-\delta_-,\delta_+]$, $\inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) \ge \frac{1}{32000}\operatorname{sech}^2((\beta/2+\max(\delta_-,\delta_+))/2)\,N = \Theta(N)$.
- **$\Omega(\beta\ln N)$ Eq. (24) bound on $[0, W]$ with $W = \beta\ln N$, $c_0 = 0$, $\ell = \ell_*$:**
  - *Maximum:* Since all eigenvalues satisfy $E_n \ge 0$, $\Lambda'(\tau) = -\mathbb{E}_{p_\tau}[E] \le 0$ for all $\tau \ge 0$, so $M = \max_{\tau\in[0,W]}\Lambda(\tau) = \Lambda(0) = 0$.
  - *Entropy-fidelity margin $S$:* Each unit-gap bath qubit has $f_{\beta,1}^2 = \frac{(1+e^{-\beta/2})^2}{2(1+e^{-\beta})} = \frac{1}{2} + \frac{e^{-\beta/2}}{1+e^{-\beta}} > \frac{1}{2}$, so $\ln f_{\beta,1}^2 > -\ln 2$. Each small-gap bath qubit ($\omega = N^{-2}$) satisfies $f_{\beta,N^{-2}}^2 = \frac{(1+e^{-\beta/(2N^2)})^2}{2(1+e^{-\beta/N^2})} \ge \frac{4e^{-\beta/(2N^2)}}{4} = e^{-\beta/(2N^2)}$, so summing over $5999m < N$ such qubits gives fidelity loss $< \frac{\beta}{2N} < \frac{\beta}{N}$. Hence
    $$S = 1000m\ln 2 + \ln f_\beta^2 \ge 999m\ln 2 - \frac{\beta}{N}.$$
  - *Upper bound on $\Gamma(0, W)$:* For $\tau \in [0, W]$, each unit-gap bath qubit satisfies $-\Lambda_{1,E}(\tau) = \ln\frac{1+e^{-\beta/2}}{1+e^{-(\beta/2+\tau)}} < \ln(1+e^{-\beta/2}) < \ln 2$. Each small-gap qubit satisfies $\frac{d}{d\tau}[-\Lambda_i(\tau)] \le \frac{\omega_i}{2}$ for $\tau \ge 0$ (as $\omega_i/(1+e^{\tau\omega_i}) \le \omega_i/2$ and $\omega_i/(1+e^{(\beta/2+\tau)\omega_i}) \le \omega_i/2$) with $-\Lambda_i(0) = 0$, so summing over $7999m < N$ qubits yields $< \frac{\tau}{2N} \le \frac{W}{2N}$. Thus $\Gamma(0, W) \le -\Lambda(W/2) \le -\Lambda(W) \le m\ln 2 + \frac{W}{2N}$.
  - *Eq. (24) at $\ell_* = \sqrt{3}-1$:* Whenever $S > 0$,
    $$t_s^{(24)}(0, \beta\ln N, 0, \ell_*) \ge \frac{\beta\ln N}{\pi}\ln\!\left(\frac{999m\ln 2 - \beta/N}{C_*(m\ln 2 + \beta\ln N/(2N))}\right) = \left(\frac{1}{\pi}\ln\frac{999}{C_*} - o(1)\right)\beta\ln N = \Omega(\beta\ln N),$$
    with certified asymptotic slope $\frac{1}{\pi}\ln(999/C_*) \ge 0.407913387753 > 0$ (checked in `verify.py` at $\beta \in \{0.5, 1, 2, 5\}$ and $m \in \{1, 10, 100\}$; e.g. at $\beta = 1, m = 1$ already $t_s^{(24)}/(\beta\ln N) \ge 0.4076554886$).
- **Which hypothesis of Corollary 1 fails:** For each unit-gap bath qubit, writing $\Lambda_1(\tau) = \psi(-\beta/2-\tau)-\psi(-\beta/2)$ with $\psi(u) = \ln(1+e^u)$, $\Delta_{\mathrm{mid},1}(0,\delta_+) \le \frac{1}{2}[\psi(-\beta/2)-\psi(-\beta/2-\delta_+)] < \frac{1}{2}\ln(1+e^{-\beta/2}) < \frac{1}{2}\ln 2 \le 0.346574$ for all $\delta_+ > 0$ (and similarly $\Delta_{\mathrm{mid},1}(-\delta_-,0) < \frac{1}{2}\ln(1+e^{\beta/2})$ for all $\delta_- > 0$). By Popoviciu's inequality, each small-gap qubit has $\Lambda_i''(\tau) \le \omega_i^2/4 = N^{-4}/4$, so its midpoint defect on $[0,\delta_+]$ is at most $\delta_+^2/(32N^4)$, summing over $7999m < N$ qubits to $< \delta_+^2/(32N^3)$. On every window with $\delta_+ = o(N^2)$ (in particular every fixed window), $\Delta_{\mathrm{mid}}(0,\delta_+) < \frac{m\ln 2}{2} + o(m)$, whereas the Corollary 1 cutoff satisfies $\frac{\pi S_+}{2(C_*-2\pi)} \ge \frac{\pi(999m\ln 2 - \beta/N)}{2(C_*-2\pi)} \ge (5.789210 m - o(1))\ln 2$ (certified $\ge 4.01277391$ at $\beta = 1, m = 1$), so the **right midpoint cutoff fails** (for $\beta \in \{0.5,1,2,5\}$ at $m = 1$ and $\delta_\pm = 100$, `verify.py` certifies both midpoint cutoffs fail). Conversely, enlarging $\delta_+$ to $\Omega(N^2)$ to restore the right midpoint cutoff drives the uniform tilted variance down to $\Lambda''(\delta_+) \le m e^{-\delta_+} + \frac{1}{4}N^{-3} = O(N^{-3})$ (certified $< N^{-3}$ at $\beta=1, m=1, \delta_+=N^2$, upper bound $3.840\times 10^{-13}$), violating the uniform tilted-variance hypothesis $V_{\min} \ge v_0 N$.

---

### Corollary 3 (Direct First-Crossing Collapse of Eq. (13) on Block-Product Families)

Suppose $\mathcal{N}_\beta = \mu^{\ast m}$ is the $m$-fold convolution of a fixed non-degenerate probability measure $\mu$ on $\mathbb{R}$ with finite fourth moment (as for $m$ decoupled blocks $\hat{H} = \sum_{r=1}^m \hat{h}_r$, $\hat{\rho}_{\beta E} = \bigotimes_{r=1}^m \hat{\rho}_r$). Let $\bar{E} = \mathbb{E}_\mu[E]$, $\sigma_1^2 = \mathbb{E}_\mu[(E-\bar{E})^2] > 0$, $m_4 = \mathbb{E}_\mu[(E-\bar{E})^4]$, and $t_0 := \sqrt{6\sigma_1^2/(m_4 + 3\sigma_1^4)}$. Then for all $t \in [0, t_0]$,
$$K_\beta(t) \le f_\beta^2 \exp\!\left(-\frac{1}{2} m\sigma_1^2 t^2\right).$$
Consequently, defining the **first crossing time** $t_K := \inf\{t \ge 0 : K_\beta(t) \le P_{\mathrm{scr}}\}$, if $S \le 0$ then $t_K = 0$, and whenever $0 < S_+ = \ln(f_\beta^2/P_{\mathrm{scr}}) \le \frac{1}{2}m\sigma_1^2 t_0^2$, the underlying bound $K_\beta(t)$ crosses to or below $P_{\mathrm{scr}}$ for the **first time** at
$$t_K \le \sqrt{\frac{2S_+}{m\sigma_1^2}},$$
which is $O(1)$ for $S_+ = \Theta(m)$ and $O(m^{-(1-\kappa)/2}) \to 0$ for $S_+ = \Theta(m^\kappa)$ ($0 < \kappa < 1$). *(Scope note — first crossing only: Corollary 3 says nothing about later times $t > t_0$, and does **not** exclude later revivals $K_\beta(t) > P_{\mathrm{scr}}$ violating sustained scrambling throughout $t_s < t < T_D$. For instance, independent 2-spin blocks with fields $1, \sqrt{2}$ and $P_{\mathrm{scr}} = e^{-m/10}$ satisfy $2\ln|\cos t\cos(\sqrt{2}\,t)| \approx -0.20382695 < -0.1$ at $t_c = \sqrt{0.2/3} < t_0$, yet revive to $-0.05026748 > -0.1$ at $t = 5\pi$.)*

**Proof.** Let $E, E'$ be i.i.d. draws from $\mu$ and $\varphi(t) = \mathbb{E}_\mu[e^{-itE}]$. Then $|\varphi(t)|^2 = \mathbb{E}[\cos(t(E-E'))]$. Using $\cos x \le 1 - x^2/2 + x^4/24$ for all $x \in \mathbb{R}$, together with $\mathbb{E}[(E-E')^2] = 2\sigma_1^2$ and $\mathbb{E}[(E-E')^4] = 2m_4 + 6\sigma_1^4$, and $1 + y \le e^y$:
$$|\varphi(t)|^2 \le 1 - \sigma_1^2 t^2 + \frac{m_4 + 3\sigma_1^4}{12}t^4 \le \exp\!\left(-\sigma_1^2 t^2 + \frac{m_4 + 3\sigma_1^4}{12}t^4\right).$$
For $t \in [0, t_0]$, $\frac{m_4 + 3\sigma_1^4}{12}t^4 \le \frac{1}{2}\sigma_1^2 t^2$, so $|\varphi(t)|^2 \le e^{-\frac{1}{2}\sigma_1^2 t^2}$. Raising to the $m$-th power and multiplying by $f_\beta^2$ yields the claim. $\square$

---

## 3. Certified Models

All bounds below are certified in `verify.py` (`python-flint` 0.9.0, 50-digit `arb`/`acb`/`arb_mat`/`acb_mat`, exact rational conversion to `Decimal` with `ROUND_FLOOR` for lower bounds and `ROUND_CEILING` for upper bounds).

### Model 1: Non-Interacting Qubits ($\hat{H} = \sum_{i=1}^N h Z_i$, $N_S = \alpha N$, $N_E = (1-\alpha)N$)

Here $f_\beta^2 = e^{-N_E\gamma(\beta h)}$ with $\gamma(x) := \ln[\cosh(x)/\cosh^2(x/2)] \in (0,\ln 2)$, and
$$\Lambda(\tau) = N_S\ln\cosh(h\tau) + N_E\ln\frac{\cosh(h(\beta/2+\tau))}{\cosh(\beta h/2)}, \qquad \Lambda''(\tau) = N_S h^2\operatorname{sech}^2(h\tau) + N_E h^2\operatorname{sech}^2(h(\beta/2+\tau)).$$
Taking the maximal possible $S_{2,S} \le N_S\ln 2$ gives $S \le \left(\frac{\alpha\ln 2}{2} - (1-\alpha)\gamma(\beta h)\right)N$:

- **Outright triviality of Eq. (18):** For any $\alpha < 2/3$, $f_\beta^2 \le P_{\mathrm{scr}}$ already holds for all $\beta h \ge x_{\mathrm{triv}}(\alpha)$, where $\gamma(x_{\mathrm{triv}}(\alpha)) = \frac{\alpha\ln 2}{2(1-\alpha)}$. Certified roots:
  - $\alpha = 1/4$: $x_{\mathrm{triv}}(1/4) \in [0.730763930814,\; 0.730763930815]$.
  - $\alpha = 1/2$: $x_{\mathrm{triv}}(1/2) \in [1.528570919480,\; 1.528570919481]$.
  - Likewise, for $\beta h = 0.5$ and sub-extensive $N_S = N^{1/2}$, $S \le 0$ (in fact $S < 0$) already at $N = 100$ ($S \le -1.77720507$) and diverges as $-\Theta(N)$.
- **Uniform-in-$(\alpha, \beta h, N)$ ceiling:** Choose $\delta_- = \delta_+ = 2/h$. Dropping the nonnegative convex $E$-contribution gives $\Delta_{\mathrm{mid}}(\pm 2/h, 0) \ge N_S[\frac{1}{2}\ln\cosh 2 - \ln\cosh 1] \ge 0.228720543195\,N_S$, which strictly exceeds $\frac{\pi}{2(C_*-2\pi)}\frac{\ln 2}{2}N_S \le 0.002008395715\,N_S$ for all $\alpha \in (0,1)$, $\beta h > 0$, and $N \ge 1$. On $[-2/h, 2/h]$, $V_{\min} \ge N_S h^2\operatorname{sech}^2(2)$. Thus, simultaneously for **all** $\alpha \in (0,1)$, $\beta h > 0$, $N \ge 1$, strips $[\tau_1,\tau_2] \ni 0$, shifts $c_0 \in \mathbb{R}$, and $\ell > 0$:
  $$h\,t_s^{(24)} \le P_*\cosh(2)\sqrt{\frac{\ln 2}{2}} \le 0.110583286572.$$
- **Nontrivial test case ($\alpha = 1/4$, $\beta h = 0.5$):** Here $\gamma(0.5) \in [0.058254899717,\; 0.058254899718]$ and $S/N \in [0.042952222781,\; 0.042952222782] > 0$, so Eq. (18) holds. On $[-0.5/h, 0.5/h]$, Corollary 1 yields $h\,t_s^{(24)} \le 0.012893860688$ for all $N = 4m \ge 4$ (while direct symmetric-strip evaluation gives $h\,t_s^{(24)} \ge 0.00750467$, completely flat across $N = 16, 10^2, 10^4, 10^6$). Directly solving $K_\beta(t) = P_{\mathrm{scr}} = 2^{-N/8}$ via $K_\beta(t)^{1/m} = \cos^2(ht)\bigl(\frac{\cosh(0.5)+\cos(2ht)}{2\cosh(0.5)}\bigr)^3 = 2^{-1/2}$ yields $h\,t_K \in [0.211386611951,\; 0.211386611952]$, independent of $N$.

### Model 2: Interacting Non-Commuting 2-Local 4-Qubit Block Chain ($N = 4m$, $N_S = m$, $N_E = 3m$)

Each block $r = 1,\dots,m$ couples one qubit of $S$ ($r,0$) to three qubits of $E$ ($r,1, r,2, r,3$) via the non-commuting 2-local Hamiltonian ($J = g = 1$)
$$\hat{h}_r = -J(Z_{r,0}Z_{r,1} + Z_{r,1}Z_{r,2} + Z_{r,2}Z_{r,3}) - g(X_{r,0} + X_{r,1} + X_{r,2} + X_{r,3}),$$
with bath Hamiltonian $\hat{h}_{E,r} = -J(Z_{r,1}Z_{r,2} + Z_{r,2}Z_{r,3}) - g(X_{r,1} + X_{r,2} + X_{r,3})$ and $\hat{\rho}_{\beta E} = \bigotimes_{r=1}^m e^{-\beta\hat{h}_{E,r}}/\operatorname{Tr}(e^{-\beta\hat{h}_{E,r}})$. Because blocks commute, $\Lambda(\tau) = m\Lambda_1(\tau)$, $f_\beta^2 = f_{\beta,1}^{2m}$, and $K_\beta(t) = f_{\beta,1}^{2m}|\varphi_1(t)|^{2m}$ hold identically for all $m \ge 1$.

With $P_1 := (\hat{\mathds{1}}_2 \otimes e^{-\beta\hat{h}_{E,1}/2})/(2\operatorname{Tr}e^{-\beta\hat{h}_{E,1}/2}) \succ 0$ and $\|\hat{h}_1\| \le 7$, we certify $\Lambda_1''(\tau)$ on $[-\delta_0,\delta_0] = [-0.3, 0.3]$ using 60 subintervals $[a_k,b_k]$ with midpoint $m_k$ and half-width $r = 0.005$ via the exact Loewner ordering $e^{-7r}e^{-m_k\hat{h}_1} \preceq e^{-\tau\hat{h}_1} \preceq e^{7r}e^{-m_k\hat{h}_1}$ (giving $e^{-7r}Z_1(m_k) \le Z_1(\tau) \le e^{7r}Z_1(m_k)$, $e^{-7r}Z_1''(m_k) \le Z_1''(\tau)$, and $Z_1'(a_k) \le Z_1'(\tau) \le Z_1'(b_k)$ since $Z_1'' > 0$), computed purely via `arb_mat.exp()`:

- **$\beta = 1.0$ (Eq. (18) trivial):** $f_{\beta,1}^2 \le 0.4825360741 < 2^{-1/2}$, so $S/m \le -0.3821260059 < 0$ for all $m \ge 1$.
- **$\beta = 0.5$ (Eq. (18) nontrivial):** $f_{\beta,1}^2 \in [0.7682809646,\; 0.7682809647]$, $S/m \in [0.0829738169,\; 0.0829738170] > 0$, $V_{\min,1} \ge 2.7987716627$, $\Delta_{\mathrm{mid},1}(-0.3,0) \ge 0.0759474046$, and $\Delta_{\mathrm{mid},1}(0,0.3) \ge 0.0588669637$ (both $> 120\times$ the large-$W$ threshold $\le 0.0004808337$). Therefore, for **all** $N = 4m \ge 4$, **all** strips $[\tau_1,\tau_2] \ni 0$, **all** shifts $c_0$, and **all** $\ell > 0$:
  $$t_s^{(24)} \le 0.0085968071.$$
- **Direct Eq. (13) drop time ($\beta = 0.5$):** Corollary 3 certifies $\sigma_1^2 \ge 6.2766780020$, $m_4 \le 95.7723667616$, $t_0 \ge 0.4195384721$, and $t_K \le 0.1626000248$ for all $m \ge 1$. Direct `acb_mat.exp()` bracketing—together with formally certified strict decrease on $(0, 0.12]$ ($K_1'(0) = 0$, $K_1'' < 0$ on $[0, 0.05]$ via 5 subintervals, and $K_1' < 0$ on $[0.05, 0.12]$ via 28 subintervals, using $\|\hat{h}_1\| \le 7$)—refines the unique first crossing to $t_K \in [0.1147500407,\; 0.1147500408]$.

### Model 3: Classical Interacting 1D Periodic Ising Chain with $S$–$E$ Boundary Coupling

Let $\hat{H} = -J\sum_{i=1}^N Z_i Z_{i+1}$ ($Z_{N+1} = Z_1$), partitioned into contiguous chains $S = \{1,\dots,N_S\}$ and $E = \{N_S+1,\dots,N\}$ ($N_S, N_E \ge 2$), with open-chain bath $\hat{H}_E = -J\sum_{i=N_S+1}^{N-1} Z_i Z_{i+1}$ coupled to $S$ via the two boundary bonds $V = -J(Z_{N_S}Z_{N_S+1} + Z_N Z_1)$. Summing over endpoint parities $\sigma = z_{N_S}z_1 \in \{\pm 1\}$ and $\eta = z_{N_S+1}z_N \in \{\pm 1\}$ yields the exact closed form (cross-checked against brute-force $2^N$ sums with max error $1.066 \times 10^{-14}$):
$$Z_\beta(\tau) = \cosh^{N_S-1}(J\tau)\left(\frac{\cosh(J(\beta/2+\tau))}{\cosh(J\beta/2)}\right)^{N_E-1}\Bigl[\cosh^2(J\tau) + \tanh^{N_S-1}(J\tau)\tanh^{N_E-1}(J(\beta/2+\tau))\sinh^2(J\tau)\Bigr],$$
and $f_\beta^2 = e^{-(N_E-1)\gamma(\beta J)}$. Since the bracket lies in $[1, \cosh(2J\tau)]$, its logarithm $B(J\tau) \in [0, \ln\cosh(2J\tau)]$ satisfies $B(J\tau_{\mathrm{mid}}) \le 2J^2\tau_{\mathrm{mid}}^2 \le \frac{1}{2}J^2 W^2$ (using $\frac{d^2}{dx^2}\ln\cosh(2x) = 4\operatorname{sech}^2(2x) \le 4$ and $|\tau_{\mathrm{mid}}| \le W/2$). Hence on $[-2/J, 2/J]$,
$$\Delta_{\mathrm{mid}}(\tau_1,\tau_2) \ge \frac{1}{8}\bigl[(N_S-1)\operatorname{sech}^2(2) - 4\bigr]J^2 W^2,$$
which is strictly positive for all $N_S \ge 58$ (with large-$W$ cutoff $\Delta_{\mathrm{mid}}(\pm 2/J,0) \ge 11.7120682148 > 0.1164869515$). This proves directly from Theorem 1(3) (without needing global positivity of $\Lambda''$ for the boundary term):
- Uniformly for all $N_S \ge 58$, $N_E \ge 2$, $\beta J > 0$: $J\,t_s^{(24)} \le 1.3598824510$.
- For $\alpha = 1/4$, $\beta J = 0.5$, all $N = 4m \ge 232$: $J\,t_s^{(24)} \le 0.9602674341$, tending asymptotically to $0.0778600321$ as $N \to \infty$.
- Directly from Eq. (13), for $Jt \in [0,\pi/4]$ we have $|\tanh(J(\beta/2+it))| \le 1$ and $\tan(Jt) \le 1$, so the bracket modulus is at most $\cos^2(Jt)+\sin^2(Jt)=1$. Using $f_\beta^2\,|\cosh(J(\beta/2+it))/\cosh(J\beta/2)|^{2(N_E-1)} = [(\cosh(\beta J)+\cos(2Jt))/(2\cosh(\beta J))]^{N_E-1}$ (which already incorporates $f_\beta^2$), we obtain for $\alpha = 1/4$, $\beta J = 0.5$, and $P_{\mathrm{scr}} = 2^{-N/8}$:
  $$\frac{1}{N}\ln\frac{K_\beta(t)}{P_{\mathrm{scr}}} \le \frac{\ln 2}{8} + 2\!\left(\frac{1}{4}-\frac{1}{N}\right)\ln\cos(Jt) + \left(\frac{3}{4}-\frac{1}{N}\right)\ln\frac{\cosh(0.5)+\cos(2Jt)}{2\cosh(0.5)}.$$
  At $Jt = 0.25$, both logarithms are strictly negative, so each $-1/N$ term is positive and strictly decreasing in $N$; hence $N = 232$ is the worst case for all $N \ge 232$, giving $K_\beta(0.25/J)/P_{\mathrm{scr}} \le e^{-0.0165035748\,N}$ (and therefore $J\,t_K \le 0.25$ for all $N = 4m \ge 232$). Direct complex transfer-matrix evaluation cross-checks this bound at $N = 232$ (where $N^{-1}\ln(K_\beta/P_{\mathrm{scr}}) \in [-0.0170480758,\; -0.0170480757]$) and at $N = 512$.

### Model 4: Canonical Partition-Function Proxy (`arXiv:2404.15403v2` Eq. (20)) — JT, AdS, and Critical 1D TFIM

All constants in Model 4 apply **solely to the canonical partition-function proxy** $Z_\beta^{\mathrm{can}}(\tau) = \mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$ of `arXiv:2404.15403v2` Eq. (20) (with $f_\beta \le 1$, so $S_+ \le S_{2,S}/2$) **under the stated entropy caps** and **in the thermodynamic limit** for 1D critical TFIM. In `arXiv:2404.15403v2`, Eq. (20) is motivated as an approximation for a **small subsystem** ($N_S \ll N_E$) whose energy eigenbasis matrix elements behave as $e^{-\beta E_n}$. We do **not** establish controlled curvature or midpoint-cutoff estimates for the actual Eq. (16) subsystem measure in JT, $\mathrm{AdS}_{d+1}$, or critical TFIM, nor do we prove that the stated entropy caps hold unconditionally in those physical regimes.

- **4a. JT / Schwarzian $\mathrm{AdS}_2$ black hole (canonical proxy Eq. (20), $S_0 = 0$, cap $S_{2,S} \le S_{\mathrm{th}}(\beta)$):** Density of states $\rho(E) = e^{S_0}\sinh(2\pi\sqrt{2CE})$ ($E \ge 0$, $C \propto N/\mathcal{J}$ extensive) has exact Laplace transform (verified by `acb.integral` to relative error $\le 10^{-40}$ at $C = \beta' = 1$):
  $$\mathcal{Z}(\beta') = e^{S_0}\frac{\sqrt{2}\pi^{3/2}C^{1/2}}{(\beta')^{3/2}}e^{2\pi^2 C/\beta'}, \qquad \Lambda^{\mathrm{can}}(\tau) = \frac{3}{2}\ln\frac{\beta/2}{\beta/2+\tau} + 2\pi^2 C\!\left(\frac{1}{\beta/2+\tau} - \frac{2}{\beta}\right)$$
  on $\tau \in (-\beta/2, \infty)$, with leading extensive thermal entropy $S_{\mathrm{th}}(\beta) = 4\pi^2 C/\beta$ and curvature $\Lambda''(\tau) > 4\pi^2 C/(\beta/2+\tau)^3$. On $[-\beta/4, \beta/4]$, $V_{\min} \ge \frac{256\pi^2 C}{27\beta^3}$, $\Delta_{\mathrm{mid}}(-\beta/4,0) \ge \frac{2\pi^2 C}{3\beta}$, and $\Delta_{\mathrm{mid}}(0,\beta/4) \ge \frac{2\pi^2 C}{15\beta}$ (dropping the strictly convex $\frac{3}{2}\ln(1/x)$ term). Under $S_0 = 0$ and the stated entropy cap $S_{2,S} \le S_{\mathrm{th}}(\beta)$ ($S_+ \le 2\pi^2 C/\beta$), $\frac{1}{15} > \frac{\pi}{2(C_*-2\pi)} \le 0.005795005074$, so $C$ (and hence $N$ and $\mathcal{J}$) cancels completely:
  $$\frac{t_s^{(24)}}{\beta} \le P_*\sqrt{\frac{27}{128}} \le 0.022931226079 \qquad \forall\,C > 0,\;\beta > 0 \quad (\text{canonical Eq. (20) proxy}).$$
  *(Remark on extremal entropy $S_0 > 0$: under the cap $S_{2,S} \le S_0 + S_{\mathrm{th}}(\beta)$, as $\tau_2 \to \infty$ the extensive part of $\Delta_{\mathrm{mid}}(0,\tau_2)$ saturates at $2\pi^2 C/\beta = S_{\mathrm{th}}/2$, so the proxy's large-$W$ cutoff holds whenever $S_0/S_{\mathrm{th}}(\beta) < \frac{2(C_*-2\pi)}{\pi} - 1$ (certified lower bound $171.5624028464$). For $S_0 \gg S_{\mathrm{th}}$ (ultra-low temperature), degenerate ground-state clustering permits slow late-time decay of $K_\beta$, consistent with the Discussion of `arXiv:2404.15403v2`. For 4D Schwarzschild black holes, $C_V < 0$ and the canonical partition function diverges, so $Z_\beta^{\mathrm{can}}$ is undefined.)*
- **4b. Large $\mathrm{AdS}_{d+1}/\mathrm{CFT}_d$ black holes (canonical proxy Eq. (20), $d \ge 2$, $p := d-1 \ge 1$, $S_0 = 0$, cap $S_{2,S} \le S(\beta)$):** Here $\ln\mathcal{Z}(\beta') = c_d N_{\mathrm{dof}}(\beta')^{-p}$, $S(\beta) = (p+1)c_d N_{\mathrm{dof}}\beta^{-p}$, $S_0 = 0$, and $\Lambda^{\mathrm{can}}(\tau) = c_d N_{\mathrm{dof}}[(\beta/2+\tau)^{-p} - (\beta/2)^{-p}]$ on $(-\beta/2,\infty)$. On $[-\beta/4,\beta/4]$, $V_{\min} = p(p+1)c_d N_{\mathrm{dof}}(3\beta/4)^{-p-2}$, and under the stated entropy cap $S_+ \le S(\beta)/2 = \frac{p+1}{2}c_d N_{\mathrm{dof}}\beta^{-p}$, both midpoint cutoffs hold for every integer $p \ge 1$ (checked directly for $p=1,2,3,4$ in `verify.py`, and for $p \ge 4$ via $\frac{1}{2}+\frac{1}{2}(2/3)^p - (4/5)^p \ge \frac{1}{2}-(4/5)^4$ and monotonicity of $2^p/(p+1)$). Thus $c_d$, $N_{\mathrm{dof}}$, and $\beta$ all cancel for the canonical Eq. (20) proxy:
  $$\frac{t_s^{(24)}}{\beta} \le \frac{\sqrt{2}\,\kappa(a)}{\sqrt{\pi C_*\,p}}\left(\frac{3}{4}\right)^{(p+2)/2},$$
  giving $\le 0.022931226079$ ($\mathrm{AdS}_3$), $\le 0.014042450768$ ($\mathrm{AdS}_4$), $\le 0.009929512162$ ($\mathrm{AdS}_5$), and $\le 0.007447134122$ ($\mathrm{AdS}_6$).
- **4c. 1D Critical Transverse-Field Ising Model (canonical proxy Eq. (20), thermodynamic limit, $J = g = 1$, $\beta = 1$, cap $S_{2,S} \le \alpha N\ln 2$):** For $\hat{H} = -J\sum_{i=1}^N(Z_i Z_{i+1} + gX_i)$, the finite-$N$ Jordan–Wigner canonical partition function is cross-checked against exact $2^N \times 2^N$ diagonalization for $N = 4,6,8$ and $g \in \{0.5, 1.0, 1.5\}$ (max relative error $5.586 \times 10^{-15}$). In the **thermodynamic limit**, $\phi(\beta') = \frac{1}{\pi}\int_0^\pi \ln[2\cosh(2J\beta'\sin(k/2))]\,dk$ satisfies $\phi''(\beta') = \frac{4J^2}{\pi}\int_0^\pi \sin^2(k/2)\operatorname{sech}^2(2J\beta'\sin(k/2))\,dk \ge 2J^2\operatorname{sech}^2(2J\beta')$. On $[-\delta_-,\delta_+] = [-0.4, 0.4]$ (certified via `acb.integral`), $\Delta_{\mathrm{mid}}(-0.4,0) \ge 0.030860173244$ and $\Delta_{\mathrm{mid}}(0,0.4) \ge 0.013333569529$, both exceeding $\frac{\pi\ln 2}{4(C_*-2\pi)} \le 0.002008395715$ (corresponding to entropy cap $S_+ \le \frac{N\ln 2}{2}$, i.e. $\alpha = 1$). Hence, **for the thermodynamic-limit canonical Eq. (20) proxy**, $J\,t_s^{(24)} \le 0.064586314371$ (for cap parameter $\alpha \in (0,1]$) and $\le 0.032293157186$ (for cap parameter $\alpha = 1/4$). *(Crucial distinction from Eq. (16): Eq. (20) is motivated only as a small-subsystem approximation $N_S \ll N_E$ with a thermal matrix-element condition. At $\alpha = 1$, where $N_E = 0$, $D_E = 1$, and $\hat{\rho}_{\beta E} = 1$, the actual Eq. (16) measure reduces to the unweighted density of states $\mathcal{N}(E) = D^{-1}\sum_n \delta(E - E_n)$ and gives the unweighted partition function $\mathcal{Z}(\tau)/\mathcal{Z}(0)$, **not** the canonical proxy $\mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$.)*

### Model 5: Gaussian Sharpness Sandwich and Sub-Extensive Benchmark

- **Gaussian $\mathcal{N}_\beta = \mathcal{N}(0,\sigma_E^2)$ ($\Lambda(\tau) = \frac{1}{2}\sigma_E^2\tau^2$):** On the symmetric strip $[-W/2, W/2]$ with shift $c_0 = 0$, $M = \frac{1}{8}\sigma_E^2 W^2$ and $M - \Lambda(\tau) = \frac{1}{8}\sigma_E^2 W^2(1 - 4t^2)$ with $t = \tau/W \in (-1/2, 1/2)$. The function $q(t) = 1 - 4t^2 - \cos(\pi t)$ vanishes at $0, 1/2$ and has $q''(t) = \pi^2\cos(\pi t) - 8$ strictly decreasing from $\pi^2-8 > 0$ to $-8 < 0$, so $q'$ has a unique zero on $(0,1/2)$ (as $q'(0)=0$ and $q'(1/2) = \pi - 4 < 0$); hence $q(t) > 0$ on $(0,1/2)$ and $\Gamma = \frac{1}{8}\sigma_E^2 W^2$ exactly. Maximizing $\frac{W}{\pi}\ln(2/C_* + 8S_+/(C_*\sigma_E^2 W^2))$ over $W > 0$ and pairing with Theorem 1 gives the certified sandwich
  $$0.039795486135\,\frac{\sqrt{S_+}}{\sigma_E} \;\le\; \sup_{\tau_1,\tau_2,c_0,\ell} t_s^{(24)}(\text{Gaussian}) \;\le\; 0.049928713839\,\frac{\sqrt{S_+}}{\sigma_E},$$
  a ratio of only $[1.25463258,\; 1.25463259]$ (within ~25% of the exact symmetric Gaussian value, and verified against a 2D scan over $(m/W, s)$).
- **Sub-extensive sharpness benchmark ($\hat{H} = N^{-\gamma}\sum_{i=1}^N h Z_i$, $\alpha = 1/4$, $\beta h = 0.5$):**

| $\gamma$ | $N$ | Fixed strip $W = \beta/4$: lower bound on $t_s^{(24)}/\beta$ | Optimized strip (Cor. 1): upper bound on $t_s^{(24)}/\beta$ | Asymptotic fixed-strip slope in $\ln N$ |
|---:|---:|---:|---:|---:|
| $0$ | $10^2$ | $-0.199493$ | $0.025788$ | $0$ |
| $0$ | $10^4$ | $-0.199493$ | $0.025788$ | $0$ |
| $0$ | $10^6$ | $-0.199493$ | $0.025788$ | $0$ |
| $0$ | $10^8$ | $-0.199493$ | $0.025788$ | $0$ |
| $0.25$ | $10^2$ | $0.033206$ | $0.104950$ | $0.039789$ |
| $0.25$ | $10^4$ | $0.220202$ | $0.333478$ | $0.039789$ |
| $0.25$ | $10^6$ | $0.403804$ | $1.050734$ | $0.039789$ |
| $0.25$ | $10^8$ | $0.587075$ | $3.317252$ | $0.039789$ |
| $0.5$ | $10^2$ | $0.220202$ | $0.333478$ | $0.079577$ |
| $0.5$ | $10^4$ | $0.587075$ | $3.317252$ | $0.079577$ |
| $0.5$ | $10^6$ | $0.953546$ | $33.147494$ | $0.079577$ |
| $0.5$ | $10^8$ | $1.320014$ | $331.449174$ | $0.079577$ |

(For $\gamma > 0$, the fixed-strip lower bound uses the shift $c_0$ making $\Lambda(-\beta/4) = \Lambda(0) = 0$ and the exact upper bound $\Gamma \le \Delta_{\mathrm{mid}}(-\beta/4,0)$. The slope matches $\gamma/(2\pi)$: $\gamma=0.25 \implies 0.039789$, $\gamma=0.5 \implies 0.079577$.) Thus `arXiv:2404.15403v2` Eqs. (8)/(24) genuinely recover $\Omega(\beta\ln N)$ when $\gamma > 0$ (sub-extensive energy variance $O(N^{1-2\gamma})$, vanishing energy scale per degree of freedom $N^{-\gamma} \to 0$), confirming that the scaling threshold in Corollary 2 (under Corollary 1's uniform tilted-variance hypothesis and both midpoint cutoffs) is sharp.

---

## 4. Scope, Limitations, and Context

- **What is proved unconditionally (Theorem 1 & Corollary 2(3)):** An exact, shift-invariant ceiling on $t_s^{(24)}$ of `arXiv:2404.15403v2` Eqs. (8)/(24) in terms of $\Delta_{\mathrm{mid}}(\tau_1,\tau_2)$, together with the fixed-strip ($W = c\beta$) necessity condition $\Delta_{\mathrm{mid}} = O(N^{1-\pi\gamma/c})$, a **first-crossing** Eq. (13) bound $t_K = \inf\{t \ge 0 : K_\beta(t) \le P_{\mathrm{scr}}\}$ on block-product families (Corollary 3; says nothing about later revivals $K_\beta(t) > P_{\mathrm{scr}}$), and the direct Eq. (13) first-crossing estimate on the boundary-coupled 1D Ising chain (Model 3, evaluated at $Jt = 0.25$).
- **What is proved conditionally (Corollaries 1–2(1),(2),(4)):** The global supremum ceiling $\sup_{\tau_1,\tau_2,c_0,\ell} t_s^{(24)} \le P_*\sqrt{S_+/V_{\min}}$, the $O(1)$ extensive-subsystem collapse (and $O(N^{-(1-\kappa)/2}) \to 0$ sub-extensive collapse), and the optimized-strip variance threshold $V_{\min} = O(N/(\beta\ln N)^2)$ are all **conditional on both hypotheses of Corollary 1**: (i) the uniform tilted-variance lower bound $V_{\min} = \inf_{\tau\in[-\delta_-,\delta_+]}\Lambda''(\tau) > 0$ and (ii) both midpoint cutoffs $\Delta_{\mathrm{mid}}(-\delta_-,0), \Delta_{\mathrm{mid}}(0,\delta_+) \ge \frac{\pi S_+}{2(C_*-2\pi)}$. As demonstrated by the certified $N = 8000m$ counterexample, extensive Gibbs heat capacity $C_V = \Theta(N)$ and fixed-window tilted variance $\Theta(N)$ alone do **not** suffice.
- **Canonical-proxy scope (Model 4):** The Model 4 constants for JT/Schwarzian $\mathrm{AdS}_2$, large $\mathrm{AdS}_{d+1}/\mathrm{CFT}_d$, and 1D critical TFIM apply **solely to the canonical partition-function proxy** $Z_\beta^{\mathrm{can}}(\tau) = \mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$ of `arXiv:2404.15403v2` Eq. (20) (motivated there as an approximation for a small subsystem $N_S \ll N_E$ with a thermal matrix-element condition) under the stated entropy caps and the thermodynamic limit for TFIM — **not** to the actual Eq. (16) subsystem measure. In particular, at $\alpha = 1$, Eq. (16) gives the unweighted partition function $\mathcal{Z}(\tau)/\mathcal{Z}(0)$, not $\mathcal{Z}(\beta/2+\tau)/\mathcal{Z}(\beta/2)$.
- **What is NOT proved:** This does not contradict the mathematical correctness of `arXiv:2404.15403v2` Eq. (8) (which holds unconditionally for every finite-dimensional Hamiltonian, and gives $\Omega(\beta\ln N)$ when $Z_\beta(\tau) = \Theta(1)$ as in its $O(1)$-bandwidth numerical examples and `D.1` spectrum, or in our $N = 8000m$ counterexample). It does not prove a general $(\beta/2\pi)\log N$ lower bound on subsystem distinguishability scrambling, nor does it settle whether thermal black holes saturate the fastest scrambling time.
- **Relation to `arXiv:2611.20958v1`:** Ma, Li, and Deng (`arXiv:2611.20958v1`, 16 November 2026) bypass the regularized-SFF variance collapse by analyzing static defects of quartered OTOCs on the MSS chaos strip $|\operatorname{Im} z| \le \beta/4$, obtaining high-probability $(1-\epsilon)(\beta/2\pi)\log N$ first-crossing lower bounds for SYK and random all-to-all $k$-local spin models at any fixed $\beta J > 0$. Bridging from such local OTOC bounds to the global subsystem distinguishability criterion of PC-11317 remains open.
- **Relation to `#3498`:** GitHub issue `OpenRSI-Foundation/physics-commons#3498` concerns the ambiguity of the absolute distinguishability cutoff (requiring an $N$-independent initial margin above $\epsilon$). Our result addresses the mathematical scope of `arXiv:2404.15403v2` Eqs. (8), (10), (13), and (24) and is completely independent of `#3498`.

---

## 5. References

All sources listed below were opened and checked directly:

1. Y. Sekino and L. Susskind, *Fast Scramblers*, JHEP **0810**, 065 (2008), `https://arxiv.org/abs/0808.2096`.
2. N. Lashkari, D. Stanford, M. Hastings, T. Osborne, and P. Hayden, *Towards the fast scrambling conjecture*, JHEP **2013**, 22 (2013), `https://arxiv.org/abs/1111.6580`.
3. A. Vikram and V. Galitski, *Exact universal bounds on quantum dynamics and fast scrambling*, Phys. Rev. Lett. **132**, 040402 (2024), `https://arxiv.org/abs/2212.14021`.
4. A. Vikram, L. Shou, and V. Galitski, *Proof of a Universal Speed Limit on Fast Scrambling in Quantum Systems*, Phys. Rev. Lett. **136**, 150401 (2026), `https://arxiv.org/html/2404.15403v2` (last revised 8 October 2026; Eqs. (4)–(10), (13)–(24), (25)–(33), (47)–(60), (77)–(86)).
5. Y. Ma, W. Li, and D.-L. Deng, *Static Bounds on Thermal Fast Scrambling*, `https://arxiv.org/html/2611.20958v1` (16 November 2026; Theorems 1–3, Proposition 1, Sec. VI, Appendices A.1, A.4, A.5, B, C, D.1–D.2, D.7).
6. Physics Commons issue `#3498`, `[Challenge] PC-11317: Absolute distinguishability needs an initial margin to test scrambling`, `https://github.com/OpenRSI-Foundation/physics-commons/issues/3498`.
