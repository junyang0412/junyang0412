#!/usr/bin/env python3
"""一次性回退：Genesis / newton / mujoco_warp 回机器人索引 3.1，2.5 改为参考链接（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

BACK = ["genesis", "newton", "mujoco_warp"]

DROP_ROWS = [
    "| [Genesis](https://github.com/junyang0412/Genesis)",
    "| [newton](https://github.com/junyang0412/newton)",
    "| [mujoco_warp](https://github.com/junyang0412/mujoco_warp)",
]

OLD_DIFF = "NVIDIA Warp、Genesis 见上表。"
NEW_DIFF = "NVIDIA Warp 见上表。"

MARK = "**GPU 并行物理引擎**"

GPU_LINE = "> 外部参考——**GPU 并行物理引擎（Newton / MuJoCo Warp / Genesis）**：Genesis、NVIDIA Newton、MuJoCo Warp 按「机器人物理引擎」口径收录在[机器人索引 · 3.1 传统物理仿真平台](index/robotics.md)，此处只作交叉引用 —— [Genesis](https://github.com/junyang0412/Genesis)、[newton](https://github.com/junyang0412/newton)、[mujoco_warp](https://github.com/junyang0412/mujoco_warp)。\n>\n"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.get("automotive_force", {})
    scene = data.get("scene_force", {})
    if not any(n in auto or n in scene for n in BACK):
        return
    for n in BACK:
        auto.pop(n, None)
        scene.pop(n, None)
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已撤销 3 条 2.5 钉死")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    lines = text.split("\n")
    lines = [ln for ln in lines if not any(ln.startswith(r) for r in DROP_ROWS)]
    text = "\n".join(lines)
    text = text.replace(OLD_DIFF, NEW_DIFF, 1)
    anchor = "> 外部参考——**基于 AI 的模型降阶**"
    j = text.find(anchor)
    assert j > 0, "降阶参考行缺失"
    return text[:j] + GPU_LINE + text[j:]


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
        print("README 2.5 已改为交叉引用")
