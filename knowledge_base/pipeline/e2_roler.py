"""E2 规则版章节角色化（B1-T03，纯函数件，DESIGN §4.1 第二层）。

分级路由的**规则档**：不上模型，仅以章节标题词表做角色分类。角色八值枚举与
匹配规则以 B1-T03 任务卡「产物结构约定」节为准（判据单源，不复制 DESIGN 正文）。

纯标准库（re）；不读文件、不发网络——契约与词表由主控侧 runner 经参数注入。
"""

import re

# 角色八值枚举（任务卡约定）
ROLES = (
    "abstract", "methods", "experiments", "conclusion",
    "appendix", "reference", "table_fig", "other",
)

# 匹配规则：大小写不敏感的子串匹配，按声明顺序先命中先归类。
# 顺序即优先级（如 "Methods and Results" 归 methods，"References" 归 reference）。
_RULES = (
    ("abstract", r"Abstract|摘要"),
    ("methods", r"Methodology|Method|方法|Model\s*Setup"),
    ("experiments", r"Experiment|Empirical|实证|Results"),
    ("conclusion", r"Conclusion|结论"),
    ("appendix", r"Appendix|附录"),
    ("reference", r"Reference|References|参考文献|Bibliography"),
    ("table_fig", r"Table|Figure|表|图"),
)
_COMPILED = tuple(
    (role, re.compile(pat, re.IGNORECASE)) for role, pat in _RULES
)


def classify_role(section_title: str) -> str:
    """把单个章节标题归入八值角色之一，未命中任一规则返回 ``other``。"""
    if not section_title:
        return "other"
    title = str(section_title)
    for role, pattern in _COMPILED:
        if pattern.search(title):
            return role
    return "other"


def _title_of(chunk: dict):
    """取 chunk 的归类依据标题：locator.section 优先，回落 headings_path 末位。"""
    locator = chunk.get("locator") or {}
    section = locator.get("section")
    if section:
        return section
    headings = chunk.get("headings_path") or []
    if headings:
        return headings[-1]
    return None


def annotate_roles(chunks: list) -> list:
    """对 B1-T02 chunker 产出的 chunk 列表逐条加 ``role`` 键，返回**新列表**。

    纯函数：不修改入参（每条 chunk 以浅拷贝承载新增 role 键）。
    """
    annotated = []
    for chunk in chunks:
        new_chunk = dict(chunk)
        new_chunk["role"] = classify_role(_title_of(chunk))
        annotated.append(new_chunk)
    return annotated
