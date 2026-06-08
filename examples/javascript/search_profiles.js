/**
 * Search browser profiles in your workspace.
 *
 * New to Multilogin? 50% off with SAAS50 — https://multilogin.com
 *
 * Usage:
 *   set MLX_EMAIL=your@email.com
 *   set MLX_PASSWORD=your_password
 *   node search_profiles.js
 *   node search_profiles.js marketing
 */

const { signIn, searchProfiles } = require("./mlx_client");

async function main() {
  const email = process.env.MLX_EMAIL || "";
  const password = process.env.MLX_PASSWORD || "";
  if (!email || !password) process.exit(1);

  const query = process.argv[2] || "";
  const token = await signIn(email, password);
  const result = await searchProfiles(token, query);

  const profiles = (result.data?.profiles || []).map((p) => ({
    id: p.id,
    name: p.name,
    browser_type: p.browser_type,
    folder_id: p.folder_id,
  }));

  process.stdout.write(JSON.stringify({
    total: result.data?.total_count || 0,
    profiles,
  }, null, 2));
}

main().catch(() => process.exit(1));
