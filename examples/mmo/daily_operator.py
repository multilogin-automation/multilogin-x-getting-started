"""
Daily MMO operator routine — health check, audit, cookie backup, stop all.

Run every morning before account work.
Save 50%: SAAS50 / MIN50 — https://multilogin.com

Usage:
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    export MLX_PROFILE_ID="profile-for-backup"   # optional
    python daily_operator.py
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from mlx_client import (
    agent_version,
    credentials_from_env,
    export_cookies,
    search_profiles,
    sign_in,
    stop_all_profiles,
    workspace_restrictions,
)

if __name__ == "__main__":
    report: dict = {"routine": "daily_operator", "steps": []}

    # Step 1: Agent
    try:
        agent_version()
        report["steps"].append({"check_agent": "ok"})
    except Exception as exc:
        report["steps"].append({"check_agent": "fail", "error": str(exc)})

    # Step 2: API + workspace stats
    try:
        email, password = credentials_from_env()
        token = sign_in(email, password)
        report["steps"].append({"sign_in": "ok"})
        report["profile_count"] = search_profiles(token, limit=1).get("data", {}).get("total_count", 0)
        report["restrictions"] = workspace_restrictions(token).get("data", {})
    except Exception as exc:
        report["steps"].append({"sign_in": "fail", "error": str(exc)})
        print(json.dumps(report, indent=2))
        sys.exit(1)

    # Step 3: Optional cookie backup
    profile_id = os.environ.get("MLX_PROFILE_ID", "")
    if profile_id:
        try:
            exported = export_cookies(token, profile_id)
            count = len(exported.get("data", {}).get("cookies", []))
            report["steps"].append({"cookie_backup": "ok", "cookies": count})
        except Exception as exc:
            report["steps"].append({"cookie_backup": "fail", "error": str(exc)})

    # Step 4: Stop stray sessions
    try:
        stop_all_profiles(token)
        report["steps"].append({"stop_all": "ok"})
    except Exception as exc:
        report["steps"].append({"stop_all": "fail", "error": str(exc)})

    print(json.dumps(report, indent=2))
