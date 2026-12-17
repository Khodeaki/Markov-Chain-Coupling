# The Coupling Method — Probability & Statistics

An undergraduate group project on total variation distance, maximal coupling, and convergence of finite Markov chains. The simulations connect mathematical probability to reproducible numerical experiments.

**Sharif University of Technology · Department of Electrical Engineering · Fall 1404 (Iranian academic calendar)**  
Course: Probability and Statistics (25732) · Instructor: Dr. Mojahedian

## 1. Total variation distance

For two discrete probability distributions on the same finite state space,

$$d_{\mathrm{TV}}(p,q)=\frac12\sum_x |p(x)-q(x)|=\sum_{x:p(x)>q(x)}[p(x)-q(x)].$$

The report studies $p=(0.1,0.2,0.3,0.4)$ and $q=(0.4,0.3,0.2,0.1)$, yielding $d_{\mathrm{TV}}=0.4$.

![Total variation distance](results/total_variation.png)

## 2. Maximal coupling

A coupling is a joint distribution with prescribed marginals. Every coupling satisfies

$$\Pr(X\ne Y)\ge d_{\mathrm{TV}}(p,q).$$

The maximal coupling algorithm samples a common state with probability $C=\sum_x\min(p(x),q(x))$; otherwise, it samples from the two residual distributions. Their supports are disjoint, so the mismatch probability is exactly $1-C=d_{\mathrm{TV}}(p,q)$.

For 10,000 simulated pairs, the reproduced experiment (seed 42) gives an empirical mismatch probability of **0.3952**, close to the theoretical 0.4. The original report gives 0.3974 in one unseeded run.

![Marginal distributions](results/marginals.png)

![Empirical joint distribution](results/joint_distribution.png)

## 3. Application to information-theoretic secrecy

The original report considers coupling a joint message/ciphertext law $P_{MC}$ to the product law $P_M P_C$. If their total variation distance is at most $\delta$, a maximal coupling makes the two pairs differ with probability at most $\delta$. For an original decoder error bound $\varepsilon$, the error event with the coupled ciphertext is bounded by $\varepsilon+\delta$ using a union bound.

**Scope:** This is a theoretical distributional argument, not an implemented encryption system. Independence of the coupled variables $M'$ and $C'$ does not by itself establish independence of the original message $M$ and $C'$. A practical perfect-secrecy transformation would require an appropriate encoder construction and a proof for the actual message. No Python listing for this section appeared in the original report.

## 4. Markov-chain convergence

The two-state weather model (Sunny, Rainy) uses

$$T=\begin{pmatrix}0.9&0.1\\0.5&0.5\end{pmatrix},\qquad \pi=(5/6,1/6).$$

Two chains start from different states and are coupled using a shared uniform random variable. While distinct, they meet at the next step with probability 0.6. Thus $\Pr(T_{\rm meet}>t)=0.4^t$ and $\mathbb E[T_{\rm meet}]=1/0.6\approx1.6667$ steps. The coupling inequality bounds the distance between the two time-$t$ laws by the meeting-time tail.

![Markov chain meeting times](results/markov_chain.png)

The original listing stops when the chains meet. In this particular model the meeting-state distribution coincides with the stationary distribution, but this is not a general convergence test. The reconstructed script also simulates both chains at a fixed horizon using common randomness, including after coalescence, to check convergence directly.

## Reproduced results

| Quantity | Theory | Reproduced simulation |
|---|---:|---:|
| Total variation distance | 0.4000 | 0.4000 (exact numerical calculation) |
| Maximal coupling mismatch | 0.4000 | 0.3952 |
| Mean meeting time | 1.6667 | 1.6731 |
| Sunny probability at step 20 | approximately 0.8333 | 0.8339 |
| Rainy probability at step 20 | approximately 0.1667 | 0.1661 |

## Run the experiments

Python 3.10+ recommended. From the repository root:

```bash
python -m pip install -r requirements.txt
python src/total_variation.py
python src/optimal_coupling.py
python src/joint_distribution.py
python src/markov_chain.py
python -m unittest discover -s tests -v
```

The scripts write figures to `results/`. All stochastic demonstrations use seed 42. Four unit tests check TV distance, marginal preservation, degenerate coupling cases, and Markov-chain statistics.

## Repository structure

```text
src/
  total_variation.py       # Report listing 1
  optimal_coupling.py      # Report listing 2
  joint_distribution.py    # Report listing 3
  markov_chain.py          # Report listing 4
results/                   # Reproduced figures and execution log
tests/                     # Regression and statistical checks
docs/                      # Original group report and presentation
```

## Credits and provenance

Original group project: Sadra Daneshvar, Mohammad Zamani Eskandari, Seyed Javad Farmanara, and Amirali Akbari. Names are transliterated from the report; the presentation identifies the same group by surname. This is collaborative coursework, not an individual research publication.

The Python files were reconstructed from listings in the supplied report, with AI-assisted repository preparation: formatting, reusable functions, input validation, deterministic random seeds, saved figures, tests, and an additional fixed-horizon Markov simulation. The original report is retained unchanged. The presentation's unrelated template contact text was removed. Results generated for this repository are labeled separately from original results. The instructor's assignment handout is not redistributed here. Confirm group and course permission before public release; no open-source license is asserted.
