"""
Full onboarding health check — agent, auth, folders, profiles.

Save 50%: SAAS50 / MIN50 — https://multilogin.com

Usage (from repo root):
    export MLX_EMAIL="your@email.com"
    export MLX_PASSWORD="your_password"
    python examples/workflows/onboarding_check.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))

from mlx_client import (
    agent_version,
    credentials_from_env,
    list_folders,
    list_workspaces,
    search_profiles,
    sign_in,
    workspace_restrictions,
)

if __name__ == "__main__":
    report: dict = {"steps": []}

    try:
        agent_version()
        report["steps"].append({"agent": "ok"})
    except Exception as exc:
        report["steps"].append({"agent": "fail", "error": str(exc)})

    try:
        email, password = credentials_from_env()
        token = sign_in(email, password)
        report["steps"].append({"sign_in": "ok"})
        report["workspaces"] = list_workspaces(token).get("data", {})
        report["folders"] = list_folders(token).get("data", {})
        report["profiles"] = search_profiles(token, limit=5).get("data", {})
        report["restrictions"] = workspace_restrictions(token).get("data", {})
    except SystemExit as exc:
        report["steps"].append({"api": "fail", "error": str(exc)})
    except Exception as exc:
        report["steps"].append({"api": "fail", "error": str(exc)})

    print(json.dumps(report, indent=2))
