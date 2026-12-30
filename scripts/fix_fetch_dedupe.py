#!/usr/bin/env python3
"""一次性修正：fetch_repos 按仓库名去重（分页 sort=updated 会在页边界重复返回同一仓库）。"""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")

OLD = '''        repos.extend(r for r in batch if not r.get("private"))
        page += 1
    return repos
'''

NEW = '''        repos.extend(r for r in batch if not r.get("private"))
        page += 1
    # 分页按 updated 排序时同一仓库可能落在两页边界上，按名字去重避免索引里出现重复行
    seen: Dict[str, dict] = {}
    for r in repos:
        seen.setdefault((r.get("name") or "").lower(), r)
    return list(seen.values())
'''

MARK = "按名字去重避免索引里出现重复行"


def apply() -> None:
    src = open(BI, encoding="utf-8").read()
    if MARK in src:
        return
    assert OLD in src, "fetch_repos 锚点不匹配"
    open(BI, "w", encoding="utf-8").write(src.replace(OLD, NEW, 1))
    print("build_index.py fetch_repos 已加去重")


if __name__ == "__main__":
    apply()
