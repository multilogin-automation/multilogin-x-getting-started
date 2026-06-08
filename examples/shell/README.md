# Shell / cURL Examples

6 zero-dependency scripts via bash + curl.  
**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com)

## Scripts

| Script | Description |
|--------|-------------|
| [`sign_in.sh`](sign_in.sh) | Get bearer token |
| [`list_folders.sh`](list_folders.sh) | List workspace folders |
| [`search_profiles.sh`](search_profiles.sh) | Search profiles |
| [`start_profile.sh`](start_profile.sh) | Start saved profile |
| [`quick_profile.sh`](quick_profile.sh) | Launch quick profile v3 |
| [`stop_all.sh`](stop_all.sh) | Stop all running profiles |

## Usage

```bash
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"
bash sign_in.sh

export MLX_TOKEN="bearer-token"
bash list_folders.sh
bash search_profiles.sh marketing
bash quick_profile.sh
bash stop_all.sh
```

See also: [docs/CLI.md](../../docs/CLI.md)

**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)
