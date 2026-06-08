"""
Create a new browser profile via API.

Save 50% on plans: SAAS50 at https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_FOLDER_ID="folder-uuid"
    export MLX_PROFILE_NAME="my-profile"
    python create_profile.py
"""

import json
import os
import sys

from mlx_client import create_profile, token_from_env

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    name = os.environ.get("MLX_PROFILE_NAME", "api-profile")

    if not folder_id:
        sys.exit("Set MLX_FOLDER_ID")

    token = token_from_env()
    result = create_profile(token, name, folder_id)
    print(json.dumps(result, indent=2))
