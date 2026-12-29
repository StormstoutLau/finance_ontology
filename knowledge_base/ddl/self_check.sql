-- =====================================================================
-- finance2kg · L1 canonical DDL 自检脚本 (B1-T01)
-- ---------------------------------------------------------------------
-- 用途: 在 PostgreSQL 可用时执行 (站上无 PG —— 本卡不运行, 仅交付)。
--   psql -d finance2kg -f knowledge_base/ddl/l1_canonical.sql
--   psql -d finance2kg -f knowledge_base/ddl/self_check.sql
-- 前置: 先执行 l1_canonical.sql 建九表。
-- 纪律: 幂等可重跑 —— 测试桩以 doc_id 前缀 'S1-TEST' 隔离, 用后即删。
-- 期望: 检查 1 返回 9; 检查 2 返回 1 行; 检查 3 插桩/查回/清桩各步一致。
-- =====================================================================

BEGIN;

-- ---------------------------------------------------------------------
-- 检查 1: 九表齐备 (information_schema.tables 计数)
--   期望 nine_tables_present = 9
-- ---------------------------------------------------------------------
SELECT count(*) AS nine_tables_present
FROM information_schema.tables
WHERE table_schema = 'public'
  AND table_name IN (
      'document', 'chunk', 'table', 'series', 'entity_record',
      'provenance_record', 'claim', 'extraction_run', 'schema_migrations'
  );

-- ---------------------------------------------------------------------
-- 检查 2: document.content_hash 唯一约束存在 (只读验证)
--   期望返回 1 行 (constraint_type = UNIQUE 覆盖列 content_hash)
-- ---------------------------------------------------------------------
SELECT tc.constraint_name, kcu.column_name
FROM information_schema.table_constraints AS tc
JOIN information_schema.key_column_usage AS kcu
  ON  tc.constraint_name = kcu.constraint_name
  AND tc.table_schema    = kcu.table_schema
WHERE tc.table_schema    = 'public'
  AND tc.table_name      = 'document'
  AND tc.constraint_type = 'UNIQUE'
  AND kcu.column_name    = 'content_hash';

-- ---------------------------------------------------------------------
-- 检查 3: 插桩一条测试 document -> 查回验证 -> 清桩 (三时间字段完整值)
-- ---------------------------------------------------------------------

-- 3a. 清历史残留桩 (幂等前置)
DELETE FROM document WHERE doc_id LIKE 'S1-TEST%';

-- 3b. 插桩测试 document (doc_id 前缀 S1-TEST, 三时间字段完整非空)
INSERT INTO document (
    doc_id, source_id, title, authors, year, venue, identifiers,
    lang, pages, content_hash, license, sensitivity, publish_rights,
    valid_from, valid_to, known_at
) VALUES (
    'S1-TEST-0001',
    'S1-001',
    'B1-T01 self-check probe document',
    '["Self Check"]'::jsonb,
    2026,
    'finance2kg-self-check',
    '{"doi": null, "arxiv": null, "ssrn": null}'::jsonb,
    'en',
    '["1"]'::jsonb,
    'sha256:0000000000000000000000000000000000000000000000000000000000000000',
    'test-only',
    'internal',
    'internal-only',
    TIMESTAMPTZ '2026-01-01T00:00:00+00',
    TIMESTAMPTZ '2099-12-31T23:59:59+00',
    TIMESTAMPTZ '2026-12-29T00:00:00+00'
);

-- 3c. 查回验证 (期望 1 行, 三时间字段均非空)
SELECT
    doc_id,
    source_id,
    content_hash,
    valid_from,
    valid_to,
    known_at,
    (valid_from IS NOT NULL AND valid_to IS NOT NULL AND known_at IS NOT NULL)
        AS three_time_fields_complete
FROM document
WHERE doc_id = 'S1-TEST-0001';

-- 3d. 清桩 (幂等收尾)
DELETE FROM document WHERE doc_id LIKE 'S1-TEST%';

COMMIT;

-- ---------------------------------------------------------------------
-- 收尾核验: 清桩后应无残留 (期望 remaining_test_rows = 0)
-- ---------------------------------------------------------------------
SELECT count(*) AS remaining_test_rows
FROM document
WHERE doc_id LIKE 'S1-TEST%';
