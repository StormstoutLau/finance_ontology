"""E1 结构解析产物 → chunk 记录转换（B1-T02，纯函数件）。

输入形态 = GROBID/MinerU 解析产物的规范化中间态 Markdown（B1-T02 任务卡约定）：
``## Page N`` 页界行、``#``/``##`` 标题、``$$ ... $$`` 公式行、
``[TABLE tN: ...]``…``[/TABLE]`` 表块、其余连续非空文本为段落。

页锚缺失不得静默（DESIGN §4.2 强制 1）：Page 界之前的内容仍生成 chunk，
但 ``locator.page = None`` 且整体进 ``locator_missing`` 列表。

纯标准库（re）；不读文件、不接数据库——落库由主控侧经 e1_loader 生成 SQL 执行。
chunk 字段语义与 records.json $defs.Chunk 对齐（chunk_id/doc_id/chunk_type/
locator/text/tokens/headings_path）。
"""

import re

# 页界行：## Page 3
_PAGE_RE = re.compile(r"^##\s+Page\s+(\d+)\s*$")
# 标题行：#/## 开头（Page 行已在前面分流）
_H2_RE = re.compile(r"^##\s+(.*\S)\s*$")
_H1_RE = re.compile(r"^#\s+(.*\S)\s*$")
# 公式行定界：$$ 开头（单行 $$ ... $$ 或开界累积）
# 公式编号：\tag{1} 或 \tag{(1)}
_TAG_RE = re.compile(r"\\tag\{\(?(\d+(?:\.\d+)*)\)?\}")
# 表块开界：[TABLE t3: caption="..."]
_TABLE_OPEN_RE = re.compile(r"^\[TABLE\s+([^\s:]+)\s*:?(.*)\]\s*$")
_TABLE_CLOSE = "[/TABLE]"


def _make_chunk(seq, doc_id, prefix, chunk_type, text, page, section,
                headings_path, table_id=None, formula_id=None):
    """组装单条 chunk 记录（字段与 records.json $defs.Chunk 对齐）。"""
    return {
        "chunk_id": f"{prefix}-{seq}",
        "doc_id": doc_id,
        "chunk_type": chunk_type,
        "locator": {
            "page": page,
            "section": section,
            "table_id": table_id,
            "formula_id": formula_id,
        },
        "text": text,
        "tokens": len(text),
        "headings_path": list(headings_path),
    }


def chunk_markdown(md: str, doc_id=None) -> dict:
    """把规范化中间态 Markdown 切分为 chunk 记录列表。

    返回 ``{"chunks": [...], "locator_missing": [...], "page_count": int}``。
    ``locator_missing`` = 页锚缺失（DESIGN §4.2 强制 1）的 chunk 整体清单，
    同一 chunk 对象同时出现在 ``chunks`` 中（不得静默丢弃）。
    """
    chunks = []
    page = None
    page_count = 0
    headings = []          # 当前标题层级路径
    section = None         # 最深标题文本 = locator.section
    prefix = doc_id if doc_id else "c"
    seq = 0
    para_buf = []

    def flush_para():
        nonlocal seq
        if para_buf:
            seq += 1
            chunks.append(_make_chunk(
                seq, doc_id, prefix, "paragraph", "\n".join(para_buf),
                page, section, headings))
            para_buf.clear()

    lines = md.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            flush_para()
            i += 1
            continue

        m = _PAGE_RE.match(stripped)
        if m:
            flush_para()
            page = int(m.group(1))
            page_count += 1
            i += 1
            continue

        m = _H2_RE.match(stripped) or _H1_RE.match(stripped)
        if m:
            flush_para()
            title = m.group(1).strip()
            level = 2 if stripped.startswith("##") else 1
            # 标题路径追踪：截断同级及更深层后追加
            headings = headings[:level - 1] + [title]
            section = title
            seq += 1
            chunks.append(_make_chunk(
                seq, doc_id, prefix, "section", title,
                page, section, headings))
            i += 1
            continue

        m = _TABLE_OPEN_RE.match(stripped)
        if m:
            flush_para()
            table_id = m.group(1)
            block = [line]
            i += 1
            while i < n and lines[i].strip() != _TABLE_CLOSE:
                block.append(lines[i])
                i += 1
            if i < n:
                block.append(lines[i])  # 含 [/TABLE] 闭合行
                i += 1
            seq += 1
            chunks.append(_make_chunk(
                seq, doc_id, prefix, "table", "\n".join(block),
                page, section, headings, table_id=table_id))
            continue

        if stripped.startswith("$$"):
            flush_para()
            if len(stripped) > 4 and stripped.endswith("$$"):
                body = stripped  # 单行形态：$$ ... $$
                i += 1
            else:                # 多行形态：$$ 开界累积至闭合 $$
                body_lines = [line]
                i += 1
                while i < n and not lines[i].strip().endswith("$$"):
                    body_lines.append(lines[i])
                    i += 1
                if i < n:
                    body_lines.append(lines[i])
                    i += 1
                body = "\n".join(body_lines)
            tag = _TAG_RE.search(body)
            formula_id = tag.group(1) if tag else None
            seq += 1
            chunks.append(_make_chunk(
                seq, doc_id, prefix, "formula", body,
                page, section, headings, formula_id=formula_id))
            continue

        para_buf.append(line)
        i += 1

    flush_para()

    locator_missing = [c for c in chunks if c["locator"]["page"] is None]
    return {"chunks": chunks, "locator_missing": locator_missing,
            "page_count": page_count}
