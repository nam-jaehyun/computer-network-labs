#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
umask 077
mkdir -p pki
if [[ -e pki/ca.key || -e pki/server.key ]]; then
    echo "Existing lab keys retained; move pki aside before regenerating." >&2
    exit 1
fi
openssl req -x509 -newkey rsa:3072 -nodes -days 90 -sha256 -subj '/CN=Example Lab CA' -keyout pki/ca.key -out pki/ca.pem
openssl req -newkey rsa:2048 -nodes -subj '/O=Example Travel/CN=www.example.com' -keyout pki/server.key -out pki/server.csr
printf 'subjectAltName=DNS:www.example.com\nextendedKeyUsage=serverAuth\nbasicConstraints=CA:FALSE\n' > pki/server.ext
openssl x509 -req -in pki/server.csr -CA pki/ca.pem -CAkey pki/ca.key -CAcreateserial -days 90 -sha256 -extfile pki/server.ext -out pki/server.pem
openssl verify -CAfile pki/ca.pem -verify_hostname www.example.com pki/server.pem
