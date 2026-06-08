"""
Search browser profiles in your workspace.

New here? Get 50% off with SAAS50 at https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python search_profiles.py
    python search_profiles.py "marketing"
"""

import json
import sys

from mlx_client import credentials_from_env, search_profiles, sign_in

if __name__ == "__main__":
    try:
        email, password = credentials_from_env()
    except SystemExit as e:
        sys.exit(str(e))

    query = sys.argv[1] if len(sys.argv) > 1 else ""
    token = sign_in(email, password)
    result = search_profiles(token, search_text=query)

    profiles = [
        {
            "id": p.get("id"),
            "name": p.get("name"),
            "browser_type": p.get("browser_type"),
            "folder_id": p.get("folder_id"),
        }
        for p in result.get("data", {}).get("profiles", [])
    ]

    print(json.dumps({
        "total": result.get("data", {}).get("total_count", 0),
        "profiles": profiles,
    }, indent=2))
