#!/usr/bin/env python3
"""一次性迁移：2.5 动力学仿真 → 2.5 车辆动力学仿真，并收 Chrono 系仓库（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
OLD = "2.5 动力学仿真"
NEW = "2.5 车辆动力学仿真"

CHRONO = [
    "chrono",
    "chrono-collision",
    "chrono-projects",
    "chrono-unity",
    "chrono-unreal",
    "gym-chrono",
    "gym-chronov2",
    "hilchrono",
    "chrono-hil",
    "chrono-ros-bridge",
]

ROWS = """| [chrono](https://github.com/junyang0412/chrono) ⑂ | Project Chrono：开源多物理场 / 多体动力学 C++ 引擎，含 Chrono::Vehicle 车辆模块（轮胎、悬架、转向、动力总成、路面） | High-performance C++ library for multiphysics and multibody dynamics simulation |
| [chrono-collision](https://github.com/junyang0412/chrono-collision) ⑂ | Chrono 的碰撞检测配套（碰撞算法与性能分支） | Collision detection companion for Project Chrono |
| [chrono-projects](https://github.com/junyang0412/chrono-projects) ⑂ | Chrono 示例与项目集 | Example projects built on Project Chrono |
| [chrono-unity](https://github.com/junyang0412/chrono-unity) ⑂ | Chrono–Unity 集成：把多体动力学带进 Unity 场景 | Chrono-Unity integration |
| [chrono-unreal](https://github.com/junyang0412/chrono-unreal) ⑂ | Chrono–Unreal 集成：在 UE 里驱动 Chrono 动力学 | Chrono - Unreal engine integration |
| [gym-chrono](https://github.com/junyang0412/gym-chrono) ⑂ | 基于 PyChrono 的 OpenAI Gym 环境，用于强化学习训练 | Custom OpenAI Gym environments based on PyChrono |
| [gym-chronoV2](https://github.com/junyang0412/gym-chronoV2) ⑂ | gym-chrono 的第二代环境集（PyChrono） | Second-generation gym environments on PyChrono |
| [HILchrono](https://github.com/junyang0412/HILchrono) ⑂ | 人机在环（human-in-the-loop）实验代码，基于 Chrono | Code for human-in-the-loop experiments built off Chrono |
| [chrono-HIL](https://github.com/junyang0412/chrono-HIL) ⑂ | 基于 Chrono 的大规模高性能交通与驾驶仿真（原在 1.2 HIL 平台，按车辆动力学口径移入本档） | A Chrono-based, large-scale, high-performance traffic and driving simulation |
| [chrono-ros-bridge](https://github.com/junyang0412/chrono-ros-bridge) ⑂ | Chrono 与 ROS 的桥接（原在机器人索引 1.2 中间件与 ROS 生态） | ROS bridge for Project Chrono |"""

EXT = "> 外部参考——**Project Chrono 生态**：[Project Chrono 官网](https://projectchrono.org/)、[Chrono::Vehicle 模块文档](https://api.projectchrono.org/vehicle_index.html)（轮胎 / 悬架 / 转向 / 动力总成 / 路面与驾驶循环，可做 HIL 与实时车辆动力学）、[PyChrono 文档](https://api.projectchrono.org/pychrono_introduction.html)。"

MARK = "chrono-ros-bridge"


def patch_build_index() -> None:
    src = open(BI, encoding="utf-8").read()
    if '"%s"' % NEW in src:
        return
    src = src.replace('"%s": [' % OLD, '"%s": [' % NEW, 1)
    src = src.replace(
        '"model-structured", "sindy", "gpu-parallel", "multibody",',
        '"model-structured", "sindy", "gpu-parallel", "multibody",\n'
        '        "chrono", "vehicle dynamics", "tire model", "suspension", "powertrain",',
        1,
    )
    open(BI, "w", encoding="utf-8").write(src)
    print("build_index.py 子类已改名并补 Chrono 关键词")


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    scene = data.setdefault("scene_force", collections.OrderedDict())
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    changed = False
    for k, v in list(scene.items()):
        if v == OLD:
            scene[k] = NEW
            changed = True
    for n in CHRONO:
        if auto.get(n) != CAT or scene.get(n) != NEW:
            auto[n] = CAT
            scene[n] = NEW
            changed = True
    if changed:
        open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print("keyword_overrides.json 已改 2.5 名称并钉 %d 个 Chrono 仓库" % len(CHRONO))


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    text = text.replace(
        "#### 2.5 动力学仿真 / Dynamics simulation (differentiable / reduced-order)",
        "#### 2.5 车辆动力学仿真 / Vehicle dynamics simulation (Chrono / differentiable / reduced-order)",
        1,
    )
    text = text.replace(
        "2.5 动力学仿真（可微仿真 / 降阶与代理模型 / PINN）",
        "2.5 车辆动力学仿真（Chrono 多体 / 可微仿真 / 降阶与代理模型 / PINN）",
        1,
    )
    text = text.replace(
        "> 这一档管「物理怎么算、算多快、算得多可导」：可微仿真把物理写进梯度图，降阶与代理模型（ROM / SINDy / MSNN / PINN）用数据把高维物理压成可实时求解的低维模型。",
        "> 这一档以车辆动力学为主：Project Chrono 的 Chrono::Vehicle 把轮胎、悬架、转向、动力总成与路面建成多体模型（可接 HIL、可跑实时）；可微仿真把物理写进梯度图；降阶与代理模型（ROM / SINDy / MSNN / PINN）用数据把高维物理压成可实时求解的低维模型。",
        1,
    )
    anchor = "| [warp](https://github.com/junyang0412/warp)"
    j = text.find(anchor)
    assert j > 0, "warp 行缺失"
    k = text.find("\n", j)
    text = text[: k + 1] + ROWS + "\n" + text[k + 1 :]
    a2 = "> 外部参考——**降阶模型 ROM / 代理模型 / PINN**"
    m = text.find(a2)
    assert m > 0
    text = text[:m] + EXT + "\n>\n" + text[m:]
    return text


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
        print("README 2.5 已改为车辆动力学仿真")
