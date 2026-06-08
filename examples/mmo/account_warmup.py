"""
Account warmup — visit URLs with human-like delays before main work.

Ban prevention pattern for MMO / multi-accounting.
More scripts: https://t.me/Multilogin_Scripts_Bot

Usage:
    export MLX_FOLDER_ID="..." MLX_PROFILE_ID="..."
    export MLX_WARMUP_URLS="https://google.com,https://youtube.com,https://wikipedia.org"
    python account_warmup.py
"""

import json
import os
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from playwright.sync_api import sync_playwright

from mlx_client import start_profile, stop_profile, token_from_env

DEFAULT_URLS = [
    "https://www.google.com",
    "https://www.youtube.com",
    "https://www.wikipedia.org",
    "https://www.reddit.com",
]

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    profile_id = os.environ.get("MLX_PROFILE_ID", "")
    urls = os.environ.get("MLX_WARMUP_URLS", ",".join(DEFAULT_URLS)).split(",")

    if not folder_id or not profile_id:
        sys.exit("Set MLX_FOLDER_ID and MLX_PROFILE_ID")

    token = token_from_env()
    visited = []

    with sync_playwright() as pw:
        port = start_profile(token, folder_id, profile_id, automation_type="playwright")
        page = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}").contexts[0].new_page()

        for url in urls:
            url = url.strip()
            if not url:
                continue
            page.goto(url, timeout=30000)
            time.sleep(random.uniform(3, 8))
            visited.append(url)

        page.close()
        stop_profile(token, profile_id)

    print(json.dumps({"warmed": len(visited), "urls": visited}, indent=2))
