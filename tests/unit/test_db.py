from pathlib import Path

from sqlalchemy import inspect, text

from app.db.session import create_engine_from_url, init_db


async def test_init_db_creates_six_tables_with_wal(tmp_path: Path) -> None:
    db_file = tmp_path / "test_tidetrace.db"
    test_engine = create_engine_from_url(f"sqlite+aiosqlite:///{db_file.as_posix()}")

    try:
        await init_db(test_engine)

        async with test_engine.connect() as conn:
            journal_mode = (await conn.execute(text("PRAGMA journal_mode;"))).scalar_one()
            foreign_keys = (await conn.execute(text("PRAGMA foreign_keys;"))).scalar_one()
            tables = await conn.run_sync(
                lambda sync_conn: set(inspect(sync_conn).get_table_names())
            )

        assert str(journal_mode).lower() == "wal"
        assert foreign_keys == 1
        assert tables == {
            "users",
            "verification_codes",
            "archives",
            "media",
            "redemption_codes",
            "ai_usage_logs",
        }
    finally:
        await test_engine.dispose()
