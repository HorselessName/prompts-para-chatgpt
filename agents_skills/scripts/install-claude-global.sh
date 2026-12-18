#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd -- "$(dirname -- "$0")" && pwd -P)"
exec python3 -I "$script_dir/install.py" --agent claude "$@"
