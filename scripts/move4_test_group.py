#!/usr/bin/env python3
"""一次性迁移：把 4 个已归类到别的组的仓库提到「测试验证与数据记录」，交由 test_force 落入 3.2（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

TEST_CAT = "测试验证与数据记录"
MOVE = [
    "adas-sotif-validation-copilot",  # 原 1.3
    "seeunsafe",  # 原 2.4
    "automotive-claude-code-agents",  # 原 4.3
    "deepeval",  # 原 9
]


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    if all(auto.get(n) == TEST_CAT for n in MOVE):
        return
    for n in MOVE:
        auto[n] = TEST_CAT
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已把 %d 个仓库提到测试验证组" % len(MOVE))


def apply(text: str) -> str:
    patch_overrides()
    return text


if __name__ == "__main__":
    patch_overrides()
