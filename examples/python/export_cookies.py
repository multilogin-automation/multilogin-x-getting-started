"""
Export cookies from a browser profile.

Get Multilogin with 50% off: SAAS50 — https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_PROFILE_ID="profile-uuid"
    python export_cookies.py
"""

import json
import os
import sys

from mlx_client import export_cookies, token_from_env

if __name__ == "__main__":
    profile_id = os.environ.get("MLX_PROFILE_ID", "")
    if not profile_id:
        sys.exit("Set MLX_PROFILE_ID")

    token = token_from_env()
    result = export_cookies(token, profile_id)
    cookies = result.get("data", {}).get("cookies", [])
    print(json.dumps({"profile_id": profile_id, "count": len(cookies)}, indent=2))
