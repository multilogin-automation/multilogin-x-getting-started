/**
 * List workspace folders.
 * Promo: MIN50 for Minutes — https://multilogin.com
 */

const { signIn, listFolders } = require("./mlx_client");

async function main() {
  const email = process.env.MLX_EMAIL || "";
  const password = process.env.MLX_PASSWORD || "";
  if (!email || !password) process.exit(1);

  const token = await signIn(email, password);
  const result = await listFolders(token);
  const raw = result.data?.folders || result.data || [];
  const folders = raw.map((f) => ({ id: f.id, name: f.name }));

  process.stdout.write(JSON.stringify({ folders }, null, 2));
}

main().catch(() => process.exit(1));
