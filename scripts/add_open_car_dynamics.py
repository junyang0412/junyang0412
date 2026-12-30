#!/usr/bin/env python3
"""一次性迁移：TUMFTM Open Car Dynamics 归入 2.5 车辆动力学仿真（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
SUB = "2.5 车辆动力学仿真"
NAME = "open-car-dynamics"

ROW = (
    "| [Open-Car-Dynamics](https://github.com/junyang0412/Open-Car-Dynamics) ⑂ | TUMFTM 的车辆动力学多体仿真 C++ 库（Open Car Dynamics）："
    "「按需细致、但尽量简单」的模块化建模，提供 Python / ROS 2 绑定、实验性 MATLAB 绑定，并用 Indy Autonomous Challenge 的 AV21 赛车实测数据做过验证 | "
    "C++ Implementation of a Multibody Vehicle Dynamics Simulation (TUMFTM) |"
)

REF = (
    "> 外部参考——**Open Car Dynamics（TUMFTM）**：上游原仓 [TUMFTM/Open-Car-Dynamics](https://github.com/TUMFTM/Open-Car-Dynamics)"
    "（Apache 2.0，C++20 / CMake / Docker；ROS 2 Humble & Jazzy、Ubuntu 22.04 & 24.04；论文 IV 2024 "
    "`10.1109/IV55156.2024.10588858`，软件归档 `10.5281/zenodo.21893356`）。\n>\n"
)

MARK = "Open-Car-Dynamics](https://github.com/junyang0412/Open-Car-Dynamics) ⑂ |"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if auto.get(NAME) == CAT and scene.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    scene[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 open-car-dynamics 到 2.5")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    anchor = "| [chrono-rag](https://github.com/junyang0412/chrono-rag)"
    j = text.find(anchor)
    assert j > 0, "chrono-rag 行缺失"
    k = text.find("\n", j)
    text = text[: k + 1] + ROW + "\n" + text[k + 1 :]
    a2 = "> 外部参考——**降阶模型 ROM / 代理模型 / PINN**"
    m = text.find(a2)
    assert m > 0, "降阶参考行缺失"
    return text[:m] + REF + text[m:]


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
        print("README 已补 Open-Car-Dynamics 行与上游参考")
