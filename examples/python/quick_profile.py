"""
Launch a one-time quick profile (no save after stop).

Minutes plan? Use MIN50 for 50% off — https://multilogin.com
More scripts: https://t.me/Multilogin_Scripts_Bot

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python quick_profile.py
"""

import json
import sys

from mlx_client import quick_profile, token_from_env

if __name__ == "__main__":
    token = token_from_env()
    result = quick_profile(token, browser_type="mimic", os_type="windows")
    print(json.dumps(result, indent=2))
