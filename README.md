# Tidetrace Server

Open-source cloud sync, SHA-256 deduplicated media storage, multi-model dual-agent router, and MCP server for **Tidetrace (汐迹)**.

- **Client repo**: [`Loo1015/tidetrace`](https://github.com/Loo1015/tidetrace)
- **Website & docs**: [`Loo1015/tidetrace-website`](https://github.com/Loo1015/tidetrace-website)
- **Chinese README**: [README_ZH.md](README_ZH.md)

## Architecture Highlights

- **Local-first, zero lock-in**: Archive JSON follows `lifeline-archive` v1 with SHA-256 media references (no hard-coded domain URLs).
- **Optimistic locking + atomic append**: `PUT /api/archive` (`expected_version` / 409) paired with idempotent `POST /api/archive/beats`.
- **Same-origin `HttpOnly` Cookie auth + `private immutable` media caching**: Native `<img>` / `<video>` `Range` playback without Blob memory duplication.
- **Storage & notification adapters**: Local disk (`LocalDiskAdapter`) -> Cloudflare R2 / S3 (`S3PresignedAdapter`); email OTP enabled by default, SMS reserved (`ENABLE_SMS_AUTH=false`).
- **Four-role `ModelRouter`**: Independent OpenAI-compatible routing for ASR, router/extractor/vision, companion, and writer roles with Pydantic validation and cost auditing.
- **Contract-first multi-repo sync**: `contracts/` is the single source of truth guarded by `tests/contract/test_contract_guard.py`.

## Quick Start (Local Development)

```bash
cp .env.example .env
uv sync --extra dev
uv run uvicorn app.main:app --reload --port 8000
```

Health check: `GET http://127.0.0.1:8000/api/health`

## Verification

```bash
uv run ruff check .
uv run mypy app scripts
uv run pytest -v
uv run python scripts/export_contracts.py
```

## License

Copyright (c) 2026 Loo1015.

Licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)** — see [LICENSE](LICENSE).
The copyright holder retains rights to distribute official builds and offer commercial/hosted licensing separately.
