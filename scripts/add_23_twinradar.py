#!/usr/bin/env python3
"""一次性迁移：2.3 传感器仿真模型 补 TwinRadar（GitLab + Zenodo）与 AuRaSim 上游参考（幂等）。"""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")

MARK = "TwinRadar（GitLab"
HEAD = "#### 2.4 传统和生成式仿真结合"

BLOCK = """> 外部参考——**虚拟雷达 ECU / 数字孪生传感器**：[TwinRadar（GitLab · GSA/UTFPR）](https://gitlab.com/GSA-UTFPR/twinradar) — 虚拟雷达 ECU（vECU）：FMCW 物理模型 + DBSCAN 聚类 + EKF 多目标跟踪 + DBC 的 CAN 接口 + FCW / AEB / ACC 闭环控制器，跑在 CARLA 与 NVIDIA DRIVE SIM 上做 MIL / SIL 回放。同项目软件发布归档见 [Zenodo 10.5281/zenodo.23578729](https://zenodo.org/records/23578729)。
>
> 外部参考——**光线追踪雷达仿真**：上表 `aurasim` 的原仓 [Wangzhaoze/aurasim](https://github.com/Wangzhaoze/aurasim)（基于光红追踪的汽车雷达仿真器）。

"""


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    j = text.find(HEAD)
    assert j > 0, "2.4 标题缺失"
    return text[:j] + BLOCK + text[j:]


def apply(text: str) -> str:
    return patch_readme(text)


if __name__ == "__main__":
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 2.3 已补 TwinRadar / AuRaSim 参考行")
