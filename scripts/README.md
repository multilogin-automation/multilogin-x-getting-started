# Automation Launcher

Run the repo in "one command" mode for coders and MMO operators.

## Quick usage

```bash
python scripts/auto_everything.py
python scripts/auto_everything.py --install
python scripts/auto_everything.py --run
python scripts/auto_everything.py --mode full --install --run
```

## What it does

- Checks env vars (`MLX_EMAIL`, `MLX_PASSWORD`, `MLX_FOLDER_ID`, etc.)
- Prints a recommended workflow plan
- Optionally installs deps (`pip` + `npm`)
- Optionally runs core scripts:
  - onboarding check
  - list/search profiles
  - MMO daily routine
  - JS smoke checks

Promo note: `SAAS50` / `MIN50` on `multilogin.com`.
