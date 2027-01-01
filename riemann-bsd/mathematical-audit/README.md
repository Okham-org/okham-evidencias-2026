# Can we identify a result that OpenAI took from OKHAM?

**Source audit · 1 January 2027 · [OpenAI snapshot](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185) · [OKHAM inputs](../december-31/downloads/Comparison-inputs.zip)**

We found exact mathematical matches. We did not find evidence identifying a distinctive OKHAM deduction incorporated into this OpenAI release. The strongest exact match is an identity for two fixed filters. The strongest numerical match uses six bounds that OKHAM explicitly credits to the earlier OpenAI release.

[31 Lean checks](lean.txt) · [43 dated observations](events.tsv) · [Numerical matches](numeric.json) · [How to reproduce the audit](REPRODUCE.md)

## What would count as evidence?

A persuasive match would preserve a distinctive construction, its assumptions and its conclusion. We would look for a dated OKHAM version containing that particular result, a later external use, earlier literature and independent evidence of a route by which the result reached the other work. Even a strong mathematical match and a reliable sequence of dates would leave independent rediscovery possible.

**A positive control shows what documented reuse looks like.** OpenAI's [guide to the arithmetic tensor curve](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex#L221-L222) credits Jeremy Rodgers for a particular test. [Paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1140-L1156) specifies the substitution $z=3$ and the resulting factor $4a$. Its [bibliography](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L31836-L31840) identifies his December 15 preprint and its Zenodo DOI. This documents use of a recent public result. It does not identify a reader, access method or access time.

We found no analogous attribution to OKHAM in the [reference search](references.json). We checked attribution, numerical matches and mathematical equivalence separately because a result can be expressed under different names. The search cannot establish what anyone saw privately.

## What happened on December 31?

The closest timestamps refer to different events. The [full table](events.tsv) distinguishes local observations, Git metadata and [GitHub activity](../december-31/results/activity.json). Madrid was one hour ahead of UTC.

| UTC | Madrid | Event |
|---|---|---|
| 21:47:32 | 22:47:32 | OKHAM's v0.25 update includes the regulator comparison and phase calculation. |
| 22:08:39 | 23:08:39 | Git timestamp of the OKHAM supplement on BSD and Sha. |
| 22:08:40 | 23:08:40 | GitHub records the supplement on main. |
| 22:12:31 | 23:12:31 | Git timestamp of the source commit for OpenAI's update. |
| 22:23:31 | 23:23:31 | OKHAM local record of a numerical test for a shift of the Hankel estimator. |
| 22:32:24 | 23:32:24 | GitHub records creation of OpenAI's release branch. |
| 22:32:43 | 23:32:43 | [PR 12](https://github.com/openai/math/pull/12) opens. |
| 22:34:18 | 23:34:18 | GitHub records the merge. |
| 22:35:07 | 23:35:07 | First located local writing of OKHAM's equal-length exchange lemma. |
| 22:36:50 | 23:36:50 | First located local writing of the unequal-length version. |

The two Git timestamps are **232 seconds apart**. The GitHub events for our supplement and their branch are **23 minutes 44 seconds apart**. The merge followed the supplement by **25 minutes 38 seconds**. The source commit grouped **93,330 new or modified Lean files**. Their common commit time gives a single observation. Treating them as independent observations would create a spurious sample size. Neither the [Git history](pr.tsv) nor the [PDF dates](pdf.tsv) give per-theorem work times.

The [Gaussian reconstruction deposit](https://doi.org/10.5281/zenodo.25726753) dated December 28 contains a Hankel fit. We did not find the explicit interchange of two filters in that text. The December 31 local numerical test concerned changing the sampling window. The first local record we found of the common lemma follows the merge by about 49 seconds. The clocks belong to different systems with unknown offsets. A first observation is not a discovery time.

## What matches in Lean?

### Fixed filters and the Shanks transformation

For a fixed coefficient vector $a$, set $T_a x(n)=\sum_j a_j x(n+j)$. The [OpenAI identity](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WeightMonodromy/HighDigits/Hankel/Track.lean#L30-L42) and the equal-length case of [OKHAM's identity](../december-31/Hankel.lean#L66-L78) give

$$
T_b(T_a x)(n)=\sum_{i,j} b_i a_j x(n+i+j)=T_a(T_b x)(n).
$$

[Comparison.lean](Comparison.lean) imports both full files and proves the two translations. We added zero padding to recover unequal lengths from the equal-length theorem. Both operators are polynomials in a single shift. This explains their commutation over a commutative ring and connects it to [classical filter cascades](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/431b597316940ea786c72a16b8cd6371_MITRES_6_007S11_lec05.pdf). The identity still holds when fitting fails. It therefore cannot by itself identify either reconstruction method.

**A closer precedent for OKHAM's own formulas** appears in [Brezinski and Redivo-Zaglia, 2018, equations (1), (10) and the first relation after (8)](https://www.imar.ro/journals/Revue_Mathematique/pdfs/2018/4/4.pdf#page=5). Write $H_d(y;n)=\det(y_{n+i+j})_{0\le i,j<d}$, $D_{n,d}=H_d(\Delta x;n)$ and $Q_{n,d}=H_d(\Delta^2x;n)$. [Shanks.lean](Shanks.lean) derives the correspondence from the OKHAM definitions.

$$
F_{n,d}=\frac{H_{d+1}(x;n)}{Q_{n,d}}
$$

$$
F_{n+1,d}-F_{n,d}=\frac{D_{n,d+1}D_{n+1,d}}{Q_{n,d}Q_{n+1,d}},
\qquad
F_{n,d+1}-F_{n,d}=-\frac{D_{n,d+1}^{\,2}}{Q_{n,d}Q_{n,d+1}}.
$$

For each estimate used, the leading first- and second-difference determinants are assumed nonzero. We recover (10) by clearing denominators and set $k=d+1$ for the order change. This comparison leaves the adaptive choice of order, singular cases and error bounds separate. See also [NIST on Shanks' transformation](https://dlmf.nist.gov/3.9#iv).

### The regulator, phases and straight lines

For heights $a,c,w$ of $P,Q,P-Q$, respectively, both sources use $ac-(a+c-w)^2/4$. The input intervals are credited in [OKHAM's module](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/blob/2d38031e12a363ba346dd772a94bf8d7c36c32b1/source/response/MathComparison.lean#L104-L124). The external [heights and determinant](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Heights.lean#L80-L142) were public on December 27, before our documented December 28 session. We reproduced the [two MIT patches](https://math.mit.edu/~drew/full-bsd/) on a temporary Git copy. They account for the entire December 27 to 31 change under BirchSwinnertonDyer. All 36 files under Three89 remained identical. [Tree hashes and replay](../december-31/#what-actually-changed)

The lower bound $0.14832575<R$ in our interval calculation implies the external threshold $0.147<R$. The latter alone is insufficient to imply the former. The value $0.148$ witnesses this logical distinction between bounds. It is not a proposed regulator for the curve. Earlier work includes [the height determinant](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.2307/2007967/fulltext.pdf#page=2) and [Cremona's numerical example](https://johncremona.github.io/papers/bsd50.pdf#page=111).

We revisited the [five matched statement-and-proof patterns absent from the previous comparison](../december-31/#scope-of-the-scans). Lean identifies $e^{ia}$ exactly, translates turns into radians for a second phase comparison and specializes a line derivative to the plane. These are standard results on [exponentials](https://mathworld.wolfram.com/ExponentialFunction.html) and [vector differentiation](https://openstax.org/books/calculus-volume-3/pages/3-2-calculus-of-vector-valued-functions). The remaining two patterns express invariance of a function and positivity of a product with different underlying definitions. See the [extracted source locations and hashes](lean.txt).


### Curvature in a fluid and in vacuum

Does a common scale law mean the same physical solution? In the [OKHAM fluid model](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/blob/701cac3067d43693da63e156c287d686852d0671/source/measures/LinearFluidInvariant.lean#L1-L21) write $J$ for the contraction of the Ricci tensor with itself and $K$ for the Kretschmann scalar. The reduced expressions in our comparison are

$$
r^4 J=(1+3w^2)y^2,\qquad
r^4 K=12x^2-8xy+(3+2w+3w^2)y^2 .
$$

[Curvature.lean](Curvature.lean) checks that the first polynomial is positive and the second is larger when $w,y>0$. At the radiation values $x=y=3/7$ and $w=1/3$, they give $J=12/(49r^4)$ and $K=72/(49r^4)$. **We introduced** the change of variable $r=r_0\exp(-t)$ in this audit. The parameter $t$ is a logarithmic radius. The explicit expression for $K$ then gives, for any real $L$ and natural $n$,

$$
K(t+nL)=\exp(4nL)K(t).
$$

OpenAI's [echo profile](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/VacuumCollapse/LightFocusing/Echo/Seed/Profile.lean#L60-L74) has the same scaling factor. The vacuum [statement](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/VacuumCollapse/LightFocusing/Echo/Statement.lean#L34-L42) imposes zero Ricci curvature and the profile takes a negative value. Our $K$ is positive at every positive radius. Lean proves that even an arbitrary positive radial reparametrization cannot give that negative value. This check takes the reduced scalar formulas and the sign hypothesis as inputs. It does not derive either spacetime. Fourth-power scaling already appears in the [2021 literature on critical collapse](https://utf.mff.cuni.cz/librtfy/papers/0000940/physrevlett.127.011104.pdf#page=2).

### Six observable classes or six bodies?

The [finite control](finite.json) checks all 16 pairs of binary transition and output functions with both initial states. Prefixes of length 1, 2 and 3 give 2, 4 and 6 observable classes. Respectively 2, 2 and 0 classes allow more than one next window. The count of six also follows from [Domaratzki, Kisman and Shallit, Theorem 4](https://cs.uwaterloo.ca/~shallit/Papers/enum.pdf#page=3). OpenAI's [Newtonian statement](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/Four/NewtonianHaltingProbability.lean#L80-L106) concerns a body count $n\geq 6$ and a survival probability. The objects counted are different.

Our [independent enumeration](controls.py) reproduces the public aggregate from the OKHAM kernel check. The separate Lean result says that a deterministic autonomous system reproducing a monotone sequence with no attained maximum exactly at every step must use infinitely many states. It does not identify a survival probability with a halting probability.

## Testing more distinctive combinations

### Several matching numbers in the same source file

We checked 721 OKHAM Lean paths (563 distinct contents) against **350,086** OpenAI Lean paths. There were **zero identical files**. The initial [numerical search](numeric.json) produced 43 file pairs with at least three common rational magnitudes. [Filtering](refined.json) removed some syntactic coincidences and left 16 pairs. Only two shared more than three values. Both used the pre-existing height bounds for 389a1.

Candidates **38 and 39** recover $(0.324,0.36)$, $(0.468,0.52)$ and $(0.677,0.74)$ in [HeightNumeric](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Dup/HeightNumeric.lean#L92-L100) and [Heights](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Heights.lean#L80-L85). Both links point to the earlier release. These are two occurrences of the same three intervals.

Four of the remaining triples appeared within ten lines on both sides in changed OpenAI files. These candidates looked especially promising until we checked what each number measured.

| Zero-based candidate IDs | Common values | Use in the OpenAI source |
|---|---|---|
| 13, 16 | 0.03, 0.13, 0.18 | Time intervals in Navier–Stokes calculations, [Clip](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NavierStokes/StableCascade/Clip.lean#L43-L52) and [Shelf](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NavierStokes/StableCascade/ExchangeMoments/Shelf.lean#L58-L66) |
| 35, 36 | 0.13, 0.16, 0.18 | Radial cutoffs in vacuum collapse, [first patch](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/VacuumCollapse/SmoothBranching/Rig/Adj/Patch.lean#L142-L149) and [second patch](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/VacuumCollapse/Stabilization/Branching/Rig/Adj/Patch.lean#L148-L155) |

The OKHAM source in each case is the shared-first-tick example in OperationalModels.lean, lines 86–104 of the input archive. It uses a coefficient of 0.03, an intermediate value of 0.13 and endpoints 0.16 and 0.18. We found no common construction that turns these examples into the same result. The counts measure the output of a search rule. They are not probabilities of independent discovery.

### Shared views and tensor rank

The [December 12 report](../../evidence/december-12/shared-views-0635.json) records 72 planes with 64 appearances each. There are 2,760 distinct points. For multiplicities $d=1,2,3,12$ the counts $n_d$ are 1,728, 432, 576 and 24. **For this audit** we give every point an independent shared bit and take the planes as tensor sites. A point seen from both sides of a partition contributes a two-dimensional diagonal factor. All other points contribute rank one. Multiplying the ranks makes the number of crossing points equal to the base-two logarithm of the matrix rank across the cut.

For a uniformly selected subset of 36 planes, a point is confined to one side with probability $2\binom{36}{d}/\binom{72}{d}$. Linearity of expectation gives

$$
\mathbb E[\log_2 \operatorname{rank}]=
\sum_d n_d\left(1-2\frac{\binom{36}{d}}{\binom{72}{d}}\right)
=\frac{4545862260}{6674071}\approx681.123.
$$

Can we recover the minimum from the same counts? [Two synthetic arrangements](cuts.py) preserve every plane size and the histogram. Disjoint consecutive blocks of each size give a balanced cut with zero crossing points. The second arrangement replaces the pairs and triples with six copies of each adjacent pair and eight copies of each consecutive triple around a cycle. Every balanced cut has at least two transitions and at least four mixed triples. With exactly two transitions there are two runs of length 36. With four or more, every transition starts a distinct mixed triple. Thus at least $6\cdot2+8\cdot4=44$ points cross. The [first 36 sites](cuts.json) attain 44.

The histogram determines this mean under the stated assumptions, while the two minima differ. Neither construction recovers the original incidence geometry. The rank rule itself has a prior source in [Zhou, November 28, Lemma 2.27 in v1](https://arxiv.org/pdf/2611.38525v1#page=37). The [ATG source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L439-L455) cites Zhou. Our numerical application is retrospective.

## What remains open?

This audit identifies shared identities, direct precedents and counterexamples to stronger interpretations. It cannot observe private work or decide whether any author encountered a particular OKHAM result. A dated source with a distinctive matching chain of reasoning, a direct citation or a documented transfer would warrant a new review. The [reproduction guide](REPRODUCE.md) describes the coverage and the limitations of each check.
