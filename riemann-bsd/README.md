# The OKHAM pendulum, the Riemann hypothesis and BSD

**Research record · 21 December 2026 – 1 January 2027 · OKHAM**

What did the OKHAM calculation establish for the elliptic curve 389a1? What Lean source was available at the time? The first question concerns a mathematical proof. The second can be answered from the record of the session.

On 28 December the session received **22 complete Lean files** from OpenAI, including a general calibration lemma. Three turns later that evening ended with an `invalid_prompt` warning. The session record contains no evidence that a Lean run was blocked. A subsequent comparison located OpenAI’s explicit theorem for 389a1. The v0.3 OKHAM calculation bounded the discrepancy from equality by $4\cdot10^{-72}$. A proof of exact equality by that independent route remains open.

The [December 31 review](december-31/) compares the GitHub push times and the actual changes in the BSD source. It includes a later numerical bound under stated inputs, the exactness criteria, the remaining obstruction and the Lean files.

| Read | What it establishes |
|---|---|
| [The December 31 release](december-31/) · [Research ZIPs](december-31/#okham-research-and-downloads) | What OKHAM published before and after the update, which files changed and how the comparison was tested. |
| [Lean and the GL(n) release](lean-timeline.md) · [Interactive timeline](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html) | The timing of the Kernel checks, MIT builds, BSD interruptions and GitHub release, plus the exact scope of the shared Hankel calculation. |
| [Chronology and 22-file inventory](chronology.md) | The three interruptions, what was being attempted at each one, what survived and how to identify each retrieved Lean file. |
| [The real regulator of 389a1](conductor-389.md) | How the two height formulas agree, what the interval proves and how the joint calculation at 971 and 1553 tests the mixed term. |
| [Triangular and Gaussian prime sums](prime-balance.md) | When the off-line correction vanishes and when the Gaussian calculation can dispense with a Hankel filter. |
| [Reproduction and verification](verification.md) | Checksums, Python certificate replays, scope of the Lean comparison and independent verification reports. |

## Three questions about zeros

A zero has a **location**, an **order** and a **first nonzero Taylor coefficient**. The first determines where to look. The second tells how many derivatives vanish. The third gives the scale of the function near the zero.

For the Riemann zeta function, the pendulum criterion tests the location. For an elliptic curve $E$ over $\mathbb Q$, write $L(E,1+h)=h^a(c+O(h))$ with $c\ne0$. The rank assertion of Birch–Swinnerton-Dyer (BSD) identifies $a$ with the Mordell–Weil rank. The leading-coefficient formula compares $c$ with periods, heights and arithmetic factors. Knowing the location alone determines neither $a$ nor $c$.

## How the pendulum criterion works

In the open strip $0<\sigma<1$, put $s=\sigma+it$ and $s^*=1-\overline{s}$. This reflection preserves the height $t$. A closure means that the ordinary partial sums of the alternating Dirichlet series tend to zero. Since $\eta(s)=(1-2^{1-s})\zeta(s)$ and the first factor is nonzero in the strip, these closures are precisely the zeros of $\zeta$ there.

The second rotating arm has radius $2^{-\sigma}$ and signed angular velocity $-\log 2$ as $t$ increases. Its signed angular momentum in the model is

$$
J_2(s)=-(\log 2)\,2^{-2\sigma}.
$$

The reflected arm has the same velocity and radius $2^{-(1-\sigma)}$. Equality of the two individual moments is therefore equivalent to $\sigma=1/2$. Reflection alone preserves their sum. Requiring their **difference** to vanish at every closure gives

$$
\left[\forall s,\quad 0<\Re s<1\ \land\ \eta(s)=0
\ \Longrightarrow\ J_2(s)=J_2(s^*)\right]\quad\Longleftrightarrow\quad\mathrm{RH}.
$$

In the [pendulum sources](papers/OKHAM_Horizontal_Uniqueness_v0.5_Sources.zip), `lean/Universal.lean`, lines 8–17, calls this `Moment.explicit_iff`. The Lean index 1 represents the second arm. Theorem 7 gives the equivalence. Theorem 10 uses two intermediate results from the [community development](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/New/Reduction/OneSidedBound.lean#L198-L201) to establish the moment law. The package records these dependencies in `lean/Integrated.lean` and `checks/integrated.log`.

The [standard and pairs theorem in `constantterm/gln`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L137) includes Mathlib’s `_root_.RiemannHypothesis`. Given a proof of that proposition, the reverse direction of `Moment.explicit_iff` yields the universal moment law. This is a logical implication between statements. The projects use different Lean versions, and this review did not compile a combined development.

## Möbius correlations and the pendulum

**[A Geometric and Arithmetic Framework for Möbius Correlations and the Riemann Hypothesis](papers/OKHAM_Mobius_Correlations_v0.7_Draft.pdf)**

Alejandro Teixeira Muñoz · Draft 0.7 · 1 January 2027 · 35 pages · Not peer reviewed

[Read the paper](papers/OKHAM_Mobius_Correlations_v0.7_Draft.pdf) · [Download the TeX, figures, Lean and Python checks](papers/OKHAM_Mobius_Correlations_v0.7_Draft_Sources.zip) · [Check file hashes](SHA256SUMS) · [Earlier v0.6 deposit](https://doi.org/10.5281/zenodo.25695067)

How much cancellation survives when each prime above three is weighted by $p/(p+1)$? Page 18 compares the cumulative energies of the unweighted Möbius sum $D$ and its weighted counterpart $C$ at every cutoff $X>0$.

$$
\frac{16}{25} I_D(X) \le J_C(X) \le \frac{9}{4} I_D(X).
$$

Pages 20–21 connect this comparison to the [pendulum criterion](papers/OKHAM_Horizontal_Uniqueness_v0.5.pdf). A closure with real part $\sigma$ yields a cumulative lower bound with exponent $|1-2\sigma|$. On the critical line the argument recovers logarithmic growth from below. The global subpower upper bound remains open.

The Lean extension checks the quantitative lower bound conditional on finite Mellin inversion, the alternating tail identity and the lower energy comparison. Sections 9 and 10 describe the numerical tests and proof boundaries. The archive includes a reproduction guide. This draft is a later research contribution and is separate from the historical comparison.

## Original OKHAM publications

The following versioned deposits by **Alejandro Teixeira Muñoz** are reproduced unchanged. The English notes in this folder were prepared later. Each archive retains its original source files, language, acknowledgements and licence terms.

| Work | Version | PDF | Source archive | Zenodo |
|---|---|---|---|---|
| Gaussian reconstruction of central orders and leading coefficients of elliptic L-function quotients | 0.1 · 28 Dec | [15 pages](papers/OKHAM_Gaussian_Reconstruction_v0.1.pdf) | [TeX and Python](papers/OKHAM_Gaussian_Reconstruction_v0.1_Sources.zip) | [25726753](https://doi.org/10.5281/zenodo.25726753) |
| A reflected Mellin check of the conductor-389 example in the strong Birch and Swinnerton-Dyer conjecture | 0.3 · 28 Dec | [23 pages](papers/OKHAM_Conductor_389_v0.3.pdf) | [TeX and Python](papers/OKHAM_Conductor_389_v0.3_Sources.zip) | [25727719](https://doi.org/10.5281/zenodo.25727719) |
| An Angular Momentum Criterion Equivalent to the Riemann Hypothesis | 0.5 · 29 Dec | [16 pages](papers/OKHAM_Horizontal_Uniqueness_v0.5.pdf) | [TeX, Lean and checks](papers/OKHAM_Horizontal_Uniqueness_v0.5_Sources.zip) | [25757383](https://doi.org/10.5281/zenodo.25757383) |

## Scope of the evidence

The conductor-389 paper expressly credits OpenAI’s worked example. Shared curves, the same invariant or a common Mathlib proposition cannot determine whether code was copied. The [file comparison](verification.md#whole-file-comparison) found no complete byte-identical match for any of the 34 files in the pendulum archive’s `lean/` directory in either external snapshot. It does not test copied fragments, independent discovery or intent.

The chronology is an English reconstruction from local session records. It separates reported results from computations rerun for this archive. Private messages and full session logs are excluded. Codex assisted with the English synthesis, source comparison and reproducibility checks.
