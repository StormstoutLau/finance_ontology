-- =====================================================================
-- finance2kg · L1 canonical PostgreSQL DDL (nine tables) · v1
-- 迁移版本: 001 (l1_canonical v1 初始九表)
-- ---------------------------------------------------------------------
-- 语义单源（本文件只落列结构，不复制判据正文）:
--   * 记录类别与关键字段  = spec/finance2kg-knowledge-engineering/DESIGN.md §3.3
--   * 六类记录 schema 真值 = knowledge_base/ontology/schema/records.json ($defs)
--   * 三时间字段与不变式   = docs/B0_DETAIL_DESIGN.md §7
--   * 九表范围与去重键     = docs/B1_DETAIL_DESIGN.md §3
-- 纪律:
--   * 全部 CREATE TABLE IF NOT EXISTS —— 幂等；DDL 变更只增不改 (B1_DETAIL_DESIGN §3)
--   * 三时间字段 valid_from / valid_to / known_at 全表贯通 (records.json $defs)
--   * content_hash 唯一约束 = 去重键末位锚 (DESIGN §3.3 / B1_DETAIL_DESIGN §3)
--   * 不启用 pgvector / 不建向量列 —— 向量索引属 B4 消歧批 (B1_DETAIL_DESIGN §3 显式裁剪)
--   * 目标环境 PostgreSQL 17；"table" 为保留字，全程双引号标识
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1. document  (canonical record: Document — records.json $defs.Document)
--    去重键优先级 (DESIGN §3.3): DOI -> arXiv -> SSRN -> 模糊标题+首作者+年份 -> content_hash
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS document (
    doc_id          TEXT        PRIMARY KEY,           -- 文档作用域标识 (records.json: doc_id)
    source_id       TEXT        NOT NULL,              -- 归属源注册表条目 id (registry/source_registry.json)
    title           TEXT,                              -- 标题
    authors         JSONB,                             -- 作者数组 (records.json: authors: string[])
    year            INTEGER,                           -- 出版年 (可空)
    venue           TEXT,                              -- 期刊/会议/来源 (可空)
    identifiers     JSONB,                             -- 外部标识 {doi, arxiv, ssrn, ...} (records.json: identifiers)
    lang            TEXT,                              -- 语言 (可空)
    pages           JSONB,                             -- 页信息数组 (records.json: pages: string[])
    content_hash    TEXT        NOT NULL UNIQUE,       -- sha256 内容地址 = 去重末位锚 (DESIGN §3.7)
    license         TEXT,                              -- 许可声明 (可空)
    sensitivity     TEXT,                              -- 记录级敏感度 (records.json enum: public/internal/restricted)
    publish_rights  TEXT,                              -- 发布权 (T10 路由 / B6 发布过滤读取位)
    valid_from      TIMESTAMPTZ NOT NULL,              -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to        TIMESTAMPTZ,                       -- 业务时间止; NULL = 现行有效 (B0_DETAIL_DESIGN §7)
    known_at        TIMESTAMPTZ NOT NULL               -- 知识可知时间 (B0_DETAIL_DESIGN §7)
);

-- ---------------------------------------------------------------------
-- 2. chunk  (canonical record: Chunk — records.json $defs.Chunk)
--    chunk_type 沿用 B0-T01 records.json 判别字段改名先例 (避开记录类型判别字段碰撞)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS chunk (
    chunk_id        TEXT        PRIMARY KEY,           -- 分块作用域标识 (records.json: chunk_id)
    doc_id          TEXT        NOT NULL REFERENCES document (doc_id),  -- 父文档
    chunk_type      TEXT,                              -- 分块类别 (records.json enum: section/table/formula/paragraph)
    locator         JSONB,                             -- 精确定位 {page, section, table_id} (DESIGN §3.5)
    text            TEXT,                              -- 分块正文
    tokens          INTEGER,                           -- token 计数 (可空)
    headings_path   JSONB,                             -- 标题层级路径数组 (records.json: headings_path)
    valid_from      TIMESTAMPTZ NOT NULL,              -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to        TIMESTAMPTZ,                       -- 业务时间止; NULL = 现行有效
    known_at        TIMESTAMPTZ NOT NULL               -- 知识可知时间
);
CREATE INDEX IF NOT EXISTS idx_chunk_doc_id ON chunk (doc_id);

-- ---------------------------------------------------------------------
-- 3. table  (canonical record: Table — records.json $defs.Table)
--    "table" 为 PostgreSQL 保留字，双引号标识
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS "table" (
    table_id        TEXT        PRIMARY KEY,           -- 表作用域标识 (records.json: table_id)
    doc_id          TEXT        NOT NULL REFERENCES document (doc_id),  -- 父文档
    caption         TEXT,                              -- 表题 (可空)
    columns         JSONB,                             -- 列名数组 (records.json: columns: string[])
    rows            JSONB,                             -- 原始行值 (不做单位换算; 规范化在 L1) (DESIGN §3.3)
    unit            TEXT,                              -- 单位 (可空)
    period          TEXT,                              -- 期间 (可空)
    source_note     TEXT,                              -- 来源注记 (可空)
    valid_from      TIMESTAMPTZ NOT NULL,              -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to        TIMESTAMPTZ,                       -- 业务时间止; NULL = 现行有效
    known_at        TIMESTAMPTZ NOT NULL               -- 知识可知时间
);
CREATE INDEX IF NOT EXISTS idx_table_doc_id ON "table" (doc_id);

-- ---------------------------------------------------------------------
-- 4. series  (canonical record: Series — records.json $defs.Series)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS series (
    series_id       TEXT        PRIMARY KEY,           -- 序列作用域标识 (records.json: series_id)
    entity_id       TEXT        NOT NULL,              -- 引用的 entity_record.entity_id
    indicator_ref   TEXT,                              -- 指标口径引用 (metric_spec/, B3 批填实)
    frequency       TEXT,                              -- 频率 (可空)
    calendar        TEXT,                              -- 交易/业务日历引用 (ODCS x-finance: calendar)
    value           JSONB,                             -- 观测值数组; null = 缺失非零填 (records.json)
    unit            TEXT,                              -- 单位 (可空)
    adjustment      JSONB,                             -- 复权基准数组 (ODCS x-finance: adjustment)
    as_of           TIMESTAMPTZ NOT NULL,              -- 快照参考日 (DESIGN §3.8 规则 1)
    snapshot_id     TEXT,                              -- 快照 id {source}@{as_of}#{vintage}#{batch_hash} (DESIGN §3.7/§3.8)
    valid_from      TIMESTAMPTZ NOT NULL,              -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to        TIMESTAMPTZ,                       -- 业务时间止; NULL = 现行有效
    known_at        TIMESTAMPTZ NOT NULL               -- 知识可知时间 (initial vs restated vintage 可见性)
);
CREATE INDEX IF NOT EXISTS idx_series_entity_id ON series (entity_id);

-- ---------------------------------------------------------------------
-- 5. entity_record  (canonical record: EntityRecord — records.json $defs.EntityRecord)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS entity_record (
    entity_id       TEXT        PRIMARY KEY,           -- 实体作用域标识 (records.json: entity_id)
    entity_type     TEXT,                              -- 实体类别 (instrument/factor/company; B0 改名先例避开判别字段碰撞)
    canonical_id    TEXT,                              -- 消歧后规范 id (B4 批填实)
    aliases         JSONB,                             -- 别名数组 (records.json: aliases)
    attributes      JSONB,                             -- 开放属性袋 (B1/B3 填实)
    valid_from      TIMESTAMPTZ NOT NULL,              -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to        TIMESTAMPTZ,                       -- 业务时间止; NULL = 现行有效
    known_at        TIMESTAMPTZ NOT NULL               -- 知识可知时间
);

-- ---------------------------------------------------------------------
-- 6. provenance_record  (canonical record: ProvenanceRecord — records.json $defs.ProvenanceRecord)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS provenance_record (
    prov_id         TEXT        PRIMARY KEY,           -- 溯源作用域标识 (records.json: prov_id)
    subject_id      TEXT        NOT NULL,              -- 被断言记录 id
    predicate       TEXT        NOT NULL,              -- 关系/断言谓词
    object_ref      TEXT        NOT NULL,              -- 对象记录/来源引用
    activity        TEXT,                              -- 派生活动 (extraction/normalization/aggregation)
    agent           TEXT,                              -- 执行主体 (connector/pipeline/model fingerprint)
    ts              TIMESTAMPTZ,                       -- 活动事件时间戳 (可空)
    locator         JSONB,                             -- 证据定位 (claim 级须解析到 page/section/theorem/table) (DESIGN §3.5)
    valid_from      TIMESTAMPTZ NOT NULL,              -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to        TIMESTAMPTZ,                       -- 业务时间止; NULL = 现行有效
    known_at        TIMESTAMPTZ NOT NULL               -- 知识可知时间
);
CREATE INDEX IF NOT EXISTS idx_provenance_subject_id ON provenance_record (subject_id);

-- ---------------------------------------------------------------------
-- 7. claim  (E4 断言合成产出 — B1_DETAIL_DESIGN §5)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS claim (
    claim_id          TEXT        PRIMARY KEY,         -- 断言作用域标识
    statement         TEXT,                            -- 断言自然语言陈述
    claim_type        TEXT,                            -- 断言类别
    subject           TEXT,                            -- 主词 (实体/概念)
    predicate         TEXT,                            -- 谓词 (关系)
    object            TEXT,                            -- 宾词 (实体/值/概念)
    scope             JSONB,                           -- 适用范围 {universe, period} (B1_DETAIL_DESIGN §5)
    evidence_locator  JSONB,                           -- 证据定位 (须解析到 chunk/页/表粒度) (DESIGN §3.5)
    confidence        NUMERIC,                         -- 置信度 (可空)
    doc_id            TEXT        REFERENCES document (doc_id),  -- 来源文档 (可空)
    valid_from        TIMESTAMPTZ NOT NULL,            -- 业务时间起 (B0_DETAIL_DESIGN §7)
    valid_to          TIMESTAMPTZ,                     -- 业务时间止; NULL = 现行有效
    known_at          TIMESTAMPTZ NOT NULL             -- 知识可知时间
);
CREATE INDEX IF NOT EXISTS idx_claim_doc_id ON claim (doc_id);

-- ---------------------------------------------------------------------
-- 8. extraction_run  (运行表 — manifest 复现锚落库; B1_DETAIL_DESIGN §5 复现锚)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS extraction_run (
    run_id              TEXT        PRIMARY KEY,       -- 运行作用域标识
    pipeline_run_id     TEXT,                          -- 管线运行 id
    model_fingerprint   TEXT,                          -- 模型指纹 (复现锚)
    seed                BIGINT,                        -- 随机种子 (复现锚)
    prompt_hash         TEXT,                          -- 提示词哈希 (复现锚)
    input_snapshot_id   TEXT,                          -- 输入快照 id
    started_at          TIMESTAMPTZ,                   -- 开始时间
    finished_at         TIMESTAMPTZ,                   -- 结束时间
    status              TEXT                           -- 运行状态
);

-- ---------------------------------------------------------------------
-- 9. schema_migrations  (DDL 版本化 — 只增不改; B1_DETAIL_DESIGN §3)
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS schema_migrations (
    version      TEXT        PRIMARY KEY,              -- 迁移版本号
    applied_at   TIMESTAMPTZ NOT NULL,                 -- 应用时间
    description  TEXT                                  -- 迁移语义说明
);

-- ---------------------------------------------------------------------
-- 初始迁移登记 (幂等: ON CONFLICT DO NOTHING)
-- ---------------------------------------------------------------------
INSERT INTO schema_migrations (version, applied_at, description)
VALUES ('001', now(), 'l1_canonical v1 初始九表')
ON CONFLICT DO NOTHING;
