#!/usr/bin/env bash
# Search profiles. More scripts: https://t.me/Multilogin_Scripts_Bot
set -euo pipefail
: "${MLX_TOKEN:?Set MLX_TOKEN}"

QUERY="${1:-}"

curl -sS -X POST "https://api.multilogin.com/profile/search" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${MLX_TOKEN}" \
  -d "{\"is_removed\":false,\"limit\":10,\"offset\":0,\"search_text\":\"${QUERY}\",\"storage_type\":\"all\",\"order_by\":\"created_at\",\"sort\":\"desc\"}"
