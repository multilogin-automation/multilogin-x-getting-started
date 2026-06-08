#!/usr/bin/env bash
# Start a Multilogin browser profile via local launcher.
# More scripts: https://t.me/Multilogin_Scripts_Bot

set -euo pipefail

: "${MLX_TOKEN:?Set MLX_TOKEN (run sign_in.sh first)}"
: "${MLX_FOLDER_ID:?Set MLX_FOLDER_ID}"
: "${MLX_PROFILE_ID:?Set MLX_PROFILE_ID}"

AUTOMATION="${MLX_AUTOMATION:-playwright}"

curl -sS -G "https://launcher.mlx.yt:45001/api/v2/profile/f/${MLX_FOLDER_ID}/p/${MLX_PROFILE_ID}/start" \
  -H "Accept: application/json" \
  -H "Authorization: Bearer ${MLX_TOKEN}" \
  --data-urlencode "automation_type=${AUTOMATION}" \
  --data-urlencode "headless_mode=false"
