# OKHAM, Lean and the GL(n) release

**21–30 December 2026** · [Interactive timeline](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html) · [41 events in Madrid and UTC](../docs/lean-events.csv) · [Full archive chronology](../HISTORY.md#chronology) · [BSD session and file inventory](chronology.md)

**OKHAM and the MIT team were both running Lean on the morning of 28 December.** OKHAM was checking a pendulum example. MIT was compiling the library later published as [constantterm/gln](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). The public release followed three interruptions in an OKHAM conversation about the Birch and Swinnerton-Dyer conjecture (BSD). MIT already held the GL(n) sources before that conversation began.

The distinction matters because two different libraries appear in the chronology. [OpenAI's BSD code](https://github.com/openai/math/pull/11) was on GitHub on 27 December. The GL(n) repository became public on 29 December. MIT checked them separately.

**Follow-up through 1 January 2027.** [The December 31 comparison](december-31/) adds events L33–L41 and distinguishes Git timestamps from GitHub branch activity. It checks all 36 files in the 389a1 directory and reproduces the six changes in the broader BSD directory. [Downloads and proof checks](december-31/#okham-research-and-downloads)

## What the times establish

All clock readings below use Madrid time (CET, UTC+1). The [event table](../docs/lean-events.csv) records UTC as well. Durations are approximate when one source reports only whole seconds.

| Comparison | Elapsed time | Interpretation |
|---|---:|---|
| MIT records 129,496 GL(n) Lean files at 04:07:37 on 28 December → BSD conversation begins at 15:31:01 | 11 h 23 min 24 s | The library was already in the build environment. |
| First GL(n) build pass ends at 13:34:46 → first Hankel proposal identified in the BSD work at 17:19:34 | At least 3 h 44 min | The first pass had already compiled the relevant module. |
| MIT exports its patched StrongBSD solution at 20:13:43 → first warning at 20:31:00.788 | 17 min 18 s | The original export was already available to the verifier on 27 December. |
| One GL(n) comparison completes at 20:29:18 → first warning | 1 min 43 s | One of several checks. The time proximity alone cannot identify a trigger. |
| Third warning at 21:44:46.950 → GitHub records public visibility at 07:10:22 on 29 December | 9 h 25 min 35 s | Public visibility followed the interruptions. The sources predated them. |

These comparisons select events retrospectively. The logs contain many other checks. They provide no estimate of how unusual a short interval would be under independent activity.

## OKHAM and Lean

The entries marked **OKHAM report** summarize project records reviewed by OKHAM. Times refer to recorded tool outputs, search events or messages. Readers can compare the summaries with published research and the [redacted session event table](checks/session-events.csv). The underlying execution times in this section have no independent timestamp certification.

| Madrid | What the record supports |
|---|---|
| 21–22 Dec | Lean accepted a symmetry example on 21 December. On 22 December the Kernel sent a claim to Lean 4.37.1, recorded the transition from pending to verified and retrieved it on a fresh query. This established a working verification cycle by that date. |
| 27–28 Dec | The Riemann search exhausted 1,295 attempts on the evening of 27 December. During the next morning's run, Lean verified `Metamaticas.QuarterControl`, a control at ¼. The 24 lanes describe the search configuration. They do not measure the number of simultaneous Lean processes. A separate 652-attempt search left the general goal open. |
| 28 Dec, 15:31–21:44 | The BSD conversation received at least 22 complete Lean files from the existing OpenAI repository. The inventory includes the general interpolation calibration lemma. It contains neither of the two curve-specific modules `Three89.Calibration` and `Three89.Exact`. The available record shows no local Lean build of the final identity for 389a1 during that conversation. |
| 29 Dec, 00:24 | A separate experiment composed four theorems. A second Lean process checked the resulting term for `RiemannHypothesis`. It depended on two already compiled external analytic results. The [pendulum paper](papers/OKHAM_Horizontal_Uniqueness_v0.5.pdf) describes the related mathematical criterion. |
| 29 Dec, 05:36–05:37 | Three overlapping agent sessions reported axiom checks for the Records, Algebra and Calculus modules of the research notebook. These were separate from the BSD calculation. |
| 30 Dec, 04:47 | OKHAM tested the Memory connector for Kernel inference and Lean checking. The earlier records document direct Kernel use of Lean before this interface was available. |

## Three interrupted turns

The session recorded `invalid_prompt` and a generic policy warning three times. The [turn-by-turn account](chronology.md#the-work-at-each-interruption) and [389a1 analysis](conductor-389.md) document what the calculation had reached.

| 28 Dec · CET | Work in progress | What survived |
|---|---|---|
| 20:31:00.788 | Control of a degree-97 coefficient and a proposed Selmer argument | The session returned another response at 20:40:27, after a separate user interruption. |
| 20:50:02.963 | Relating the joint levels 971 and 1553 and the determinant comparison modulo 97 to the real regulator | A later retry saved the same 3,773-byte note at 21:43:44. |
| 21:44:46.950 | Mixed term, Hecke relations and Euler factors | The preceding file-name error was a separate event. The independent real comparison remained open. |

The warnings document failed conversation turns. They do not identify the internal trigger, show that a running Lean process was stopped, or establish a decision by a person. The records provide no evidence that one project received the other project's work through these interruptions.

## Two separate MIT verification records

**OpenAI and BSD.** The [merge of PR 11](https://github.com/openai/math/pull/11) at 08:10:01 on 27 December included [the exact formula for 389a1](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Exact.lean#L13-L23). MIT exported the general StrongBSD solution [at 16:43:27 that day](https://math.mit.edu/~drew/full-bsd/record/build-b/timeline.txt). Its [second build](https://math.mit.edu/~drew/full-bsd/record/build-e/timeline.txt) applied two patches at 19:14:22 on 28 December and exported StrongBSD at 20:13:43. The [verification report](https://math.mit.edu/~drew/full-bsd/) explains the memory constraints and distinguishes the versions. A general export does not date a separate execution of the curve-specific file.

**GL(n).** The [build timeline](https://math.mit.edu/~drew/gln/record/build-gln3/final/timeline.txt) records the source inventory at 04:07:37 and the build start at 04:10:23 on 28 December. The first pass failed. [Andrew Sutherland's report](https://math.mit.edu/~drew/gln/) identifies five deleted documentation or diagnostic lines, with no change to mathematical declarations. It identifies the resulting sources with the published commit. The second pass exited with code 0 at 18:17:33 and recorded 942 panic diagnostics, which the report discusses. The export of `Results.All` finished at 19:49:57. The [check log](https://math.mit.edu/~drew/gln/record/check-gln/timeline.txt) records `Results-con-leche-compare` exiting with code 0 at 20:29:18. Other checks had different outcomes. A build or export timestamp cannot certify the mathematical interpretation of a statement.

## The Hankel system

Equation (15) on page 6 of [Gaussian Reconstruction](papers/OKHAM_Gaussian_Reconstruction_v0.1.pdf#page=6) and [the Lean definitions and theorem `sol_spec`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ArtinConjecture/GaloisFields/Analysis/HankelVandermonde/HankelRecurrences.lean#L8-L17) give the same linear system under a specific substitution. Use the OKHAM order $d>0$ for the Lean size parameter, the OKHAM starting index $n$ for the Lean shift, and $F(k)=x_{k+1}-x_k$. For $0\le i,j<d$ set

$$
H_{ij}=F(n+i+j),\qquad b_i=F(n+i+d).
$$

For $\det H\ne 0$, the Lean definition gives $a=-H^{-1}b$. Its theorem states $Ha+b=0$, exactly the coefficient equation in (15). For instance, at order two the first row is $F(n)a_0+F(n+1)a_1=-F(n+2)$. This checks the sign and the index offset directly.

The OKHAM rule also selects $d$ by a singular value threshold of $n^{-1/4}$ and normalizes the filtered result in equation (16) by $A_n(1)$. The shared equation does not establish that the Lean module implements those choices or that the two proofs coincide. The elimination technique has classical precedents in [Prony's method](https://www-user.tu-chemnitz.de/~potts/paper/nprony.pdf#page=4) and [Shanks' transformation](https://dlmf.nist.gov/3.9#iv).

In the MIT [first build log](https://math.mit.edu/~drew/gln/record/build-gln3/build.log), line 361689 records `Built …HankelRecurrences`. Line 348633 of the [second log](https://math.mit.edu/~drew/gln/record/build-gln3/final/build2.log) records `Replayed`. Search for `HankelRecurrences` in each log. The first pass ended at 13:34:46, an upper bound on the module's build time. The first identified OKHAM proposal in this BSD investigation was at 17:19:34.681. The [archived comparison](checks/source-scan.txt) also found zero whole-file matches for 34 distinct OKHAM Lean files across the two public inventories. A whole-file comparison cannot rule out common fragments.

## GitHub visibility

| Record | UTC | Madrid |
|---|---|---|
| [Root commit](https://github.com/constantterm/gln/commit/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474), author and committer fields | 29 Dec 00:00:00 | 29 Dec 01:00:00 |
| [Repository metadata](https://api.github.com/repos/constantterm/gln), `created_at` | 29 Dec 06:10:22 | 29 Dec 07:10:22 |
| [Public event feed](https://api.github.com/users/constantterm/events/public), `PublicEvent` 25269611798 for `constantterm/gln` | 29 Dec 06:10:22 | 29 Dec 07:10:22 |

The last row transcribes the public event observed during the review. The event feed is transient. [GitHub defines PublicEvent](https://docs.github.com/en/rest/using-the-rest-api/github-event-types#publicevent) as the transition of a repository to public visibility. The creation field agrees to the second. Neither field identifies the first authoring time, the first push, or the first distribution outside GitHub.

The [Gaussian reconstruction](https://doi.org/10.5281/zenodo.25726753) and [389a1](https://doi.org/10.5281/zenodo.25727719) entries use Zenodo record creation times. These fields, like Git commit dates, have narrower meanings than the date of discovery.
