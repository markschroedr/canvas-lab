#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
[[ -z "$(git status --porcelain -- projects core)" ]] || { echo 'Build from a clean checkout.' >&2; exit 1; }
uv run --no-project --python 3.12 --with pyinstaller==6.21.0 --with pyobjc-framework-Cocoa \
  pyinstaller 'Canvas Lab.spec'
