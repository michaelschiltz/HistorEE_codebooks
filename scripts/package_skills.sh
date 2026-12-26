#!/usr/bin/env bash
# Package the HistorEE agent skills as .skill archives, for installing them in a
# place that does not read the repositories directly (the maintainer's claude.ai
# account, a user's global skills folder, another agent's skill upload).
#
# The repository copies under .agents/skills/ are canonical (AGENTS.md, Skills).
# An installed copy is built from them with this script and never edited where it
# is installed; a change goes into the repo, is committed, and is packaged again.
#
# A .skill archive is a zip whose top level is the skill's own folder
# (<name>/SKILL.md, <name>/references/...), which is what claude.ai's skill upload
# expects; other agents take the folder itself, unzipped.
#
# Usage, from the codebooks root:
#   scripts/package_skills.sh                 # writes to _skills-dist/
#   scripts/package_skills.sh OUTDIR          # writes to OUTDIR
#   scripts/package_skills.sh OUTDIR VAULT    # vault clone elsewhere than ../HistorEE_vault
#
# Reads nothing outside the two repos, runs no git, and overwrites only the
# archives it writes. _skills-dist/ is gitignored.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-$root/_skills-dist}"
vault="${2:-$root/../HistorEE_vault}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"

if command -v sha256sum >/dev/null 2>&1; then sha() { sha256sum "$1" | cut -d' ' -f1; }
else sha() { shasum -a 256 "$1" | cut -d' ' -f1; }; fi

n=0
for base in "$root/.agents/skills" "$vault/.agents/skills"; do
  [ -d "$base" ] || { echo "skip: no $base" >&2; continue; }
  for dir in "$base"/*/; do
    name="$(basename "$dir")"
    [ -f "$dir/SKILL.md" ] || { echo "skip: $name has no SKILL.md" >&2; continue; }
    version="$(sed -n 's/^[[:space:]]*version:[[:space:]]*"\{0,1\}\([^"]*\)"\{0,1\}[[:space:]]*$/\1/p' "$dir/SKILL.md" | head -1)"
    archive="$out/$name.skill"
    rm -f "$archive"
    (cd "$base" && zip -rqX "$archive" "$name" -x '*.DS_Store')
    printf '%-32s version %-12s sha256 %s\n' "$name" "${version:-unversioned}" "$(sha "$archive")"
    n=$((n + 1))
  done
done
echo "$n skill(s) packaged in $out"
