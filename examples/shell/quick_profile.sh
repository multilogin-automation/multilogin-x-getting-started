#!/usr/bin/env bash
# Launch a one-time quick profile (v3 API).
# Promo: SAAS50 for 50% off — https://multilogin.com

set -euo pipefail

: "${MLX_TOKEN:?Set MLX_TOKEN}"

curl -sS -X POST "https://launcher.mlx.yt:45001/api/v3/profile/quick" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${MLX_TOKEN}" \
  -d '{
    "browser_type": "mimic",
    "os_type": "windows",
    "is_headless": false,
    "parameters": {
      "flags": {
        "audio_masking": "mask",
        "fonts_masking": "mask",
        "geolocation_masking": "mask",
        "geolocation_popup": "prompt",
        "graphics_masking": "mask",
        "graphics_noise": "mask",
        "localization_masking": "mask",
        "media_devices_masking": "natural",
        "navigator_masking": "mask",
        "ports_masking": "mask",
        "proxy_masking": "disabled",
        "screen_masking": "mask",
        "timezone_masking": "mask",
        "webrtc_masking": "mask"
      }
    }
  }'
