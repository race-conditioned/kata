#!/usr/bin/env bash
set -euo pipefail

ROOT="$(dirname "$0")"
FILTERS=("$@")

# map short names to numbered dirs
declare -A MAP=(
  [go]="01_go"
  [ts]="02_ts"
  [react]="03_react"
  [nvim]="04_nvim"
  [python]="05_python"
  [shell]="06_shell"
  [git]="07_git"
  [sql]="08_sql"
  [arch - linux]="09_arch-linux"
  [docker]="10_docker"
  [kubernetes]="11_kubernetes"
  [regex]="12_regex"
  [c]="13_c"
  [rust]="14_rust"
  [iac]="15_iac"
  [zig]="16_zig"
)

SEARCH_PATHS=()

if [[ ${#FILTERS[@]} -gt 0 ]]; then
  for f in "${FILTERS[@]}"; do
    if [[ -n "${MAP[$f]:-}" ]]; then
      SEARCH_PATHS+=("$ROOT/${MAP[$f]}")
    else
      echo "Unknown filter: $f"
      echo "Available: ${!MAP[@]}"
      exit 1
    fi
  done
else
  # default: search inside all numbered dirs only
  for d in "$ROOT"/*; do
    [[ -d "$d" ]] && SEARCH_PATHS+=("$d")
  done
fi

# find kata files
mapfile -t files < <(
  find "${SEARCH_PATHS[@]}" -maxdepth 1 -type f \
    -regextype posix-extended \
    -regex '.*/[0-9]{1,3}[-_][^/]+$'
)

if [ ${#files[@]} -eq 0 ]; then
  echo "No kata files found in: ${SEARCH_PATHS[*]}"
  exit 1
fi

# pick a random file
random_file="${files[RANDOM % ${#files[@]}]}"

# show the prompt (first line of the file)
head -n 1 "$random_file"
echo
echo "👉 File: $random_file"
