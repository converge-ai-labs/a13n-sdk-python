#!/usr/bin/env bash
# Exercise an artifact without letting imports or analysis resolve to the checkout.
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
[[ $# == 1 ]] || { echo 'usage: bash scripts/check-installed.sh WHEEL_OR_SDIST' >&2; exit 1; }
artifact=$(realpath -- "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
uv venv --python 3.13 "$work/venv"
python="$work/venv/bin/python"
uv pip install --python "$python" "$artifact"
cp "$root/scripts/package_smoke.py" "$root/scripts/consumer_typecheck.py" "$work/"
cd "$work"
"$python" -I package_smoke.py
if [[ "$artifact" == *.whl ]]; then
  printf '%s\n' '{"include":["consumer_typecheck.py"],"typeCheckingMode":"strict"}' > pyrightconfig.json
  "$root/.venv/bin/pyright" --project pyrightconfig.json --pythonpath "$python"
  if command -v ty >/dev/null; then
    ty check --python "$python" consumer_typecheck.py
  fi
fi
