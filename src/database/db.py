import json
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from typing import Any

from config.settings import DATABASE_PATH


def _connect() -> sqlite3.Connection:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with _connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_name TEXT NOT NULL,
                analyzed_at TEXT NOT NULL,
                clause_count INTEGER NOT NULL,
                high_risk_count INTEGER NOT NULL,
                medium_risk_count INTEGER NOT NULL,
                report_json TEXT
            )
        """)


def save_analysis(document_name: str, report: dict[str, Any]) -> int:
    init_db()
    with _connect() as connection:
        cursor = connection.execute("""
            INSERT INTO analyses(document_name, analyzed_at, clause_count,
                                 high_risk_count, medium_risk_count, report_json)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            document_name,
            datetime.now(timezone.utc).isoformat(),
            len(report.get("clauses", [])),
            sum(1 for finding in report.get("findings", []) if finding["risk_level"] == "High"),
            sum(1 for finding in report.get("findings", []) if finding["risk_level"] == "Medium"),
            json.dumps(report, ensure_ascii=False),
        ))
        return int(cursor.lastrowid)


def list_analyses() -> list[dict[str, Any]]:
    init_db()
    with _connect() as connection:
        rows = connection.execute("SELECT * FROM analyses ORDER BY analyzed_at DESC").fetchall()
        return [dict(row) for row in rows]


def get_analysis(analysis_id: int) -> dict[str, Any] | None:
    init_db()
    with _connect() as connection:
        row = connection.execute("SELECT * FROM analyses WHERE id = ?", (analysis_id,)).fetchone()
        if not row:
            return None
        result = dict(row)
        result["report"] = json.loads(result.pop("report_json")) if result.get("report_json") else None
        return result


def delete_analysis(analysis_id: int) -> None:
    init_db()
    with _connect() as connection:
        connection.execute("DELETE FROM analyses WHERE id = ?", (analysis_id,))
