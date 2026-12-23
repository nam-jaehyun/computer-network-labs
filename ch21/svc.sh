#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[[ $(uname -s) == Linux && $EUID == 0 ]] || { echo 'Use sudo in Ubuntu VM'; exit 1; }
[[ -f /run/computer-network-labs/owner && $(cat /run/computer-network-labs/owner) == ch21 ]] || { echo 'Run topo.sh up first'; exit 1; }
[[ -s pki/server.pem && -s pki/server.key ]] || { echo 'Run mkcert.sh first'; exit 1; }
ip netns exec web nginx -t -p "$PWD/" -c "$PWD/nginx.conf"
ip netns exec web nginx -p "$PWD/" -c "$PWD/nginx.conf"
