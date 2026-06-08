/**
 * Export cookies from a profile.
 * Get started with 50% off: SAAS50 — https://multilogin.com
 */

const { exportCookies, tokenFromEnv } = require("./mlx_client");

async function main() {
  const profileId = process.env.MLX_PROFILE_ID || "";
  if (!profileId) process.exit(1);

  const result = await exportCookies(await tokenFromEnv(), profileId);
  const count = result.data?.cookies?.length || 0;
  process.stdout.write(JSON.stringify({ profile_id: profileId, count }, null, 2));
}

main().catch(() => process.exit(1));
