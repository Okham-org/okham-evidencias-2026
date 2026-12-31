# How early did OKHAM use a shared record ID?

**Evidence from November 10–25, 2026 · Retrospective tests on December 31, 2026**

[Full chronology](https://github.com/Okham-org/okham-evidencias-2026/blob/main/HISTORY.md#chronology) · [27 November entries](events.csv) · [Evidence guide](#what-the-dates-establish) · [Test output](recorded-output.txt) · [Run the public check](#reproduction)

**The earliest local implementation found in this review is dated November 10.** It intersects sets of record IDs. A November 11 file contains the same search method as the November 22 private Git commit. Tested later, each implementation reproduced the three December query streams, including their updates and page order.

The evidence supports an engineering claim about what the code could do. The December workload was designed later. No November record examined here gives a geometric cost law for sharing an index.

## What the dates establish

The [event table](events.csv) reports November OKHAM observations at day precision. Within a day the rows follow the order of the records. Public GitHub events and PDF readings show Madrid time (CET, UTC+1) and UTC. Source labels in this report group the evidence by subject. Private source files, technical metadata and transcripts remain local.

| Record | Evidence | What a reader can establish |
|---|---|---|
| Local file dates | S10, S11 and related files | These are the observed modification dates. A file can be copied or have its timestamp reset. |
| Git history | S22 | The implementation appears in the private repository and the local tracking log on November 22. Neither establishes a public release. |
| Packaged code | P22 | The November 22 Linux pilot archive contains the same `store.py` bytes as S22. The package checksum agrees with its accompanying checksum file. |
| Session records | Paraphrased entries | They distinguish discussion, implementation requests and the names used at the time. A request alone cannot establish that the work ran. |
| OpenAI files and GitHub events | PDF24, PRs 5 and 6 | Readers can inspect both the released files and the merge events. A PDF timestamp cannot date discovery or a first model run. |
| December 31 replay | [Recorded output](recorded-output.txt) | The public check reconstructs the answers. An independent rerun of the historical code requires access to the private snapshots. |

The event labels group the summaries below. **S**, **Q** and **T** mark search code, query reports and test definitions. **C** and **D** refer to the Docs pilot. **R**, **V22**, **A**, **B**, **F** and **M** refer to the arithmetic experiments and checks. **I** and **J** mark identity tests and notes. **P22** is the pilot package, **V23** the visualization and **PDF24** the public manuscript. **FUNC** refers to the method comparison. **BENCH** and **DEC** identify the December workload and recorded output.

## November 10–18 · Which records belong together?

**November 10.** The early test project (S10) indexed records by kind, status and tag. Its query retained a record only when the same ID survived every requested filter. By default it also removed superseded entries. A separate installed-service report (Q10) records two partial searches returning four and three hits, with the same operation first. An exact lookup found one item and an all-terms search found none. A test definition later that day covers component lookup, editing and reopening (T10). These records do not show the December workload running in November.

**November 11.** The local file S11 also supports a component filter. The November 11 and 22 files differ. Extracting `Store.search` from each with Python's `ast.get_source_segment` produced identical method text (FUNC). This observation is based on private sources. The public query outputs can be checked separately.

**November 18.** The Docs pilot addressed the converse problem. Two documents with similar titles and editions could hide one another. The catalogue used provenance, the exact source URL and project information to distinguish their origins. An isolated check covered 14 catalogue entries and 28 blobs and reopened a prior citation (C18, D18). This was a catalogue identity rule, separate from the query benchmark.

## November 22 · What could be reused?

The discussion proposed checking stored plans against current permissions before generating a plan. The four completed traces in R22 all used the same question about eight boxes of six lamps. They returned 48 in two generation cases and two reuse cases. A revoked permission prevented reuse of a previously available plan. Rechecking the traces with V22 reproduced the saved evaluation without running the language model again.

A stricter admission rule accepted the answer but declined to retain either procedure. One included an unrelated divisor sum and the other multiplied by one. The earlier saved plans were archived. The separate 11 × 4 control used a cleaned plan and simulated memory (A22, B22, F22). The wider 20-problem trial delivered **zero confirmed answers**. Nine cases were rejected, eight remained unconfirmed and three failed technically (M22). The four repeated examples give no evidence of general mathematical transfer.

Later that day the discussion separated four identities. A project can survive a rename, a task can survive revision, and an agent can survive a credential change. An execution can resume after waiting, while a fresh start after interruption receives a new attempt ID. The verification record lists three passing AI suites, 11 execution tests and three plugin tests. Queue correlation, deployment and a real task across installed clients remained open (I22, J22).

The project was packaged as a standalone Memory pilot later that day. A discussion about generating documentation from project memory used “OKR memory” and then “OKHAM Memory” two minutes apart. This supports reading both expressions as references to the same project.

## November 23–25 · Comparing the clocks

On November 23 a separate least-squares visualization showed two cross-sections of an error surface (V23). It concerned fitting position and velocity. Two service logs record shutdown later that day. The review found no corresponding OKHAM development event on November 24 in the available sessions, project files and Git histories. That gap cannot establish inactivity.

| Madrid | Public record |
|---|---|
| Nov 24, 02:30:38 | [PR #5](https://github.com/openai/math/pull/5) merged an earlier paper discussing [bits shared across a network and wire costs](https://github.com/openai/math/blob/f5702854040e97fa7675c21ba37a9608f5f92dd3/preprints/VP-and-VNP-are-different-November-23-2026/build/Paper.tex#L195-L206). |
| Nov 24, 22:31:06 | [*Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) has a [November 24 title date](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/style.tex#L33). Its creation and modification fields both read `D:20261124213106Z`. |
| Nov 25, 01:04:41 | [Source commit](https://github.com/openai/math/commit/92b516ef8e2abf66c3db7aa31438d3010bc7956f). The recorded offset is UTC−8, so the calendar day in Madrid is November 25. |
| Nov 25, 01:17:44 and 01:18:48 | GitHub records [PR #6](https://github.com/openai/math/pull/6) opening and merging. Its [merge snapshot](https://github.com/openai/math/commit/3344da59991ed94f9ba711217b29c1d760badfa6) has the same file tree as the source commit. The merge commit clock reads one second earlier than GitHub's merge event. |

The November 22 implementation commit predates the November 24 PDF reading on the clocks examined. The order of these observations cannot date the development of the underlying ideas.

## Where the mathematical comparison stops

Let $k_i,s_i,t_i,c_i,u_i$ indicate the requested kind, active status, tag, component and superseded status of record $i$. The count before pagination is

$$
M=\sum_i k_i s_i t_i c_i(1-u_i).
$$

A record belonging to the requested room and a different record having the requested component cannot jointly satisfy the query. The same $i$ must satisfy every condition. This is exactly the equality constraint expressed by a [diagonal tensor](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L17-L25). The binary case already appears in [Biamonte and Bergholm, 2017, Example 4, equation 23](https://arxiv.org/pdf/1708.00006v1#page=7). OKHAM evaluated sets of IDs. The tensor description is retrospective.

The [November manuscript](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L25-L58) assigns a geometric price to sharing a label with $q$ possible values across sites $S$ in a real Hilbert space,

$$
H(\Delta_S(q))=W(S)\log_2 q,
$$

where $W$ is the normalized mean width of the convex hull. In its [triangle example](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L77-L94), one shared bit costs half the perimeter. Three separate edge bits cost the whole perimeter. The memory filter assigns no such spatial positions or prices. Its output agreement cannot establish that geometric law, shared source code, access, priority or influence.

## December 31 · Retrospective tests

The [December 12 archive](https://github.com/Okham-org/okham-evidencias-2026/blob/18b24f2a907ef2df442823094e9f66d01acba53a/evidence/december-12/memory-phase-1-2-results.json) contains three input sizes, with three Python and three Go results for each. The two November versions were tested separately against those same entries.

| Rows | Initial room 1 hits | Pages per stream | Nov 11 matches | Nov 22 matches |
|---:|---:|---:|---:|---:|
| 1,000 | 2 | 7,261 | 6/6 | 6/6 |
| 10,000 | 14 | 7,261 | 6/6 | 6/6 |
| 50,000 | 70 | 7,261 | 6/6 | 6/6 |
| **Three distinct streams** | | **21,783 pages per version** | **18/18** | **18/18** |

- **Initial queries.** Each version passed 97 rooms × three sizes = **291 checks**. The test compared the total and the first five ordered IDs with an independent calculation. Room 96 is an empty control.
- **Exclusions.** The initial 1,000-row query returned IDs 673 and 1, in that order. Marking 673 as superseded left only 1. Starting again and changing its kind to `context` also left only 1. These controls vary two properties held constant in the base fixture.
- **Updates.** Each stream includes 97 initial pages, six batches of 1,000 queries, then two passes of 97 rooms × three views × two offsets. The first pass changes revisions and update times. The next also changes tags and titles. Each hash covers page totals and ordered ID/revision pairs.
- **Scope.** The replay used each version's general search method and removed and reinserted updated rows. It bypassed later performance optimizations. Agreement concerns returned values and order. The test does not measure historical speed, certify the first execution date or establish equivalence for all inputs.

## Reproduction

From a repository checkout, using Python 3.14 and the standard library, run

```sh
sha256sum -c timeline/november/SHA256SUMS
python3 -B timeline/november/verify.py
```

The [public verifier](verify.py) reconstructs the expected results, checks the [December reconstruction](../schanuel/replay.py) against the original archive and compares both sections of [recorded-output.txt](recorded-output.txt). It also compares every row of the [November 11 table](initial-11.csv) and [November 22 table](initial-22.csv) against an independent calculation. These two files contain the totals and ordered IDs captured during the December 31 replay. The IDs are synthetic and omit leading zeros.

For reviewers with the trusted private sources, the [snapshot runner](run_snapshot.py) accepts a directory containing `store.py` and its historical dependencies, plus the December benchmark file. The operator supplies the versions and is responsible for authenticating these inputs before running the code. The runner imports local modules and checks which store it loaded. It uses synthetic records in temporary stores. Run each snapshot in a separate process. Use new file names for the CSV exports.

```sh
python3 -B timeline/november/run_snapshot.py --snapshot 11 --source "$SOURCE_11" --benchmark "$COMPARE_PY" --initial-csv check-11.csv
python3 -B timeline/november/run_snapshot.py --snapshot 22 --source "$SOURCE_22" --benchmark "$COMPARE_PY" --initial-csv check-22.csv
cmp check-11.csv timeline/november/initial-11.csv
cmp check-22.csv timeline/november/initial-22.csv
```

The published output omits private source fingerprints. The two replay summaries can be compared with the recorded text in date order. The two CSV exports were also identical. The public verifier and the private runner answer different questions. Only the latter executes the original search code.

[Continue to December 12](https://github.com/Okham-org/okham-evidencias-2026/tree/main/timeline/schanuel) · [Open the interactive timeline](https://okham-org.github.io/okham-evidencias-2026/#okham-timeline)
