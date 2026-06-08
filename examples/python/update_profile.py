"""
Rename or update a profile.

Save 50%: SAAS50 at https://multilogin.com

Usage:
    export MLX_PROFILE_ID="profile-uuid"
    export MLX_PROFILE_NAME="new-name"
    python update_profile.py
"""

import json
import os
import sys

from mlx_client import token_from_env, update_profile

if __name__ == "__main__":
    profile_id = os.environ.get("MLX_PROFILE_ID", "")
    name = os.environ.get("MLX_PROFILE_NAME", "")

    if not profile_id or not name:
        sys.exit("Set MLX_PROFILE_ID and MLX_PROFILE_NAME")

    result = update_profile(token_from_env(), profile_id, name=name)
    print(json.dumps(result, indent=2))
