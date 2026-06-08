# Python Examples

12 ready-to-run scripts for Multilogin X API.  
**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com) · [Telegram Bot](https://t.me/Multilogin_Scripts_Bot)

## Setup

```bash
cd examples/python
pip install -r requirements.txt
playwright install chromium
cp ../../.env.example ../../.env   # optional
```

## Scripts

| Script | Description |
|--------|-------------|
| [`mlx_client.py`](mlx_client.py) | Shared client library |
| [`check_agent.py`](check_agent.py) | Verify agent is running |
| [`sign_in.py`](sign_in.py) | Get sign-in & automation tokens |
| [`list_folders.py`](list_folders.py) | List workspace folders |
| [`search_profiles.py`](search_profiles.py) | Search profiles |
| [`create_profile.py`](create_profile.py) | Create a saved profile |
| [`quick_profile.py`](quick_profile.py) | Launch one-time quick profile |
| [`start_stop_profile.py`](start_stop_profile.py) | Start → wait → stop |
| [`export_cookies.py`](export_cookies.py) | Export profile cookies |
| [`playwright_automation.py`](playwright_automation.py) | Playwright screenshot |
| [`selenium_scrape.py`](selenium_scrape.py) | Selenium scraping |
| [`batch_launch.py`](batch_launch.py) | Batch launch from JSON |

## Environment Variables

See [`.env.example`](../../.env.example).

## Quick Run

```bash
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"

python check_agent.py
python sign_in.py
python list_folders.py
python quick_profile.py

export MLX_FOLDER_ID="folder-uuid"
export MLX_PROFILE_ID="profile-uuid"
python playwright_automation.py
```

## Workflows

Copy-paste recipes: [docs/RECIPES.md](../../docs/RECIPES.md)
