# CLI Automation Guide

Use Multilogin from the terminal without writing full scripts.

**Save 50%:** `SAAS50` / `MIN50` — [multilogin.com](https://multilogin.com)

---

## Official MLX CLI (Python package)

Install the community SDK:

```bash
pip install multilogin
mlx credentials   # set email/password
mlx agent status  # check agent
mlx ping          # expect "pong"
mlx quick         # launch quick profile
mlx sessions      # list active sessions
mlx token         # print auth token
```

Docs: [pypi.org/project/multilogin](https://pypi.org/project/multilogin/)

---

## Shell scripts in this repo

No install required — just `curl`:

```bash
cd examples/shell
export MLX_EMAIL="you@mail.com"
export MLX_PASSWORD="secret"
bash sign_in.sh

export MLX_TOKEN="bearer-token"
bash list_folders.sh
bash search_profiles.sh "marketing"
bash start_profile.sh
bash quick_profile.sh
bash stop_all.sh
```

[Shell README](../examples/shell/README.md)

---

## PowerShell (Windows)

```powershell
.\examples\powershell\quick_start.ps1 -Email "you@mail.com" -Password "secret" -FolderId "..." -ProfileId "..."
```

---

## When to use CLI vs code

| Task | Best tool |
|------|-----------|
| Quick test | Shell / `mlx ping` |
| One-off start | `start_profile.sh` |
| Production automation | Python / JavaScript examples |
| No-code exploration | Postman |

[Recipes →](RECIPES.md) · [API Cheatsheet →](API-CHEATSHEET.md)
