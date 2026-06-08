#!/usr/bin/env bash
# Sign in to Multilogin API and print bearer token (MD5 password hash).
# Save 50%: SAAS50 / MIN50 — https://multilogin.com

set -euo pipefail

: "${MLX_EMAIL:?Set MLX_EMAIL}"
: "${MLX_PASSWORD:?Set MLX_PASSWORD}"

PASS_HASH=$(echo -n "$MLX_PASSWORD" | md5sum | awk '{print $1}')

curl -sS -X POST "https://api.multilogin.com/user/signin" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$MLX_EMAIL\",\"password\":\"$PASS_HASH\"}"
