#!/usr/bin/env python3
"""一次性迁移：新增「2.4 传统和生成式仿真结合」，原 2.4 兜底顺延为 2.5（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
S24 = "2.4 传统和生成式仿真结合"
OLD24 = "2.4 其他场景、交通与地图工具"
NEW25 = "2.5 其他场景、交通与地图工具"

PULL = ["auto_e2e", "hugsim", "edgar_digital_twin", "terasim", "terasim-deploy"]
PIN = [
    "auto_e2e",
    "hugsim",
    "3dgs_io",
    "edgar_digital_twin",
    "carla2real",
    "terasim",
    "terasim-deploy",
    "terasim-mcity-2.0",
]

BLOCK = '''
    "2.4 传统和生成式仿真结合": [
        "real2sim", "real-to-sim", "digital twin", "digital-twin", "photorealistic",
        "photo-realistic", "hybrid simulation", "splat + carla", "closed-loop render",
    ],
'''

ROWS = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [auto_e2e](https://github.com/junyang0412/auto_e2e) ⑂ | Autoware 的端到端 AI 驾驶模型（E2E）：把感知到控制收进一个网络，仿真端需要同时供得上画面与闭环反馈 | Autoware's open-source end-to-end AI driving model |
| [HUGSIM](https://github.com/junyang0412/HUGSIM) ⑂ | HUGSIM：实时、照片级真实且闭环的驾驶仿真器（3DGS 重建场景 + 车辆动力学闭环） | HUGSIM — real-time, photo-realistic and closed-loop driving simulator |
| [3dgs_io](https://github.com/junyang0412/3dgs_io) ⑂ | 3DGS 数据的读写库：glTF（KHR_gaussian_splatting）、3D Tiles、SPZ、PLY，并定义 splatsim 的场景 / 轨迹 schema | Python library for reading and writing 3D Gaussian Splatting data |
| [edgar_digital_twin](https://github.com/junyang0412/edgar_digital_twin) ⑂ | TUM EDGAR 研究车的数字孪生：车辆参数与行为模型，可在 2D / 3D 仿真环境里复现实车 | Digital twin of the TUM EDGAR research vehicle |
| [CARLA2Real](https://github.com/junyang0412/CARLA2Real) ⑂ | 实时提升 CARLA 的照片真实感：在确定性仿真栈上叠加增强渲染，是「传统 + 生成式」的典型拼法 | Enhances the photorealism of the CARLA simulator in real time |
| [TeraSim](https://github.com/junyang0412/TeraSim) ⑂ | TeraSim：用生成式仿真挖掘未知不安全事件（Mcity / 密歇根大学交通实验室） | Discover unknown unsafe events via generative simulation |
| [TeraSim-Deploy](https://github.com/junyang0412/TeraSim-Deploy) ⑂ | TeraSim 的部署包：把生成式场景生成与 SUMO 交通流、闭环评测接起来跑 | Deployment bundle for TeraSim |
| [TeraSim-Mcity-2.0](https://github.com/junyang0412/TeraSim-Mcity-2.0) ⑂ | TeraSim 开源学术版 2.0：带联合仿真（co-simulation）的场景生成能力 | TeraSim open-source academic version with co-simulation |"""

NOTE = """> 上游与外部参考——**AUTO_E2E / 生成式场景**：[autowarefoundation/auto_e2e#140](https://github.com/autowarefoundation/auto_e2e/issues/140)（E2E 模型与仿真器对接的讨论，这一档最直接的动机）；[qingpowuwu/emd](https://github.com/qingpowuwu/emd)（ICCV 2025，显式运动建模的街景高斯泼溅）；[valeoai/HUGSIM_garage](https://github.com/valeoai/HUGSIM_garage)（HUGSIM 的 garage 场景版）；[tier4/splatsim](https://github.com/tier4/splatsim)（3DGS 仿真器，带 DDS 与 CARLA 集成）；[autowarefoundation/alpamayo-autoware](https://github.com/autowarefoundation/alpamayo-autoware)（Alpamayo 端到端模型的 ROS 2 节点）。
>
> 外部参考——**TeraSim**：[TeraSim 落地页](https://michigan-traffic-lab.github.io/TeraSim-Landing-Page/)、[SAFER Drive](https://www.saferdrive.ai/)、[TeraSim 下载页](https://unlab.tech/nano_downloads/terasim/)、原仓 [michigan-traffic-lab/TeraSim](https://github.com/michigan-traffic-lab/TeraSim)。
>
> 外部参考——**SimForge**：[SimForge](https://simforge.io/)、[SimForge Helios](https://simforge.ai/helios)（合成数据与场景生成产品线）。"""


def patch_build_index() -> None:
    src = open(BI, encoding="utf-8").read()
    if S24 in src:
        return
    anchor = '        "weather model", "isp", "cmos", "sensor coverage", "capacitive", "sensor interface",\n    ],\n}'
    assert anchor in src, "SCENE_SUB tail anchor missing"
    src = src.replace(anchor, anchor[:-2] + BLOCK + "}", 1)
    src = src.replace('SCENE_FALLBACK = "%s"' % OLD24, 'SCENE_FALLBACK = "%s"' % NEW25, 1)
    src = src.replace(
        "仿真范式（传统引擎 / 生成式 / 传感器模型）",
        "仿真范式（传统 / 生成式 / 传感器模型 / 混合）",
        1,
    )
    open(BI, "w", encoding="utf-8").write(src)
    print("build_index.py 已新增 2.4 子类，兜底改为 2.5")


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if all(auto.get(n) == CAT and scene.get(n) == S24 for n in PIN):
        return
    for n in PULL:
        auto[n] = CAT
    for n in PIN:
        scene[n] = S24
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 %d 条到 2.4" % len(PIN))


def patch_readme(text: str) -> str:
    if "#### 2.4 传统和生成式仿真结合" in text:
        return text
    text = text.replace(
        "> 按仿真范式分三档策展：2.1 传统引擎（Unreal / UE 生态）、2.2 生成式（世界模型 / 3DGS / NeRF）、2.3 传感器仿真模型；交通流、地图与场景库工具收在 2.4。",
        "> 按仿真范式分四档策展：2.1 传统引擎（Unreal / UE 生态）、2.2 生成式（世界模型 / 3DGS / NeRF）、2.3 传感器仿真模型、2.4 传统与生成式结合（实时照片级重建 + 确定性仿真闭环）；交通流、地图与场景库工具收在 2.5。",
        1,
    )
    text = text.replace(
        "#### 2.4 其他场景、交通与地图工具 / Other scenario, traffic & map tools",
        "#### 2.5 其他场景、交通与地图工具 / Other scenario, traffic & map tools",
        1,
    )
    text = text.replace(
        "见 [汽车索引](index/automotive.md) 的 2.4 小节。",
        "见 [汽车索引](index/automotive.md) 的 2.5 小节。",
        1,
    )
    head = "#### 2.4 传统和生成式仿真结合 / Hybrid simulation (traditional + generative)"
    block = (
        head
        + "\n\n> 这一类把「物理引擎 / CARLA 跑逻辑」与「世界模型 / 3DGS 出画面」拼在一起：用确定性仿真器保证闭环可控与可复现，用生成式重建补上照片级视觉与长尾场景。\n\n"
        + ROWS
        + "\n\n"
        + NOTE
        + "\n\n"
    )
    j = text.find("#### 2.5 其他场景、交通与地图工具")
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
        print("README 已新增 2.4 章节，2.4→2.5")
