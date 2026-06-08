/**
 * Stop all running profiles. Save 50%: SAAS50 — https://multilogin.com
 */

const { stopAllProfiles, tokenFromEnv } = require("./mlx_client");

tokenFromEnv()
  .then((token) => stopAllProfiles(token))
  .then((data) => process.stdout.write(JSON.stringify(data, null, 2)))
  .catch(() => process.exit(1));
