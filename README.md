# OKHAM research archive · December 2026

**What did OKHAM record, when did it happen, and which results can you check?** This archive brings together experimental data, a chronology of OpenAI's mathematical preprints and a separate record of the OKHAM pendulum research.

[Read the timeline](HISTORY.md#chronology) · [Explore 795 manuscripts](https://okham-org.github.io/okham-evidencias-2026/) · [Download the offline date audit](https://github.com/Okham-org/okham-evidencias-2026/raw/refs/heads/main/docs/openai-math-dates-0364b3e.zip)

## Start with a question

| Question | Where to look |
|---|---|
| What had OKHAM recorded by 03:19:56 on December 12? | [The p-adic Schanuel timeline](timeline/schanuel/) separates working queries, proposals, file times and publication. [22 events in Madrid time and UTC](timeline/schanuel/events.csv) |
| What matches mathematically? | [One operation in two mathematical languages](timeline/schanuel/#one-operation-in-two-mathematical-languages) shows how a shared record ID becomes a diagonal tensor. [The broader ATG comparison](HISTORY.md#mathematical-correspondences) covers the 24-cell experiments. |
| Why does a paper show December 9, 11 and 12? | [The 12 manuscripts](HISTORY.md#december-12-release--latex-dates-and-pdf-metadata) distinguish printed dates, editions and PDF metadata. [Download the table](docs/11_december_12_latex_pdf_dates.csv) |
| What happened in the Riemann and BSD investigation? | The [pendulum and curve 389a1](riemann-bsd/) review covers the Lean sources, three interrupted turns and the limits of the independent numerical calculation. |

## December 12 at a glance

The two papers have different PDF timestamps. **03:19:56** belongs to the p-adic Schanuel paper. **08:36:29** belongs to *Arithmetic Tensor Geometry* (ATG). The earlier file already cites ATG.

| Madrid time (UTC+1) | OKHAM local record | OpenAI file or public record |
|---|---|---|
| 02:49:08 | [Python and Go query results](evidence/december-12/memory-phase-1-2-results.json) | |
| 02:49:36–03:12:14 | [Proposal for a memory cube and directional projections](timeline/schanuel/#the-overnight-record) | |
| **03:19:56** | | [P-adic Schanuel PDF metadata](timeline/schanuel/#three-dates-for-one-preprint) |
| 03:23:53 | [Adaptive bitmap results](evidence/december-12/memory-bitmap-results.json) | |
| 04:31:49 | [Boolean cube results](evidence/december-12/cube-results.json) | |
| 06:35:26 | [Shared views of a 24-cell](HISTORY.md#the-shared-view-experiment) | |
| **08:36:29** | | [ATG PDF metadata](HISTORY.md#december-12-timestamps) |
| 18:28:30 | | [GitHub merges PR #8](https://github.com/openai/math/pull/8) |

Times above are shown to the second. The [detailed timeline](timeline/schanuel/#the-overnight-record) identifies each source and retains fractional seconds where available. Original file times are local observations. Checksums let readers verify the archived content. The clocks have no verified synchronization. OpenAI's [November release](https://github.com/openai/math/pull/6) already described the shared index. The December sequence alone cannot establish priority, access or influence.

## Check the evidence

The query replay matches **18 of 18** archived page counts and digests for three distinct data sizes. The [worked example](timeline/schanuel/#a-concrete-check) shows why a query over 1,000 records keeps exactly IDs 673 and 1.

Run these commands from a checkout of this repository with Python 3.14 and the standard library.

```sh
sha256sum -c evidence/SHA256SUMS
sha256sum -c timeline/schanuel/SHA256SUMS
python3 -B timeline/schanuel/replay.py
python3 -B verify-e42.py
```

The [provenance table](evidence/PROVENANCE.md) distinguishes exact copies from extracts. The [query replay](timeline/schanuel/replay.py) reconstructs the December 12 output. The [E4.2 verifier](verify-e42.py) checks December 13 medians, case counts and response fingerprints. Rerunning the historical performance benchmarks requires the private runtime.

## Browse the sources

- **Manuscript and Lean history.** The [online viewer](https://okham-org.github.io/okham-evidencias-2026/#december-12-pdfs) covers [openai/math through 0364b3e](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15). Of 795 manuscripts, 774 have an identifiable cover date. Of these, 766 agree with their edition and eight differ. Dates in Lean source files cannot establish when Lean first ran. To browse offline, extract the ZIP above and open `index.html`.
- **Experimental records.** [December 12](evidence/december-12/) · [December 13 E4.2](evidence/december-13-e42/) · [English X thread](timeline/okham-atg-x-thread-en.txt)
- **Riemann and BSD.** [Chronology and Lean inventory](riemann-bsd/chronology.md) · [Prime sums](riemann-bsd/prime-balance.md) · [Real regulator](riemann-bsd/conductor-389.md) · [Verification](riemann-bsd/verification.md)
