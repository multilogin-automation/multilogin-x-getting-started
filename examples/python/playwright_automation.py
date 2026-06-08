"""
Automate a Mimic profile with Playwright (screenshot demo).

Save 50% on browser plans: code SAAS50 — https://multilogin.com
More scripts: https://t.me/Multilogin_Scripts_Bot

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_FOLDER_ID="folder-uuid"
    export MLX_PROFILE_ID="profile-uuid"
    python playwright_automation.py
"""

import json
import os
import sys

from playwright.sync_api import sync_playwright

from mlx_client import start_profile, stop_profile, token_from_env

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    profile_id = os.environ.get("MLX_PROFILE_ID", "")

    if not folder_id or not profile_id:
        sys.exit("Set MLX_FOLDER_ID and MLX_PROFILE_ID")

    token = token_from_env()

    with sync_playwright() as pw:
        port = start_profile(token, folder_id, profile_id, automation_type="playwright")
        browser = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
        page = browser.contexts[0].new_page()
        page.goto("https://multilogin.com/")
        page.screenshot(path="example.png")
        page.close()
        stop_profile(token, profile_id)

    print(json.dumps({"status": "ok", "screenshot": "example.png"}, indent=2))
