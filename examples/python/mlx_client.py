"""
Shared Multilogin X API client.

Save 50% at checkout: SAAS50 (browser plans) or MIN50 (minutes) — https://multilogin.com
More scripts & coupons: https://t.me/Multilogin_Scripts_Bot
"""

import hashlib
import os
from typing import Any

import requests

MLX_BASE = "https://api.multilogin.com"
MLX_LAUNCHER_V1 = "https://launcher.mlx.yt:45001/api/v1"
MLX_LAUNCHER = "https://launcher.mlx.yt:45001/api/v2"
MLX_LAUNCHER_V3 = "https://launcher.mlx.yt:45001/api/v3"
HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}

DEFAULT_FLAGS = {
    "audio_masking": "mask",
    "fonts_masking": "mask",
    "geolocation_masking": "mask",
    "geolocation_popup": "prompt",
    "graphics_masking": "mask",
    "graphics_noise": "mask",
    "localization_masking": "mask",
    "media_devices_masking": "natural",
    "navigator_masking": "mask",
    "ports_masking": "mask",
    "proxy_masking": "disabled",
    "screen_masking": "mask",
    "timezone_masking": "mask",
    "webrtc_masking": "mask",
}


def sign_in(email: str, password: str) -> str:
    payload = {
        "email": email,
        "password": hashlib.md5(password.encode()).hexdigest(),
    }
    r = requests.post(f"{MLX_BASE}/user/signin", json=payload, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()["data"]["token"]


def get_automation_token(bearer_token: str, expiration: str = "24h") -> str:
    headers = {**HEADERS, "Authorization": f"Bearer {bearer_token}"}
    r = requests.get(
        f"{MLX_BASE}/workspace/automation_token",
        params={"expiration_period": expiration},
        headers=headers,
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["data"]["token"]


def auth_headers(token: str) -> dict[str, str]:
    return {**HEADERS, "Authorization": f"Bearer {token}"}


def agent_version() -> dict[str, Any]:
    r = requests.get(f"{MLX_LAUNCHER_V1}/version", headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.json()


def list_folders(token: str) -> dict[str, Any]:
    r = requests.get(
        f"{MLX_BASE}/workspace/folders",
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def search_profiles(token: str, search_text: str = "", limit: int = 10) -> dict[str, Any]:
    body = {
        "is_removed": False,
        "limit": limit,
        "offset": 0,
        "search_text": search_text,
        "storage_type": "all",
        "order_by": "created_at",
        "sort": "desc",
    }
    r = requests.post(
        f"{MLX_BASE}/profile/search",
        json=body,
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def create_profile(
    token: str,
    name: str,
    folder_id: str,
    browser_type: str = "mimic",
    os_type: str = "windows",
) -> dict[str, Any]:
    body = {
        "name": name,
        "folder_id": folder_id,
        "browser_type": browser_type,
        "os_type": os_type,
        "parameters": {
            "flags": DEFAULT_FLAGS,
            "storage": {
                "bookmarks": True,
                "cookies": True,
                "extensions": True,
                "history": True,
                "local_storage": True,
                "passwords": True,
            },
        },
    }
    r = requests.post(
        f"{MLX_BASE}/profile/create",
        json=body,
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def quick_profile(
    token: str,
    browser_type: str = "mimic",
    os_type: str = "windows",
    headless: bool = False,
    automation: str | None = None,
) -> dict[str, Any]:
    body: dict[str, Any] = {
        "browser_type": browser_type,
        "os_type": os_type,
        "is_headless": headless,
        "parameters": {"flags": DEFAULT_FLAGS},
    }
    if automation:
        body["automation"] = automation

    r = requests.post(
        f"{MLX_LAUNCHER_V3}/profile/quick",
        json=body,
        headers=auth_headers(token),
        timeout=60,
    )
    r.raise_for_status()
    return r.json()


def start_profile(
    token: str,
    folder_id: str,
    profile_id: str,
    automation_type: str = "playwright",
    headless: bool = False,
) -> int:
    url = (
        f"{MLX_LAUNCHER}/profile/f/{folder_id}/p/{profile_id}/start"
        f"?automation_type={automation_type}&headless_mode={'true' if headless else 'false'}"
    )
    r = requests.get(url, headers=auth_headers(token), timeout=60)
    r.raise_for_status()
    return r.json()["data"]["port"]


def stop_profile(token: str, profile_id: str) -> None:
    r = requests.get(
        f"{MLX_LAUNCHER}/profile/stop/p/{profile_id}",
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()


def export_cookies(token: str, profile_id: str) -> dict[str, Any]:
    r = requests.post(
        f"{MLX_LAUNCHER_V1}/cookies/export",
        json={"profile_id": profile_id},
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def import_cookies(token: str, profile_id: str, cookies: list[dict[str, Any]]) -> dict[str, Any]:
    r = requests.post(
        f"{MLX_LAUNCHER_V1}/cookies/import",
        json={"profile_id": profile_id, "cookies": cookies},
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def list_workspaces(token: str) -> dict[str, Any]:
    r = requests.get(
        f"{MLX_BASE}/user/workspaces",
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def refresh_token(email: str, refresh: str, workspace_id: str | None = None) -> dict[str, Any]:
    body: dict[str, Any] = {"email": email, "refresh_token": refresh}
    if workspace_id:
        body["workspace_id"] = workspace_id
    r = requests.post(f"{MLX_BASE}/user/refresh_token", json=body, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()


def workspace_restrictions(token: str) -> dict[str, Any]:
    r = requests.get(
        f"{MLX_BASE}/workspace/restrictions",
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def workspace_statistics(token: str) -> dict[str, Any]:
    r = requests.get(
        f"{MLX_BASE}/workspace/statistics",
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def create_folder(token: str, name: str) -> dict[str, Any]:
    r = requests.post(
        f"{MLX_BASE}/workspace/folder/create",
        json={"name": name},
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def update_profile(token: str, profile_id: str, name: str | None = None, **params: Any) -> dict[str, Any]:
    body: dict[str, Any] = {"profile_id": profile_id}
    if name:
        body["name"] = name
    if params:
        body["parameters"] = params
    r = requests.post(
        f"{MLX_BASE}/profile/update",
        json=body,
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def clone_profile(
    token: str,
    profile_id: str,
    name: str,
    folder_id: str,
    include_cookies: bool = True,
) -> dict[str, Any]:
    body = {
        "profile_id": profile_id,
        "name": name,
        "folder_id": folder_id,
        "include_cookies": include_cookies,
        "include_extensions": True,
        "include_bookmarks": True,
    }
    r = requests.post(
        f"{MLX_BASE}/profile/clone",
        json=body,
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def remove_profile(token: str, profile_ids: list[str], permanently: bool = False) -> dict[str, Any]:
    r = requests.post(
        f"{MLX_BASE}/profile/remove",
        json={"ids": profile_ids, "permanently": permanently},
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def move_profiles(token: str, profile_ids: list[str], folder_id: str) -> dict[str, Any]:
    r = requests.post(
        f"{MLX_BASE}/profile/move",
        json={"profile_ids": profile_ids, "folder_id": folder_id},
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def profile_metas(token: str, profile_ids: list[str]) -> dict[str, Any]:
    r = requests.post(
        f"{MLX_BASE}/profile/metas",
        json={"ids": profile_ids},
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def stop_all_profiles(token: str) -> dict[str, Any]:
    r = requests.get(
        f"{MLX_LAUNCHER_V1}/profile/stop_all",
        headers=auth_headers(token),
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def credentials_from_env() -> tuple[str, str]:
    email = os.environ.get("MLX_EMAIL", "")
    password = os.environ.get("MLX_PASSWORD", "")
    if not email or not password:
        raise SystemExit("Set MLX_EMAIL and MLX_PASSWORD environment variables")
    return email, password


def token_from_env() -> str:
    email, password = credentials_from_env()
    env_token = os.environ.get("MLX_TOKEN", "")
    if env_token:
        return env_token
    return get_automation_token(sign_in(email, password))
