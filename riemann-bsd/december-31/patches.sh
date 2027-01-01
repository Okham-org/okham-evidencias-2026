#!/usr/bin/env bash
# Usage: bash patches.sh /absolute/path/to/bare-copy.git /path/to/0001.patch /path/to/0002.patch
# Writes temporary objects only in a disposable bare copy. No working tree changes.
set -euo pipefail
export GIT_DIR="${1:?bare repository required}"
test "$(git rev-parse --is-bare-repository)" = true
base=0364b3e06d1c3b91010358658966a9ae79491f15
tip=a2bbc6fd79ca59f967fa6599169d1e688ca75185
bsd=lean/OAI/NumberTheory/BirchSwinnertonDyer
tree=$(mktemp -d)
trap 'rm -rf -- "$tree"' EXIT
export GIT_INDEX_FILE="$tree/index"
echo "82170036f8a19cd85025bfcc0669139f3e8d12dac473dedbc6b648b3717d2478  $2" | sha256sum -c --quiet
echo "1f21c2a67928c8eccf4231e4a370ec22980a878a3c613189b2784284248c67ee  $3" | sha256sum -c --quiet
git read-tree "$base"
git apply --cached "$2" "$3"
git diff --cached --exit-code "$tip" -- "$bsd"
patched=$(git write-tree)
printf 'BSD patched and merged trees\n'
git rev-parse "$patched:$bsd" "$tip:$bsd"
git diff --exit-code "$base" "$tip" -- "$bsd/BSD/P6"
printf 'Three89 original and merged trees\n'
git rev-parse "$base:$bsd/BSD/P6/Three89" "$tip:$bsd/BSD/P6/Three89"
git ls-tree -r "$tip" "$bsd/BSD/P6/Three89/" | wc -l
git diff --stat "$base" "$tip" -- "$bsd"
