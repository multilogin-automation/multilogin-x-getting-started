/**
 * Stop a running browser profile.
 *
 * Save 50%: SAAS50 / MIN50 — https://multilogin.com
 *
 * Usage:
 *   set MLX_EMAIL=your@email.com
 *   set MLX_PASSWORD=your_password
 *   set MLX_PROFILE_ID=profile-uuid
 *   node stop_profile.js
 */

const { stopProfile, tokenFromEnv } = require("./mlx_client");

async function main() {
  const profileId = process.env.MLX_PROFILE_ID || "";
  if (!profileId) process.exit(1);

  const token = await tokenFromEnv();
  await stopProfile(token, profileId);

  process.stdout.write(JSON.stringify({ status: "ok", profile_id: profileId }, null, 2));
}

main().catch(() => process.exit(1));
