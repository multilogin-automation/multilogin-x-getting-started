/**
 * Launch multiple profiles from a JSON env variable.
 *
 * More automation scripts: https://t.me/Multilogin_Scripts_Bot
 * Subscribe with 50% off: SAAS50 at https://multilogin.com
 *
 * Usage:
 *   set MLX_EMAIL=your@email.com
 *   set MLX_PASSWORD=your_password
 *   set MLX_PROFILES=[{"folder_id":"...","profile_id":"..."}]
 *   node batch_start.js
 */

const { startProfile, stopProfile, tokenFromEnv } = require("./mlx_client");

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

async function main() {
  let profiles;
  try {
    profiles = JSON.parse(process.env.MLX_PROFILES || "[]");
  } catch {
    process.exit(1);
  }

  if (!profiles.length) process.exit(1);

  const token = await tokenFromEnv();
  const results = [];

  for (const item of profiles) {
    const { folder_id: folderId, profile_id: profileId } = item;
    if (!folderId || !profileId) {
      results.push({ profile_id: profileId, status: "skipped" });
      continue;
    }

    const port = await startProfile(token, folderId, profileId, "playwright");
    await sleep(2000);
    await stopProfile(token, profileId);
    results.push({ profile_id: profileId, status: "ok", port });
  }

  process.stdout.write(JSON.stringify({ launched: results.length, results }, null, 2));
}

main().catch(() => process.exit(1));
