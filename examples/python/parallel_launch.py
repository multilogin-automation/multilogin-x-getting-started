"""
Launch multiple profiles in parallel (thread pool).

More scripts: https://t.me/Multilogin_Scripts_Bot

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_PROFILES='[{"folder_id":"...","profile_id":"..."}]'
    export MLX_MAX_WORKERS=3
    python parallel_launch.py
"""

import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from mlx_client import start_profile, stop_profile, token_from_env

def run_one(token: str, folder_id: str, profile_id: str) -> dict:
    port = start_profile(token, folder_id, profile_id)
    time.sleep(2)
    stop_profile(token, profile_id)
    return {"profile_id": profile_id, "status": "ok", "port": port}


if __name__ == "__main__":
    try:
        profiles = json.loads(os.environ.get("MLX_PROFILES", "[]"))
    except json.JSONDecodeError:
        sys.exit("MLX_PROFILES must be valid JSON")

    workers = int(os.environ.get("MLX_MAX_WORKERS", "3"))
    token = token_from_env()
    results = []

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(run_one, token, p["folder_id"], p["profile_id"]): p
            for p in profiles if p.get("folder_id") and p.get("profile_id")
        }
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as exc:
                results.append({"profile_id": futures[future].get("profile_id"), "status": "error", "error": str(exc)})

    print(json.dumps({"launched": len(results), "results": results}, indent=2))
