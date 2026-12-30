#!/usr/bin/env python3
"""一次性迁移：把 fork `agent-testing-framework` 归入「AI 安全与测评」组，并在 README 第 9 章补策展行（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "AI 安全与测评"
NAME = "agent-testing-framework"

ROW = (
    "| [agent-testing-framework](https://github.com/junyang0412/agent-testing-framework) ⑂ | "
    "奔驰（Mercedes-Benz）的 LLM agent 预集成测试框架：用 mock 的车辆 API（VAPI）调用评估 agent 的"
    "精确率 / 召回率 / F1 / 时延 / 超时率与多余调用，是 AI agent 上车前的准入评测 | "
    "Pre-integration testing framework for evaluating LLM-based agents before they interact with "
    "real vehicle functions through Vehicle APIs (VAPIs) |"
)
ANCHOR = "| [langwatch](https://github.com/junyang0412/langwatch)"


def patch_overrides() -> None:
    with open(KO, encoding="utf-8") as fh:
        data = json.load(fh, object_pairs_hook=collections.OrderedDict)
    force = data.setdefault("automotive_force", collections.OrderedDict())
    if force.get(NAME) == CAT:
        return
    force[NAME] = CAT
    with open(KO, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已把 agent-testing-framework 归入 AI 安全与测评")


def patch_readme(text: str) -> str:
    if "| [agent-testing-framework]" in text:
        return text
    out = []
    for line in text.splitlines():
        out.append(line)
        if line.startswith(ANCHOR):
            out.append(ROW)
    text = "\n".join(out)
    if text and not text.endswith("\n"):
        text += "\n"
    text = text.replace(
        "索引当前收录 10 个——下面是点名的 6 个",
        "索引当前收录 11 个——下面是点名的 7 个",
        1,
    )
    return text


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)
