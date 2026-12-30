#!/usr/bin/env python3
"""一次性迁移：chrono-rag 归入 2.5 车辆动力学仿真（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
SUB = "2.5 车辆动力学仿真"
NAME = "chrono-rag"

ROW = "| [chrono-rag](https://github.com/junyang0412/chrono-rag) ⑂ | 面向 Project Chrono / PyChrono 的本地代码检索与带引用问答（RAG），查源码与用法 | Local code search and cited answers for Project Chrono and PyChrono |"

MARK = "[chrono-rag](https://github.com/junyang0412/chrono-rag) ⑂ |"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if auto.get(NAME) == CAT and scene.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    scene[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 chrono-rag 到 2.5")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    anchor = "| [chrono-ros-bridge](https://github.com/junyang0412/chrono-ros-bridge)"
    j = text.find(anchor)
    assert j > 0, "chrono-ros-bridge 行缺失"
    k = text.find("\n", j)
    return text[: k + 1] + ROW + "\n" + text[k + 1 :]


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)


if __name__ == "__main__":
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 已补 chrono-rag 行")
