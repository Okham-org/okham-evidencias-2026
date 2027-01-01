#!/usr/bin/env bash
# Start with Lean and the matching Mathlib dependencies on PATH / LEAN_PATH.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "${1:?Supply the path to the Git directory of openai/math}" && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
python3 -B "$here/prepare.py" "$repo" "$work"
cp "$here"/{Comparison,Curvature,Shanks}.lean .
export LEAN_PATH="$work:${LEAN_PATH:?Include Mathlib and all of its dependencies by absolute path}"
lean --version
for m in Track Determinant Sample Hankel Shanks MathComparison Principios/Records Principios/Representation Language Composition Modelos Universal BinaryExample OrderTest OrderLimit LinearFluidInvariant Curvature Comparison; do
  sha256sum "$m.lean"
  if grep -nE '\b(sorry|admit|axiom|unsafe|native_decide)\b' "$m.lean"; then exit 1; fi
  lean -j2 -o "$m.olean" "$m.lean" | tee -a reports.log
done
if grep -E 'sorryAx|warning:|error:' reports.log; then exit 1; fi
test "$(grep -Ec "^'(Forensic|CurvatureComparison)\." reports.log)" = 31
printf 'PASS Lean\n'
