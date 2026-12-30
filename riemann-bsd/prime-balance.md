[Back to the comparison](README.md) · [Gaussian reconstruction, v0.1](papers/OKHAM_Gaussian_Reconstruction_v0.1.pdf)

# What the critical line changes in two prime sums

Locating the zeros simplifies the extraction of a central order from prime data. The order itself still has to be measured. A triangular weight records it in a quadratic growth term. A Gaussian weight records it in a limit.

## What the two sums measure

Let $E,F$ be elliptic curves over $\mathbb Q$. Let $T,G$ be quadratic twists of $E,F$ respectively. Assume the analytic orders of $T,F,G$ at $s=1$ are $0,0,1$. Choose a nonnegative integer $r$ and use weights $(1,-1,r,-r)$ on $(E,T,F,G)$. Write $h=s-1$ and let $N_A$ be the conductor of curve $A$. Set

$$
J_A(h)=\Gamma(1+h)\left(\frac{\sqrt{N_A}}{2\pi}\right)^h L(A,1+h),
\qquad Q(h)=\frac{J_E(h)J_F(h)^r}{J_T(h)J_G(h)^r}.
$$

The multiplier of each $L$-function equals one at the center. Hence

$$
\delta=\operatorname{ord}_{0}Q=\operatorname{ord}_{s=1}L(E,s)-r.
$$

Only when $r$ is the Mordell–Weil rank does $\delta=0$ express the rank assertion of Birch–Swinnerton-Dyer for $E$.

## Matching the Lean statements

Both translations below assume that the full Euler products agree, including at bad primes. One can compare them first in $\Re s>3/2$ and then continue analytically. These are mathematical translations. A Lean proof connecting the libraries remains to be supplied.

* [OpenAI's elliptic-curve theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/EllipticCurve/LSeries/CriticalLine.lean#L28-L35) gives a positive integer $N'$ and a completion $\Lambda_O(s)=b^s\Gamma(s)L(A,s)$ with $b=\sqrt{N'}/(2\pi)$. Thus $J_A(h)=b^{-1}(N_A/N')^{h/2}\Lambda_O(1+h)$. Even identifying $N'$ with the conductor is unnecessary for locating zeros.
* The [weight-one result in gln](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L211-L221) includes [EveryPlace and the Hasse–Weil assertion](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Motives/AbelianVarieties/ClassicalResults/GaloisRepresentations/WeightOneSystems/Statement.lean#L80-L109). In dimension one over $\mathbb Q$, its gamma factor is $\Gamma_{\mathbb C}(s)=2(2\pi)^{-s}\Gamma(s)$. Thus $J_A(h)=\pi N_A^{h/2}\Lambda_{\mathrm{gln}}(1+h)$.

Both multipliers are entire and zero-free. Either critical-line result applied to all four curves places every remaining zero or pole of $Q$ on $\Re h=0$. This relative condition can also hold through cancellation.

## Triangular weighting

Exclude a finite set $S$ containing the bad primes and primes ramified in the twists. For the other primes put $a_p(A)=p+1-\#A(\mathbb F_p)$ and $d_p=a_p(E)-a_p(T)+r(a_p(F)-a_p(G))$. With $x_+=\max(x,0)$ define

$$
R_1(Y)=\sum_{p\notin S}\frac{d_p\log p}{p}(Y-\log p)_+.
$$

Apply [Bober's explicit formula, equation (3)](https://antsmath.org/ANTSX/bober/paper.pdf#page=4) with $\Delta=Y/(2\pi)$. Bober uses a center of $1/2$. His $1/2+i\gamma$ corresponds to $1+i\gamma$ here, with $\gamma$ possibly complex. Multiply by $Y^2/2$, solve for the prime-power sum and add over curves with their weights $\nu_A$. The common gamma terms cancel. The conductor term is $CY$ with $C=\tfrac12\sum_A\nu_A\log N_A$. Each divisor point $z=i\gamma$ contributes

$$
-m_z\frac{Y^2}{2}\left(\frac{\sin(Y\gamma/2)}{Y\gamma/2}\right)^2
=-m_z\frac{\cosh(Yz)-1}{z^2},\qquad m_z=\operatorname{ord}_{z}Q.
$$

At zero this means $-\delta Y^2/2$ by continuity. The nonzero imaginary terms together are bounded by $2\sum_{z\ne0}|m_z|/|z|^2<\infty$ by the zero count. Denote the sum of $m_z(\cosh(Yz)-1)/z^2$ over $\Re z\ne0$ by $Z_{\rm off}(Y)$, counting each point once with signed multiplicity.

At retained primes the twists cancel every even power. The Hasse bound makes the remaining powers of exponent at least three absolutely summable even with an extra logarithmic weight. Together with the excluded primes they contribute $BY+O(1)$ to the full prime sum for a constant $B$. Subtraction gives

$$
R_1(Y)+Z_{\rm off}(Y)=-\frac{\delta}{2}Y^2+(C-B)Y+O(1).
$$

Under relative critical-line support $Z_{\rm off}=0$, so $\delta=-2\lim_{Y\to\infty}R_1(Y)/Y^2$. Proving $R_1(Y)=o(Y^2)$ would then give the rank equality for the calibrated rank. Localization alone leaves the quadratic coefficient undetermined.

## Gaussian weighting

The [Gaussian paper](papers/OKHAM_Gaussian_Reconstruction_v0.1.pdf) studies

$$
s_n=-\frac{1}{\sqrt{\pi n}}\sum_{p\notin S}
\frac{d_p\log p}{p}\exp\left(-\frac{(\log p)^2}{4n}\right).
$$

The raw samples converge to $\delta$ precisely when the quotient has no uncancelled zero or pole in

$$
0<|h|,\qquad |\Im h|\le|\Re h|\le\tfrac12.
$$

Critical-line support suffices. Excluding this smaller region already allows the Hankel filter to be omitted. The paper proves that exclusion directly for the quartet containing the rank-three curve of conductor **5077**. There the central orders are $3,0,0,1$ and $r=3$, so the raw samples tend to zero. The **389a1** comparison uses a different triple and direct reflected Mellin quadrature.

The limit gives no universal finite cutoff for correct rounding. Recovering the leading coefficient still requires full local factors, including bad primes and prime powers. Neither simplification identifies that coefficient with a regulator.
