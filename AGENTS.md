# AGENTS.md — Tidetrace Server 协作红线

## 仓库定位
- 本仓是 `Tidetrace` 三仓架构中的**开源后端 + MCP + 契约真源仓**（AGPL-3.0）。
- 所有修改必须遵循单向分层：`api/` -> `services/` -> `db/`；禁止在路由层直写复杂事务或 ORM 拼装。

## 硬性纪律
1. **契约守卫不可绕过**：凡修改 `app/api/` 或 `app/schemas/`，必须运行 `uv run python scripts/export_contracts.py` 更新 `contracts/`，并同步告知客户端仓运行 `scripts/sync-contracts.mjs`。
2. **严禁密钥入库**：`.env`、API Key、证书、私有数据绝不进代码、测试、日志或提交。
3. **私人媒体缓存红线**：媒体响应头严禁使用 `Cache-Control: public`，必须使用 `private, max-age=31536000, immutable` + `HttpOnly Cookie` 归属校验。
4. **到期/软删绝不误删用户数据**：媒体删除必须走 `media.deleted_at` 30 天软删回收站。
5. **提交前必跑门禁**：
   ```bash
   uv run ruff check .
   uv run mypy app scripts
   uv run pytest -v
   ```
6. **过程文件不脏仓库**：临时截图、压测日志、本地数据库样本统一放 `D:\Studio\projects\Tidetrace\tidetrace-local\`，严禁堆进本仓。
