#!/usr/bin/env python3
"""一次性迁移：把 thinking-cars 相关的 autonomy_evaluation / autonomy_datasets 归入「测试验证与数据记录」（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "测试验证与数据记录"
NAMES = ["autonomy_evaluation", "autonomy_datasets"]

ROW_EVAL = (
    "| [autonomy_evaluation](https://github.com/junyang0412/autonomy_evaluation) ⑂ | "
    "Autonomy.Evaluation：Autonomy.Benchmarks 里的指标驱动评测——对任意 ROS 被测系统"
    "（数据集回放 / 闭环仿真 / 实车）按场景算出 3D 检测、轨迹偏差、临界度（TTC / THW / PET）、"
    "规则符合度、进度与舒适度等指标，产出基准证据 | Metrics-based evidence generation for "
    "benchmarking automated driving deployments on arbitrary ROS systems under test |"
)
ROW_DATA = (
    "| [autonomy_datasets](https://github.com/junyang0412/autonomy_datasets) ⑂ | "
    "Autonomy.Datasets：把 Waymo、nuScenes、MAN TruckScenes、NVIDIA Alpamayo、Zenseact、TUM Traffic、"
    "FZI-AURA 等异构驾驶数据集统一成 ROS 2 接口（预切 Rosbag），供 Autonomy.Evaluation 直接评测 | "
    "Unified ROS 2 interface making heterogeneous automated driving datasets available for evaluation |"
)
ANCHOR = "| [halos-data-science]("
NOTE = (
    "> 上游参考：thinking-cars 的 [autonomy_evaluation](https://github.com/thinking-cars/autonomy_evaluation)"
    "（指标驱动的 AD 基准评测）与 [autonomy_datasets](https://github.com/thinking-cars/autonomy_datasets)"
    "（异构数据集统一 ROS 2 接口），本页两个同名仓库均为其 fork；该组织另有 4 个仓"
    "（autoware_multi_object_tracker、autoware_lidar_centerpoint、focalformer3d_detector、"
    "alpamayo2_foundation_model）尚未 fork，暂作参考。"
)


def patch_overrides() -> None:
    with open(KO, encoding="utf-8") as fh:
        data = json.load(fh, object_pairs_hook=collections.OrderedDict)
    force = data.setdefault("automotive_force", collections.OrderedDict())
    changed = False
    for name in NAMES:
        if force.get(name) != CAT:
            force[name] = CAT
            changed = True
    if not changed:
        return
    with open(KO, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已把 thinking-cars 两个仓固定到测试验证与数据记录")


def patch_readme(text: str) -> str:
    if "| [autonomy_evaluation](https://github.com/junyang0412/autonomy_evaluation)" in text:
        return text
    out: list[str] = []
    for line in text.splitlines():
        out.append(line)
        if line.startswith(ANCHOR):
            out.append(ROW_EVAL)
            out.append(ROW_DATA)
            out.append("")
            out.append(NOTE)
    text = "\n".join(out)
    if text and not text.endswith("\n"):
        text += "\n"
    return text


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)
