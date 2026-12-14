# tidetrace-mcp (Planned)

Standalone Model Context Protocol (MCP) server for Tidetrace archives, supporting both local directory archives and self-hosted `tidetrace-server` instances.

- **Resources**: `tidetrace://outline`, `tidetrace://people`, `tidetrace://inbox`
- **Tools**: `capture_to_inbox`, `commit_beat`, `search_memories`, `get_beat_detail`, `get_person_profile`, `upsert_person`
- **Safety defaults**: `--write-mode inbox` (default), privacy-masked hidden media & contact fields unless explicitly opted in.
