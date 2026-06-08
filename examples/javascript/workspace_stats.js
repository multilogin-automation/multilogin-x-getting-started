/**
 * Workspace limits and statistics.
 * More scripts: https://t.me/Multilogin_Scripts_Bot
 */

const { signIn, workspaceRestrictions, workspaceStatistics } = require("./mlx_client");

async function main() {
  const email = process.env.MLX_EMAIL || "";
  const password = process.env.MLX_PASSWORD || "";
  if (!email || !password) process.exit(1);

  const token = await signIn(email, password);
  const [restrictions, statistics] = await Promise.all([
    workspaceRestrictions(token),
    workspaceStatistics(token),
  ]);
  process.stdout.write(JSON.stringify({ restrictions, statistics }, null, 2));
}

main().catch(() => process.exit(1));
