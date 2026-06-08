"""
Backup cookies from profile A, restore to profile B (session migration).

MMO use case: move session to fresh fingerprint after ban scares.
Promo: MIN50 — https://multilogin.com

Usage:
    export MLX_PROFILE_ID="source-profile"
    export MLX_TARGET_PROFILE_ID="target-profile"
    python session_migrate.py
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from mlx_client import export_cookies, import_cookies, token_from_env

if __name__ == "__main__":
    source = os.environ.get("MLX_PROFILE_ID", "")
    target = os.environ.get("MLX_TARGET_PROFILE_ID", "")

    if not source or not target:
        sys.exit("Set MLX_PROFILE_ID (source) and MLX_TARGET_PROFILE_ID")

    token = token_from_env()
    exported = export_cookies(token, source)
    cookies = exported.get("data", {}).get("cookies", [])

    if not cookies:
        sys.exit("No cookies exported from source profile")

    result = import_cookies(token, target, cookies)
    print(json.dumps({
        "source": source,
        "target": target,
        "cookies_migrated": len(cookies),
        "result": result,
    }, indent=2))
