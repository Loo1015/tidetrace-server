"""契约守卫测试：防止后端代码修改后忘记同步 contracts/*.json 导致三仓契约漂移。"""

from __future__ import annotations

import json
from pathlib import Path

from scripts.export_contracts import CONTRACTS_DIR, build_contracts


def test_committed_contracts_match_live_schemas() -> None:
    expected = build_contracts()
    for filename, live_payload in expected.items():
        committed_path: Path = CONTRACTS_DIR / filename
        assert committed_path.is_file(), (
            f"Missing contract file: {committed_path}. "
            "Run `uv run python scripts/export_contracts.py`."
        )
        committed_payload = json.loads(committed_path.read_text(encoding="utf-8"))
        assert committed_payload == live_payload, (
            f"Contract drift detected in {filename}. "
            "Re-export contracts and sync to tidetrace client repo."
        )
