[Overview](README.md) · [Chronology](chronology.md) · [Conductor 389](conductor-389.md)

# Reproduction and verification

This review separates file identity, numerical reproduction, examination of Lean statements and independent checking of proofs. Each answers a different question.

## Archived files

The [Zenodo inventory](checks/zenodo-files.csv) records the six deposited files, their sizes and publisher-supplied MD5 values, plus locally calculated SHA-256 digests. The files matched the corresponding API records for [Gaussian reconstruction](https://zenodo.org/records/25726753), [conductor 389](https://zenodo.org/records/25727719) and [the pendulum](https://zenodo.org/records/25757383). The `created` timestamps in the CSV refer to the version records. They do not measure when a proof was written or first run.

The [folder manifest](SHA256SUMS) covers every file in this directory except itself. The three ZIPs also contain their own manifests. All 123 internal entries passed, comprising 12 Gaussian, 32 conductor-389 and 79 pendulum entries.

## Replaying the calculations

Use a local copy of this folder on Linux with Bash, Info-ZIP, GNU core utilities and Python 3. The review used CPython 3.14.4. The Python scripts use the standard library. Keep assertions enabled. Start in `riemann-bsd/`. The following commands unpack into a fresh temporary directory and leave the archive unchanged.

~~~bash
set -eu
sha256sum -c SHA256SUMS
root="$PWD"
work="$(mktemp -d)"
unzip -q papers/OKHAM_Conductor_389_v0.3_Sources.zip -d "$work/389"
unzip -q papers/OKHAM_Gaussian_Reconstruction_v0.1_Sources.zip -d "$work/gaussian"
unzip -q papers/OKHAM_Horizontal_Uniqueness_v0.5_Sources.zip -d "$work/pendulum"
for paper in 389 gaussian pendulum
do
  (cd "$work/$paper" && sha256sum --quiet -c SHA256SUMS)
done
for paper in 389 gaussian
do
  (
    cd "$work/$paper"
    for script in certificates/*.py
    do
      name="$(basename "$script" .py)"
      python3 -E -B "$script" > "$work/$paper-$name.txt"
      cmp "results/$name.txt" "$work/$paper-$name.txt"
      echo "Matched $paper $name"
    done
  )
done
cmp checks/comparison_389_integrality.txt "$work/389-comparison_389_integrality.txt"
cp checks/*.py "$work/389/certificates/"
for name in modular_time_winding_certificate two_level_height_certificate
do
  python3 -E -B "$work/389/certificates/$name.py" > "$work/$name.txt"
  cmp "$root/checks/$name.txt" "$work/$name.txt"
  echo "Matched follow-up $name"
done
~~~

The 10 conductor-389 and 3 Gaussian program outputs matched the results in their respective ZIPs byte for byte. The two follow-up programs rely on the same conductor-389 helpers. Their outputs are included separately and postdate the v0.3 material.

| Evidence | What the calculation checks |
|---|---|
| [389 interval output](checks/comparison_389_integrality.txt) | Two meshes of the same implementation. The strict inequality uses the full internal integer bounds. The displayed endpoints are rounded outwards in units of $10^{-72}$. The analytic remainder estimates are in `precision.tex`. |
| [Winding program](checks/modular_time_winding_certificate.py) and [output](checks/modular_time_winding_certificate.txt) | Reconstruction of the modular symbols, individual winding coefficients and the scalar combination at 971 and 1553. |
| [Joint program](checks/two_level_height_certificate.py) and [output](checks/two_level_height_certificate.txt) | Two projections, the local height matrices, and all three coefficients of the scaled determinant modulo 97. |

These finite checks do not prove the real regulator identity, the denominator assumption or a general rank formula. The [recovered note](checks/recovered-note.txt) is a working document preserved byte for byte. The [event CSV](checks/session-events.csv) records selected session events to the second. Its turn numbers follow the chronological order in the main session. The source transcript is private, so independent readers can check the recovered file and calculations but cannot authenticate the original message times from this package alone.

## Whole-file comparison

This independent check uses the 34 files immediately under `lean/` in the pendulum v0.5 ZIP. Three separate Lean files under `upstream/` are excluded. Compare against clean source trees of [openai/math at 0364b3e](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15) and [constantterm/gln at 2e2c0bf](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). The trees must contain only tracked sources, with no build products or independently downloaded dependencies.

| Snapshot | Lean paths | Exact whole-file matches with the 34 |
|---|---:|---:|
| OpenAI | 256,818 | 0 |
| constantterm | 129,497 | 0 |

The [recorded output](checks/source-scan.txt) counts paths in the two external trees. This test hashes unmodified file bytes. It makes no claim about partial matches, equivalent definitions, proof strategies or priority. The 22 files in the [session inventory](chronology.md#the-22-complete-files) concern a separate question, namely which external sources were retrieved during that session.

Set `OPENAI_MATH` and `GLN` to the respective source directories. Run from this folder with Python 3.10 or newer.

~~~bash
python3 - "$OPENAI_MATH" "$GLN" <<'PY'
from hashlib import sha256
from pathlib import Path
from sys import argv
from zipfile import ZipFile

with ZipFile("papers/OKHAM_Horizontal_Uniqueness_v0.5_Sources.zip") as z:
    local = {sha256(z.read(n)).digest() for n in z.namelist()
             if Path(n).parent == Path("lean") and n.endswith(".lean")}
print("OKHAM distinct Lean files", len(local))
for label, root in zip(("openai/math", "constantterm/gln"), argv[1:], strict=True):
    paths = hits = 0
    for p in Path(root).rglob("*.lean"):
        if ".git" in p.parts or not p.is_file():
            continue
        paths += 1
        if sha256(p.read_bytes()).digest() in local:
            print("Matching path", p.relative_to(root))
            hits += 1
    print(label, paths, "Lean paths,", hits, "exact matches")
PY
~~~

## Lean verification status as of 30 December 2026

The [MIT verification report on BSD](https://math.mit.edu/~drew/full-bsd/) lists 88 successful checks covering 11 challenges. The general `StrongBSD` result passed eight checks with the authors’ two patches applied. The elliptic-curve critical-line result passed eight on the published commit. The report does not list `Three89.valueE` as a separate challenge. The cited repository links in these notes point to the published source snapshot.

The [MIT report on gln](https://math.mit.edu/~drew/gln/) dated 30 December at 15:40 UTC lists six successful checks and two without a verdict due to the size of the export. These are counts of checking procedures, not counts of theorems. Neither the scope of the statements nor the translation between different formal libraries follows from that count alone.

The pendulum archive targets Lean 4.38.0-rc2. The external snapshots use Lean 4.34.1. The archived pendulum `README.md` explains the pinned environment and dependencies, including the two intermediate results used by Theorem 10. This review inspected the Lean sources and archived logs. It did not rebuild the three Lean developments or compile a combined proof.
