#!/usr/bin/env python3
"""一次性迁移：TUMFTM 轮胎与车辆动力学工具归入 2.5 车辆动力学仿真（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
SUB = "2.5 车辆动力学仿真"

PINNED = [
    "3d-road-geometry-coupling",
    "gptireukf",
    "tire_parameter_and_uncertainty_estimation",
]

ROWS = """| [3d-road-geometry-coupling](https://github.com/junyang0412/3d-road-geometry-coupling) ⑂ | 三维路面几何耦合工具：把道路的三维几何（坡度、横坡、不平度）耦合进车辆动力学模型（TUMFTM） | Tool for modelling vehicle dynamics on three-dimensional roads |
| [GPTireUKF](https://github.com/junyang0412/GPTireUKF) ⑂ | 面向卡尔曼滤波的多向高斯过程轮胎模型：用 GP 学轮胎力特性并嵌进 UKF（TUMFTM） | Multidirectional Gaussian-Process Tire Models for Kalman Filtering |
| [Tire_Parameter_and_Uncertainty_Estimation](https://github.com/junyang0412/Tire_Parameter_and_Uncertainty_Estimation) ⑂ | 用贝叶斯优化从实车数据估计轮胎参数并给出不确定性（TUMFTM） | Tire Parameter and Uncertainty Estimation for Real-World Data with Bayesian Optimization |"""

REF = "> 外部参考——**TUMFTM 车辆动力学与轮胎工具链**：[Open-Car-Dynamics](https://github.com/TUMFTM/Open-Car-Dynamics)、[3d-road-geometry-coupling](https://github.com/TUMFTM/3d-road-geometry-coupling)、[3DVehicleDynamicsStateEstimation](https://github.com/TUMFTM/3DVehicleDynamicsStateEstimation)（三维车辆动力学状态估计，本账号暂无 fork）、[GPTireUKF](https://github.com/TUMFTM/GPTireUKF)、[Tire_Parameter_and_Uncertainty_Estimation](https://github.com/TUMFTM/Tire_Parameter_and_Uncertainty_Estimation)。这一组的配套关系：Open-Car-Dynamics 出多体车辆模型，3d-road-geometry-coupling 给三维路面几何，GPTireUKF / Tire_Parameter 给轮胎力与参数不确定性，3DVehicleDynamicsStateEstimation 做状态估计。\n>\n"

MARK = "3d-road-geometry-coupling](https://github.com/junyang0412/3d-road-geometry-coupling) ⑂ |"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if all(auto.get(n) == CAT and scene.get(n) == SUB for n in PINNED):
        return
    for n in PINNED:
        auto[n] = CAT
        scene[n] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 %d 个 TUMFTM 轮胎/路面库到 2.5" % len(PINNED))


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    anchor = "| [Open-Car-Dynamics](https://github.com/junyang0412/Open-Car-Dynamics)"
    j = text.find(anchor)
    assert j > 0, "Open-Car-Dynamics 行缺失"
    k = text.find("\n", j)
    text = text[: k + 1] + ROWS + "\n" + text[k + 1 :]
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
        print("README 已补 TUMFTM 三行与工具链参考")
