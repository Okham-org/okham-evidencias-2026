# From rules over records to 24-cell projections

All dates are in 2026 and all times are CET. Early-morning times on December 12 are modification timestamps from the surviving reports. Other internal times identify when the corresponding records were closed or updated.

## Before the spatial experiments

| Date | Evidence |
|---|---|
| Nov 24 | OpenAI publishes its first paper on Euclidean tensor geometry. [Official release history](https://github.com/openai/math/blob/main/history.md) |
| Dec 1 | A state machine queries native memory and a SPARQL source. A policy decides whether to continue, ask for more evidence, or stop. Thirteen runs of the final version were archived. |
| Dec 2–3 | The extension of the workflow through contracts and remote operations is documented alongside private Linux pilots and a technical reference. The date of the earliest spatial work in this interval remains open. |

## December 12 · From bitmaps to spatial rules

| Time | What was tested | Evidence |
|---|---|---|
| 02:49–03:23 | Index comparisons, followed by adaptive bitmaps over 65,536 positions. | [Bitmap results](evidence/december-12/memory-bitmap-results.json) |
| 03:46 | Bitmap composition using the same input sets for each approach. | [Results](evidence/december-12/memory-chain-results.json) |
| 03:57 | Incremental updates after edits. Counts and output words were checked against full recomputation. | [Results](evidence/december-12/memory-delta-results.json) |
| 04:08 | A state machine evaluates a rule that selects confirmed, uncancelled bookings from 65,536 synthetic records. | [Results](evidence/december-12/bitmapflow-results.json) |
| 04:19 | Typed projections connect bookings to rooms and rooms to buildings. Eight selected rooms reached four buildings. The reverse projection reached 32 rooms, including 24 without a matching booking in the original selection. | [Results](evidence/december-12/pattern-results.json) |
| 04:31 | A 64 × 64 × 64 Boolean cube supports masked projections along its axes, composition, and incremental updates. | [Results](evidence/december-12/cube-results.json) |
| 04:48 | Reconstruction under constraints keeps known positions separate from their stored values. | [Results](evidence/december-12/reconstruct-results.json) |
| 05:04 | Hypothesis testing, parity, and parallel propagation on partially observed cubes. | [Results](evidence/december-12/reconstruct-hypotheses.json) |
| 05:19 | A spatial rule combines 16 sources over 262,144 coordinates. It uses OR within each group, AND across groups, and selective refinement of regions. | [Results](evidence/december-12/hypercube-results.json) |
| 05:36 | Octahedron faces select octants for local recomputation. Queries, edits, and face combinations were checked against a scalar reference. | [Results](evidence/december-12/hypercube-octahedron.json) |
| 05:55 | The 24-cell projects sets through the eight face neighbors of each cell. The exhaustive test checks every 24-bit input mask on both the polytope and a degree-eight ring. | [Samples and verification](evidence/december-12/hypercube-cell24.json) |
| 06:35–06:55 | Planes and views of the 24-cell are documented for counting discrepancies. | Dated technical reports |
| 14:27 | An articulated simulation responds to walk and run commands. Tests included pushes and eight stable transitions. | Archived experiment record |
| 18:28 | *Arithmetic Tensor Geometry* is added to the public repository, 12 h 33 min after the modification timestamp of the 24-cell report. The exact publication time comes from the archived chronology. | [Preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) · [Release history](https://github.com/openai/math/blob/main/history.md) |
| 20:12 | A Sudoku experiment projects eliminations for 729 options onto shared points. It compares all views, a single owner, a linear control, and the reference solver. | Archived experiment record |
| 21:02 | A separate optimization experiment over 414,594 Sudoku puzzles reports a 5.2% time reduction with the same response fingerprint. | Archived experiment record |

The transition to spatial rules has three documented steps: typed projections between places at 04:19, rules over cube coordinates at 04:31, and hierarchical evaluation of regions at 05:19. The octahedron and 24-cell experiments followed.

## December 13–27 · Shared views and further experiments

| Date | Evidence |
|---|---|
| Dec 13 | A reading experiment combines visible bits, a lexicon, and icons. Four spatial reference representations are tested on 6,894 sentences. Separately, E4.2 compiles 512 points with multiple references so that different views read the same physical bits. [E4.2 report and runs](evidence/december-13-e42/) |
| Dec 14 | A 3D water simulation runs with 100,000 points and 32 workers at 51 FPS in the archived test. |
| Dec 15 | The C1.6 profile integrates 24-cell and octahedral views over shared cubes. |
| Dec 16 | A reference computation combines corner values using tensor-product weights. This is the earliest recovered record that explicitly calls the computation tensorial. |
| Dec 17 | A first ring of linked 24-cells is documented alongside experiments with independent execution instances. |
| Dec 19–20 | A visual atlas documents differential propagation. Experiments explore addressing, trajectories, and compression. |
| Dec 21 | A technical comparison checks the spatial views, the congruence identity, and cache behavior. An experimental 8-bit CPU runs two test programs. OpenAI presents GPT-Ada with demonstrations in robot control, GPU optimization, and RISC-V RTL design. [Announcement](https://openai.com/index/voyager/) |
| Dec 27 | An experimental RV64IMAC core boots Linux in Verilator. The experiment synthesizes the decoder and branch logic. |

## Mathematical correspondences

1. **Neighbor union.** Boolean union returns one when any active source reaches a destination. With two active sources, ordinary arithmetic summation returns two. A network using the Boolean gates and bit copies supported by the preprint can compute the same union exactly. Applying those gates to the 24-cell adjacency is a construction derived from the prototype. [Preprint, §9](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=35)
2. **Congruence.** Matching exactly the lowest $q$ bits is equivalent to congruence modulo $2^q$. The mask in OKHAM selects known bits. In the preprint, divisibility characterizes one component of the approximation error. [Preprint, Theorem 1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=3)
3. **Shared index.** Twelve views reading the same bit admit either twelve zeros or twelve ones. These are exactly the nonzero configurations of a binary diagonal tensor. A shared address guarantees consistency in the runtime. The preprint studies the geometric cost of sharing an index. [Preprint, §1.1](https://mathcommunity.github.io/oai-math-revised/papers/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2)

## Replay and verification

- The functional test suites for memory indexing, state-machine rules, typed projections, cube operations, reconstruction, and spatial queries passed with the private runtime. The archived checksum matches the original 24-cell test source. The replay covered exhaustive projection, reads with their controls, and midpoints.
- The E4.2 report was regenerated byte for byte from the original runs using the archived verifier. Audits R, D, and F were also rerun using a rebuilt private executable. Response fingerprints matched for 414,594 Sudoku puzzles and 65,536 shift assignments. All R counters matched. One auxiliary counter differed in D and F. The rebuilt executable has a different checksum from the original, which is missing from its recorded location. The six historical timing rounds were retained as recorded.
- The [public-facing verifier](verify-e42.py) checks the saved measurements and response fingerprints without executing the private runtime.
