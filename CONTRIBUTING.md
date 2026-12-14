# Contributing to Tidetrace Server

1. Read [AGENTS.md](AGENTS.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) before making architectural changes.
2. Keep PRs focused and include unit/API tests under `tests/`.
3. If schemas or API routes change, re-run `uv run python scripts/export_contracts.py` and verify `tests/contract/test_contract_guard.py` passes.
4. All contributions are licensed under **AGPL-3.0-or-later** (see [LICENSE](LICENSE)). By submitting a pull request, you confirm you have the right to grant your contribution under AGPL-3.0 and allow the project maintainer to include it in official App Store / commercial dual-licensed builds.
