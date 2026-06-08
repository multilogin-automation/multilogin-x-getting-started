"""
List workspace folders (get folder_id for profile scripts).

Promo: SAAS50 / MIN50 — https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python list_folders.py
"""

import json
import sys

from mlx_client import credentials_from_env, list_folders, sign_in

if __name__ == "__main__":
    try:
        email, password = credentials_from_env()
    except SystemExit as e:
        sys.exit(str(e))

    token = sign_in(email, password)
    result = list_folders(token)
    folders = [
        {"id": f.get("id"), "name": f.get("name")}
        for f in result.get("data", {}).get("folders", result.get("data", []))
        if isinstance(f, dict)
    ]
    print(json.dumps({"folders": folders}, indent=2))
