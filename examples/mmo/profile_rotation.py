"""
Rotate through multiple profiles — open, wait, close each sequentially.

MMO pattern: manage many accounts without manual clicking.
Save 50%: SAAS50 — https://multilogin.com

Usage:
    export MLX_PROFILES='[{"folder_id":"...","profile_id":"..."}]'
    export MLX_ROTATE_DELAY=5
    python profile_rotation.py
"""

import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from mlx_client import start_profile, stop_profile, token_from_env

if __name__ == "__main__":
    try:
        profiles = json.loads(os.environ.get("MLX_PROFILES", "[]"))
    except json.JSONDecodeError:
        sys.exit("MLX_PROFILES must be valid JSON array")

    delay = int(os.environ.get("MLX_ROTATE_DELAY", "5"))
    token = token_from_env()
    log = []

    for item in profiles:
        folder_id = item.get("folder_id", "")
        profile_id = item.get("profile_id", "")
        if not folder_id or not profile_id:
            continue
        port = start_profile(token, folder_id, profile_id)
        time.sleep(delay)
        stop_profile(token, profile_id)
        log.append({"profile_id": profile_id, "port": port, "status": "ok"})

    print(json.dumps({"rotated": len(log), "log": log}, indent=2))
