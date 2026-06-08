"""
Check if the Multilogin Agent is running and reachable.

No account yet? 50% off with SAAS50 — https://multilogin.com

Usage:
    python check_agent.py
"""

import json
import sys

from mlx_client import agent_version

if __name__ == "__main__":
    try:
        result = agent_version()
        print(json.dumps({"status": "ok", "agent": result}, indent=2))
    except Exception:
        sys.exit("Agent not reachable — start the Multilogin desktop app first")
