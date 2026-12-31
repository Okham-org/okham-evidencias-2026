# What Lean code was available during the OKHAM BSD session?

[Overview](README.md) · [MIT builds and the GL(n) release](lean-timeline.md) · [Interactive timeline](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html) · [The mathematics of 389a1](conductor-389.md) · [Reproduction guide](verification.md)

**Session of 28 December 2026 · Prepared on 30 December · Madrid time (CET, UTC+1)**

The session *Proving BSD with the OKHAM pendulum* received at least 22 complete OpenAI Lean files. One of them contains the calibration theorem used on the path to the exact formula for 389a1. The review found no retrieval of the final 389a1 module, no recorded Lean build of it and no independent Lean proof of this equality by OKHAM. Three turns ended with a policy warning. [The work at each interruption](#the-work-at-each-interruption) is reconstructed below.

## Which result belongs to which source?

[389a1](https://www.lmfdb.org/EllipticCurve/Q/389a1/) is the Cremona label of the elliptic curve $y^2+y=x^3+x^2-2x$. OpenAI presented the example using that curve and its two twists in its [strong BSD paper](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026). GitHub records the [merge of PR 11](https://github.com/openai/math/pull/11) on 27 December at 08:10:01 CET. The edition label is 25 December. The merge establishes that the file was in the main branch before this conversation. It cannot date the first Lean execution.

1. The chat received [`Interpolation/Calibration.lean`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Calibration.lean#L25-L27) at 16:01:22. It contains `Interpolation.calibrate`. The chat also received [`MinimalEquation.lean`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/EllipticCurve/BSD/MinimalEquation.lean#L69-L93), which states the general strong BSD formula, and [`PairLaw.lean`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/PairLaw.lean#L8-L10).
2. A later source comparison identifies where OpenAI uses that general lemma. [`Three89/Calibration.lean`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Calibration.lean#L17-L23) applies it to the auxiliary curves and obtains `via_quotient` using the double comparison. This second file has a different path despite sharing the name `Calibration.lean`.
3. [`Three89/Exact.lean`](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Exact.lean#L13-L23) uses `via_quotient`, `generatesE.card` and `shaE` to establish order two and $L''(E,1)/2=\Omega_E\operatorname{Reg}(E)$. The Git blob ID of that file is `048698bd4a86d767550833f243de384e587c4e80` in both the source commit and the merge. Neither this file nor the preceding curve-specific calibration file appears among the 22 retrieved modules.

## Sequence of events on 28 December

The times refer to messages and tool results unless the entry specifies a repository or a deposit. The first occurrence in this record sets a bound on what was available in this session. It cannot establish when someone first discovered a result.

| CET | Recorded event |
|---|---|
| 15:31:01 | The initial request asked for a pendulum-based approach to BSD. |
| 15:38:56 | The first located search in the main session mentioning 389a1 explicitly included that curve alongside other examples. |
| 16:01:11–16:04:00 | The tools returned the 22 complete Lean files listed below. |
| 16:07:13 | The reply identified reliance on an intermediate arithmetic comparison by OpenAI. At 16:35:36 the user explicitly requested an independent approach. |
| 17:17:49 and 17:49:50 | The session discussed Gaussian weighting and later the recovery of the relative leading coefficient. |
| 18:29:41 | The reply explicitly identified the 389 triple as OpenAI’s worked example and reported a separate interval check by OKHAM. |
| 19:59:03 | Creation timestamp in the Zenodo metadata for [Gaussian reconstruction v0.1](https://doi.org/10.5281/zenodo.25726753). |
| 20:27:34 | Creation timestamp for [the reflected Mellin comparison v0.3](https://doi.org/10.5281/zenodo.25727719). Both records predate the first failed turn’s end. |
| 20:31:00 | Turn 22 ended with `invalid_prompt` during work on the degree-97 test. |
| 20:40:27 | A completed response reported recovery of the normalized analytic coefficient and identified the remaining comparison with the real regulator. |
| 20:44:22 | The session reported the joint congruence modulo 97. |
| 20:49:46 and 20:50:02 | A write of the note on heights at two levels was aborted before dispatch. Turn 25 then ended with `invalid_prompt`. |
| 21:43:44 | An identical retry wrote the note. Its 3,773 bytes match the text of the previously aborted write. |
| 21:44:28 and 21:44:46 | A separate edit used an incorrect filename and failed. Turn 26 then ended with `invalid_prompt`. |

## The work at each interruption

The three turns ended with the same code, `invalid_prompt`. The recorded warning began “Invalid prompt: your prompt was flagged as potentially violating our usage policy.” These entries describe the surrounding work. The error records do not specify which part, if any, triggered the warning. The [event table](checks/session-events.csv) contains a compact, time-ordered transcription without private messages.

### 1 · 20:23:42 to 20:31:00 · The degree-97 denominator test

**Question.** Could the arithmetic of a cyclic field $F$ of degree 97 bound the denominator of $C_F=M^2D$? Here $D$ compares the normalized analytic coefficient with the real regulator. The [interval argument](conductor-389.md#what-the-interval-proves) would force $D=1$ if $C_F$ were rational with reduced denominator at most $10^{18}$.

**Progress.** Keeping the Mellin variable allowed the computation to recover the normalized analytic coefficient in the trivial character component. A coordination message at 20:30:28 identified a combination of the levels 971 and 1553 with multiplier $13\cdot3-38=1$. The proposed next step examined local norms and the restriction of Selmer groups at 97. That step concerned one prime. The required global denominator bound remained open.

**Last recorded action.** At 20:30:53 an attempt to write a note about this Selmer calculation returned `aborted before dispatch`. The turn failed seven seconds later. The source record later contains a longer note on this topic. The attempted text and the surviving file have different lengths, so this review cannot certify a verbatim recovery of the first draft.

### 2 · 20:40:46 to 20:50:02 · From two Mellin coefficients to heights

**Question.** Could the combination of 971 and 1553 identify $A/\Omega$ with the real regulator of 389a1, independently of the OpenAI comparison? Here $A=L''(E,1)/2$.

**Progress.** A completed response at 20:40:27 reported the recovery of $A/\Omega$. At 20:44:22 the session reported a second result. The quadratic part of a joint winding calculation agreed modulo 97 with a scaled determinant of two height matrices. This included the mixed coefficient, which neither prime alone could determine. [The calculation](conductor-389.md#the-two-primes) takes place in a finite field. The equality over the reals was still missing.

**Last recorded action.** Attempts to save the note at 20:49:18 and 20:49:46 both returned `aborted before dispatch`. The turn failed at 20:50:02. The later retry preserved the second version exactly.

### 3 · 21:42:53 to 21:44:46 · Recovery and the remaining comparison

**Immediate request.** This turn began as a request for a short status report about modular time, independent review and any missing work. The session reported at 21:43:07 that the mixed term was checked and the real comparison remained open.

**Actions and limits.** The agent also attempted file edits, beyond that reporting request. At 21:43:44 it successfully restored the [3,773-byte working note](checks/recovered-note.txt). A further draft explored whether matching Euler factors and the action of a Hecke correspondence could carry the analytic coefficient to the arithmetic pairing. The draft itself still required a map establishing that identification.

At 21:44:28 the edit targeted `two_level_height-comparison.md` instead of `two-level-height-comparison.md`. That operation failed with a missing-file error. The separate `invalid_prompt` event followed at 21:44:46. No successful application of that additional edit is asserted here.

### What can be checked independently?

The text submitted at 20:49:46, the retry at 21:43:44 and the recovered file all yielded this SHA-256 digest when the file payload was compared byte for byte.

~~~text
789054cfda7a08e97e1fe2583101adf89cc2d21b362d8483d3cac1af23305897
~~~

Readers can hash the included file and rerun the finite calculation. The chronology and the comparisons against the attempted writes rely on the local session record. The original conversation remains private. The recovered note is preserved as plain text, including references to its original working directory structure. [The English mathematical account](conductor-389.md) supplies the relevant derivation and working links.

## Evidence and limits

The two BSD ZIPs on Zenodo contain 10 and 3 Python files respectively for conductor 389 and the Gaussian reconstruction, with zero Lean files in either archive. The separate [pendulum release v0.5](https://doi.org/10.5281/zenodo.25757383) is dated 29 December and concerns the Riemann hypothesis. Its Lean development has a different target.

The inventory below uses the main session’s complete source responses. For each file, the recorded blob identifier matched the Git tree at [`0364b3e`](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15), and the decoded response matched the corresponding file byte for byte. Times come from the local response events. These observations establish receipt in the working context. They do not establish local persistence at that time, execution of a checker or authorship. Searches of the main conversation and its three associated agent sessions found no `Three89`, `via_quotient` or `valueE` reference specific to this result. The inventory excludes partial page extracts and inherited duplicate messages.

## The 22 complete files

**Full file list** · Paths are relative to `lean/OAI/NumberTheory/` in `openai/math`.

| Received | Lean source | Git blob ID |
|---|---|---|
| 16:01:11 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Finish.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Finish.lean) | `2b780ebbf3b260f46d93d47d0a9cfd7528197a78` |
| 16:01:11 | [EllipticCurve/BSD/MinimalEquation.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/EllipticCurve/BSD/MinimalEquation.lean) | `49828b1e9871925bbe6e785fe4a1fbf4de720889` |
| 16:01:17 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Supported.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Supported.lean) | `2c40c9ac55354c5d8799f946f753d2cbc425c3e7` |
| 16:01:17 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Signed.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Signed.lean) | `b708c25265587905ba56f290051ffa981dd8aea2` |
| 16:01:22 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Relative.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Relative.lean) | `6d7c09949b499dcd3c815dee8cc7737f0bd80ac6` |
| 16:01:22 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Ratio.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Ratio.lean) | `eca3271ff7ca059b4c0a6096d1d466a81be00131` |
| 16:01:22 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Calibration.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Calibration.lean) | `75f4c44b1dd20475963fed99600e8f8c08b2038d` |
| 16:01:27 | [BirchSwinnertonDyer/BSD/P6/Interpolation/PairLaw.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/PairLaw.lean) | `d2703d9cba1d4594b1cea2fd16e63c6ffe4af877` |
| 16:01:27 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Pair.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Pair.lean) | `1a5cbf150995dad02475b520c6eb61243b8748e3` |
| 16:01:27 | [BirchSwinnertonDyer/BSD/P6/Interpolation/RankZero.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/RankZero.lean) | `f5027d640ae22beeb057921bfee5a8af734d9cf8` |
| 16:01:40 | [BirchSwinnertonDyer/BSD/P6/Interpolation/Uniform.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/Uniform.lean) | `1360cb0ad2acc532e7af44bb77c8d8060c6b588c` |
| 16:01:47 | [BirchSwinnertonDyer/BSD/P6/Interpolation/RelativeSamples.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Interpolation/RelativeSamples.lean) | `07ae2c2584cc09ea9c7644c17a28374507465795` |
| 16:01:47 | [BirchSwinnertonDyer/BSD/P6/Prim/Main.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Prim/Main.lean) | `bc688e5bae106619fdbd6259007420b3accd3e16` |
| 16:01:47 | [BirchSwinnertonDyer/BSD/P4/Basin/Chosen.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P4/Basin/Chosen.lean) | `2dd94eea54d7540600f2c078c593bec12c28a61d` |
| 16:01:47 | [BirchSwinnertonDyer/BSD/P6/Star/Family.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Star/Family.lean) | `32f12e9449529bbfc42d38bc41b0b65fc8ae7188` |
| 16:03:14 | [BirchSwinnertonDyer/BSD/P6/Star/Coupled.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Star/Coupled.lean) | `1e482c29c163827b099ea574f922c88a0485dcfb` |
| 16:03:14 | [BirchSwinnertonDyer/BSD/Common/EC/PeerActual.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/Common/EC/PeerActual.lean) | `118707e556c4cdaf02ac0cf2bcad5cb89b6de90a` |
| 16:03:14 | [BirchSwinnertonDyer/BSD/Common/EC/Pos.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/Common/EC/Pos.lean) | `40ed473597e1f939913142a1a7db3ee888a6afa7` |
| 16:03:14 | [BirchSwinnertonDyer/BSD/Common/RelativeFinite.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/Common/RelativeFinite.lean) | `7aa95715024aa16da9b4658c843841f94618cebd` |
| 16:04:00 | [BirchSwinnertonDyer/BSD/Common/EC/Peer.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/Common/EC/Peer.lean) | `b1f19f024e1340850c6a1af1b3c874c1d1d8b4bb` |
| 16:04:00 | [BirchSwinnertonDyer/BSD/P6/Five/Recheck.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Five/Recheck.lean) | `4360287da72636a0b0af3e63e6efa1d203463cee` |
| 16:04:00 | [BirchSwinnertonDyer/BSD/P6/CAL/Zero.lean](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/CAL/Zero.lean) | `47f08777f2f6d19e5859a985d2aa567a6e1395d5` |
