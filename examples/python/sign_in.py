"""
Multilogin X API — Sign in and retrieve authentication token.

Based on the official Multilogin Python guide:
https://multilogin.com/help/en_US/custom-api-scripts-with-python/retrieve-token-python

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python sign_in.py
"""

import hashlib
import json
import os
import sys

import requests

MLX_BASE = "https://api.multilogin.com"
HEADERS = {"Accept": "application/json"}


def sign_in(email: str, password: str) -> str:
    """Authenticate with Multilogin API and return bearer token."""
    payload = {
        "email": email,
        "password": hashlib.md5(password.encode()).hexdigest(),
    }
    response = requests.post(
        f"{MLX_BASE}/user/signin",
        json=payload,
        headers=HEADERS,
        timeout=30,
    )

    if response.status_code != 200:
        sys.exit(f"Sign-in failed ({response.status_code})")

    token = response.json().get("data", {}).get("token")
    if not token:
        sys.exit("Sign-in failed: no token in response")

    return token


def get_automation_token(bearer_token: str, expiration: str = "24h") -> str:
    """Generate a long-lived automation token."""
    headers = {
        **HEADERS,
        "Authorization": f"Bearer {bearer_token}",
    }
    response = requests.get(
        f"{MLX_BASE}/workspace/automation_token",
        params={"expiration_period": expiration},
        headers=headers,
        timeout=30,
    )

    if response.status_code != 200:
        sys.exit(f"Automation token failed ({response.status_code})")

    return response.json()["data"]["token"]


if __name__ == "__main__":
    email = os.environ.get("MLX_EMAIL", "")
    password = os.environ.get("MLX_PASSWORD", "")

    if not email or not password:
        sys.exit("Set MLX_EMAIL and MLX_PASSWORD environment variables")

    token = sign_in(email, password)
    print(json.dumps({
        "sign_in_token": token,
        "automation_token": get_automation_token(token),
    }, indent=2))
