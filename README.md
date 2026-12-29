# OKHAM experiment archive · December 2026

This repository preserves dated results from experiments in memory, rule evaluation, and spatial projection, alongside a timeline and a technical comparison with OpenAI's tensor geometry work.

- [History and sources](HISTORY.md)
- [File provenance and SHA-256 checksums](evidence/PROVENANCE.md)
- [December 12 results](evidence/december-12/)
- [December 13 E4.2 results](evidence/december-13-e42/)
- [Timeline graphic](timeline/timeline-x.png)

Run `sha256sum -c evidence/SHA256SUMS` from the repository root to verify the archived copies. Run `python3 verify-e42.py` to recalculate the E4.2 medians and check the recorded case counts and response fingerprints. Rerunning the original benchmarks requires the private runtime. The archived timings are historical measurements.

The provenance table distinguishes exact copies from extracts and records the checksum of each source file. Archived JSON contents retain their original wording and bytes.
