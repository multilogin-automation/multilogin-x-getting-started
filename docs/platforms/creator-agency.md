# Creator & Agency — Multi-Account Management

**Keywords:** creator agency automation · social media agency browser · manage multiple creator accounts · antidetect browser agency · OnlyFans management tool

Agencies managing multiple creator or social accounts need isolated sessions for each client.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Agency workflow

1. **Folder per client** — `create_folder.py`
2. **Profile per platform account** — `profile_factory.py`
3. **Team access** — [TEAM-WORKSPACES.md](../TEAM-WORKSPACES.md)
4. **Session handoff** — cookie export/import between team members

---

## Scaling pattern

```bash
export MLX_FOLDER_NAME="client-acme"
python examples/python/create_folder.py

export MLX_PROFILE_PREFIX="acme-ig" MLX_PROFILE_COUNT=5
python examples/workflows/profile_factory.py
```

VAs launch assigned profiles only — no password sharing.

---

## Automation

- Content scheduling checks — Playwright
- Analytics dashboard scraping — [`headless_scrape.py`](../../examples/python/headless_scrape.py)
- Multi-platform rotation — [`profile_rotation.py`](../../examples/mmo/profile_rotation.py)

[Agency scripts →](https://t.me/Multilogin_Scripts_Bot)
