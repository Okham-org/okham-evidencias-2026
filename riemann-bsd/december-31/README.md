# What changed in the 31 December mathematics release?

[Timeline in Madrid and UTC](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html#L34) · [Research downloads](#okham-research-and-downloads) · [GitHub activity](results/activity.json) · [Reproduction](#reproduction)

**OKHAM pushed its exactness supplement for the elliptic curve 389a1 to GitHub before OpenAI created the branch for its 31 December update.** GitHub records a gap of **23 minutes 44 seconds** to branch creation and **25 minutes 38 seconds** to the merge. The shorter interval of **3 minutes 52 seconds** compares the timestamps stored in two Git commits.

**The 389a1 formula had already appeared on 27 December.** The 31 December update left all 36 files of the corresponding directory unchanged. Two patches distributed by MIT reproduce every change in the broader Birch–Swinnerton-Dyer (BSD) directory. Below we document what the two projects were working on, what can be reconstructed from their records, and how to check the code independently.

## Chronology

Times use Madrid time (CET, UTC+1). The [activity extract](results/activity.json) records GitHub reference changes. The [commit data](results/commits.json), [pull requests](results/pulls.json), [Zenodo records](results/zenodo.json) and [session events](../checks/session-events.csv) have separate clocks. Times are displayed to whole seconds.

| Date | Time | Event and evidentiary value |
|---|---|---|
| 27 Dec | 08:10:01 | GitHub merged [OpenAI PR 11](https://github.com/openai/math/pull/11). It contains [the exact formula for 389a1](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Exact.lean#L13-L23). |
| 28 Dec | 15:31:01 | Start of the [recorded OKHAM BSD session](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/chronology.md), 31 h 21 min after that merge. The session received 22 complete OpenAI Lean files, including general calibration. The [OKHAM paper](../papers/OKHAM_Conductor_389_v0.3.pdf) explicitly credits the choice of curves. |
| 28 Dec | 19:59:03 and 20:27:34 | Zenodo creation timestamps of [Gaussian reconstruction](https://zenodo.org/records/25726753) and [conductor 389 v0.3](https://zenodo.org/records/25727719). Both API records were submitted, open and marked done when checked. The MD5 values of the four archived files agree with the API. Creation is not an exact measurement of first public access. |
| 28 Dec | 20:31:00, 20:50:02 and 21:44:46 | Three turns ended with `invalid_prompt` according to the [event transcription](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/checks/session-events.csv#L12-L30). They concerned degree 97, the joint heights and follow-up work. A 3,773-byte note was saved on retry at 21:43:44. The record distinguishes an incorrect filename and a separate interruption. It identifies neither the exact trigger nor a person intervening. |
| 31 Dec | 22:47:32 | GitHub recorded the OKHAM push of [v0.25 and the independent checks for conductor 389](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/commit/2d38031e12a363ba346dd772a94bf8d7c36c32b1). The commit carries 22:47:31. |
| 31 Dec | 23:08:39 | Commit timestamp of [OKHAM’s exactness and Sha supplement](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/commit/33197a844e3ac3b5396402f28a14b8fa36b780a7). The [manifest](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/blob/33197a844e3ac3b5396402f28a14b8fa36b780a7/supplements/bsd-exactness/SHA256SUMS) matches the local copy. |
| 31 Dec | **23:08:40** | [GitHub recorded the OKHAM push](results/activity.json) to `main` at `33197a8`. This is the reference time for the server comparisons. |
| 31 Dec | 23:12:31 | [OpenAI’s source commit](https://github.com/openai/math/commit/c2ab1aacf3956511db957253dc2a81f987ce529a) carries a Git timestamp 232 seconds after the OKHAM commit timestamp. |
| 31 Dec | **23:32:24** | [GitHub recorded branch creation](results/activity.json) for `codex/update-12-31` at `c2ab1aa`, **23 min 44 s** after the OKHAM push. |
| 31 Dec | 23:32:43 | [OpenAI PR 12](https://github.com/openai/math/pull/12) opened **24 min 03 s** after that push. |
| 31 Dec | **23:34:18** | GitHub recorded both the merge of PR 12 and the update of `main` to [a2bbc6f](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185), **25 min 38 s** after the OKHAM push. GitHub recorded branch deletion two seconds later. |
| 31 Dec | 23:35:07 | Local creation time of the examined copy of [Hankel.lean](Hankel.lean), 49 seconds after that merge. This file time refers to one copy. The Gaussian reconstruction paper already had a Zenodo record on 28 December. |
| 31 Dec | 23:43:02 | [OKHAM gravitational estimates and Lean checks](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/commit/a7a1aac888575363de96b0d420c0099e66c175d8) reached `main`. This was a separate project update. |
| 1 Jan 2027 | 00:27:57 | [OKHAM weighted balance](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/commit/5a8e8e3486d8bb0aa4f0bbb5fe9b75c15b1515fc) reached `main` after PR 12. The corresponding UTC date is still 31 December. |

The feeds for [OKHAM](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/activity) and [OpenAI](https://github.com/openai/math/activity) were read at approximately 23:53 UTC on 31 December. The extract retains six public fields per event. Activity feeds roll over. For PR 11, GitHub records the branch update at 08:10:00 and the PR merge at 08:10:01 Madrid time. For PR 12 the merge and branch update agree to the second. Commit timestamps can differ from either event. None of these dates establishes first authorship, compilation, first visibility to every reader or who read the work.

## OKHAM research and downloads

The independent question for the rank-two curve is whether the analytic leading coefficient agrees exactly with the real period times the regulator. In the conventions of the [conductor-389 paper](../papers/OKHAM_Conductor_389_v0.3.pdf), the ratio is

$$
D=\frac{L''(E,1)}{2\Omega_E\operatorname{Reg}(E)},\qquad E:\ y^2+y=x^3+x^2-2x.
$$

| Package | Result and limit |
|---|---|
| [Independent checks](downloads/BSD_389_Independent_Checks.zip) | The second numerical mesh gives $\lvert D-1\rvert < 3\times10^{-132}$ under the stated inputs. Finite precision alone does not force equality. |
| [Exactness and the Tate–Shafarevich group](downloads/BSD_389_Exactness_and_Sha.zip) | Lean reduces the desired conclusions to tests on a numerical mesh and on Selmer bounds under stated assumptions. The two universal tests remain open along this route. |
| [Weighted balance](downloads/BSD_389_Weighted_Balance.zip) | Two distinct scales obey the tested constraints. An additional integrality condition at one position would suffice. The arithmetic justification is missing. |
| [Hankel recovery and the 39-module analysis](downloads/Hankel-and-389a1-public.zip) | Conditional recovery of a constant from Gaussian samples, finite filter identities and arithmetic criteria. The public edition omits two files containing internal references from an older search. Its Lean sources are unchanged. |
| [Multipliers and selective amplitudes](downloads/389a1-multipliers-selective-amplitudes.zip) | For $X=M^2D$ and the specified nonzero integer $M$, unrestricted positive integer multipliers clearing $3X$ and $-38X$ exist exactly when $D$ is rational. The bounded criterion under the original interval is equivalent to $D=1$. The package also studies deterministic amplitude error bounds and their precedents. |
| [Comparison inputs](downloads/Comparison-inputs.zip) | All 721 Lean paths, preserved notices, a Go scanner and the v0.25 TeX input. The [three already archived Zenodo source ZIPs](../papers/) supply the rest of the public text comparison. |

The first three ZIPs are byte-identical to the files at [OKHAM commit 5a8e8e3](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/tree/5a8e8e3486d8bb0aa4f0bbb5fe9b75c15b1515fc). The remaining packages accompany this review. Their inclusion here does not date their contents to before the release. [Checksums](../SHA256SUMS) cover the review, scripts, results and downloads.

### Why there are both 36 files and 39 modules

The 36 are files in one directory. The [39-module inventory](results/modules.tsv) instead follows transitive `OAI` imports in the 27 December release, including each root. The dependency sets of `Three89.Exact` and `EllipticCurve.BSD.MinimalEquation` contain 15,455 and 15,523 modules, with 15,416 in common. Subtraction leaves **39** exclusive to the first set, 32 of them inside `P6/Three89`. The [22 files recorded in the session](../chronology.md) all belong to the second set, 17 to both and none to the exclusive 39. Import reachability alone cannot tell us which theorems someone used.

## What actually changed

**Strongest check.** All 36 files under `BSD/P6/Three89` have the same Git tree in the two published releases. The whole P6 directory also matches. Only six files changed under `lean/OAI/NumberTheory/BirchSwinnertonDyer`. Applying [patch 1](https://math.mit.edu/~drew/full-bsd/patches/0001-support-opacity.patch) and [patch 2](https://math.mit.edu/~drew/full-bsd/patches/0002-local-field-conversions.patch) from [Sutherland's verification report](https://math.mit.edu/~drew/full-bsd/) to PR 11 reproduced that entire directory in PR 12 byte for byte. The changes concern kernel replay and local-field conversions. See the [tree comparison](results/patches.txt) and the [42 file-specific pairs of blob IDs](results/bsd-files.tsv). This comparison says nothing about whether all external proofs compile. The comparison covers published files. It cannot date any private work.

**The number 389.** [Family 389](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md) indexes the arithmetic tensor curve series. The earlier BSD release is family 387. [Paper XV](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XV/paper.tex#L222-L233) explicitly invokes the previous numerical BSD result to equate two independently computed quantities. Its TeX suppresses PDF dates. Edition dates cannot establish when the mathematics was done.

**Direct comparison with the exactness supplement.** The eleven main Lean files of OKHAM's exactness supplement yielded zero matches under either declaration test below. [OKHAM's criterion](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/blob/33197a844e3ac3b5396402f28a14b8fa36b780a7/supplements/bsd-exactness/JointCriterion.lean#L79-L96) combines a test from index 103 with a finite Selmer bound for primes from 107. OpenAI's new [JointCriterion](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/ArithmeticIntersections/Measurements/Joint.lean#L21-L25) concerns joint Gaussian laws. The new [Bloch–Kato statement](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/BlochKato.lean#L138-L149) compares vanishing order and Selmer dimension. The scans found no new proof combining the two thresholds, mesh and geometric tail of the OKHAM argument.

## What overlaps

* **Hankel.** [OpenAI's earlier paper IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L24498-L24545) already uses singular values and Vandermonde matrices to recover poles. OKHAM studies the constant in differences of Gaussian observations. The new [run_comm](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WeightMonodromy/HighDigits/Hankel/Track.lean#L30-L42) and [exchange_orders](Hankel.lean#L66-L78) agree for equal filter lengths by interchanging finite sums. The new [arithmetic recovery](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WeightMonodromy/HighDigits/Hankel/Recovery.lean#L7-L13) lifts a recurrence. This overlap does not identify the weighted amplitude estimator or its error guarantee.
* **Pendulum.** Nineteen changed Lean paths contain Pendulum. [One module](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Pendulum.lean#L88-L108) compares representations of a scalar through two clocks. It lacks the reflected angular momentum and energy formula. A hit under renaming makes the difference concrete. OKHAM's [mirror_twice](PenduloVII.lean#L37-L42) and OpenAI's [flip_flip](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Price/Highland/Inversion.lean#L22-L39) prove an involution by simplification, for real-axis-coordinate reflection about the critical line and negative inversion respectively.
* **Negative controls.** The only substring `389a1` in the changed Lean, TeX and Markdown files is [inside hexadecimal data](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/Two/Euler/Delay/Check/Data.lean#L653). The [other two marker matches](results/markers.json) involve shifting a residual in a different construction. No OKHAM project name, tested DOI suffix, exact multiplier or tested long interval signature was found. Generic words and numbers co-occur in unrelated passages. [Raw candidates](results/patterns.tsv) include local positive controls.

## Scope of the scans

The [diff](results/numbers.json) covers 94,055 paths, including 93,268 new and 62 modified Lean files. The content searches examined 93,541 complete files with Lean, TeX or Markdown extensions, including 93,330 Lean files. All 721 local paths in [seven specified collections](compare.py#L8-L10) reduce to 563 distinct files. Some postdate the release. They serve as comparisons only. The scan does not assert common authorship of local dependencies.

| Test | Result |
|---|---|
| Identical files and eight consecutive nonempty lines after heuristic removal of comments, headers and whitespace | Zero on both tests |
| Eight lines after broadly masking names | 219 windows in 81 files. All 13 [patterns](results/review.txt) were field lists, structure headers or simple constraints. |
| Consistent identifier substitution retaining number literals, selected tactics and identifier reuse, independent of line breaks | The existing [scanner](shapes.go) extracted 6,230 local candidates and 1,452,156 from changed files. There were 16 distinct full signatures with matching statement-and-proof shape, and 39 proof-only signatures with at least 16 tokens. The categories can overlap. |
| Prior-release control | Among 3,214,515 candidates from the previous checkout, 11 of those 16 full signatures and 21 of the 39 proof signatures were already present. The longest shared proof shape, 32 tokens, is induction over an appended list. [This template is already in the October source history](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Analysis/FactorGeneration/ResidualMoments.lean#L55-L60). |
| Text comparison | [25 public TeX inputs against 141 changed TeX files](results/tex.json). Matches of 24 tokens or 14 prose words point to theorem setup and references, including links to earlier OpenAI titles. No distinctive shared argument was identified. |

The [new-release signatures](results/declarations.json) and [prior-release signatures](results/baseline.json) include source positions and token counts. A separate recount of 976 reported position and signature pairs matched their digests and token counts. This checks the recorded matches only. The scanner works on text, ignores declaration names in the full test, and splits at the first assignment token. It can miss declarations or confuse local bindings with proof bodies. Candidate counts are neither verified Lean theorems nor independent statistical trials. The TeX comparison is lexical and keeps a first representative per local sequence. Near paraphrases and changes to proof structure can evade these checks. This audit used published sources, the project evidence transcription and local project artifacts. It had no access to internal access logs, model inputs, moderation decisions or financial records.

### What the evidence supports

The timing is real. It concerns a later release containing multiple subjects. The earlier 389a1 result already existed when the documented OKHAM session began. Two OKHAM Zenodo records predate the first of the three recorded session errors. The evidence identifies neither the internal cause of those errors nor a link to the release. The reviewed materials provide no affirmative evidence of a transfer of private work, an attempt to prevent publication or a payment tied to OKHAM. An access record or a distinctive earlier nonpublic derivation traceable into the later release could change that assessment.

## Reproduction

### Dates and integrity

From the repository’s `riemann-bsd` directory, run `sha256sum -c SHA256SUMS`. Change into `december-31` and run `python3 -B activity.py` to recompute all four intervals. To reproduce the extract while the events remain on the two public Activity pages, save the HTML of each page locally. Run `python3 -B activity.py okham.html openai.html` and compare the output to [activity.json](results/activity.json). Only the extracted fields are needed. The [event CSV](../../docs/lean-events.csv) adds the local dates. The three historical Zenodo source ZIPs remain under [papers](../papers/).

### Source comparison

Use Linux with Git, Python 3.10 or later, Go and unzip. Keep this repository’s folder layout. Extract [Comparison-inputs.zip](downloads/Comparison-inputs.zip) into an empty working directory. Start the following commands in this report’s directory. Set `INPUTS` to that extracted directory, `GIT_DIR_COPY` to a disposable bare clone of [openai/math](https://github.com/openai/math) containing both commits, and `PRIOR` to a separate clean checkout at `0364b3e06d1c3b91010358658966a9ae79491f15` with its own `.git` directory. Use absolute paths. Download the two MIT patches linked above unchanged and set `PATCH1` and `PATCH2` to their paths. The script checks their SHA-256 digests before applying them in a temporary Git index.

```bash
set -eu
d="$PWD"
out=$(mktemp -d)
cd "$INPUTS"
sha256sum --quiet -c SHA256SUMS
python3 -B "$d/compare.py" "$GIT_DIR_COPY" "$out" 4 > "$out/numbers.json"
python3 -B "$d/blocks.py" "$GIT_DIR_COPY" "$out"
python3 -B "$d/blocks.py" "$PRIOR/.git" "$out" baseline
python3 -B "$d/review.py" "$out" > "$out/review.txt"
python3 -B "$d/patterns.py" "$GIT_DIR_COPY" > "$out/patterns.tsv"
python3 -B "$d/tex.py" "$GIT_DIR_COPY" > "$out/tex.json"
bash "$d/patches.sh" "$GIT_DIR_COPY" "$PATCH1" "$PATCH2" > "$out/patches.txt"
for name in numbers.json local.json markers.json declarations.json baseline.json review.txt patterns.tsv tex.json patches.txt
do
  cmp "$out/$name" "$d/results/$name"
done
```

The public text run excludes one unpublished draft from the initial local inspection. Repeating the test with 25 inputs retained all 102 groups of matches. The seven prose groups were references. The rest were reference or theorem formatting. The two example Lean files in this folder are reading copies. Their imports are in the packages. The scanner is included both here and at its expected path in the input archive.

### Lean and the import inventory

Extract the Hankel and selective-amplitude packages into **separate** clean folders. Each provides `checks.sh` and a verification transcript. The second script is in `bsd-pendulum/selective-followup` and uses its sibling directory of supporting modules. Use Lean 4.38.0-rc2 with a built Mathlib at `3b556f815b813d7d43e156c4ffc2c07abb413ce0`. Set `LEAN_BIN` to the Lean executable and `LEAN_PATH` to the absolute library paths. From the extracted Hankel directory, `python3 -B audit/modules.py "$PRIOR" --output checked-modules.tsv` and `cmp checked-modules.tsv audit/modules.tsv` reproduce the import list.

The three previously released packages also include a verification script. Set `LEAN` to the Lean executable and use the same `LEAN_PATH`. Run `python3 -B verify.py` from the directory containing each script. For each of the five packages we compared fresh output with the bundled verification transcript. The [verification record](results/verification.json) identifies the files, program outputs and checksums. Counts include dependencies within each build and overlap between builds.

| OKHAM package | Modules checked by the script | Recorded result |
|---|---:|---|
| Independent checks | 9 | 58 new theorems and 14 operational prerequisites |
| Exactness and Sha | 16 | 86 new theorems and 52 prior declarations |
| Weighted balance | 99 | 63 new theorems |
| Hankel and 389a1 | 13 | 92 axiom reports |
| Selective amplitudes | 3 additional | 21 axiom reports |

All five outputs matched their bundled transcripts byte for byte. The import inventory was independently regenerated. These checks cover the stated Lean propositions under their hypotheses. They do not establish the missing arithmetic inputs or validate every proof in the external repositories.
