# JavaScript Examples

Node.js examples for Multilogin X automation with Puppeteer.

## Setup

```bash
cd examples/javascript
npm install
```

Ensure the **Multilogin Agent** is running before launching profiles.

## Launch profile with Puppeteer

```bash
# Windows (PowerShell)
$env:MLX_EMAIL="your@email.com"
$env:MLX_PASSWORD="your_password"
$env:MLX_FOLDER_ID="your-folder-uuid"
$env:MLX_PROFILE_ID="your-profile-uuid"
node puppeteer_launch.js

# macOS / Linux
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"
export MLX_FOLDER_ID="your-folder-uuid"
export MLX_PROFILE_ID="your-profile-uuid"
node puppeteer_launch.js
```

The script connects to the profile's remote debugging port, navigates to multilogin.com, and saves `example.png`.

## Find folder and profile IDs

Use the Multilogin API or workspace UI to get your `folder_id` and `profile_id` UUIDs.

## Official reference

- [Puppeteer automation example (Multilogin)](https://multilogin.com/help/puppeteer-automation-example)
