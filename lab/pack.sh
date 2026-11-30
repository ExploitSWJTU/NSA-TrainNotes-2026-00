#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LAB_DIR="$SCRIPT_DIR/linux101-lab"
DIST_DIR="$SCRIPT_DIR/dist"

rm -rf "$LAB_DIR/build" "$LAB_DIR/.venv" "$LAB_DIR/src/__pycache__"
chmod 0644 "$LAB_DIR/scripts/precheck.sh"
mkdir -p "$DIST_DIR"

tar --exclude='.git' -czf "$DIST_DIR/linux101-lab.tar.gz" -C "$SCRIPT_DIR" linux101-lab
echo "[ok] 已生成 $DIST_DIR/linux101-lab.tar.gz"
