#!/usr/bin/env python3
"""一次性迁移：把 dynamic-obstacle-parking-env（CARLA/UE）钉进 2.1 传统仿真引擎，并补 README 行（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

NAME = "dynamic-obstacle-parking-env"
CAT = "场景生成与传感器仿真"
SUB = "2.1 传统仿真引擎（UE / Unreal）"

ROW = "| [dynamic-obstacle-parking-env](https://github.com/junyang0412/dynamic-obstacle-parking-env) ⑂ | DOPE：基于 CARLA 的端到端自动泊车评测环境——用动态障碍 NPC（驶出车位 / 跟随 / 对向逼近）构造对抗式泊车场景（Bosch Research，ICRA 2026 Workshop） | DOPE — CARLA-based evaluation framework for end-to-end autonomous parking with dynamic obstacle NPCs |"
NOTE = "> 上游参考：[boschresearch/dynamic-obstacle-parking-env](https://github.com/boschresearch/dynamic-obstacle-parking-env) — Bosch Research 的 DOPE，思路源自 [e2e-parking-carla](https://github.com/qintonguav/e2e-parking-carla)，但为独立重实现并扩展了动态障碍评测流程。"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if auto.get(NAME) == CAT and scene.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    scene[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 %s -> %s" % (NAME, SUB))


def patch_readme(text: str) -> str:
    if "junyang0412/dynamic-obstacle-parking-env" in text:
        return text
    anchor = "| [OpenDRIVE-1](https://github.com/junyang0412/OpenDRIVE-1) ⑂ | UE 的 OpenDRIVE 路网插件 | Unreal Engine OpenDRIVE plugin |"
    if anchor in text:
        text = text.replace(anchor, anchor + "\n" + ROW, 1)
    a22 = "#### 2.2 生成式仿真（世界模型 / 3DGS）/ Generative simulation"
    j = text.find(a22)
    if j >= 0:
        text = text[:j] + NOTE + "\n\n" + text[j:]
    return text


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
        print("README 2.1 已补行")
