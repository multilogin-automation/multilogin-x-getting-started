/**
 * Export cookies to JSON file. More scripts: https://t.me/Multilogin_Scripts_Bot
 */

const fs = require("fs");
const { exportCookies, tokenFromEnv } = require("./mlx_client");

async function main() {
  const profileId = process.env.MLX_PROFILE_ID || "";
  const outfile = process.argv[2] || `cookies_${profileId.slice(0, 8)}.json`;
  if (!profileId) process.exit(1);

  const result = await exportCookies(await tokenFromEnv(), profileId);
  const cookies = result.data?.cookies || [];
  fs.writeFileSync(outfile, JSON.stringify({ profile_id: profileId, cookies }, null, 2));
  process.stdout.write(JSON.stringify({ saved: outfile, count: cookies.length }, null, 2));
}

main().catch(() => process.exit(1));
