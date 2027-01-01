# OKHAM and OpenAI publication chronology

[Mathematical audit](riemann-bsd/mathematical-audit/) · [December 31 comparison](riemann-bsd/december-31/) · [GitHub event times](riemann-bsd/december-31/results/activity.json) · [OKHAM research downloads](riemann-bsd/december-31/#okham-research-and-downloads)

The chronology begins with an indexed lookup on November 10, 2026. On December 12, OKHAM tested how overlapping views of a 24-cell could share one value per point. This archive compares these operations with OpenAI's November Euclidean tensor paper and December *Arithmetic Tensor Geometry* (ATG) preprint. [English X thread](timeline/okham-atg-x-thread-en.txt) · [Full chronology](#chronology)

[Archive home](README.md) · [Lean and BSD](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html) · [November evidence](timeline/november/) · [All 117 entries](docs/okham-timeline.csv) · [P-adic Schanuel timeline and replay](timeline/schanuel/) · [Mathematical correspondences](#mathematical-correspondences) · [Original files](evidence/PROVENANCE.md)

## From the November code to the December tests

On December 31 a retrospective check ran the November 11 local version and the November 22 version against the December 12 inputs. Each produced the expected initial answers in **291 cases**, then reproduced **three complete query streams**. The [November report](timeline/november/) distinguishes the original dates from this later test and documents two exclusion controls. [Jump to November 10](#chronology) · [Check the recorded output](timeline/november/recorded-output.txt)

## December 12 timestamps

**Two different PDF times matter here.** The [p-adic Schanuel manuscript](timeline/schanuel/) records **03:19:56 CET**. It already cites the ATG paper. The separate **ATG PDF** records **08:36:29 CET**. The first is the reference for the earlier memory queries. The second is the reference for the shared-view report below.

Both intervals start at the last modification of OKHAM's shared-view report. The ATG PDF records a creation time **2 hours and 1 minute** later. OpenAI merged the paper into `main` **11 hours and 53 minutes** after the report. The [X thread](timeline/okham-atg-x-thread-en.txt) rounds these intervals to the minute. The table retains the seconds.

| Record | UTC | CET (UTC+1) | Elapsed from the report |
|---|---|---|---|
| [OKHAM shared-view report](evidence/december-12/shared-views-0635.json) · last modification | 05:35:26 | **06:35:26** | Start |
| [ATG PDF](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) · creation time in the file metadata | 07:36:29 | **08:36:29** | **2 h 1 min 3 s** |
| [OpenAI pull request #8](https://github.com/openai/math/pull/8) · [merge into `main`](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) | 17:28:30 | **18:28:30** | **11 h 53 min 4 s** |

The [LaTeX source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L32) dates the manuscript December 9. The [repository entry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) labels it the December 11 edition. The PDF's `CreationDate` and `ModDate` fields both read `D:20261212073629Z`. These timestamps describe the file and its release. They cannot establish when the mathematics was developed or which drafts preceded this edition.

The pull request contained [one commit](https://github.com/openai/math/commit/2c4c41bc28c6b9ea621a8ca587988cfff55c269c), dated 17:59:06 CET. GitHub records the pull request opening at 18:24:12 CET and merging at 18:28:30 CET. [Comparing the commit with the merge](https://github.com/openai/math/compare/2c4c41bc28c6b9ea621a8ca587988cfff55c269c...0a7d702ba75db81ba09de7600adeefcd637588c1) shows no file changes. The PDF and LaTeX source match byte for byte.

## December 12 release · LaTeX dates and PDF metadata

The PR added 12 manuscripts. No LaTeX compilation log (.log, .fls, .fdb_latexmk, .aux, or .blg) was found in the changes or in the manuscript directories at the merge snapshot. The recorded GitHub check is a lock check. PDF metadata records a generation timestamp, but the exact time LaTeX ran remains unverified. [PR #8](https://github.com/openai/math/pull/8) · [Merge snapshot](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) · [GitHub check](https://github.com/openai/math/actions/runs/49003524850/job/150725613757)

Ten PDFs record December 12 in their metadata. Seven share the same pdfTeX version and fall within 08:36:29–08:36:32 CET. The other three dated PDFs fall at 03:19:56, 15:21:32, and 15:21:34 CET. Two PDFs lack both timestamp fields. [Download the CSV](docs/11_december_12_latex_pdf_dates.csv)

| Manuscript | LaTeX date | Edition | PDF CreationDate | PDF ModDate | Creation in CET |
|---|---|---|---|---|---|
| [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L31) | 2026-12-11 | `D:20261212073629Z` | `D:20261212073629Z` | 2026-12-12 08:36:29 |
| [Algebraic independence of odd zeta values](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L54) | 2026-12-11 | `D:20261212073631Z` | `D:20261212073631Z` | 2026-12-12 08:36:31 |
| [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L32) | 2026-12-11 | `D:20261212073629Z` | `D:20261212073629Z` | 2026-12-12 08:36:29 |
| [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L32) | 2026-12-11 | `D:20261212073631Z` | `D:20261212073631Z` | 2026-12-12 08:36:31 |
| [Schanuels conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L62) | 2026-12-11 | `D:20261212073632Z` | `D:20261212073632Z` | 2026-12-12 08:36:32 |
| [The Mumford Tate conjecture for abelian varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026/build/main.tex#L51) | 2026-12-11 | `D:20261212073631Z` | `D:20261212073631Z` | 2026-12-12 08:36:31 |
| [The conjectures of Leopoldt and Gross Kuzmin](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) | [2026-12-08](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L23) | 2026-12-11 | `D:20261212073631Z` | `D:20261212073631Z` | 2026-12-12 08:36:31 |
| [The p-adic Schanuel conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/paper.pdf) | [2026-12-09](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L164-L181) | 2026-12-11 | `D:20261212021956Z` | `D:20261212021956Z` | 2026-12-12 03:19:56 |
| [Effective Zilber Pink for mixed Shimura varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) | [2026-12-11](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L154) | 2026-12-11 | `D:20261212062132-08'00'` | `D:20261212062132-08'00'` | 2026-12-12 15:21:32 |
| [The abc conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | [2026-12-11](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L51) | 2026-12-11 | `Absent` | `Absent` | Absent |
| [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) | [Empty date field](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex) | 2026-12-11 | `D:20261212062134-08'00'` | `D:20261212062134-08'00'` | 2026-12-12 15:21:34 |
| [Vojtas conjecture and strong Bombieri Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) | [2026-12-11](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L125) | 2026-12-11 | `Absent` | `Absent` | Absent |

**Correction.** In the [earlier table](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/HISTORY.md#L34), the p-adic Schanuel row overlooked the printed `\editiondate` because the ordinary `\date{}` field was empty. The title page reads **December 9**. The [full audit](timeline/schanuel/#three-dates-for-one-preprint) explains why the aggregate count of eight cover differences is unchanged.

## What OKHAM tested

OKHAM moved from rules over records to rules over coordinates, regions, and neighboring cells. On December 12, it stacked 64 binary relations into a cube, evaluated masked selections and compositions, queried 262,144 coordinates, and projected sets through the 24-cell's face adjacency. The shared-view experiment compared reading a single stored value per point with maintaining copies in each view. [Boolean cube](evidence/december-12/cube-results.json) · [Spatial query](evidence/december-12/hypercube-results.json) · [24-cell projection](evidence/december-12/hypercube-cell24.json) · [Shared views](evidence/december-12/shared-views-0635.json)

OpenAI's November 24 paper used diagonal tensors to model shared indices and assigned a cost based on their geometric placement. ATG extends the analysis to arithmetic approximation. OKHAM measured the time required to read and update overlapping views. [November paper, §1](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=1) · [December paper, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3)

## Mathematical correspondences

The [January 1 audit](riemann-bsd/mathematical-audit/) separates the dates of the public supplement, the OpenAI release and the first located local statement of the common filter identity. It checks the regulator, Hankel operators and curvature profiles in Lean. It also gives [two arrangements with the same shared-view counts](riemann-bsd/mathematical-audit/#shared-views-and-tensor-rank) but different minimum cut ranks. That calculation applies a new assumption to the December measurements.

| Correspondence | What matches exactly | How much does it tell us? |
|---|---|---|
| **Lowest bits and congruence** | Two unsigned integers agree in their lowest $q$ bits exactly when they are congruent modulo $2^q$. OKHAM uses a mask to test agreement on known positions. OpenAI uses divisibility to specify one term in a tensor approximation error. | **An elementary identity.** The lowest bits encode the remainder on division by $2^q$, so the match is forced once those positions are chosen. [OpenAI, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3) |
| **Boolean neighbor union** | The 05:55 CET report describes a projection on the 24-cell. A cell is marked if any of its eight face neighbors is selected. | Copy each input bit to its neighbors and OR the incoming bits. The resulting circuit reproduces the projection for all 16,777,216 input masks. This construction applies the general circuit elements in ATG §9.1 to OKHAM's adjacency map. [OKHAM samples](evidence/december-12/hypercube-cell24.json) · [ATG, §9.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=35) |
| **Shared views and a diagonal tensor** | In one snapshot, twelve views of the same bit admit exactly two patterns, twelve zeros or twelve ones. They index the only nonzero entries of a binary diagonal tensor with twelve indices. The same description extends to the view map with one equality constraint per shared address. | OKHAM reads from a shared address to keep views consistent. ATG studies the geometric cost of reproducing a shared index. [OKHAM's December 12 evidence](#the-shared-view-experiment) · [Later E4.2 evidence](evidence/december-13-e42/) · [ATG, §1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2) |

These correspondences specify which bit patterns agree and which outputs a circuit must reproduce. Comparing the geometric wire cost in ATG with execution time in OKHAM would require a model relating the two measures.

<a id="shared-points-before-the-preprint"></a>

### The shared-view experiment

The [06:35:26 CET report](#december-12-timestamps), *Sparse point indexing and three square sections in a 24-cell*, describes **4,608 appearances across 72 planes for 2,760 distinct coordinates**. Twenty-four points appear in twelve planes each. The sparse control gathers from canonical packed values through the coordinate map. Other variants maintain separate view words and update each appearance. The report records verification of the alias map and **3,360 matched updates and 61,931,520 bit-position comparisons**.

The **06:43 CET** follow-up reuses the same shared points and compares canonical reads, maintained views, and selective caching. E4.2 on December 13 tests another implementation in which compiled aliases access the same packed bits inside the solver, with private changes for each branch.

The repository includes extracts from the [06:35 shared-view results](evidence/december-12/shared-views-0635.json) and the [06:43 caching follow-up](evidence/december-12/shared-views-0643.json). They retain archived measurements and derived incidence totals while omitting internal coordinate and address mappings. The SHA-256 checksums identify the original files.

| Archived source | SHA-256 |
|---|---|
| Shared-point report | `b45de218d46015d01fea02807426be9a200c6ad22aacc4b5e3166dddb692d17d` |
| Shared-point raw results | `16aeb30719a83ff7d27bb5e2c2c27d5c49bab9030fb9f9f4623ac8e24d599524` |
| Canonical reads and caching follow-up | `a2ce645777c8dfbebad1de260712048a45cea05b239cba69e2e4eec62fdd5d86` |

## Replay verification

- The functional test suites for memory indexing, state-machine rules, typed projections, cube operations, reconstruction, and spatial queries passed with the private runtime. The archived checksum matches the original 24-cell test source. The replay covered exhaustive projection, reads with their controls, and midpoints.
- The E4.2 report was regenerated byte for byte from the original runs using the archived verifier. Audits R, D, and F were also rerun using a rebuilt private executable. Response fingerprints matched for 414,594 Sudoku puzzles and 65,536 shift assignments. All R counters matched. One auxiliary counter differed in D and F. The rebuilt executable has a different checksum from the original, which is missing from its recorded location. The six historical timing rounds were retained as recorded.
- The [public-facing verifier](verify-e42.py) checks the saved measurements and response fingerprints without executing the private runtime.

## Chronology

All dates are in 2026. Times in this chronology use CET (UTC+1). The early OKHAM report times on December 12 are file modification times. Other entries identify executions, session messages, record updates and publication events. The [timestamp table](#december-12-timestamps) gives the source and UTC equivalent for each interval endpoint.

### Before the spatial experiments

[November report and methods](timeline/november/) · [Evidence guide](timeline/november/#what-the-dates-establish) · [November events and public timestamps](timeline/november/events.csv) · [Interactive timeline](https://okham-org.github.io/okham-evidencias-2026/#okham-timeline)

The November OKHAM entries summarize local observations by date. Public GitHub and PDF times are shown separately. The full [combined CSV](docs/okham-timeline.csv) preserves date-only entries and ranges without inventing a time of day.

| Date and time in Madrid | Source | Work and evidence |
|---|---|---|
| **Nov 10** | OKHAM local file | An early search intersects kind, state and tag sets on a record ID and excludes superseded records by default. [S10, Q10, T10](timeline/november/#november-1018--which-records-belong-together) |
| Nov 10 | OKHAM service report and test code | An installed-service report records two text searches, an exact lookup and an all-terms control. A later test definition covers component changes and reopening. |
| **Nov 11** | OKHAM local file | The search method supports all filters used in the later example. Its text matches the method in the November 22 version. The whole files differ. [Method comparison](timeline/november/#november-1018--which-records-belong-together) |
| Nov 18 | OKHAM Docs pilot | The catalogue distinguishes sources with similar edition data. The isolated check covers 14 entries and 28 blobs. |
| Nov 22 | OKHAM plan memory | Four completed runs of the same question produce 48. A stricter rule then declines to store two correct but unnecessarily long plans. [Plans and controls](timeline/november/#november-22--what-could-be-reused) |
| Nov 22 | OKHAM sample report | No confirmed answer was delivered in the 20-problem control. Nine cases were rejected, eight unconfirmed and three failed technically. |
| Nov 22 | OKHAM identity work | The team distinguishes projects, tasks, agents and execution attempts. Tests cover identity and revision changes. A full cross-client check remains open. |
| **Nov 22** | OKHAM version history | Two dates in the November report agree on the implementation date. They do not establish public availability. |
| Nov 22 | OKHAM discussion and packaging | The OKHAM Memory proposal covers documentation. The Linux pilot package carries the same search module as the November 22 implementation. |
| Nov 23 | Local records | A separate least-squares visualization and two service shutdowns provide context only. No November 24 OKHAM development event was identified in the sources reviewed. |
| Nov 24 · 02:30:38 | OpenAI, GitHub | [PR #5](https://github.com/openai/math/pull/5) merges a paper discussing shared bits and wire costs. |
| **Nov 24 · 22:31:06** | OpenAI, PDF metadata | [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) records this time in both PDF fields. The [paper's geometric price](timeline/november/#where-the-mathematical-comparison-stops) adds a condition beyond equality of IDs. |
| Nov 25 · 01:04–01:18 | OpenAI, GitHub | The [source commit](https://github.com/openai/math/commit/92b516ef8e2abf66c3db7aa31438d3010bc7956f) carries 01:04:41. [PR #6](https://github.com/openai/math/pull/6) opens at 01:17:44 and merges at 01:18:48. |
| Dec 1 | **OKHAM** | OKHAM runs a state machine that queries native memory and a SPARQL source. A policy decides whether to continue, ask for more evidence, or stop. Thirteen runs of the final version were archived. |
| Dec 2–3 | **OKHAM** | OKHAM documents how contracts and remote operations extend the workflow, alongside Linux pilot tests and a technical reference. The date of the earliest spatial work in this interval remains open. |

### December 11 afternoon through early December 12 · From dependency lookup to execution

The dated transcript records the start of each discussion or work turn. The times below identify when these topics appear in that record. The original benchmark outputs from the overnight study are linked separately.

| Time (CET) | Who | Work and evidence |
|---|---|---|
| Dec 11 · 22:36–23:25 | **OKHAM** | OKHAM works on direct symbol and reference indexes, compact JSON projections, inverse links, incremental updates to the project tree, and paginated responses with a context budget. The session reports a median of 11.25 ms before and 0.91 ms after for ten repeated tree lookups on the measured inventory. |
| Dec 12 · 01:00–01:26 | **OKHAM** | OKHAM works on native batch queries, prefix search, incremental index changes, assisted repair of moved references, selective cache invalidation, and declarative indexes over schema and JSON paths. |
| Dec 12 · 01:27–01:50 | **OKHAM** | OKHAM tests key-based and inverse lookups and evaluates preselecting candidate transitions by state. On a static inventory, indexed candidate lookup preserves the results and reduces median latency from 253.55 µs to 91.05 µs. A temporary state-machine variant matches decisions in 105 synthetic scenarios and checks policy denial. The archived full-flow medians are 117.678 µs and 109.234 µs with simulated operations. [Original index output](evidence/december-11-12/reverse-index-benchmark.txt) · [Original state-machine output](evidence/december-11-12/state-machine-routing-benchmark.txt) |
| Dec 12 · 01:54 | **OKHAM** | OKHAM tests ordered views of stable record references. The prototype matches all 2,000 synthetic pages checked after insertions, deletions, and updates. [Original ordered-view output](evidence/december-11-12/ordered-reference-views-benchmark.txt) |

The sequence documents an engineering progression from retrieving the records affected by a change to preparing the candidate rules and transitions in advance. The earliest recovered dated bitmap benchmark in this sequence is the adaptive-posting experiment at 03:23 on December 12.

### December 12 · From bitmaps to spatial rules

| Time | Who | Work | Evidence |
|---|---|---|---|
| 02:45:44 | **OKHAM** | A source-writing request contains a filter over a shared record ID, with an exclusion for superseded entries. | [Session chronology](timeline/schanuel/#the-overnight-record) |
| 02:49:08 | **OKHAM** | OKHAM compares the phase 1–2 memory indexes in Go and Python on identical synthetic records, including intersection and update workloads. | [Original phase 1–2 runs](evidence/december-12/memory-phase-1-2-results.json) |
| 02:49:36–03:12:14 | **OKHAM** | A side conversation proposes a memory cube. The discussion moves to aligned binary arrays and directional projections. | [Proposals and examples](timeline/schanuel/#the-overnight-record) |
| 03:19:54.940 | **OKHAM** | A request lists bitmap operations to register. | [Session chronology](timeline/schanuel/#the-overnight-record) |
| **03:19:56** | **OpenAI** | Both PDF date fields of the p-adic Schanuel paper show this second. The local and PDF clocks have no verified synchronization. | [Three dates for one preprint](timeline/schanuel/#three-dates-for-one-preprint) |
| 03:19:57.662 | **OKHAM** | The registration response appears in the session. | [Event data](timeline/schanuel/events.csv) |
| 03:23:53 | **OKHAM** | OKHAM benchmarks adaptive bitmap postings over 65,536 positions against a copy of the earlier Go index. The archived results identify both source versions by checksum. | [Bitmap results](evidence/december-12/memory-bitmap-results.json) |
| 03:46 | **OKHAM** | OKHAM tests bitmap composition using the same input sets for each approach. | [Results](evidence/december-12/memory-chain-results.json) |
| 03:57 | **OKHAM** | OKHAM tests incremental updates after edits. Counts and output words were checked against full recomputation. | [Results](evidence/december-12/memory-delta-results.json) |
| 04:08 | **OKHAM** | OKHAM runs a state machine that selects confirmed, uncancelled bookings from 65,536 synthetic records. | [Results](evidence/december-12/bitmapflow-results.json) |
| 04:19 | **OKHAM** | OKHAM projects bookings to rooms and rooms to buildings using typed relations. Eight selected rooms reached four buildings. The reverse projection reached 32 rooms, including 24 without a matching booking in the original selection. | [Results](evidence/december-12/pattern-results.json) |
| 04:31:49 | **OKHAM** | OKHAM tests masked projections, composition, and incremental updates over a 64 × 64 × 64 Boolean cube. | [Results](evidence/december-12/cube-results.json) |
| 04:48 | **OKHAM** | OKHAM tests reconstruction under constraints, keeping known positions separate from their stored values. | [Results](evidence/december-12/reconstruct-results.json) |
| 05:04 | **OKHAM** | OKHAM tests hypotheses, parity, and parallel propagation on partially observed cubes. | [Results](evidence/december-12/reconstruct-hypotheses.json) |
| 05:19 | **OKHAM** | OKHAM evaluates a spatial rule that combines 16 sources over 262,144 coordinates. It uses OR within each group, AND across groups, and selective refinement of regions. | [Results](evidence/december-12/hypercube-results.json) |
| 05:36 | **OKHAM** | OKHAM uses octahedron faces to select octants for local recomputation. Queries, edits, and face combinations were checked against a scalar reference. | [Results](evidence/december-12/hypercube-octahedron.json) |
| 05:55 | **OKHAM** | OKHAM projects sets through the eight face neighbors of each cell in the 24-cell. The exhaustive test checks every 24-bit input mask on both the polytope and a degree-eight ring. | [Samples and verification](evidence/december-12/hypercube-cell24.json) |
| 06:24 | **OKHAM** | OKHAM tests selective 24-cell routing over 10,000 synthetic guards using scalar and packed controls. | Archived routing report |
| 06:35:26 | **OKHAM** | The report documents tests of intersecting views with shared point IDs and a read mode that gathers from canonical packed values. | [Shared-point report summary](#the-shared-view-experiment) |
| 06:43–06:55 | **OKHAM** | OKHAM compares canonical reads, maintained planes, and selective caching, and tests views for counting discrepancies. | [Follow-up report summary](#the-shared-view-experiment) |
| 08:36:29 | **OpenAI** | The ATG PDF records its creation time **2 h 1 min 3 s** after the shared-view report's modification time. | [PDF metadata and time conversion](#december-12-timestamps) |
| 14:27 | **OKHAM** | OKHAM tests an articulated simulation that responds to walk and run commands. Tests included pushes and eight stable transitions. | Archived experiment record |
| 17:59:06 | **OpenAI** | The pull request's single commit includes ATG and eleven other manuscripts. | [Commit 2c4c41b](https://github.com/openai/math/commit/2c4c41bc28c6b9ea621a8ca587988cfff55c269c) |
| 18:24:12 | **OpenAI** | OpenAI opens the pull request. | [Pull request #8](https://github.com/openai/math/pull/8) |
| 18:28:30 | **OpenAI** | OpenAI merges the pull request into `main`, **11 h 53 min 4 s** after the shared-view report's modification time. | [Merge 0a7d702](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) · [Release history](https://github.com/openai/math/blob/main/history.md#december-12-2026) |
| 20:12 | **OKHAM** | OKHAM projects eliminations for 729 Sudoku options onto shared points. It compares all views, a single owner, a linear control, and the reference solver. | Archived experiment record |
| 21:02 | **OKHAM** | OKHAM reports a 5.2% time reduction in a separate optimization experiment over 414,594 Sudoku puzzles, with the same response fingerprint. | Archived experiment record |

The index benchmarks precede the cube work. The phase 1–2 comparison is timestamped 02:49 on December 12, and the adaptive bitmap benchmark is timestamped 03:23. The earlier Go baseline confirms a preceding index implementation. The records identified here do not establish that the adaptive bitmap implementation was already running on December 11.

OKHAM was already computing with multidimensional Boolean relations on December 12. It stacked 64 binary relations into a rank-three array, projected masked selections, and composed relations. These operations have exact tensor formulations over Boolean operations. Bitmap indexes alone are evidence of set and index operations. The later corner-weight computation uses numerical tensor-product weights and is a distinct calculation.

The transition to spatial rules has three documented steps: typed projections between places at 04:19, rules over cube coordinates at 04:31, and hierarchical evaluation of regions at 05:19. The octahedron and 24-cell experiments followed.

### December 13–27 · Shared views and further experiments

| Date | Who | Work and evidence |
|---|---|---|
| Dec 13 | **OKHAM** | OKHAM tests reading with visible bits, a lexicon, and icons. OKHAM compares four spatial reference representations on 6,894 sentences. In E4.2, OKHAM compiles 512 points with multiple references so that different views read the same physical bits. [E4.2 report and runs](evidence/december-13-e42/) |
| Dec 14 | **OKHAM** | OKHAM runs a 3D water simulation with 100,000 points and 32 workers at 51 FPS in the archived test. |
| Dec 15 | **OKHAM** | OKHAM integrates 24-cell and octahedral views over shared cubes in the C1.6 profile. |
| Dec 16 | **OKHAM** | OKHAM records a numerical reference computation that combines corner values using tensor-product weights. This is the earliest recovered record that explicitly uses tensor terminology for a kernel operation. The Boolean array projections and compositions had already been tested on December 12. |
| Dec 17 | **OKHAM** | OKHAM documents a first ring of linked 24-cells alongside experiments with independent execution instances. |
| Dec 19–20 | **OKHAM** | OKHAM documents differential propagation in a visual atlas. OKHAM also tests addressing, trajectories, and compression. |
| Dec 21 | **OKHAM** | OKHAM compares spatial views, the congruence identity, and cache behavior. OKHAM also runs two test programs on an experimental 8-bit CPU. |
| Dec 21 | **OpenAI** | OpenAI presents GPT-Ada with demonstrations in robot control, GPU optimization, and RISC-V RTL design. [Announcement](https://openai.com/index/voyager/) |
| Dec 27 | **OKHAM** | OKHAM boots Linux in Verilator with an experimental RV64IMAC core. The experiment synthesizes the decoder and branch logic. |

### December 21–30 · Lean, BSD and the GL(n) release

[Interactive viewer](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html) · [Event data with UTC timestamps](docs/lean-events.csv) · [Methods and sources](riemann-bsd/lean-timeline.md) · [The common Hankel system](riemann-bsd/lean-timeline.md#the-hankel-system)

This table follows the mathematical work separately from the hardware and spatial experiments above. **OKHAM report** identifies a project account of a recorded event. The MIT logs, GitHub records and Zenodo creation times are external sources. All times in this table use Madrid time (UTC+1). Each L identifier links to a source or a public account of the event.

MIT had the GL(n) sources before the BSD session. GitHub recorded public visibility after the three warnings. The evidence establishes overlap in the use of Lean and a common linear system. It gives no cause for the warnings and establishes no transfer of work.

| Madrid | Event and source | Evidence | Observation |
|---|---|---|---|
| Dec 21 · 13:03:43.168 | [L01 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **Symmetry check in Lean.** Lean accepted a symmetry example in a terminal. OKHAM subsequently tested its software bridge to the checker. |
| Dec 22 · 12:42:11.701 | [L02 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **The Kernel invoked Lean.** OKHAM submitted a symmetry claim to Lean 4.37.1. The claim moved from pending to verified, and a second query retrieved that result. |
| Dec 27 · 08:10:01 | [L03 · OpenAI · BSD](https://github.com/openai/math/pull/11) | GitHub | **OpenAI merged PR 11.** The merged source includes Three89.valueE for the curve 389a1. The merge dates the source on the main branch. It cannot date discovery or the first Lean run. |
| Dec 27 · 16:43:27 | [L04 · OpenAI · BSD](https://math.mit.edu/~drew/full-bsd/record/build-b/timeline.txt) | MIT log | **MIT exported StrongBSD.** The first build produced a StrongBSD solution export for the general theorem. A later build applied two patches. This entry does not certify a separate build of Three89.Exact. |
| Dec 27 · 22:33:12.919 | [L05 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **OKHAM searched for a proof of RH.** The search exhausted 1,295 attempts. The Riemann hypothesis remained open in this run. |
| Dec 28 · 04:07:37 | [L06 · GL(n)](https://math.mit.edu/~drew/gln/record/build-gln3/final/timeline.txt) | MIT log | **MIT counted the GL(n) sources.** The machine counted 129,496 Lean source files. Sutherland reports five deletions before the second pass, all concerning documentation or diagnostics. He identifies the resulting sources with the GitHub commit. |
| Dec 28 · 04:10:23 | [L07 · GL(n)](https://math.mit.edu/~drew/gln/record/build-gln3/final/timeline.txt) | MIT log | **First gln build began.** The isolation checks had already run. The first pass included the Hankel recurrence module. |
| Dec 28 · 04:38:40.451 | [L08 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **OKHAM checked the pendulum at ¼.** The search used 24 lanes. Lean verified Metamaticas.QuarterControl. This tested one case, leaving both RH and BSD open in this investigation. |
| Dec 28 · 05:14:41.059 | [L09 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **The broader RH search remained open.** The composed run exhausted 652 attempts. |
| Dec 28 · 13:34:46 | [L10 · GL(n)](https://math.mit.edu/~drew/gln/record/build-gln3/build.log) | MIT log | **Upper bound for the Hankel module.** The first pass ended with errors elsewhere. Line 361689 already lists HankelRecurrences as Built. The second pass lists the same module as Replayed at line 348633. Neither line gives a completion time for the module. |
| Dec 28 · 15:31:01.097 | [L11 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/chronology.md) | OKHAM report | **The BSD session began.** The question concerned a pendulum approach to Birch and Swinnerton-Dyer. MIT had recorded its GL(n) source inventory about 11 hours and 23 minutes earlier. |
| Dec 28 · 16:01:11 | [L12 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/chronology.md) | OKHAM report | **The session received OpenAI source files.** By 16:04:00 Madrid time, tools had returned at least 22 complete Lean files, including Interpolation.Calibration. The inventory excludes Three89.Exact and Three89.Calibration. The session contains no recorded local build of the final identity. |
| Dec 28 · 17:19:34.681 | [L13 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#the-hankel-system) | OKHAM report | **An agent proposed a Hankel filter.** The proposal on successive differences named the Shanks transformation. The main session wrote the linear system 58 seconds later. |
| Dec 28 · 18:17:33 | [L14 · GL(n)](https://math.mit.edu/~drew/gln/record/build-gln3/final/timeline.txt) | MIT log | **Second GL(n) build finished.** MIT recorded exit code 0, zero errors and 942 panic diagnostics. Its report explains the diagnostics and the five lines deleted before this pass. |
| Dec 28 · 19:14:22 | [L15 · OpenAI · BSD](https://math.mit.edu/~drew/full-bsd/record/build-e/timeline.txt) | MIT log | **MIT applied the two StrongBSD patches.** The build log identifies both patches by name and digest. The new build started five minutes later. |
| Dec 28 · 19:49:57 | [L16 · GL(n)](https://math.mit.edu/~drew/gln/record/build-gln3/final/timeline.txt) | MIT log | **MIT exported Results.All.** The export of the gln solution completed before any of the three chat errors. Other checks continued later. |
| Dec 28 · 19:59:03 | [L17 · OKHAM · BSD](https://doi.org/10.5281/zenodo.25726753) | Zenodo | **Gaussian reconstruction record created.** The Zenodo creation field dates the record. Equation (15) contains the Hankel system. Equation (16) gives the filtered value. |
| Dec 28 · 20:13:43 | [L18 · OpenAI · BSD](https://math.mit.edu/~drew/full-bsd/record/build-e/timeline.txt) | MIT log | **MIT exported the patched StrongBSD solution.** This second export completed about 17 minutes before the first chat error. The first export had been made the previous day. |
| Dec 28 · 20:27:34 | [L19 · OKHAM · BSD](https://doi.org/10.5281/zenodo.25727719) | Zenodo | **The 389a1 record was created.** Second Zenodo creation timestamp. The independent real regulator identity remained open in the OKHAM investigation. |
| Dec 28 · 20:29:18 | [L20 · GL(n)](https://math.mit.edu/~drew/gln/record/check-gln/timeline.txt) | MIT log | **One GL(n) comparator finished.** Results-con-leche-compare exited with code 0. Other checks had different outcomes and completion times. This event preceded the first chat warning by about 103 seconds. |
| Dec 28 · 20:31:00.788 | [L21 · Chat errors](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/checks/session-events.csv) | OKHAM report | **First invalid_prompt.** Turn 22 concerned the degree-97 coefficient and a proposed Selmer control. The turn ended without a final answer. |
| Dec 28 · 20:40:27 | [L22 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/chronology.md) | OKHAM report | **The chat returned another answer.** A separate user interruption preceded this reply. The answer reported recovery of the normalized coefficient and left the real regulator comparison open. |
| Dec 28 · 20:50:02.963 | [L23 · Chat errors](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/chronology.md) | OKHAM report | **Second invalid_prompt.** Turn 25 investigated whether the levels 971 and 1553 and a determinant comparison modulo 97 could establish the real regulator identity. |
| Dec 28 · 21:43:44 | [L24 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/checks/session-events.csv) | OKHAM report | **The note was saved on retry.** The same 3,773-byte payload was written successfully. A later file name error was a separate event. |
| Dec 28 · 21:44:46.950 | [L25 · Chat errors](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/chronology.md) | OKHAM report | **Third invalid_prompt.** Turn 26 resumed work on the mixed term, Hecke relations and Euler factors. None of the three errors identifies the internal trigger. |
| Dec 29 · 00:24:40.417 | [L26 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **Lean checked a four-theorem chain.** An experimental OKHAM search composed a pendulum argument with two external analytic theorems. A second Lean process checked the term for RiemannHypothesis. Both external results remained dependencies. |
| Dec 29 · 01:00:00 | [L27 · GL(n)](https://github.com/constantterm/gln/commit/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474) | GitHub | **Root commit timestamp.** Author and committer fields both show midnight UTC. These fields alone cannot establish when the repository became public. |
| Dec 29 · 05:36:50.163 | [L28 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **Records module checked.** The notebook work involved three overlapping agent sessions. Each time here records a separate Lean output. The logs do not establish simultaneous CPU execution. |
| Dec 29 · 05:37:29.449 | [L29 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **Algebra checked.** The agent collected Lean axiom reports for the algebra module. |
| Dec 29 · 05:37:36.251 | [L30 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **Calculus checked.** The calculus session returned axiom reports following an earlier correction. |
| Dec 29 · 07:10:22 | [L31 · GL(n)](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#github-visibility) | GitHub | **GitHub recorded public visibility.** The repository creation time and PublicEvent 25269611798 agree to the second. The latter records visibility. Neither field dates the original research. The public event feed rolls over. |
| Dec 30 · 04:47:58.654 | [L32 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/lean-timeline.md#okham-and-lean) | OKHAM report | **Memory connector test.** The MCP tools for Kernel inference and Lean checking were tested after the earlier native and experimental integrations. |

### December 31 · Replaying the November code

The [snapshot runner](timeline/november/run_snapshot.py) used the December fixture and two historical search implementations. The [November 11](timeline/november/initial-11.csv) and [November 22](timeline/november/initial-22.csv) tables each contain 291 synthetic observations. Both versions matched the three streams of 7,261 pages and the two exclusion controls. The 18 comparisons per version reuse the same nine Python/Go pairs. [Public verification and limitations](timeline/november/#reproduction)

### December 31 to January 1 · OKHAM’s 389a1 supplements and OpenAI’s update

The Git timestamps are 3 min 52 s apart. The recorded OKHAM push preceded OpenAI’s branch creation by 23 min 44 s and its merge by 25 min 38 s. The [complete comparison](riemann-bsd/december-31/) checks the contents against the December 27 release. [View these events](https://okham-org.github.io/okham-evidencias-2026/bsd-lean-gln-timeline.html#L33) · [Verify the intervals](riemann-bsd/december-31/activity.py)

| Madrid | Event and source | Evidence | Observation |
|---|---|---|---|
| Dec 31 · 22:47:32 | [L33 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/december-31/results/activity.json) | GitHub | **Foundations v0.25 and independent checks.** OKHAM pushed 2d38031 to main. The conductor-389 supplement separates the central vanishing argument from the arithmetic inputs needed for the regulator and the Tate–Shafarevich group. |
| Dec 31 · 23:08:39 | [L34 · OKHAM · BSD](https://github.com/Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics/commit/33197a844e3ac3b5396402f28a14b8fa36b780a7) | Git metadata | **OKHAM exactness supplement.** Commit 33197a8 records criteria for exact equality and for triviality of the Tate–Shafarevich group. The two universal conditions remain open by this route. The next row gives the server time. |
| Dec 31 · 23:08:40 | [L35 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/december-31/results/activity.json) | GitHub | **OKHAM pushed 33197a8 to main.** GitHub recorded this push one second after the commit timestamp. It is the reference event for the branch and merge intervals below. |
| Dec 31 · 23:12:31 | [L36 · OpenAI · math](https://github.com/openai/math/commit/c2ab1aacf3956511db957253dc2a81f987ce529a) | Git metadata | **OpenAI source commit for the December 31 update.** The timestamp on c2ab1aa is 232 seconds after the timestamp on 33197a8. These fields date commits. They cannot establish when either team wrote the proofs or first ran Lean. |
| Dec 31 · 23:32:24 | [L37 · OpenAI · math](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/december-31/results/activity.json) | GitHub | **OpenAI created the update branch.** GitHub recorded branch_creation for codex/update-12-31 at c2ab1aa, 23 min 44 s after the OKHAM push at L35. |
| Dec 31 · 23:32:43 | [L38 · OpenAI · math](https://github.com/openai/math/pull/12) | GitHub | **OpenAI opened PR #12.** The pull request for the December 31 manuscripts and Lean formalizations opened 19 seconds after the branch event. |
| Dec 31 · 23:34:18 | [L39 · OpenAI · math](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/december-31/results/activity.json) | GitHub | **OpenAI merged PR #12 into main.** GitHub recorded the merge at a2bbc6f, 25 min 38 s after L35. The exact formula for 389a1 was already in PR #11, which merged on December 27. |
| Dec 31 · 23:43:02 | [L40 · OKHAM · Lean](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/december-31/results/activity.json) | GitHub | **Gravitational estimates and Lean checks.** OKHAM pushed a7a1aac to main with three gravitational estimates, an exchange criterion and reproducible checks. The supplement includes two synthetic trials. |
| Jan 1, 2027 · 00:27:57 | [L41 · OKHAM · BSD](https://github.com/Okham-org/okham-evidencias-2026/blob/main/riemann-bsd/december-31/results/activity.json) | GitHub | **Weighted balance and the 389a1 scale.** OKHAM pushed 5a8e8e3 to main. The supplement gives two scales consistent with the tested constraints. This push fell on January 1 in Madrid and December 31 in UTC. |
