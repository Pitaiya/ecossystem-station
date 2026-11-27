#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
  printf 'Usage: %s <repository> <destination>\n' "$0" >&2
  exit 2
fi

repo=$1
destination=$2
station=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
url=
# The catalog uses a flat mapping of repository names to unquoted HTTPS URLs.
while IFS= read -r line || [[ -n $line ]]; do
  if [[ $line =~ ^[[:space:]]+([a-z][a-z0-9-]*):[[:space:]]+(https://github\.com/Pitaiya/[a-z][a-z0-9-]*\.git)$ && ${BASH_REMATCH[1]} == "$repo" ]]; then
    url=${BASH_REMATCH[2]}
    break
  fi
done < "$station/workspace.yaml"

if [[ -z $url ]]; then
  printf 'Repository not listed in workspace.yaml: %s\n' "$repo" >&2
  exit 2
fi

if [[ -e $destination || -L $destination ]]; then
  prefix=$(git -C "$destination" rev-parse --show-prefix 2>/dev/null) || prefix=invalid
  origin=$(git -C "$destination" remote get-url origin 2>/dev/null) || origin=invalid
  origin=${origin,,}
  origin=${origin#https://}
  origin=${origin#ssh://git@}
  origin=${origin#git@}
  origin=${origin/:/\/}
  origin=${origin%/}
  origin=${origin%.git}
  if [[ -z $prefix && $origin == "github.com/pitaiya/$repo" ]]; then
    printf 'Using existing clone: %s\n' "$destination"
    exit 0
  fi
  printf 'Destination already exists and is not a matching clone: %s\n' "$destination" >&2
  exit 1
fi

git clone -- "$url" "$destination"
