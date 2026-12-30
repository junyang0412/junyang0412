#!/usr/bin/env python3
"""一次性迁移：把 simfusion 从「感知与融合」挪到「测试验证与数据记录」，并在 README 第 3 章补策展行（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "测试验证与数据记录"
NAME = "simfusion"

ROW = (
    "| [simfusion](https://github.com/junyang0412/simfusion) ⑂ | SimFusion：低保真度（LoFi）与高保真度（HiFi）"
    "仿真协同的自动驾驶测试框架——训练一个预测器来编排测试在不同保真度仿真器上的执行，"
    "在保持结果质量的同时压低测试成本（fortiss / TUM AST 组，ICSE'27 论文复现包） | "
    "Multi-fidelity simulation-based testing of automated driving systems: a predictor orchestrates "
    "test execution across LoFi and HiFi simulators |"
)
ROW_ANCHOR = "| [autonomy_datasets](https://github.com/junyang0412/autonomy_datasets)"
NOTE_ANCHOR = "> 上游参考：thinking-cars"
NOTE = (
    "> 上游参考：[ast-fortiss-tum/simfusion](https://github.com/ast-fortiss-tum/simfusion) — "
    "fortiss 与 TUM 自动化软件测试组（AST）的 SimFusion 复现包，论文见 ICSE'27。"
)


def patch_overrides() -> None:
    with open(KO, encoding="utf-8") as fh:
        data = json.load(fh, object_pairs_hook=collections.OrderedDict)
    force = data.setdefault("automotive_force", collections.OrderedDict())
    if force.get(NAME) == CAT:
        return
    force[NAME] = CAT
    with open(KO, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已把 simfusion 固定到测试验证与数据记录")


def patch_readme(text: str) -> str:
    if "| [simfusion](https://github.com/junyang0412/simfusion)" in text:
        return text
    out: list[str] = []
    for line in text.splitlines():
        out.append(line)
        if line.startswith(ROW_ANCHOR):
            out.append(ROW)
        elif line.startswith(NOTE_ANCHOR):
            out.append("")
            out.append(NOTE)
    text = "\n".join(out)
    if text and not text.endswith("\n"):
        text += "\n"
    return text


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)
