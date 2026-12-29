# OKHAM experiments and OpenAI publications

OKHAM was testing how a state machine could move from rules over records to rules over coordinates, regions, and neighboring cells. By the morning of December 12, 2026, its reports documented a Boolean cube, a spatial query over 262,144 coordinates, and a 24-cell prototype that projected sets through neighboring cells. Later that day, OpenAI's *Arithmetic Tensor Geometry* appeared in its public repository. The archive brings those records together so readers can see what OKHAM had tested by then, what OpenAI's paper actually says, and which claims can be checked against the saved evidence.

The striking part is the combination of timing and subject matter: both bodies of work connect geometry with how information is shared or propagated, and part of OKHAM's shared-view design has an exact description in the language of the paper. The dates matter here. OpenAI's November 24 paper already used diagonal tensors to model shared indices and assigned a cost based on their geometric placement. OKHAM's spatial memory views, canonical reads, and 24-cell neighbor projection are a separate engineering design. The December paper extends the mathematical theory to arithmetic approximation, including an error term divisible by a power of two. [November paper, §1](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=1) · [December paper, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3) The 12 h 33 min interval on December 12 compares the modification timestamp of OKHAM's 24-cell report with the recorded public repository addition. The December 12 report timestamped 06:35 CET already documents shared logical points across intersecting views and a read mode that gathers their values from canonical packed state. The December 13 E4.2 experiment extends this to a solver whose geometrically aliased views access the same physical bits.

## What OKHAM had already applied

OKHAM's dated engineering contribution is an executable use of Boolean relations in a spatial memory system. On December 12, OKHAM stacked 64 binary relations into a cube, evaluated masked selections and compositions, projected sets through the 24-cell's face adjacency, and tested intersecting views that could read from canonical state. In the 06:35 experiment, 4,608 appearances across 72 planes referred to 2,760 distinct points. This made shared identity operational: an update to one logical point could be checked across its appearances and counted once. [Boolean cube results](evidence/december-12/cube-results.json) · [24-cell projection results](evidence/december-12/hypercube-cell24.json) · [Shared-view results](evidence/december-12/shared-views-0635.json)

The Boolean operations and diagonal-tensor representation were available mathematically. OKHAM's work was to use them, or operations exactly expressible in those terms, to organize and query memory and to test the resulting behavior. The OpenAI papers study the geometric cost of shared indices and how that cost behaves under arithmetic approximation. They do not describe the tested OKHAM architecture of canonical point values, overlapping 24-cell memory views, and incremental updates. Documents timestamped on the morning of December 12 establish that OKHAM was already testing that application before the recorded public addition of the December preprint. The November paper had already formalized the geometric cost of sharing an index. [November paper, §1](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=1) · [December paper, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3)

## Mathematical correspondences

| Correspondence | What matches exactly | How much does it tell us? |
|---|---|---|
| **Lowest bits and congruence** | Two unsigned integers agree in their lowest $q$ bits exactly when they are congruent modulo $2^q$. OKHAM uses a mask to test agreement on known positions. OpenAI uses divisibility to specify one term in a tensor approximation error. | **An elementary identity.** The lowest bits encode the remainder on division by $2^q$, so the match is forced once those positions are chosen. The identity alone gives little reason to infer a connection between the projects. [OpenAI, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3) |
| **Boolean neighbor union** | By 05:55 CET on December 12, OKHAM had documented testing a 24-cell projection that marks a destination whenever any selected source reaches it through the adjacency relation. This predates the recorded addition of the OpenAI preprint to the public repository at 18:28 CET that day. | **An exact representation of OKHAM's existing operation.** Copying each selected source bit to its neighbors and OR-ing the incoming bits reproduces the tested output for every selection. Section 9 of the preprint describes general Boolean circuits that can express this operation. The correspondence was identified by comparing the two records. [OKHAM samples](evidence/december-12/hypercube-cell24.json) · [OpenAI, §9](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=35) |
| **Shared views and a diagonal tensor** | At the point traced in OKHAM's technical comparison, twelve views of one bit admit exactly two coherent configurations: twelve zeros or twelve ones. Those are exactly the nonzero configurations of a binary diagonal tensor with twelve indices. The same description extends to the view map by imposing one equality constraint per shared address. | **The strongest structural parallel.** It describes which configurations are valid across the views, beyond an isolated arithmetic identity. Once one address supplies all twelve views, equality follows. What is more interesting is that both works make shared information across geometric positions central. OKHAM uses address sharing to maintain consistency. OpenAI studies the geometric cost of reproducing a shared index. [OKHAM’s December 12 evidence](#shared-points-before-the-preprint) · [Later E4.2 evidence](evidence/december-13-e42/) · [OpenAI, §1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2) |

The most unusual candidate is the **shared-index correspondence together with the role of geometry**. It connects a specific behavior of the implementation with a mathematical object central to the paper. The exact equality is still a consequence of sharing a value, and the sources establish different computational goals. The chronology gives too little information to estimate the chance of this overlap: the dates, features, and comparisons were selected retrospectively. A stronger case would require dated evidence that both works chose the same unusual construction or derived the same nontrivial result under comparable assumptions. The records here establish a close timing and an exact structural correspondence, while leaving any causal connection open.

### Shared points before the preprint

OKHAM's December 12 report, *Sparse point indexing and three square sections in a 24-cell*, is timestamped **06:35 CET**, 11 h 53 min before the recorded addition of the preprint. The report describes **4,608 appearances across 72 planes for 2,760 distinct coordinates**. Twenty-four points appear in twelve planes each. The sparse control gathers from canonical packed values through the coordinate map. Other variants maintain separate view words and update each appearance. The report records verification of the alias map and **3,360 matched updates and 61,931,520 bit-position comparisons**. This dates both the shared-identity assumption and an implemented canonical-read path to the morning of December 12.

The **06:43 CET** follow-up reuses the same shared points and compares canonical reads, maintained views, and selective caching. E4.2 on December 13 tests another implementation: compiled aliases access the same packed bits inside the solver, with private changes for each branch.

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

All dates are in 2026 and all times are CET. Early-morning times on December 12 are modification timestamps from the surviving reports. Other internal times identify when the corresponding records were closed or updated.

### Before the spatial experiments

| Date | Who | Work and evidence |
|---|---|---|
| Nov 24 | **OpenAI** | OpenAI publishes its paper on Euclidean tensor geometry, including the geometric cost of a shared index. [Paper, §1](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=1) · [Official release history](https://github.com/openai/math/blob/main/history.md) |
| Dec 1 | **OKHAM** | OKHAM runs a state machine that queries native memory and a SPARQL source. A policy decides whether to continue, ask for more evidence, or stop. Thirteen runs of the final version were archived. |
| Dec 2–3 | **OKHAM** | OKHAM documents how contracts and remote operations extend the workflow, alongside private Linux pilots and a technical reference. The date of the earliest spatial work in this interval remains open. |

### December 11 afternoon through early December 12 · From dependency lookup to execution

The dated transcript records the start of each discussion or work turn. The times below identify when these topics appear in that record. The original benchmark outputs from the overnight study are linked separately.

| Time (CET) | Who | Work and evidence |
|---|---|---|
| Dec 11 · 17:05–17:35 | **OKHAM** | OKHAM develops an illustrated booking example that separates responsibilities, interfaces, storage outcomes, architecture rules, and validation. |
| Dec 11 · 18:50–20:10 | **OKHAM** | OKHAM tests presenting and annotating the architecture material. The example is extended to show how an agent retrieves interface agreements, checks what a change affects, verifies the result, and feeds the evidence into the next design iteration. |
| Dec 11 · 21:58–22:07 | **OKHAM** | OKHAM tests references between contracts and finds that the existing component validator accepts a reference that the type linter would reject. The session records adding checks for embedded schemas and type references. |
| Dec 11 · 22:36–23:25 | **OKHAM** | OKHAM works on direct symbol and reference indexes, compact JSON projections, inverse links, incremental updates to the project tree, and paginated responses with a context budget. The session reports a median of 11.25 ms before and 0.91 ms after for ten repeated tree lookups on the measured inventory. |
| Dec 11 · 23:35–23:59 | **OKHAM** | OKHAM integrates lint into the development and verification flow and discusses the boundary between the native engine and a possible formal interpreter. The formal interpreter is recorded as a separate proposal. |
| Dec 12 · 00:03–00:51 | **OKHAM** | OKHAM works on packaging, restoring document navigation, and a shared read-only view of documentation, the project tree, and design plans. |
| Dec 12 · 01:00–01:26 | **OKHAM** | OKHAM works on native batch queries, prefix search, incremental index changes, assisted repair of moved references, selective cache invalidation, and declarative indexes over schema and JSON paths. |
| Dec 12 · 01:27–01:50 | **OKHAM** | OKHAM tests key-based and inverse lookups and evaluates preselecting candidate transitions by state. On a static inventory, indexed candidate lookup preserves the results and reduces median latency from 253.55 µs to 91.05 µs. A temporary state-machine variant matches decisions in 105 synthetic scenarios and checks policy denial. The archived full-flow medians are 117.678 µs and 109.234 µs with simulated operations. [Original index output](evidence/december-11-12/reverse-index-benchmark.txt) · [Original state-machine output](evidence/december-11-12/state-machine-routing-benchmark.txt) |
| Dec 12 · 01:54 | **OKHAM** | OKHAM tests ordered views of stable record references. The prototype matches all 2,000 synthetic pages checked after insertions, deletions, and updates. [Original ordered-view output](evidence/december-11-12/ordered-reference-views-benchmark.txt) |

The sequence documents an engineering progression from retrieving the records affected by a change to preparing the candidate rules and transitions in advance. The earliest recovered dated bitmap benchmark in this sequence is the adaptive-posting experiment at 03:23 on December 12.

### December 12 · From bitmaps to spatial rules

| Time | Who | Work | Evidence |
|---|---|---|---|
| 02:49 | **OKHAM** | OKHAM compares the phase 1–2 memory indexes in Go and Python on identical synthetic records, including intersection and update workloads. | [Original phase 1–2 runs](evidence/december-12/memory-phase-1-2-results.json) |
| 03:23 | **OKHAM** | OKHAM benchmarks adaptive bitmap postings over 65,536 positions against a copy of the earlier Go index. The archived results identify both source versions by checksum. | [Bitmap results](evidence/december-12/memory-bitmap-results.json) |
| 03:46 | **OKHAM** | OKHAM tests bitmap composition using the same input sets for each approach. | [Results](evidence/december-12/memory-chain-results.json) |
| 03:57 | **OKHAM** | OKHAM tests incremental updates after edits. Counts and output words were checked against full recomputation. | [Results](evidence/december-12/memory-delta-results.json) |
| 04:08 | **OKHAM** | OKHAM runs a state machine that selects confirmed, uncancelled bookings from 65,536 synthetic records. | [Results](evidence/december-12/bitmapflow-results.json) |
| 04:19 | **OKHAM** | OKHAM projects bookings to rooms and rooms to buildings using typed relations. Eight selected rooms reached four buildings. The reverse projection reached 32 rooms, including 24 without a matching booking in the original selection. | [Results](evidence/december-12/pattern-results.json) |
| 04:31 | **OKHAM** | OKHAM tests masked projections, composition, and incremental updates over a 64 × 64 × 64 Boolean cube. | [Results](evidence/december-12/cube-results.json) |
| 04:48 | **OKHAM** | OKHAM tests reconstruction under constraints, keeping known positions separate from their stored values. | [Results](evidence/december-12/reconstruct-results.json) |
| 05:04 | **OKHAM** | OKHAM tests hypotheses, parity, and parallel propagation on partially observed cubes. | [Results](evidence/december-12/reconstruct-hypotheses.json) |
| 05:19 | **OKHAM** | OKHAM evaluates a spatial rule that combines 16 sources over 262,144 coordinates. It uses OR within each group, AND across groups, and selective refinement of regions. | [Results](evidence/december-12/hypercube-results.json) |
| 05:36 | **OKHAM** | OKHAM uses octahedron faces to select octants for local recomputation. Queries, edits, and face combinations were checked against a scalar reference. | [Results](evidence/december-12/hypercube-octahedron.json) |
| 05:55 | **OKHAM** | OKHAM projects sets through the eight face neighbors of each cell in the 24-cell. The exhaustive test checks every 24-bit input mask on both the polytope and a degree-eight ring. | [Samples and verification](evidence/december-12/hypercube-cell24.json) |
| 06:24 | **OKHAM** | OKHAM tests selective 24-cell routing over 10,000 synthetic guards using scalar and packed controls. | Archived routing report |
| 06:35 | **OKHAM** | OKHAM tests intersecting views with shared point IDs and a read mode that gathers from canonical packed values. | [Shared-point report summary](#shared-points-before-the-preprint) |
| 06:43–06:55 | **OKHAM** | OKHAM compares canonical reads, maintained planes, and selective caching, and tests views for counting discrepancies. | [Follow-up report summary](#shared-points-before-the-preprint) |
| 14:27 | **OKHAM** | OKHAM tests an articulated simulation that responds to walk and run commands. Tests included pushes and eight stable transitions. | Archived experiment record |
| 18:28 | **OpenAI** | OpenAI adds *Arithmetic Tensor Geometry* to its public repository, 12 h 33 min after the modification timestamp of the 24-cell report. The exact publication time comes from the archived chronology. | [Preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) · [Release history](https://github.com/openai/math/blob/main/history.md) |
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
