#!/usr/bin/env python3
"""一次性迁移：warp 从 2.5 车辆动力学仿真 移到 机器人「2. 机器人动力学仿真」（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

ROBO_CH2 = "2. 机器人动力学仿真"
DROP_ROW = "| [warp](https://github.com/junyang0412/warp) ⑂ |"

OLD_REF = "；NVIDIA Warp 见上表。"
NEW_REF = "；NVIDIA Warp 收录在[机器人索引 · 2. 机器人动力学仿真](index/robotics.md)。"

MARK = "机器人索引 · 2. 机器人动力学仿真"


def patch_build_index() -> None:
    src = open(BI, encoding="utf-8").read()
    if '"warp": "%s"' % ROBO_CH2 in src:
        return
    anchor = '    "spot_ros2": "1. 算法",\n}'
    assert anchor in src
    src = src.replace(anchor, '    "spot_ros2": "1. 算法",\n    "warp": "%s",\n}' % ROBO_CH2, 1)
    open(BI, "w", encoding="utf-8").write(src)
    print("build_index.py 已把 warp 钉进机器人 2. 机器人动力学仿真")


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.get("automotive_force", {})
    scene = data.get("scene_force", {})
    changed = False
    if auto.pop("warp", None) is not None:
        changed = True
    if scene.pop("warp", None) is not None:
        changed = True
    if changed:
        open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print("keyword_overrides.json 已撤销 warp 的汽车侧钉死")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    lines = text.split("\n")
    lines = [ln for ln in lines if not ln.startswith(DROP_ROW)]
    text = "\n".join(lines)
    return text.replace(OLD_REF, NEW_REF, 1)


def apply(text: str) -> str:
    patch_build_index()
    patch_overrides()
    return patch_readme(text)


if __name__ == "__main__":
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 2.5 已移除 warp 行，改交叉引用")
