# TypeScript Examples

Typed Multilogin X API client for Node.js, Bun, and Deno-compatible fetch environments.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

## Setup

```bash
cd examples/typescript
npm install
```

## Run

```bash
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"
npm run sign-in

export MLX_FOLDER_ID="..." MLX_PROFILE_ID="..."
npm run start
```

## Files

| File | Description |
|------|-------------|
| [`mlx_client.ts`](mlx_client.ts) | Typed API client — import into your TS project |
| [`sign_in.ts`](sign_in.ts) | Authentication example |
| [`start_profile.ts`](start_profile.ts) | Start/stop lifecycle |

[Developer guide →](../../docs/FOR-DEVELOPERS.md)
