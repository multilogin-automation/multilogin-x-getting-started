#!/usr/bin/env bash
# Stop all running profiles. Save 50%: SAAS50 — https://multilogin.com
set -euo pipefail
: "${MLX_TOKEN:?Set MLX_TOKEN}"

curl -sS "https://launcher.mlx.yt:45001/api/v1/profile/stop_all" \
  -H "Accept: application/json" \
  -H "Authorization: Bearer ${MLX_TOKEN}"
