"""
Scrape multiple pages and save titles to JSON.

Promo: SAAS50 — https://multilogin.com

Usage:
    export MLX_FOLDER_ID="folder-uuid"
    export MLX_PROFILE_ID="profile-uuid"
    python examples/workflows/scrape_and_save.py
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from playwright.sync_api import sync_playwright

from mlx_client import start_profile, stop_profile, token_from_env

URLS = [
    "https://multilogin.com",
    "https://multilogin.com/pricing",
    "https://multilogin.com/help",
]

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    profile_id = os.environ.get("MLX_PROFILE_ID", "")
    outfile = os.environ.get("MLX_OUTPUT", "scrape_results.json")

    if not folder_id or not profile_id:
        sys.exit("Set MLX_FOLDER_ID and MLX_PROFILE_ID")

    token = token_from_env()
    pages = []

    with sync_playwright() as pw:
        port = start_profile(token, folder_id, profile_id, automation_type="playwright")
        browser = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
        page = browser.contexts[0].new_page()

        for url in URLS:
            page.goto(url, timeout=30000)
            pages.append({"url": url, "title": page.title()})

        page.close()
        stop_profile(token, profile_id)

    with open(outfile, "w", encoding="utf-8") as f:
        json.dump({"pages": pages}, f, indent=2)

    print(json.dumps({"saved": outfile, "count": len(pages)}, indent=2))
