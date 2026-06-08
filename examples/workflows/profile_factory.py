"""
Create multiple profiles in a folder (profile factory pattern).

More scripts: https://t.me/Multilogin_Scripts_Bot

Usage:
    export MLX_FOLDER_ID="folder-uuid"
    export MLX_PROFILE_PREFIX="shop"
    export MLX_PROFILE_COUNT=3
    python examples/workflows/profile_factory.py
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from mlx_client import create_profile, token_from_env

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    prefix = os.environ.get("MLX_PROFILE_PREFIX", "auto")
    count = int(os.environ.get("MLX_PROFILE_COUNT", "3"))

    if not folder_id:
        sys.exit("Set MLX_FOLDER_ID")

    token = token_from_env()
    created = []

    for i in range(1, count + 1):
        name = f"{prefix}-{i:02d}"
        result = create_profile(token, name, folder_id)
        created.append({"name": name, "result": result.get("data", result)})

    print(json.dumps({"created": len(created), "profiles": created}, indent=2))
