#!/usr/bin/env bash
# Publish one verified main commit to all managed Codex installations.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOSTS=("$@")
if [[ $# -eq 0 || "${1:-}" == --list-hosts ]]; then
  HOSTS=()
  while read -r host || [[ -n "$host" ]]; do
    [[ -z "$host" ]] || HOSTS+=("$host")
  done < "$SCRIPT_DIR/gpu-hosts.txt"
fi
[[ -n "${HOSTS[*]:-}" ]] || exit 1
if [[ "${1:-}" == --list-hosts ]]; then
  printf '%s\n' "${HOSTS[@]}"
  exit
fi

tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
repo="${SKILLS_RELEASE_REPO:-$SCRIPT_DIR/..}"
if [[ -z "${SKILLS_RELEASE_REPO:-}" && ! -e "$repo/.git" ]]; then
  repo="$tmp/release"
  git clone -q --single-branch -b main https://github.com/JasperPWang/lab-codex-skills.git "$repo"
fi
test -e "$repo/.git"
cd "$repo"
head=$(git rev-parse refs/heads/main)
published=$(git ls-remote --exit-code origin refs/heads/main)
status=$(git status --porcelain)
[[ "$head" == "$(git rev-parse HEAD)" && "$published" == "$head"$'\t'refs/heads/main && -z "$status" ]] || {
  echo "Expected a clean checkout of the published main commit." >&2
  exit 1
}

SSH=(ssh -o BatchMode=yes -o ConnectTimeout=15 -o ServerAliveInterval=10 -o ServerAliveCountMax=3)

deploy() {
  local host=$1 base bundle
  local exclude=""
  [[ "$host" =~ ^[a-zA-Z0-9_][a-zA-Z0-9_.-]*$ ]] || return 1
  base=$("${SSH[@]}" "$host" 'set -eu
    if test -e "$HOME/lab-codex-skills"; then
      cd "$HOME/lab-codex-skills"
      test -d .git
      test "$(git rev-parse --abbrev-ref HEAD)" = main
      status=$(git status --porcelain)
      test -z "$status" || { echo "Dirty checkout; no stash made" >&2; exit 1; }
      git rev-parse HEAD
    else
      echo initial
    fi') || return 1
  if [[ "$base" != initial ]]; then
    [[ "$base" =~ ^[a-f0-9]{40}$ ]] || return 1
    git merge-base --is-ancestor "$base" "$head" || return 1
    exclude="^$base"
  fi
  bundle="$tmp/$base.bundle"
  if [[ "$base" == "$head" ]]; then
    bundle=/dev/null
  elif [[ ! -s "$bundle" ]]; then
    git bundle create "$bundle" refs/heads/main ${exclude:+"$exclude"} || return 1
  fi

  "${SSH[@]}" "$host" "bash -c '$(remote_script)' _ $base $head" < "$bundle" || return 1
}

remote_script() {
  cat <<'REMOTE'
set -eu
base=$1
head=$2
repo="$HOME/lab-codex-skills"
if test "$base" != "$head"; then
  bundle=$(mktemp)
  trap "rm -f \"$bundle\"" EXIT
  dd bs=1M of="$bundle" status=none
  test "$(git bundle list-heads "$bundle" refs/heads/main | cut -c1-40)" = "$head"
  if test "$base" = initial; then
    test ! -e "$repo"
    git clone -q -b main "$bundle" "$repo"
    git -C "$repo" remote set-url origin https://github.com/JasperPWang/lab-codex-skills.git
  else
    cd "$repo"
    test "$(git rev-parse HEAD)" = "$base"
    git fetch -q "$bundle" refs/heads/main:refs/remotes/origin/main
    git -c merge.autoStash=false merge -q --ff-only "$head"
  fi
fi
cd "$repo"
test "$(git rev-parse HEAD)" = "$head"
status=$(git status --porcelain)
test -z "$status"
live="$HOME/.codex/skills"
mkdir -p "$live"
ensure_link() {
  local name=$1 link="$live/$2"
  test -f "$repo/$name/SKILL.md"
  if ! test -e "$link" && ! test -L "$link"; then
    ln -s "$repo/$name" "$link"
  fi
  test "$link" -ef "$repo/$name" || { echo "Unmanaged path: $link" >&2; exit 1; }
}
count=0
for entry in */SKILL.md; do
  name=${entry%/SKILL.md}
  ensure_link "$name" "$name"
  count=$((count+1))
done
ensure_link feishu-doc-workflow feishu-cli
ensure_link llm-wiki-skill llm-wiki
ensure_link paper-to-slides-skill paper-to-slides
python3 -B scripts/delivery_rules.py --apply
echo "$head: $count skills verified"
REMOTE
}

failed=()
for host in "${HOSTS[@]}"; do
  echo "Syncing $host"
  deploy "$host" || failed+=("$host")
done
if [[ -n "${failed[*]:-}" ]]; then
  echo "Pending: ${failed[*]}" >&2
  exit 1
fi
echo "All ${#HOSTS[@]} targets verified."
