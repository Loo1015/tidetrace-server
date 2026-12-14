# 汐迹服务端 · Tidetrace Server

**汐迹（Tidetrace）** 的开源后端服务、双 Agent 多模型路由与 MCP 底座。支持个人 5 分钟自托管，确保你的记忆与照片永不被平台锁死。

- **客户端主仓**：[`Loo1015/tidetrace`](https://github.com/Loo1015/tidetrace)
- **官方宣传与文档站**：[`Loo1015/tidetrace-website`](https://github.com/Loo1015/tidetrace-website)

## 目录总览

- `app/`：FastAPI 应用源码（`core/`、`db/`、`api/`、`schemas/`、`services/`、`tasks/`）
- `migrations/`：Alembic 数据库迁移脚本
- `mcp/`：`tidetrace-mcp` 开源 MCP Server（规划与实现）
- `contracts/`：三仓共享契约单一真源（OpenAPI + Archive / Agent JSON Schema）
- `tests/`：分层测试（`unit/`、`api/`、`contract/`、`mcp/`、`eval/` Bad Case 评测集）
- `deploy/`：Nginx / Caddy / Docker Compose / Cloudflared 自托管与生产模板
- `docs/`：架构、API、自托管与灾备恢复文档
- `scripts/`：契约导出、自托管初始化与备份演练脚本

## 本地开发

```bash
cp .env.example .env
uv sync --extra dev
uv run uvicorn app.main:app --reload --port 8000
```

## 门禁校验

```bash
uv run ruff check .
uv run mypy app scripts
uv run pytest -v
```

## 开源协议

本项目采用 **GNU AGPL-3.0** 协议开源（见 [LICENSE](LICENSE)）。个人及内部自托管永久免费；修改后对外提供网络服务须按 AGPL-3.0 开源服务端修改。版权所有者保留官方客户端分发及商业双许可权利。
