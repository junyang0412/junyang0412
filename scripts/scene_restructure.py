#!/usr/bin/env python3
"""一次性迁移：把「2. 场景生成与传感器仿真」拆成 2.1 / 2.2 / 2.3 子类，
并把 Unreal 系仿真、NVIDIA Cosmos 与 3DGS / NeRF 系仓库归位（幂等，可重复执行）。
"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

SCENE_CAT = "场景生成与传感器仿真"
SUB_21 = "2.1 传统仿真引擎（UE / Unreal）"
SUB_22 = "2.2 生成式仿真（世界模型 / 3DGS）"
SUB_FALLBACK = "2.4 其他场景、交通与地图工具"

# Unreal / UE 系仿真
UE = [
    "carla",
    "scenario_runner",
    "airsim",
    "cosys-airsim",
    "deepdrive-sim",
    "matrix",
    "sumo2unreal",
    "ue_esmini_feature",
    "eg4u",
    "es4u",
    "opendrive-1",
]

# NVIDIA Cosmos + 3DGS / NeRF 生成式场景
GEN = [
    "cosmos2",
    "cosmos-framework",
    "cosmos-transfer1",
    "cosmos-av-sample-toolkits",
    "cosmos-cookbook",
    "cosmos-drive-dreams",
    "cosmos-dreams-alpasim",
    "cosmos-data-factory",
    "cosmos-evaluator",
    "plannerforge",
    "gaussian-splatting",
    "gaussian-splatting-lightning",
    "gsplat",
    "3dgrut",
    "3dgs_io",
    "3dgstream",
    "3dgaussiansplugin-demo",
    "xv3dgs-ueplugin",
    "4dgaussians",
    "4d-gaussian-splatting",
    "citygaussian",
    "gaussianobject",
    "mip-splatting",
    "nurec",
    "instant-nurec",
    "worldsplat",
    "drivinggaussian",
    "splatad",
    "street_gaussians",
    "street-gaussians-ns",
    "s3gaussian",
    "idsplat",
    "ds-splat",
    "gaussiandwm",
    "gaussianrpg",
    "nerfstudio",
    "instant-ngp",
    "block-nerf",
    "emernerf",
    "unboundednerfpytorch",
    "rcnerf",
    "scenerf",
    "driveenvnerf",
    "ue4-nerf",
    "neural-sim-nerf",
    "lidar-nerf",
    "nerf-lidar",
    "nerf_and_beyond_docs",
]

SCENE_BLOCK = '''
# 「2. 场景生成与传感器仿真」组按仿真范式再分二级子类
SCENE_CAT = "场景生成与传感器仿真"
SCENE_SUB: Dict[str, List[str]] = {
    "2.1 传统仿真引擎（UE / Unreal）": [
        "unreal", "ue4", "ue5", "carla", "airsim", "esmini", "sumo2unreal", "open drive",
    ],
    "2.2 生成式仿真（世界模型 / 3DGS）": [
        "cosmos", "world model", "world-model", "alpasim", "omnidreams", "gaussian",
        "splat", "3dgs", "gsplat", "nerf", "generative", "synthetic data", "procedural",
    ],
    "2.3 传感器仿真模型": [
        "sensor model", "sensor sim", "sensor synthesis", "ray trac", "ray-trac",
        "lidar sim", "radar sim", "camera sim", "physics_based", "physics-based",
        "weather model", "isp", "cmos", "sensor coverage", "capacitive", "sensor interface",
    ],
}
SCENE_FALLBACK = "2.4 其他场景、交通与地图工具"
SCENE_FORCE: Dict[str, str] = {}
'''


def _read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def _write(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def patch_build_index() -> None:
    src = _read(BI)
    if "SCENE_SUB" in src:
        return
    anchor = 'ROBO_DATA_FALLBACK = "4.4 模型生成工具与其他"\n'
    src = src.replace(anchor, anchor + SCENE_BLOCK, 1)
    anchor2 = (
        '    "4. 数据闭环": (ROBO_DATA_SUB, ROBO_DATA_FALLBACK, "《机器人应用综述》第 4 章"),\n}'
    )
    src = src.replace(
        anchor2,
        '    "4. 数据闭环": (ROBO_DATA_SUB, ROBO_DATA_FALLBACK, "《机器人应用综述》第 4 章"),\n'
        '    SCENE_CAT: (SCENE_SUB, SCENE_FALLBACK, "仿真范式（传统引擎 / 生成式 / 传感器模型）"),\n}',
        1,
    )
    anchor3 = '    "4. 数据闭环": {},\n}'
    src = src.replace(anchor3, '    "4. 数据闭环": {},\n    SCENE_CAT: SCENE_FORCE,\n}', 1)
    anchor4 = (
        '    for name, sub in (data.get("sdlc_force") or {}).items():\n'
        '        SDLC_FORCE[(name or "").lower()] = sub\n'
    )
    src = src.replace(
        anchor4,
        anchor4
        + '    for name, sub in (data.get("scene_force") or {}).items():\n'
        + '        SCENE_FORCE[(name or "").lower()] = sub\n',
        1,
    )
    _write(BI, src)
    print("build_index.py 已加入 SCENE 子类规则")


def patch_overrides() -> None:
    data = json.loads(_read(KO), object_pairs_hook=collections.OrderedDict)
    if "scene_force" in data:
        return
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    for name in UE + GEN:
        auto[name] = SCENE_CAT
    scene = collections.OrderedDict()
    for name in UE:
        scene[name] = SUB_21
    for name in GEN:
        scene[name] = SUB_22
    data["scene_force"] = scene
    _write(KO, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已补场景生成子类规则")


README_ROWS_21 = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [carla](https://github.com/junyang0412/carla) ⑂ | CARLA：基于 Unreal Engine 的开源城市驾驶仿真器，自动驾驶研究里最常用的开源场景源 | Open-source simulator for autonomous driving research |
| [scenario_runner](https://github.com/junyang0412/scenario_runner) ⑂ | CARLA 的场景定义与执行引擎（按 OpenSCENARIO 描述跑交通场景） | Traffic scenario definition and execution engine |
| [AirSim](https://github.com/junyang0412/AirSim) ⑂ | 微软 AirSim：跑在 Unreal / Unity 上的车辆与无人机仿真器 | Open source simulator for autonomous vehicles built on Unreal Engine / Unity |
| [Cosys-AirSim](https://github.com/junyang0412/Cosys-AirSim) ⑂ | AirSim 的社区续作（Cosys-Lab），补齐传感器模型与场景资产 | AirSim fork expanded with new sensors and environments |
| [matrix](https://github.com/junyang0412/matrix) ⑂ | Matrix：把 MuJoCo、UE5 与 CARLA 缝在一起的一体化仿真平台 | Simulation platform integrating MuJoCo, Unreal Engine 5 and CARLA |
| [deepdrive-sim](https://github.com/junyang0412/deepdrive-sim) ⑂ | Deepdrive：Unreal 工程 + Python 绑定，做端到端驾驶实验 | Deepdrive Unreal project and Python bindings |
| [ue_esmini_feature](https://github.com/junyang0412/ue_esmini_feature) ⑂ | GEMSTAR：DLR 的 esmini × Unreal Engine 特性实现 | GEMSTAR — Unreal Engine esmini feature |
| [Sumo2Unreal](https://github.com/junyang0412/Sumo2Unreal) ⑂ | 把 SUMO 的路网文件转成 Unreal 内的道路几何 | Convert SUMO road network into Unreal geometry |
| [eg4u](https://github.com/junyang0412/eg4u) ⑂ | EG4U：为 UE4 生成虚拟环境的插件 | Environment generator for Unreal |
| [es4u](https://github.com/junyang0412/es4u) ⑂ | ES4U：在 UE5 里搭建与回放仿真场景的插件 | Environment simulator for Unreal Engine 5 |
| [OpenDRIVE-1](https://github.com/junyang0412/OpenDRIVE-1) ⑂ | UE 的 OpenDRIVE 路网插件 | Unreal Engine OpenDRIVE plugin |"""

README_ROWS_22 = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [cosmos2](https://github.com/junyang0412/Cosmos2) ⑂ | NVIDIA Cosmos：世界基础模型 + tokenizer 的开发平台（世界模型主力仓库） | Cosmos — world model development platform |
| [cosmos-framework](https://github.com/junyang0412/cosmos-framework) ⑂ | Cosmos 模型的推理与训练框架 | Inference and training framework for Cosmos models |
| [cosmos-transfer1](https://github.com/junyang0412/cosmos-transfer1) ⑂ | Cosmos-Transfer1：世界到世界（world-to-world）转换模型，弥合仿真与真实的感知差 | Cosmos-Transfer1 — world-to-world transfer model |
| [cosmos-av-sample-toolkits](https://github.com/junyang0412/cosmos-av-sample-toolkits) ⑂ | Cosmos-Transfer1-7B 的 AV 样例工具包 | Cosmos-Transfer1-7B sample AV toolkits |
| [cosmos-cookbook](https://github.com/junyang0412/cosmos-cookbook) ⑂ | Cosmos 生态的后训练脚本与样例 | Post-training scripts and samples for NVIDIA Cosmos |
| [cosmos-drive-dreams](https://github.com/junyang0412/cosmos-drive-dreams) ⑂ | Cosmos-Drive-Dreams：用世界基础模型规模化生成驾驶合成数据 | Scalable synthetic driving data generation with world foundation models |
| [cosmos-dreams-alpasim](https://github.com/junyang0412/cosmos-dreams-alpasim) ⑂ | OmniDreams × AlpaSim：基于真实数据 rollout 的闭环自动驾驶仿真 | Closed-loop AD simulation with OmniDreams on AlpaSim |
| [cosmos-data-factory](https://github.com/junyang0412/cosmos-data-factory) ⑂ | 面向 Physical AI 的合成数据生成工作流 | Synthetic data generation workflows for Physical AI |
| [cosmos-evaluator](https://github.com/junyang0412/cosmos-evaluator) ⑂ | 对生成视频做自动评测与打分的系统 | Automated evaluation and grading for synthetic video |
| [gaussian-splatting](https://github.com/junyang0412/gaussian-splatting) ⑂ | 3DGS 原始参考实现：实时辐射场渲染 | Original reference implementation of 3D Gaussian Splatting |
| [gsplat](https://github.com/junyang0412/gsplat) ⑂ | CUDA 加速的高斯泼溅光栅化库（工程界最常用的 3DGS 内核） | CUDA accelerated rasterization of gaussian splatting |
| [3dgrut](https://github.com/junyang0412/3dgrut) ⑂ | 3DGRT / 3DGRUT：高斯粒子的光线追踪与混合光栅化 | Ray tracing and hybrid rasterization of Gaussian particles |
| [nurec](https://github.com/junyang0412/nurec) ⑂ | 英伟达 Omniverse NuRec：神经重建 API，把实车日志重建为可渲染场景 | Omniverse NuRec neural reconstruction APIs |
| [instant-nurec](https://github.com/junyang0412/instant-nurec) ⑂ | InstantNuRec：从驾驶日志前馈式重建 3D 高斯 | Feed-forward 3D Gaussian reconstruction from driving logs |
| [worldsplat](https://github.com/junyang0412/worldsplat) ⑂ | WorldSplat：以高斯为中心的前馈式 4D 场景生成 | Gaussian-centric feed-forward 4D scene generation |
| [drivinggaussian](https://github.com/junyang0412/DrivingGaussian) ⑂ | DrivingGaussian：面向周边动态自动驾驶场景的复合高斯泼溅 | Composite Gaussian Splatting for dynamic AD scenes |
| [splatad](https://github.com/junyang0412/splatad) ⑂ | SplatAD：用 3DGS 做实时 LiDAR 与相机渲染 | Real-time LiDAR and camera rendering with 3D Gaussian Splatting |
| [street_gaussians](https://github.com/junyang0412/street_gaussians) ⑂ | 街道高斯：动态城市街景建模 | Street Gaussians for modeling dynamic urban scenes |
| [nerfstudio](https://github.com/junyang0412/nerfstudio) ⑂ | NeRF 的工程化工作室（训练、导出、可视化一站式） | A collaboration friendly studio for NeRF |
| [procedure-world-sim](https://github.com/junyang0412/procedure-world-sim) | 程序化生成世界 / 场景的仿真 | Procedural world simulation |
| [SynTiSC](https://github.com/junyang0412/SynTiSC) | 交通场景合成与生成实验 | Synthetic traffic scenario experiments |
| [FM-for-Scenario-Generation-Analysis](https://github.com/junyang0412/FM-for-Scenario-Generation-Analysis) | 用基础模型做驾驶场景生成与分析的论文清单 | Foundation models for driving-scenario generation (paper list) |"""

README_ROWS_23 = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [aurasim](https://github.com/junyang0412/aurasim) ⑂ | AuRaSim：基于光线追踪的车载雷达仿真器（动态场景） | Ray-tracing based automotive radar simulator |
| [gemstar](https://github.com/junyang0412/gemstar) ⑂ | GEMSTAR：面向汽车与轨道的几何驱动传感器仿真工具链 | GEometry based sensor simulation toolchain |
| [blensor](https://github.com/junyang0412/blensor) ⑂ | Blender 传感器仿真（激光雷达 / 相机 / 深度） | Blender sensor simulation |
| [MuJoCo-LiDAR](https://github.com/junyang0412/MuJoCo-LiDAR) ⑂ | MuJoCo 高性能 LiDAR 仿真，支持 CPU / Warp / Taichi / Jax 后端 | High-performance LiDAR simulation for MuJoCo |
| [openSensor](https://github.com/junyang0412/openSensor) ⑂ | 面向仿真的高性能相机 / LiDAR / 雷达传感器接口 | High performant sensor interface for simulation on camera, lidar and radar |
| [LidarLimbs](https://github.com/junyang0412/LidarLimbs) ⑂ | PerCollECT 的 LiDAR 传感器退化 / 性能建模 | PerCollECT for LiDAR sensors |
| [CameraCopse](https://github.com/junyang0412/CameraCopse) ⑂ | PerCollECT 的相机传感器退化 / 性能建模 | PerCollECT for camera sensors |
| [capsense](https://github.com/junyang0412/capsense) ⑂ | CapSense：实时电容式接近传感器仿真 | Real-time capacitive proximity sensor simulation |
| [AVSensorCoverage](https://github.com/junyang0412/AVSensorCoverage) ⑂ | 自动驾驶传感器覆盖、冗余与盲区分析 | Coverage, redundancy and blind spots of autonomous vehicles |
| [HDR-ISP](https://github.com/junyang0412/HDR-ISP) ⑂ | HDR CMOS 图像传感器的 ISP 管线 | An ISP pipeline for HDR CMOS image sensor |
| [Physics_Based_Weather_Models](https://github.com/junyang0412/Physics_Based_Weather_Models) | 物理驱动的天气模型（雨雾雪对传感器的影响） | Physics-based weather models for sensor simulation |
| [Physics_Based_Weather_Models2](https://github.com/junyang0412/Physics_Based_Weather_Models2) | 上述天气模型工作的续作 | Successor of the weather-model work |"""


def patch_readme(text: str) -> str:
    if "#### 2.1 传统仿真引擎" in text:
        return text
    start = text.find("### 2. 场景生成与传感器仿真")
    end = text.find("### 3. 测试验证与数据记录")
    if start < 0 or end < 0 or end < start:
        return text
    new_section = (
        "### 2. 场景生成与传感器仿真 / Scenario generation & sensor simulation\n\n"
        "> 按仿真范式分三档策展：2.1 传统引擎（Unreal / UE 生态）、2.2 生成式（世界模型 / 3DGS / NeRF）、"
        "2.3 传感器仿真模型；交通流、地图与场景库工具收在 2.4。"
        "完整清单见 [汽车索引 · 场景生成与传感器仿真](index/automotive.md)。\n\n"
        "#### 2.1 传统仿真引擎（UE / Unreal）/ Conventional simulation engines\n\n"
        + README_ROWS_21
        + "\n\n#### 2.2 生成式仿真（世界模型 / 3DGS）/ Generative simulation\n\n"
        "> NVIDIA Cosmos 系列单独成串：平台与推理框架、Transfer1 世界到世界转换、AV 样例工具包、cookbook、"
        "Drive-Dreams 合成数据、OmniDreams × AlpaSim 闭环、Evaluator 评测；其后是 3DGS / NeRF 的场景重建与渲染栈。\n\n"
        + README_ROWS_22
        + "\n\n#### 2.3 传感器仿真模型 / Sensor simulation models\n\n"
        + README_ROWS_23
        + "\n\n#### 2.4 其他场景、交通与地图工具 / Other scenario, traffic & map tools\n\n"
        "> 交通流仿真、场景库 / 基准、OpenDRIVE / OpenSCENARIO 地图与场景编辑等工具由索引自动列出，"
        "见 [汽车索引](index/automotive.md) 的 2.4 小节。\n\n"
    )
    return text[:start] + new_section + text[end:]


def apply(text: str) -> str:
    patch_build_index()
    patch_overrides()
    return patch_readme(text)
