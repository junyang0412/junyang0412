#!/usr/bin/env python3
"""一次性迁移：rslcpp 归入 1.1 SIL 平台；MVSim 在 2.5 补外部参考链接（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

NAME = "rslcpp"
CAT = "仿真与 SIL/HIL 平台"
SUB = "1.1 SIL 平台"

ROW = "| [rslcpp](https://github.com/junyang0412/rslcpp) ⑂ | TUMFTM 的 ROS 2 确定性仿真库：把一组常规 `rclcpp::Node` 放进单线程仿真循环 + 显式仿真时钟跑，现有节点零改造，时序可复现；支持快于 / 慢于实时的时间缩放、CSV 注入确定性网络时延与抖动，适合 CI 与 RL / Gym 原子步进 | rslcpp — deterministic simulations using ROS 2 |"

NOTE_SIL = "> 外部参考——**rslcpp（TUMFTM）**：上游 [TUMFTM/rslcpp](https://github.com/TUMFTM/rslcpp)，Apache 2.0，ROS 2 Jazzy / C++17 / Ubuntu 24.04，论文 DOI [10.1109/RAP.2026.3704080](https://doi.org/10.1109/RAP.2026.3704080)、软件归档 [10.5281/zenodo.21894045](https://doi.org/10.5281/zenodo.21894045)。它的做法是把整张 ROS 2 节点图收进单进程、单线程步进：显式仿真时钟 + 确定性调度保证同一场景每次跑出同一结果（本机 / CI 一致），且不用改代码就能给通信注入固定或概率化的时延与抖动；与 1.1 里的 vECU / SIL Kit / OpenXilEnv 是同一层的问题——一个管「虚拟 ECU」，它管「ROS 2 节点图的确定性时间」。\n\n"

NOTE_MVSIM = "> 外部参考——**MVSim（MRPT）**：[MRPT/mvsim](https://github.com/MRPT/mvsim)（本账号暂无 fork），BSD-3-Clause，2.5D 动力学多车 / 多机器人仿真器，C++ / Python API，可独立运行或走 ROS 1 / ROS 2。车型含差速与滑移转向、Ackermann、帶机械差速器（开式 / Torsen，2WD / 4WD）的 Ackermann 传动系；控制器有原始力矩、twist PID、理想 twist 与轨迹跟踪（路径完全可复现）；摩擦模型有 Coulomb、Ward-Iagnemma（越野）、椭圆（滑移角 + 滑移率），并有隨位置变化的摩擦区；传感器含 2D LiDAR（含 RPLidar A2）与可选 GPU 3D 光线追踪。自带交互式 GUI，也可 headless 跑 CI 与 Docker，文档在 [mvsimulator.readthedocs.io](https://mvsimulator.readthedocs.io)。\n\n"

MARK = "| [rslcpp](https://github.com/junyang0412/rslcpp) ⑂ |"
MARK_M = "MVSim（MRPT）"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict)
    sim = data.setdefault("sim_force", collections.OrderedDict)
    if auto.get(NAME) == CAT and sim.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    sim[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 rslcpp → 1.1 SIL 平台")


def patch_readme(text: str) -> str:
    if MARK not in text:
        anchor = "| [hsil-lib](https://github.com/junyang0412/hsil-lib) ⑂ |"
        j = text.find(anchor)
        assert j > 0, "hsil-lib 行缺失"
        k = text.find("\n", j)
        text = text[: k + 1] + ROW + "\n" + text[k + 1 :]
        h = "#### 1.2 HIL 平台 / Hardware-in-the-loop platforms"
        m = text.find(h)
        assert m > 0, "1.2 标题缺失"
        text = text[:m] + NOTE_SIL + text[m:]
    if MARK_M not in text:
        a2 = "> 外部参考——**降阶模型 ROM / 代理模型 / PINN**"
        m2 = text.find(a2)
        assert m2 > 0, "降阶参考行缺失"
        text = text[:m2] + NOTE_MVSIM + text[m2:]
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
        print("README 已补 rslcpp 行 / 参考段与 MVSim 参考段")
