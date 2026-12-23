#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
exec bash ../common/topo.sh ch12 "$@"
