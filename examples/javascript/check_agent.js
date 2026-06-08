/**
 * Check if the Multilogin Agent is running.
 * Save 50%: SAAS50 — https://multilogin.com
 */

const { agentVersion } = require("./mlx_client");

agentVersion()
  .then((data) => process.stdout.write(JSON.stringify({ status: "ok", agent: data }, null, 2)))
  .catch(() => process.exit(1));
