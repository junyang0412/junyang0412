#!/usr/bin/env python3
"""一次性迁移：新增「2.5 动力学仿真」，原 2.5 兜底顺延为 2.6（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
S25 = "2.5 动力学仿真"
OLD25 = "2.5 其他场景、交通与地图工具"
NEW26 = "2.6 其他场景、交通与地图工具"

PIN = [
    "sindy4engineers",
    "nnodely",
    "nnodely-applications",
    "warp",
    "genesis",
    "newton",
    "mujoco_warp",
]

BLOCK = '''
    "2.5 动力学仿真": [
        "differentiable sim", "differentiable physics", "pinn", "physics-informed",
        "reduced order", "reduced-order", "model order reduction", "surrogate model",
        "model-structured", "sindy", "gpu-parallel", "multibody",
    ],
'''

ROWS = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [SINDy4Engineers](https://github.com/junyang0412/SINDy4Engineers) ⑂ | 面向工程师的 SINDy（稀疏非线性动力学辨识）交互教程：从数据里识别 ODE / PDE 项，得到可解释的降阶模型 | Interactive SINDy (sparse identification of nonlinear dynamics) tutorial for engineers |
| [nnodely](https://github.com/junyang0412/nnodely) ⑂ | 模型结构化神经网络（MSNN）：把物理结构（状态、输入、非线性项）直接编码进网络拓扑，用于物理系统建模与控制 | Model-structured neural network framework for modeling and control of physical systems |
| [nnodely-applications](https://github.com/junyang0412/nnodely-applications) ⑂ | nnodely / MSNN 的应用集：把模型结构化网络落到具体物理系统案例上 | Applications of model-structured neural networks using nnodely |
| [warp](https://github.com/junyang0412/warp) ⑂ | NVIDIA Warp：面向加速仿真、数据生成与空间计算的 Python 框架（JIT 到 CUDA，天然支持可微） | A Python framework for accelerated simulation, data generation and spatial computing |
| [Genesis](https://github.com/junyang0412/Genesis) ⑂ | Genesis：面向通用机器人与具身智能的物理引擎 / 生成式世界（可微仿真栈） | A generative world for general-purpose robotics and embodied AI learning |
| [newton](https://github.com/junyang0412/newton) ⑂ | NVIDIA Newton：构建在 Warp 之上的开源 GPU 加速物理引擎，面向机器人学 | Open-source GPU-accelerated physics engine built upon NVIDIA Warp |
| [mujoco_warp](https://github.com/junyang0412/mujoco_warp) ⑂ | MuJoCo Warp：MuJoCo 的 GPU 优化版本，专为 NVIDIA 硬件设计 | GPU-optimized version of the MuJoCo physics simulator for NVIDIA hardware |"""

NOTE = """> 外部参考——**降阶模型 ROM / 代理模型 / PINN**：[DeepXDE](https://github.com/lululxvi/deepxde)（PINN、fPINN、DeepONet 等物理知情神经网络的库，`lululxvi`）。
>
> 外部参考——**可微仿真**：[JAX](https://github.com/jax-ml/jax)（可微、可 JIT、可自动并行的数值底座，Waymax / jax-md / jax-cfd 都建在它上面）；NVIDIA Warp、Genesis 见上表。
>
> 外部参考——**基于 AI 的模型降阶**：[SINDy4Engineers](https://github.com/paullililili/SINDy4Engineers)（上表 fork 的原仓）。
>
> 外部参考——**代理模型（surrogate）**：[Physics Factory demo](https://physicsfactory.beyondmath.com/login#demo)（BeyondMath）、[NVIDIA PhysicsNeMo](https://github.com/NVIDIA/physicsnemo)（原 Modulus）、[Luminary AI](https://luminary.ai/)（面向工程 PDE 的基础模型）、[Neural Concept](https://www.neuralconcept.com/platform)（CAE 代理模型平台）。
>
> 外部参考——**PINN / 模型结构化神经网络（MSNN）**：[Neu4Mes（MSNN 方法主页）](https://neu4mes.github.io/)；`nnodely` / `nnodely-applications` 上游见 [tonegas/nnodely](https://github.com/tonegas/nnodely)。"""


def patch_build_index() -> None:
    src = open(BI, encoding="utf-8").read()
    if S25 in src:
        return
    anchor = '        "hybrid simulation", "splat + carla", "closed-loop render",\n    ],\n}'
    assert anchor in src, "SCENE_SUB tail anchor missing"
    src = src.replace(anchor, anchor[:-2] + BLOCK + "}", 1)
    src = src.replace('SCENE_FALLBACK = "%s"' % OLD25, 'SCENE_FALLBACK = "%s"' % NEW26, 1)
    src = src.replace(
        "仿真范式（传统 / 生成式 / 传感器模型 / 混合）",
        "仿真范式（传统 / 生成式 / 传感器模型 / 混合 / 动力学）",
        1,
    )
    open(BI, "w", encoding="utf-8").write(src)
    print("build_index.py 已新增 2.5 动力学仿真，兜底改为 2.6")


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if all(auto.get(n) == CAT and scene.get(n) == S25 for n in PIN):
        return
    for n in PIN:
        auto[n] = CAT
        scene[n] = S25
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 %d 条到 2.5" % len(PIN))


def patch_readme(text: str) -> str:
    if "#### 2.5 动力学仿真" in text:
        return text
    text = text.replace(
        "> 按仿真范式分四档策展：2.1 传统引擎（Unreal / UE 生态）、2.2 生成式（世界模型 / 3DGS / NeRF）、2.3 传感器仿真模型、2.4 传统与生成式结合（实时照片级重建 + 确定性仿真闭环）；交通流、地图与场景库工具收在 2.5。",
        "> 按仿真范式分五档策展：2.1 传统引擎（Unreal / UE 生态）、2.2 生成式（世界模型 / 3DGS / NeRF）、2.3 传感器仿真模型、2.4 传统与生成式结合（实时照片级重建 + 确定性仿真闭环）、2.5 动力学仿真（可微仿真 / 降阶与代理模型 / PINN）；交通流、地图与场景库工具收在 2.6。",
        1,
    )
    text = text.replace(
        "#### 2.5 其他场景、交通与地图工具 / Other scenario, traffic & map tools",
        "#### 2.6 其他场景、交通与地图工具 / Other scenario, traffic & map tools",
        1,
    )
    text = text.replace(
        "见 [汽车索引](index/automotive.md) 的 2.5 小节。",
        "见 [汽车索引](index/automotive.md) 的 2.6 小节。",
        1,
    )
    head = "#### 2.5 动力学仿真 / Dynamics simulation (differentiable / reduced-order)"
    block = (
        head
        + "\n\n> 这一档管「物理怎么算、算多快、算得多可导」：可微仿真把物理写进梯度图，降阶与代理模型（ROM / SINDy / MSNN / PINN）用数据把高维物理压成可实时求解的低维模型。\n\n"
        + ROWS
        + "\n\n"
        + NOTE
        + "\n\n"
    )
    j = text.find("#### 2.6 其他场景、交通与地图工具")
    if j >= 0:
        text = text[:j] + block + text[j:]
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
        print("README 已新增 2.5 动力学仿真，2.5→2.6")
