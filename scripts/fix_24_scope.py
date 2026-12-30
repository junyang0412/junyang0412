#!/usr/bin/env python3
"""修正 2.4 口径：去掉过宽的 digital twin 关键词，并把 2 个被 1.x 抢走的仓库改钉到 2.4（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
MOVE = ["carla2real", "terasim-mcity-2.0"]
OLD_RULE = '        "real2sim", "real-to-sim", "digital twin", "digital-twin", "photorealistic",\n        "photo-realistic", "hybrid simulation", "splat + carla", "closed-loop render",\n'
NEW_RULE = '        "real2sim", "real-to-sim", "photorealistic", "photo-realistic",\n        "hybrid simulation", "splat + carla", "closed-loop render",\n'


def patch_build_index() -> None:
    src = open(BI, encoding="utf-8").read()
    if OLD_RULE not in src:
        return
    src = src.replace(OLD_RULE, NEW_RULE, 1)
    open(BI, "w", encoding="utf-8").write(src)
    print("build_index.py 已收紧 2.4 关键词")


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    if all(auto.get(n) == CAT for n in MOVE):
        return
    for n in MOVE:
        auto[n] = CAT
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已把 %d 个仓库改钉到场景仿真组" % len(MOVE))


def apply(text: str) -> str:
    patch_build_index()
    patch_overrides()
    return text


if __name__ == "__main__":
    patch_build_index()
    patch_overrides()
