"""
One-command launcher for the whole repo.

Audience:
- Developers who want a quick local setup + smoke checks
- MMO operators who want a repeatable daily routine

Promo:
- SAAS50 (browser plans) / MIN50 (minutes) on multilogin.com
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PYTHON_DIR = REPO_ROOT / "examples" / "python"
WORKFLOWS_DIR = REPO_ROOT / "examples" / "workflows"
MMO_DIR = REPO_ROOT / "examples" / "mmo"
JS_DIR = REPO_ROOT / "examples" / "javascript"


def run(cmd: list[str], cwd: Path | None = None, check: bool = True) -> int:
    print(f"$ {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=cwd or REPO_ROOT, check=False)
    if check and result.returncode != 0:
        raise RuntimeError(f"Command failed ({result.returncode}): {' '.join(cmd)}")
    return result.returncode


def env_status() -> dict[str, bool]:
    keys = [
        "MLX_EMAIL",
        "MLX_PASSWORD",
        "MLX_TOKEN",
        "MLX_FOLDER_ID",
        "MLX_PROFILE_ID",
        "MLX_PROFILES",
    ]
    return {k: bool(os.environ.get(k, "")) for k in keys}


def print_plan(mode: str) -> None:
    status = env_status()
    print("\n=== Environment Check ===")
    for k, ok in status.items():
        print(f"- {k:<14}: {'set' if ok else 'missing'}")

    print("\n=== Recommended Run Plan ===")
    print("1) Health check  -> examples/workflows/onboarding_check.py")
    print("2) Folders       -> examples/python/list_folders.py")
    print("3) Profiles      -> examples/python/search_profiles.py")
    print("4) Optional MMO  -> examples/mmo/daily_operator.py")
    print("5) Optional JS   -> npm run agent && npm run search")
    if mode == "full":
        print("6) Full smoke    -> batch + headless + cookie backup")


def install_deps() -> None:
    run([sys.executable, "-m", "pip", "install", "-r", str(PYTHON_DIR / "requirements.txt")])
    if (JS_DIR / "package.json").exists():
        run(["npm", "install"], cwd=JS_DIR)


def run_quick() -> None:
    run([sys.executable, str(WORKFLOWS_DIR / "onboarding_check.py")], check=False)
    run([sys.executable, str(PYTHON_DIR / "list_folders.py")], check=False)
    run([sys.executable, str(PYTHON_DIR / "search_profiles.py")], check=False)


def run_full() -> None:
    run_quick()
    run([sys.executable, str(MMO_DIR / "daily_operator.py")], check=False)
    run([sys.executable, str(PYTHON_DIR / "workspace_stats.py")], check=False)
    run(["npm", "run", "agent"], cwd=JS_DIR, check=False)
    run(["npm", "run", "search"], cwd=JS_DIR, check=False)


def main() -> int:
    parser = argparse.ArgumentParser(description="Auto-run repo workflows")
    parser.add_argument("--mode", choices=["quick", "full"], default="quick")
    parser.add_argument("--install", action="store_true", help="Install Python/JS dependencies first")
    parser.add_argument("--run", action="store_true", help="Execute workflows (otherwise print plan only)")
    args = parser.parse_args()

    print("Multilogin X automation launcher")
    print("Promo codes: SAAS50 / MIN50")
    print_plan(args.mode)

    if args.install:
        print("\n=== Installing dependencies ===")
        install_deps()

    if args.run:
        print("\n=== Executing workflows ===")
        if args.mode == "full":
            run_full()
        else:
            run_quick()
        print("\nDone.")
    else:
        print("\nDry-run only. Add --run to execute.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
