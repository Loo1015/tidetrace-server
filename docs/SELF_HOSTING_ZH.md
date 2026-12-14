# 汐迹服务端 5 分钟自托管指南

1. 生成配置文件（自动填充随机 `SECRET_KEY`）：
   ```bash
   bash scripts/init-selfhost.sh
   ```
   编辑 `.env` 填入域名与邮件通道参数（默认关闭短信 `ENABLE_SMS_AUTH=false`）。
2. 启动容器：
   ```bash
   docker compose -f deploy/compose.selfhost.yml up -d
   ```
3. 健康探针验证：`curl http://127.0.0.1:8000/api/health`。
4. 按需配合 `deploy/nginx/tidetrace.conf.example`、`deploy/caddy/Caddyfile` 或 `deploy/compose.cloudflared.yml` 暴露同源 HTTPS。
