[Overview](README.md) · [Session chronology](chronology.md) · [Reproduction guide](verification.md)

# The real regulator of 389a1

The rank-two curve [389a1](https://www.lmfdb.org/EllipticCurve/Q/389a1/) makes the distinction between an exact identity and a very tight interval concrete. Put $A=L''(E,1)/2$ and let $\Omega_E$ include **all** real components with the absolute minimal differential. The question is whether

$$
\frac{A}{\Omega_E}=\operatorname{Reg}(E).
$$

OpenAI includes this example in its [strong BSD paper](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026). The [OKHAM paper, v0.3](papers/OKHAM_Conductor_389_v0.3.pdf) explicitly takes that example as its starting point. Its independent calculation avoids using OpenAI’s general comparison as a premise. The choice of curves has a documented source.

## Why these three curves?

| Curve | Equation | Analytic order at 1 | Mordell–Weil rank |
|---|---|---:|---:|
| $E$ | $y^2+y=x^3+x^2-2x$ | 2 | 2 |
| $F_0$ | $y^2=x^3-2x^2-8x-2$ | 0 | 0 |
| $F_1$ | $y^2=x^3-4x^2-32x-16$ | 1 | 1 |

The twists $F_0$ and $F_1$ correspond to square classes $-2$ and $-1$. The order of the numerator and denominator of the following quotient is two in each case.

$$
R(s)=\frac{L(E,s)L(F_0,s)}{L(F_1,s)^2},
\qquad R(1)=\frac{A\,L(F_0,1)}{L'(F_1,1)^2}.
$$

The value at 1 is obtained by removing the common zero. For the completed functions in the [prime-sum note](prime-balance.md), the corresponding triple satisfies $J_E(h)J_{F_0}(h)/J_{F_1}(h)^2=2^{-h}R(1+h)$. Indeed the conductors are $389$, $64\cdot389$ and $16\cdot389$. The common gamma factors cancel and the conductor multiplier is one at $h=0$. This explains why both normalizations recover the same central coefficient.

OKHAM’s reflected Mellin quadrature encloses $R(1)$ strictly between $0.074325392$ and $0.074325420$. The paper separately treats the two auxiliary arithmetic factors. The rank-two comparison that remains is encoded by $D=A/(\Omega_E\operatorname{Reg}(E))$.

## How the Lean proof reaches the curve

The [specification](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSDSpec/Three89/Three89.lean#L12-L43) names the models and points explicitly. The [definition of `Value` and theorem `valueE`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Exact.lean#L13-L23) give both the analytic order and the Taylor coefficient.

~~~lean
public theorem valueE : Value E 2 (E.period * E.regulator) := by
  rw [←rankE]
  exact value via_quotient generatesE.card shaE
~~~

Here `Value` divides the second derivative by $2!=2$. The [quotient comparison](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Calibration.lean#L17-L23) supplies `via_quotient`. The proof also uses a torsion calculation and [`shaE`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Clearance.lean#L36-L45), which establishes that the Tate–Shafarevich group has order one. The [comparator theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/Three89Comparator.lean#L51-L80) expresses the result in terms of the specified models. The [session inventory](chronology.md#the-22-complete-files) distinguishes the supporting modules read on 28 December from this later identification of the specialization.

## Why the two regulator formulas agree

Use $P=(0,0)$ and $Q=(1,0)$. Both calculations use the height $H$ attached to $2[O]$. In a convention that halves the limiting logarithmic $x$-height, $H$ is twice that canonical height. A change of normalization would affect the rank-two determinant.

The OKHAM calculation uses $P+Q=(-2,-1)$. The [Lean regulator lemma](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Heights.lean#L136-L142) uses $P-Q$. The parallelogram identity gives the same off-diagonal entry directly.

$$
b=\frac{H(P+Q)-H(P)-H(Q)}{2}
 =\frac{H(P)+H(Q)-H(P-Q)}{2}.
$$

Thus $\operatorname{Reg}(E)=H(P)H(Q)-b^2$ in either description. This identifies the arithmetic quantity being compared. It does not evaluate the analytic coefficient.

## What the interval proves

The [replayed calculation](checks/comparison_389_integrality.txt) and the analytic bounds in `precision.tex` of the [v0.3 sources](papers/OKHAM_Conductor_389_v0.3_Sources.zip) yield

$$
|D-1|<4\cdot10^{-72}.
$$

* **Using the external theorem.** With the [general strong BSD formula](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/EllipticCurve/BSD/MinimalEquation.lean#L69-L124), the unit Tamagawa factors and trivial rational torsion give $D=\#\mathrm{Sha}(E/\mathbb Q)$. The only positive integer in the interval is one. This is a second way to combine the external theorem with the OKHAM calculation.
* **Working independently.** If $D=a/b\ne1$ with $b>0$, then $|D-1|\ge1/b$. It would suffice to prove rationality with denominator at most $2.5\cdot10^{71}$. The interval itself gives neither rationality nor integrality. Even a direct proof of $D=1$ would still need an arithmetic comparison to infer the order of the Tate–Shafarevich group.

For the real cyclic field $F$ of degree 97 inside $\mathbb Q(\zeta_{389})$, the paper gives $C_F=M^2D$ for the normalized coefficient omitting the Tate–Shafarevich term, with $M=187022866628199982766488387$. The certificate checks $10^{18}M^2|D-1|<1$. If $C_F$ is rational with denominator at most $10^{18}$, its distance to the integer $M^2$ must therefore be zero. Proving this extra condition was the aim of the [first interrupted turn](chronology.md#the-work-at-each-interruption).

## The two primes

The following calculations continued after the work in the deposited paper. They use two auxiliary primes, 971 and 1553. Their roles differ from the conductor 389 of the original curve.

**The analytic calculation.** Write $J(h)=J_E(h)$ and $\varepsilon\Theta_m(h)$ for the sum of the translated Mellin terms over the nonzero residues modulo a good prime $m$, normalized by $\Omega_E$. The sum of the translating roots of unity weights Fourier coefficient $n$ by $m\mathbf{1}_{m\mid n}-1$. The good-prime Hecke recurrence gives

$$
\varepsilon\Theta_m(h)=(a_m m^{-h}-m^{-2h}-1)J(h)/\Omega_E.
$$

Since $J(h)=Ah^2+O(h^3)$, the multiplier at zero suffices to recover the quadratic coefficient. Point counting gives $a_{971}=5$ and $a_{1553}=-36$. The two multipliers are 3 and $-38$, so $13\cdot3-38=1$ gives

$$
[h^2]\,\varepsilon(13\Theta_{971}(h)+\Theta_{1553}(h))=A/\Omega_E.
$$

The variable $h$ must be retained for this calculation. Evaluating at zero alone discards the quadratic coefficient.

**The finite calculation.** In two cyclic quotients of order 97, let $T,U$ denote the chosen generators minus one. For the choices in the [recovered working note](checks/recovered-note.txt), the two height matrices modulo 97 are

$$
H_{971}=\begin{pmatrix}43&10\\10&38\end{pmatrix},
\qquad H_{1553}=\begin{pmatrix}89&84\\84&48\end{pmatrix}.
$$

The [joint certificate](checks/two_level_height_certificate.py) computes the winding polynomial and the scaled determinant separately. With $n_m=\#E(\mathbb F_m)$, the product $n_{971}n_{1553}=967\cdot1590$ is 80 modulo 97. In $\mathbb F_{97}[T,U]$ the comparison reads

$$
n_{971}n_{1553}\det(TH_{971}+UH_{1553})
=80(79T^2+80TU+29U^2)=15T^2+95TU+89U^2.
$$

The [rerun](checks/two_level_height_certificate.txt) agrees in all three coefficients. In particular the mixed term, 95, tests information lost when one sets either variable to zero. This finite identity and the analytic recovery above are distinct results. The missing step in the independent approach is a proof identifying the real analytic coefficient with the real height determinant, or an arithmetic bound strong enough to force their equality.
