"""E1 chunk/document → SQL 生成（B1-T02，纯函数层）。

站上无 PostgreSQL 驱动与实例：本件**不 import psycopg2**、不建连接，
只生成 ``(sql, params)`` 对，连接与执行由主控侧 B1-T0 环境注入。
列序与 ``knowledge_base/ddl/l1_canonical.sql`` 一致；JSONB 列以
``json.dumps`` 序列化（确定性排序，保证同输入恒等输出 = 幂等前提）。
"""

import json

_DOC_COLUMNS = [
    "doc_id", "source_id", "title", "authors", "year", "venue",
    "identifiers", "lang", "pages", "content_hash", "license",
    "sensitivity", "publish_rights", "valid_from", "valid_to", "known_at",
]
_DOC_JSONB = {"authors", "identifiers", "pages"}

_CHUNK_COLUMNS = [
    "chunk_id", "doc_id", "chunk_type", "locator", "text", "tokens",
    "headings_path",
]
_CHUNK_JSONB = {"locator", "headings_path"}


def _jsonb(value):
    """JSONB 列序列化：dict/list → 确定性 JSON 字符串；str 原样；None 保持 NULL。"""
    if value is None or isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def build_insert_document_sql(doc: dict) -> tuple:
    """document 表单行 INSERT（列序同 l1_canonical.sql）+ ON CONFLICT DO NOTHING。"""
    placeholders = ", ".join(["%s"] * len(_DOC_COLUMNS))
    sql = (
        "INSERT INTO document (" + ", ".join(_DOC_COLUMNS) + ") VALUES ("
        + placeholders + ") ON CONFLICT DO NOTHING"
    )
    params = tuple(
        _jsonb(doc.get(col)) if col in _DOC_JSONB else doc.get(col)
        for col in _DOC_COLUMNS
    )
    return sql, params


def build_insert_chunks_sql(chunks: list) -> tuple:
    """chunk 表批量 INSERT（chunk_id/doc_id/chunk_type/locator/text/tokens/
    headings_path）+ ON CONFLICT DO NOTHING。空列表 → 空 SQL 哨兵。"""
    if not chunks:
        return "", ()
    one_row = "(" + ", ".join(["%s"] * len(_CHUNK_COLUMNS)) + ")"
    values = ", ".join([one_row] * len(chunks))
    sql = (
        "INSERT INTO chunk (" + ", ".join(_CHUNK_COLUMNS) + ") VALUES "
        + values + " ON CONFLICT DO NOTHING"
    )
    params = []
    for c in chunks:
        params.extend(
            _jsonb(c.get(col)) if col in _CHUNK_JSONB else c.get(col)
            for col in _CHUNK_COLUMNS
        )
    return sql, tuple(params)
