# Reproducing the comparison

Run commands in this directory of a complete checkout of [the archive](../../README.md). Use Python 3.11 or later with its standard library and Europe/Madrid time-zone data, Git, Bash and GNU coreutils. Keep Python assertions enabled. Use a disposable working directory for external source verification. The scripts do not need credentials or access to OKHAM services.

## Check the archived sample

```bash
set -eu
sha256sum --check --quiet SHA256SUMS
python3 -B controls.py
python3 -B cuts.py | diff -u cuts.json -
```

[controls.py](controls.py) verifies the pinned public ZIP and the SHA-256 and Git blob IDs of [29 OKHAM source files](okham.tsv). It checks the three intervals using [GitHub events](../december-31/results/activity.json), [PR metadata](pr.json) and recorded commit times, plus the time-zone conversions and offsets of the [43 observations](events.tsv). A local file modification time can change on copying. A Git time is supplied to Git. A GitHub event records platform activity. These timestamps support different claims.

The local observations are summaries. The private logs and original filesystem are outside this dataset. Their timestamps cannot be independently recovered from the public ZIP. The [finite table](finite.json) is a projection of OKHAM results, reproducible by enumeration without its implementation. The [cut calculations](cuts.py) use the previously published point counts. The script constructs the example cuts and checks the incidence counts. The argument for minimality is in the [report](README.md).

## Repeat the external scans

Use a complete, non-shallow clone of [openai/math](https://github.com/openai/math). This is a large repository. The scripts read Git objects without checking out hundreds of thousands of files. They use the December 27 and 31 merges even if the default branch moves. The date and text checks use Poppler's pdfinfo and pdftotext.

```bash
G=/absolute/path/to/math/.git  # or the absolute path of a bare Git repository
out=$(mktemp -d)
git --git-dir="$G" cat-file -e a2bbc6fd79ca59f967fa6599169d1e688ca75185^{commit}
python3 -B history.py "$G" "$out"
for f in pr.tsv lean.tsv timestamps.tsv pdf.tsv; do
  diff -u "$f" "$out/$f"
done
for name in corpus refine references; do
  python3 -B "$name.py" "$G" > "$out/$name.json"
done
diff -u numeric.json "$out/corpus.json"
diff -u refined.json "$out/refine.json"
diff -u references.json "$out/references.json"
```

* [history.py](history.py) checks the history of 25 commits against [12 pull requests](pr.tsv) and the [archived API sample](github.json). It reports [39 selected Lean sources](lean.tsv) and [58 PDF metadata rows](pdf.tsv). The [timestamp table](timestamps.tsv) has only a header. No added or modified Lean file in PR 12 contained a date of the form YYYY-MM-DD, YYYY/MM/DD or YYYY.MM.DD with a 19xx or 20xx year, or a full 24-hour HH:MM:SS time. This test misses other formats. PDF creation or modification dates are metadata rather than proof of authorship or discovery.
* [corpus.py](corpus.py) reads Git paths with NUL separators and checks the Git object hash of every blob it reads. This corrects the earlier total of 350,085 Lean paths to **350,086** (3,255,546,248 bytes). The quoted name [Kappa₁.lean](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/Analysis/MatrixSigning/Arithmetic/Kappa₁.lean) was missed. It was present before the release, leaving the 93,330 changed paths unchanged.
* The numerical search treats equal contents on the OKHAM side as one source. It recognizes decimal magnitudes with 2–18 fractional digits and integer ratios, with up to 9 digits per integer part, up to three spaces or tabs beside a slash and reduced denominator at least 25. It ignores signs. There are 117 such magnitudes in the OKHAM sample. The threshold is three distinct common values per pair. Of 43 candidates, 39 refer to changed files. [refine.py](refine.py) uses the archived [candidates](numeric.json), dropping same-line comment tails and matches immediately following a power operator. It reports the most distinct common values within ten successive lines on each side. Block comments and mathematical context can still mislead this test. It is a lexical search with no statistical significance assigned.
* [references.py](references.py) checks names and contents of 364,968 paths (362,239 distinct blobs), including text extracted from 900 PDFs and four decompressed XZ files. It searches for OKHAM, a surname, selected phrases and four record numbers [25695067](https://zenodo.org/records/25695067), [25726753](https://zenodo.org/records/25726753), [25727719](https://zenodo.org/records/25727719) and [25757383](https://zenodo.org/records/25757383). The control [25228539](https://doi.org/10.5281/zenodo.25228539) occurs in Paper I in both TeX and PDF. Occurrences inside longer numbers are counted separately. The [results](references.json) include unrelated surname and phrase matches. The two phrase hits concern [affine geometry](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/Probability/Subsphere/Geometry/Affine.lean) and [an arithmetic network](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P4/Fax/Network.lean). The search uses ASCII case folding and collapses PDF whitespace. Two font warnings occurred. All PDFs returned some text. OCR, alternate spellings, unlisted identifiers, private sources and other releases lie outside the test.

## Recheck the Lean statements

Use Lean 4.38.0-rc2 with [Mathlib at the recorded revision](https://github.com/leanprover-community/mathlib4/tree/3b556f815b813d7d43e156c4ffc2c07abb413ce0) and its compiled dependencies. Set PATH for that Lean executable and LEAN_PATH to absolute paths for Mathlib and all dependencies. For a standard prebuilt checkout the following example uses the same G and out as above.

```bash
MATHLIB=/absolute/path/to/mathlib4
paths=$(printf '%s:' "$MATHLIB/.lake/build/lib/lean" "$MATHLIB"/.lake/packages/*/.lake/build/lib/lean)
export LEAN_PATH="${paths%:}"
bash verify.sh "$G" > "$out/lean.txt"
diff -u lean.txt "$out/lean.txt"
```

[prepare.py](prepare.py) retrieves the full Hankel and Track modules, checks the regulator expression and bounds at both snapshots, extracts the determinant proof and builds a small module from selected declarations. The [earlier signature counts](../december-31/#scope-of-the-scans) are inputs. It does not import the entire OpenAI development. Review unfamiliar Lean sources in an isolated environment before compiling them.

[verify.sh](verify.sh) compiles 18 modules in a temporary directory, rejects listed placeholder and unsafe constructs, checks warnings and counts 31 printed dependency reports for the audit. [lean.txt](lean.txt) records the source hashes, toolchain and axioms. The work concerns the statements written in [Comparison.lean](Comparison.lean), [Shanks.lean](Shanks.lean) and [Curvature.lean](Curvature.lean). Some are translations, some conditional results, others counterexamples. These checks do not certify publication dates, originality, physical validity or the complete external proofs.
