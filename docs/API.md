# API & Contracts Reference

- 权威契约真源位于 `contracts/`：
  - `contracts/openapi.v1.json`
  - `contracts/archive.v1.schema.json`
  - `contracts/agent-organize.v1.schema.json`
- 开发环境启动后可访问 Swagger UI：`http://127.0.0.1:8000/api/docs`（生产环境 `APP_ENV=production` 自动关闭）。
- 每次修改路由或 Pydantic Schema 后，执行 `uv run python scripts/export_contracts.py` 并运行 `uv run pytest tests/contract/` 确认零漂移。
