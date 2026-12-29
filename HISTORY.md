# OKHAM experiments and OpenAI publications

All dates are in 2026 and all times are CET. Early-morning times on December 12 are modification timestamps from the surviving reports. Other internal times identify when the corresponding records were closed or updated.

## Before the spatial experiments

| Date | Who | Work and evidence |
|---|---|---|
| Nov 24 | **OpenAI** | OpenAI publishes its first paper on Euclidean tensor geometry. [Official release history](https://github.com/openai/math/blob/main/history.md) |
| Dec 1 | **OKHAM** | OKHAM runs a state machine that queries native memory and a SPARQL source. A policy decides whether to continue, ask for more evidence, or stop. Thirteen runs of the final version were archived. |
| Dec 2–3 | **OKHAM** | OKHAM documents how contracts and remote operations extend the workflow, alongside private Linux pilots and a technical reference. The date of the earliest spatial work in this interval remains open. |

## December 12 · From bitmaps to spatial rules

| Time | Who | Work | Evidence |
|---|---|---|---|
| 02:49–03:23 | **OKHAM** | OKHAM compares indexes and tests adaptive bitmaps over 65,536 positions. | [Bitmap results](evidence/december-12/memory-bitmap-results.json) |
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
| 06:35–06:55 | **OKHAM** | OKHAM documents planes and views of the 24-cell for counting discrepancies. | Dated technical reports |
| 14:27 | **OKHAM** | OKHAM tests an articulated simulation that responds to walk and run commands. Tests included pushes and eight stable transitions. | Archived experiment record |
| 18:28 | **OpenAI** | OpenAI adds *Arithmetic Tensor Geometry* to its public repository, 12 h 33 min after the modification timestamp of the 24-cell report. The exact publication time comes from the archived chronology. | [Preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) · [Release history](https://github.com/openai/math/blob/main/history.md) |
| 20:12 | **OKHAM** | OKHAM projects eliminations for 729 Sudoku options onto shared points. It compares all views, a single owner, a linear control, and the reference solver. | Archived experiment record |
| 21:02 | **OKHAM** | OKHAM reports a 5.2% time reduction in a separate optimization experiment over 414,594 Sudoku puzzles, with the same response fingerprint. | Archived experiment record |

The transition to spatial rules has three documented steps: typed projections between places at 04:19, rules over cube coordinates at 04:31, and hierarchical evaluation of regions at 05:19. The octahedron and 24-cell experiments followed.

## December 13–27 · Shared views and further experiments

| Date | Who | Work and evidence |
|---|---|---|
| Dec 13 | **OKHAM** | OKHAM tests reading with visible bits, a lexicon, and icons. OKHAM compares four spatial reference representations on 6,894 sentences. In E4.2, OKHAM compiles 512 points with multiple references so that different views read the same physical bits. [E4.2 report and runs](evidence/december-13-e42/) |
| Dec 14 | **OKHAM** | OKHAM runs a 3D water simulation with 100,000 points and 32 workers at 51 FPS in the archived test. |
| Dec 15 | **OKHAM** | OKHAM integrates 24-cell and octahedral views over shared cubes in the C1.6 profile. |
| Dec 16 | **OKHAM** | OKHAM records a reference computation that combines corner values using tensor-product weights. This is the earliest recovered record that explicitly calls the computation tensorial. |
| Dec 17 | **OKHAM** | OKHAM documents a first ring of linked 24-cells alongside experiments with independent execution instances. |
| Dec 19–20 | **OKHAM** | OKHAM documents differential propagation in a visual atlas. OKHAM also tests addressing, trajectories, and compression. |
| Dec 21 | **OKHAM** | OKHAM compares spatial views, the congruence identity, and cache behavior. OKHAM also runs two test programs on an experimental 8-bit CPU. |
| Dec 21 | **OpenAI** | OpenAI presents GPT-Ada with demonstrations in robot control, GPU optimization, and RISC-V RTL design. [Announcement](https://openai.com/index/voyager/) |
| Dec 27 | **OKHAM** | OKHAM boots Linux in Verilator with an experimental RV64IMAC core. The experiment synthesizes the decoder and branch logic. |

## Mathematical correspondences

1. **Neighbor union.** Boolean union returns one when any active source reaches a destination. With two active sources, ordinary arithmetic summation returns two. A network using the Boolean gates and bit copies supported by the preprint can compute the same union exactly. Applying those gates to the 24-cell adjacency is a construction derived from the prototype. [Preprint, §9](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=35)
2. **Congruence.** Matching exactly the lowest $q$ bits is equivalent to congruence modulo $2^q$. The mask in OKHAM selects known bits. In the preprint, divisibility characterizes one component of the approximation error. [Preprint, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3)
3. **Shared index.** Twelve views reading the same bit admit either twelve zeros or twelve ones. These are exactly the nonzero configurations of a binary diagonal tensor. A shared address guarantees consistency in the runtime. The preprint studies the geometric cost of sharing an index. [Preprint, §1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2)

## Replay and verification

- The functional test suites for memory indexing, state-machine rules, typed projections, cube operations, reconstruction, and spatial queries passed with the private runtime. The archived checksum matches the original 24-cell test source. The replay covered exhaustive projection, reads with their controls, and midpoints.
- The E4.2 report was regenerated byte for byte from the original runs using the archived verifier. Audits R, D, and F were also rerun using a rebuilt private executable. Response fingerprints matched for 414,594 Sudoku puzzles and 65,536 shift assignments. All R counters matched. One auxiliary counter differed in D and F. The rebuilt executable has a different checksum from the original, which is missing from its recorded location. The six historical timing rounds were retained as recorded.
- The [public-facing verifier](verify-e42.py) checks the saved measurements and response fingerprints without executing the private runtime.
