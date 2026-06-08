#!/usr/bin/env bash
# List workspace folders. Promo: MIN50 — https://multilogin.com
set -euo pipefail
: "${MLX_TOKEN:?Set MLX_TOKEN}"

curl -sS "https://api.multilogin.com/workspace/folders" \
  -H "Accept: application/json" \
  -H "Authorization: Bearer ${MLX_TOKEN}"
