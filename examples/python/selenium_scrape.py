"""
Web scraping with Selenium + Multilogin (Mimic profile).

Get started with 50% off: SAAS50 at https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_FOLDER_ID="folder-uuid"
    export MLX_PROFILE_ID="profile-uuid"
    python selenium_scrape.py
"""

import json
import os
import sys

import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromiumOptions
from selenium.webdriver.common.by import By

from mlx_client import MLX_LAUNCHER, auth_headers, stop_profile, token_from_env

if __name__ == "__main__":
    folder_id = os.environ.get("MLX_FOLDER_ID", "")
    profile_id = os.environ.get("MLX_PROFILE_ID", "")

    if not folder_id or not profile_id:
        sys.exit("Set MLX_FOLDER_ID and MLX_PROFILE_ID")

    token = token_from_env()
    headers = auth_headers(token)

    r = requests.get(
        f"{MLX_LAUNCHER}/profile/f/{folder_id}/p/{profile_id}/start?automation_type=selenium",
        headers=headers,
        timeout=60,
    )
    r.raise_for_status()
    port = r.json()["data"]["port"]

    driver = webdriver.Remote(
        command_executor=f"http://127.0.0.1:{port}",
        options=ChromiumOptions(),
    )

    try:
        driver.get("https://multilogin.com/")
        title = driver.title
        links = len(driver.find_elements(By.TAG_NAME, "a"))
    finally:
        driver.quit()
        stop_profile(token, profile_id)

    print(json.dumps({"status": "ok", "title": title, "links_found": links}, indent=2))
