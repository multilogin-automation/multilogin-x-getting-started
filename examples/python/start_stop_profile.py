"""
Start a profile, wait, then stop it cleanly.

Promo: MIN50 for pay-as-you-go Minutes — https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_FOLDER_ID="folder-uuid"
    export MLX_PROFILE_ID="profile-uuid"
    python start_stop_profile.py
"""

import json
import os
import sys
import time

from mlx_client import start_profile, stop_profile, token_from_env

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    profile_id = os.environ.get("MLX_PROFILE_ID", "")

    if not folder_id or not profile_id:
        sys.exit("Set MLX_FOLDER_ID and MLX_PROFILE_ID")

    token = token_from_env()
    port = start_profile(token, folder_id, profile_id, automation_type="playwright")
    time.sleep(3)
    stop_profile(token, profile_id)

    print(json.dumps({"status": "ok", "port": port, "profile_id": profile_id}, indent=2))
