"""
Show workspace limits and usage statistics.

More coupons: https://t.me/Multilogin_Scripts_Bot

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python workspace_stats.py
"""

import json
import sys

from mlx_client import (
    credentials_from_env,
    sign_in,
    workspace_restrictions,
    workspace_statistics,
)

if __name__ == "__main__":
    try:
        email, password = credentials_from_env()
    except SystemExit as e:
        sys.exit(str(e))

    token = sign_in(email, password)
    print(json.dumps({
        "restrictions": workspace_restrictions(token),
        "statistics": workspace_statistics(token),
    }, indent=2))
