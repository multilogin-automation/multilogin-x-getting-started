"""
Check which profiles exist vs your rotation list (audit before MMO session).

Save 50%: SAAS50 at https://multilogin.com

Usage:
    export MLX_PROFILES='[{"folder_id":"...","profile_id":"..."}]'
    python audit_profiles.py
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from mlx_client import search_profiles, token_from_env

if __name__ == "__main__":
    try:
        wanted = json.loads(os.environ.get("MLX_PROFILES", "[]"))
    except json.JSONDecodeError:
        sys.exit("MLX_PROFILES must be valid JSON")

    token = token_from_env()
    all_profiles = search_profiles(token, limit=100).get("data", {}).get("profiles", [])
    known_ids = {p.get("id") for p in all_profiles}

    audit = []
    for item in wanted:
        pid = item.get("profile_id", "")
        audit.append({
            "profile_id": pid,
            "exists": pid in known_ids,
            "folder_id": item.get("folder_id"),
        })

    print(json.dumps({"total_in_workspace": len(all_profiles), "audit": audit}, indent=2))
