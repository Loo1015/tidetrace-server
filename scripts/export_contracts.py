"""导出 Tidetrace 三仓共享契约快照（OpenAPI + Archive/Agent JSON Schema）。"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.main import app
from app.schemas.agent import AgentOrganizeResponse
from app.schemas.archive import ArchiveDocument

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS_DIR = ROOT / "contracts"


def build_contracts() -> dict[str, dict[str, Any]]:
    return {
        "openapi.v1.json": app.openapi(),
        "archive.v1.schema.json": ArchiveDocument.model_json_schema(by_alias=True),
        "agent-organize.v1.schema.json": AgentOrganizeResponse.model_json_schema(by_alias=True),
    }


def write_contracts(target_dir: Path = CONTRACTS_DIR) -> list[Path]:
    target_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for filename, payload in build_contracts().items():
        path = target_dir / filename
        path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written.append(path)
    return written


if __name__ == "__main__":
    for out in write_contracts():
        print(f"Exported: {out.relative_to(ROOT)}")
