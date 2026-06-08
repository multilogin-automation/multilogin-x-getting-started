"""
Stop every running browser profile at once.

Save 50%: SAAS50 / MIN50 — https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python stop_all_profiles.py
"""

import json

from mlx_client import stop_all_profiles, token_from_env

if __name__ == "__main__":
    result = stop_all_profiles(token_from_env())
    print(json.dumps(result, indent=2))
