"""
Retrieve sign-in and automation tokens.

Save 50%: SAAS50 / MIN50 at https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python sign_in.py
"""

import json
import sys

from mlx_client import credentials_from_env, get_automation_token, sign_in

if __name__ == "__main__":
    try:
        email, password = credentials_from_env()
    except SystemExit as e:
        sys.exit(str(e))

    token = sign_in(email, password)
    print(json.dumps({
        "sign_in_token": token,
        "automation_token": get_automation_token(token),
    }, indent=2))
