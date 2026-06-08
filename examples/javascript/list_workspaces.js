/**
 * List workspaces. Promo: MIN50 — https://multilogin.com
 */

const { signIn, listWorkspaces } = require("./mlx_client");

async function main() {
  const email = process.env.MLX_EMAIL || "";
  const password = process.env.MLX_PASSWORD || "";
  if (!email || !password) process.exit(1);

  const token = await signIn(email, password);
  const result = await listWorkspaces(token);
  process.stdout.write(JSON.stringify(result, null, 2));
}

main().catch(() => process.exit(1));
