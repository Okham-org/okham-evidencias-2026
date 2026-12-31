# What had OKHAM recorded by 03:19:56?

**The shared index in OKHAM memory queries and the p-adic Schanuel preprint**  
Events of December 12, 2026 · Madrid (CET, UTC+1) · Review dated December 31, 2026

[Archive home](../../README.md) · [Full chronology](../../HISTORY.md#chronology) · [22 events in CSV](events.csv) · [Query replay](replay.py) · [Recorded output](replay-output.txt)

By the time shown in the p-adic Schanuel PDF, the local OKHAM records already contained **a working intersection of indexed sets and a proposal to represent memory as a cube**. The first saved bitmap and cube results identified in this sequence carry later timestamps. The evidence supports a precise mathematical comparison at the level of one operation.

**The common operation is agreement on an identifier.** A room test and a component test must succeed on the same record. A diagonal tensor expresses this condition exactly. That mathematical translation is retrospective. The [November tensor paper](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L15-L41) had already described the shared index before the December session.

| Question | Finding | Check |
|---|---|---|
| Did the phase 1–2 query work? | The replay matches all 18 archived page counts and digests across three distinct input sizes. | [Run the replay](#reproduce-the-query-results) |
| Was the cube already tested at 03:19:56? | The proposal carries an earlier timestamp than the PDF. The known cube report carries a later file time of 04:31:49. | [Compare the records](#the-overnight-record) |
| Why do three dates appear for one paper? | The title page says December 9, the edition says December 11 and both PDF fields say December 12. | [Inspect the source](#three-dates-for-one-preprint) |
| Does this establish priority or access? | No. The clocks, the mathematics and the available records cannot establish a direction of influence. | [Scope](#what-can-be-concluded) |

## Three dates for one preprint

This review concerns [*The p-adic Schanuel conjecture*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/paper.pdf). A **separate** paper on the ordinary Schanuel conjecture in the same [12-paper release](../../docs/11_december_12_latex_pdf_dates.csv) has a PDF timestamp of 08:36:32 CET.

| Evidence | Value | How to verify it |
|---|---|---|
| Printed date | **December 9, 2026** | [TeX lines 164–181](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L164-L181) define `\editiondate` on line 164 and print it on line 169. The standard `\date{}` on line 181 is empty. See also [page 1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/paper.pdf#page=1). |
| Edition | **December 11, 2026** | The [release directory](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/) labels this edition. |
| PDF creation and modification | **December 12, 2026, 02:19:56 UTC** | Both fields read `D:20261212021956Z`. Madrid was one hour ahead, giving **03:19:56 CET**. Git PDF blob `380ec1fd46698beacea111b9f546f23268619d61`. |
| Merge into the public main branch | **December 12, 2026, 18:28:30 CET** | [GitHub PR #8](https://github.com/openai/math/pull/8) records the opening and merge. The [source commit](https://github.com/openai/math/commit/2c4c41bc28c6b9ea621a8ca587988cfff55c269c) carries an earlier Git author date. |

**Correction to this archive.** The [previous 12-row table](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/HISTORY.md#L34) reported the empty standard field and missed the printed macro. The corrected table has seven December 9 dates, one December 8 date, three December 11 dates and one empty field for the Dedekind zeta manuscript. The larger audit already counted the printed date correctly. Of 795 manuscripts, 774 had an identifiable cover date, 766 agreed with the edition and eight differed. The [original offline package](https://github.com/Okham-org/okham-evidencias-2026/raw/18b24f2a907ef2df442823094e9f66d01acba53a/docs/openai-math-dates-0364b3e.zip) remains available.

## The overnight record

**Earlier implementation evidence.** The [November review](../november/) traces shared-ID filtering to a local file dated November 10. Two November versions reproduced the later query output in a December 31 test. The December 12 file time below dates a benchmark report. It gives no date for the first use of the operation. [Combined chronology](../../docs/okham-timeline.csv)

Overnight on December 11–12, OKHAM moved from symbol indexes and inverse links to candidate rules and ordered views. By 01:54 on December 12 a prototype had matched 2,000 synthetic pages after changes to the records. The [broader history](../../HISTORY.md#chronology) describes those tests.

**Reading the times.** Every row below is on December 12. Local session entries are paraphrases from the main session and a related conversation. File times refer to last modification on the original machine. Links on those rows verify archived content. A Git checkout does not preserve the original modification time. The transcripts and the private runtime are outside this release. The [CSV](events.csv) also includes the November merge. A blank reference identifies a local observation without a public source file.

| Madrid | UTC | Source | Recorded event |
|---|---|---|---|
| 02:31:48.369 | 01:31:48.369 | OKHAM file time | The local search module contains intersect_postings, which intersects lists of record IDs. |
| 02:45:44.842 | 01:45:44.842 | OKHAM source request | The request contains direct_intersection with four tests on a common ID and an exclusion for superseded records. |
| 02:49:08.882 | 01:49:08.882 | [OKHAM file time](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/evidence/december-12/memory-phase-1-2-results.json) | The saved phase 1–2 report contains the Python and Go page counts and digests. |
| 02:49:36.631 | 01:49:36.631 | OKHAM user proposal | The user proposes a memory cube for inspecting many states together in a side conversation. |
| 02:50:21.976 | 01:50:21.976 | OKHAM assistant example | The assistant illustrates three aligned binary arrays combined by pointwise AND. |
| 02:50:41.944 | 01:50:41.944 | OKHAM user proposal | The user proposes representing a concept by a pattern and combining patterns by superposition. |
| 02:53:55 | 01:53:55 | OKHAM session | The side discussion enters the main session. |
| 03:09:47 | 02:09:47 | OKHAM user proposal | The user suggests that projecting two premises in different directions might reveal different relations. |
| 03:12:14 | 02:12:14 | OKHAM user proposal | The user describes a question as a projection direction, reasoning as a transformation and the answer as a pattern. |
| 03:14:51 | 02:14:51 | OKHAM assistant report | The assistant reports recording the projection proposal in the phase 2.5 plan. |
| 03:17:41 | 02:17:41 | OKHAM user request | The user asks to add an OWL experiment to the plan and start adaptive bitmaps. |
| 03:19:54.940 | 02:19:54.940 | OKHAM operation request | A registration request lists commonBlocks and appendIntersection among the proposed operations. |
| **03:19:56** | 02:19:56 | [OpenAI PDF metadata](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/paper.pdf) | **The p-adic Schanuel PDF records the same second in CreationDate and ModDate.** |
| 03:19:57.662 | 02:19:57.662 | OKHAM operation response | The response to the registration request appears in the session record. |
| 03:23:53 | 02:23:53 | [OKHAM file time](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/evidence/december-12/memory-bitmap-results.json) | The adaptive bitmap benchmark report contains results. |
| 04:31:49 | 03:31:49 | [OKHAM file time](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/evidence/december-12/cube-results.json) | The separate 64 × 64 × 64 Boolean relation-cube report contains results. |
| 06:35:26 | 05:35:26 | [OKHAM file time](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/evidence/december-12/shared-views-0635.json) | The shared-view report tests overlapping views of a 24-cell with a common point ID. |
| 08:36:29 | 07:36:29 | [OpenAI PDF metadata](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) | The Arithmetic Tensor Geometry PDF records its creation time. |
| 17:59:06 | 16:59:06 | [Git author date](https://github.com/openai/math/commit/2c4c41bc28c6b9ea621a8ca587988cfff55c269c) | The source commit of PR #8 includes both manuscripts. |
| 18:24:12 | 17:24:12 | [GitHub PR opened](https://github.com/openai/math/pull/8) | PR #8 opens with twelve manuscripts. |
| 18:28:30 | 17:28:30 | [GitHub merge](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) | PR #8 merges into main. |

**The three entries around 03:19:56 warrant particular care.** On the displayed clocks the request is 1.060 seconds earlier and its response is 1.662 seconds later. The PDF stores whole seconds. There is no independent measurement of the clock offset between systems. The request documents a proposed registration. The first saved adaptive bitmap results in this sequence carry a file time **3 minutes 57 seconds later** than the PDF reading.

The earlier phase 1–2 report precedes the PDF reading by about **30 minutes 47 seconds**. The cube proposal precedes it by about **30 minutes 19 seconds**. The [cube benchmark](../../evidence/december-12/cube-results.json) follows it by **1 hour 11 minutes 53 seconds**. Those intervals compare clock readings. They do not measure development time.

## Why Arithmetic Tensor Geometry matters here

The p-adic manuscript [explicitly invokes arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L727-L740) for measurements of filtrations and a Gaussian cut formula in a change of radix. Its [bibliography](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L13644-L13647) identifies the ATG preprint. The [ATG PDF](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) records a time **5 hours 16 minutes 33 seconds later** than the p-adic PDF. A citation can refer to an earlier draft of a work whose distributed PDF was generated later. The order of these two timestamps cannot date the underlying mathematics.

There is also a prior public reference. The November 24 edition of the Euclidean tensor paper [defines a diagonal tensor](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L15-L41). GitHub records the [merge of PR #6](https://github.com/openai/math/pull/6) on **November 25 at 01:18:48 CET**. This earlier example matters when assessing how distinctive the shared index is.

## One operation in two mathematical languages

The [p-adic manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L4113-L4122) places one basis index at every position of a shared label. With $N$ labels and $r$ positions, write the resulting diagonal tensor as

$$
\Delta_r(N)=\sum_{i=1}^{N} e_i^{\otimes r}.
$$

In the OKHAM query, let $k_i,s_i,t_i,c_i,u_i$ be the indicators for the requested kind, active status, room, component and superseded status of record $i$. Regard each list of indicators as the values of a linear form on the basis. Counting the selected records gives

$$
\Delta_5(N)(k,s,t,c,1-u)=\sum_{i=1}^{N}k_i s_i t_i c_i(1-u_i).
$$

**Proof.** Each summand evaluates all five forms on the same basis vector. Its product is one exactly when that record passes the four inclusion tests and is not marked superseded. The sum counts each surviving record once. The common index rules out combining the room of one record with the component of another. Sorting and pagination come afterwards.

### A concrete check

In the initial 1,000-row fixture all entries are current notes. The IDs run from 0 to 999. Room 1 requires $i\equiv1\pmod{96}$, component 1 requires $i\equiv1\pmod{7}$, and active status excludes multiples of 13. The first two constraints give $i\equiv1\pmod{672}$.

| ID | Room 1 | Component 1 | Active | Keep |
|---:|:---:|:---:|:---:|:---:|
| 1 | Yes | Yes | Yes | **Yes** |
| 8 | No | Yes | Yes | No |
| 97 | Yes | No | Yes | No |
| 673 | Yes | Yes | Yes | **Yes** |

The initial answer has exactly two IDs, **673 and 1**, in descending update order. The query need never materialize a tensor. Set intersection computes this operation directly. The fixture keeps kind and supersession constant, so it only exercises three varying tests.

The side conversation also considered three binary arrays on the same grid. Keep one leg of a four-position diagonal tensor free and the result is the whole array $R_i=A_i B_i C_i$. Summing it gives a count. This explains the pointwise AND example. A general projection between different coordinate systems or a rule about the meaning of a concept requires further structure.

## Reproduce the query results

Run from the root of this repository with Python 3.14 and the standard library. The recorded replay used Python 3.14.4.

```sh
sha256sum -c evidence/SHA256SUMS
sha256sum -c timeline/schanuel/SHA256SUMS
python3 -B timeline/schanuel/replay.py
```

The [script](replay.py) checks the SHA-256 of the [archived JSON](../../evidence/december-12/memory-phase-1-2-results.json), reconstructs the synthetic records and updates, then serializes each page's total count and ordered ID/revision pairs. It compares each reconstructed stream's SHA-256 and page count with every corresponding Python and Go entry. The [expected output](replay-output.txt) includes the complete digests.

| Rows | Initial room 1 and component 1 hits | Pages per run | Matching archived entries |
|---:|---:|---:|---:|
| 1,000 | 2 | 7,261 | 3 Python + 3 Go |
| 10,000 | 14 | 7,261 | 3 Python + 3 Go |
| 50,000 | 70 | 7,261 | 3 Python + 3 Go |

The 7,261 pages comprise 97 initial queries, six batches of 1,000 queries and two update passes of 97 rooms × three views × two offsets. There are **three distinct deterministic streams** repeated three times in each implementation. This checks output consistency. It cannot verify the historical timings, the time of first execution or the complete behavior of the original engines.

## What can be concluded

The common-index identity is exact. The local record also distinguishes a geometric proposal from the later benchmarks. Nothing in that identity supplies the [arithmetic estimates](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L4164-L4175) or settles the [p-adic statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L185-L197) about algebraic independence of arguments and their p-adic exponentials. No shared source code, access to a private session, priority claim, date falsification or causal relationship follows from this comparison.

[Back to the archive](../../README.md) · [Date audit](https://okham-org.github.io/okham-evidencias-2026/#december-12-pdfs) · [Original experiment provenance](../../evidence/PROVENANCE.md)
