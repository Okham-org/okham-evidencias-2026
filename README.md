# OKHAM experiment archive · December 2026

This repository preserves dated results from experiments in memory, rule evaluation, and spatial projection, alongside a timeline and a technical comparison with OpenAI's tensor geometry work.

- [Explore manuscript dates and Lean source history](https://okham-org.github.io/okham-evidencias-2026/) · [Download the offline viewer and CSV files](https://github.com/Okham-org/okham-evidencias-2026/raw/refs/heads/main/docs/openai-math-dates-0364b3e.zip)
- [December 12 timeline and timestamps](HISTORY.md#december-12-timestamps)
- [LaTeX and PDF dates for the 12 December manuscripts](HISTORY.md#december-12-release--latex-dates-and-pdf-metadata) · [Open the table in the viewer](https://okham-org.github.io/okham-evidencias-2026/#december-12-pdfs)
- [English X thread](timeline/okham-atg-x-thread-en.txt)
- [Mathematical correspondences](HISTORY.md#mathematical-correspondences)
- [Full chronology and sources](HISTORY.md#chronology)
- [File provenance and SHA-256 checksums](evidence/PROVENANCE.md)
- [December 12 results](evidence/december-12/)
- [December 13 E4.2 results](evidence/december-13-e42/)

The date audit covers 795 manuscripts in [openai/math through commit 0364b3e](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15). It compares cover dates, repository records, PDF metadata and dates mentioned in Lean source files. These records alone cannot establish when a result was discovered or when Lean ran. To browse offline, extract the ZIP and open `index.html`.

Run `sha256sum -c evidence/SHA256SUMS` from the repository root to verify the archived copies. Run `python3 verify-e42.py` to recalculate the E4.2 medians and check the recorded case counts and response fingerprints. Rerunning the original benchmarks requires the private runtime. The archived timings are historical measurements.

The provenance table distinguishes exact copies from extracts and records the checksum of each source file. Archived JSON contents retain their original wording and bytes.
