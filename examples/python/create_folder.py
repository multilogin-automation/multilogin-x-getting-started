"""
Create a new folder in your workspace.

Save 50%: SAAS50 at https://multilogin.com

Usage:
    export MLX_FOLDER_NAME="automation-profiles"
    python create_folder.py
"""

import json
import os
import sys

from mlx_client import create_folder, token_from_env

if __name__ == "__main__":
    name = os.environ.get("MLX_FOLDER_NAME", "")
    if not name:
        sys.exit("Set MLX_FOLDER_NAME")

    result = create_folder(token_from_env(), name)
    print(json.dumps(result, indent=2))
