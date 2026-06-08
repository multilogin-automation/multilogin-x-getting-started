# JavaScript Examples

11 Node.js scripts for Multilogin X API.  
**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com) · [Telegram Bot](https://t.me/Multilogin_Scripts_Bot)

## Setup

```bash
cd examples/javascript
npm install
```

## Scripts

| Script | npm script | Description |
|--------|------------|-------------|
| [`mlx_client.js`](mlx_client.js) | — | Shared client library |
| [`check_agent.js`](check_agent.js) | `npm run agent` | Verify agent is running |
| [`list_folders.js`](list_folders.js) | `npm run folders` | List workspace folders |
| [`search_profiles.js`](search_profiles.js) | `npm run search` | Search profiles |
| [`create_profile.js`](create_profile.js) | `npm run create` | Create saved profile |
| [`quick_profile.js`](quick_profile.js) | `npm run quick` | One-time quick profile |
| [`export_cookies.js`](export_cookies.js) | `npm run cookies` | Export cookies |
| [`puppeteer_launch.js`](puppeteer_launch.js) | `npm run puppeteer` | Puppeteer screenshot |
| [`playwright_launch.js`](playwright_launch.js) | `npm run playwright` | Playwright screenshot |
| [`stop_profile.js`](stop_profile.js) | `npm run stop` | Stop running profile |
| [`batch_start.js`](batch_start.js) | `npm run batch` | Batch launch |

## Quick Run

```bash
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"

npm run agent
npm run folders
npm run quick

export MLX_FOLDER_ID="folder-uuid"
export MLX_PROFILE_ID="profile-uuid"
npm run puppeteer
```

## Workflows

[docs/RECIPES.md](../../docs/RECIPES.md)
