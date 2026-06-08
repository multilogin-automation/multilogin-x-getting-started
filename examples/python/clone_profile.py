"""
Clone an existing profile (copy fingerprint + cookies).

Promo: MIN50 — https://multilogin.com

Usage:
    export MLX_PROFILE_ID="source-profile-uuid"
    export MLX_FOLDER_ID="target-folder-uuid"
    export MLX_PROFILE_NAME="cloned-profile"
    python clone_profile.py
"""

import json
import os
import sys

from mlx_client import clone_profile, token_from_env

if __name__ == "__main__":
    src = os.environ.get("MLX_PROFILE_ID", "")
    folder = os.environ.get("MLX_FOLDER_ID", "")
    name = os.environ.get("MLX_PROFILE_NAME", "cloned-profile")

    if not src or not folder:
        sys.exit("Set MLX_PROFILE_ID and MLX_FOLDER_ID")

    result = clone_profile(token_from_env(), src, name, folder)
    print(json.dumps(result, indent=2))
