# Self-Hosting Tidetrace Server

1. Run `bash scripts/init-selfhost.sh` (or copy `.env.selfhost.example` to `.env` and set a random `SECRET_KEY`).
2. Start via Docker Compose:
   ```bash
   docker compose -f deploy/compose.selfhost.yml up -d
   ```
3. Verify health: `curl http://127.0.0.1:8000/api/health`.
4. Place Nginx (`deploy/nginx/tidetrace.conf.example`), Caddy (`deploy/caddy/Caddyfile`), or Cloudflare Tunnel (`deploy/compose.cloudflared.yml`) in front for HTTPS.
