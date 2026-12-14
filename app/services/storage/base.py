from collections.abc import AsyncIterator
from typing import Protocol


class StorageAdapter(Protocol):
    """媒体存储抽象层：阶段 0 本地卷挂载，阶段 1 切换 S3 / Cloudflare R2，上层路由零改动。"""

    async def exists(self, key: str) -> bool: ...

    async def put(self, key: str, data: bytes, content_type: str) -> int: ...

    async def stream(self, key: str) -> AsyncIterator[bytes]: ...

    async def delete(self, key: str) -> None: ...
