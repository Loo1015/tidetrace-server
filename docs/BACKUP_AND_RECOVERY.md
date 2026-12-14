# Backup & Recovery Runbook

## 策略红线
- 上线公网服务前必须完成一次**完整热备 + 删库恢复演练**。
- SQLite 在 WAL 模式下严禁直接 `cp` 正在写入的 `.db` 文件，必须使用 SQLite Online Backup API（`sqlite3 tidetrace.db ".backup '/backup/tidetrace.db'"`）。
- 每日定时将热备快照与 `LOCAL_MEDIA_DIR` 增量同步至独立对象存储（如 Cloudflare R2）。
