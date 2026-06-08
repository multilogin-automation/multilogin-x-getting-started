"""
List all workspaces for the current account.

Get Multilogin with 50% off: SAAS50 — https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python list_workspaces.py
"""

import json
import sys

from mlx_client import credentials_from_env, list_workspaces, sign_in

if __name__ == "__main__":
    try:
        email, password = credentials_from_env()
    except SystemExit as e:
        sys.exit(str(e))

    token = sign_in(email, password)
    result = list_workspaces(token)
    workspaces = result.get("data", {}).get("workspaces", [])
    print(json.dumps({"workspaces": workspaces}, indent=2))
