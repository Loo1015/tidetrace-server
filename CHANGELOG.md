# Changelog

## Unreleased

- Split `tidetrace-server` out of legacy monorepo into standalone AGPL-3.0 repository.
- Migrated SQLite WAL + async SQLAlchemy 6-table schema (`users`, `verification_codes`, `archives`, `media`, `redemption_codes`, `ai_usage_logs`).
- Added contract export & guard (`contracts/openapi.v1.json`, `archive.v1.schema.json`, `agent-organize.v1.schema.json`), Alembic setup, self-host templates, and CI workflows.
