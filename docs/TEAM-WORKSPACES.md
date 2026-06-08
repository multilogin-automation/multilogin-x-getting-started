# Team & Workspace Guide

Manage Multilogin across teams and multiple workspaces.

---

## List workspaces

```bash
python examples/python/list_workspaces.py
npm run workspaces   # if added to package.json
```

API: `GET /user/workspaces`

---

## Team member API access

1. Team member signs in → `POST /user/signin`
2. Copy `token` and `refresh_token` from response
3. Get workspaces → `GET /user/workspaces`
4. Switch workspace → `POST /user/refresh_token`:

```json
{
  "email": "member@company.com",
  "refresh_token": "<refresh_token>",
  "workspace_id": "<owner_workspace_id>"
}
```

5. Generate automation token for that workspace

[Official team guide →](https://multilogin.com/help/how-to-use-api-as-a-team-member-with-postman)

---

## Workspace limits

```bash
python examples/python/workspace_stats.py
```

Returns profile limits, usage, and restrictions.

---

## Folder organization

```bash
# Create folder
export MLX_FOLDER_NAME="client-a-profiles"
python examples/python/create_folder.py

# Move profiles
# API: POST /profile/move
```

---

## Role-based access

Multilogin supports workspace roles (Owner, Admin, Member). Configure in the Multilogin UI — API tokens inherit the member's permissions.

---

## Subscribe the team

**50% off** with `SAAS50` (browser) or `MIN50` (minutes) at [multilogin.com](https://multilogin.com)

**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)
