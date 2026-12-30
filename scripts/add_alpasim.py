#!/usr/bin/env python3
"""一次性迁移：AlpaSim / Alpamayo 全家桶归入 2.2 生成式仿真（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

CAT = "场景生成与传感器仿真"
SUB = "2.2 生成式仿真"

PINNED = [
    "alpasim",
    "alpagym",
    "alpamayo",
    "alpamayo1.5",
    "alpamayo2",
    "alpamayo2-edge",
    "alpamayo-recipes",
    "alpamayo-coc-autolabeler",
]

ROWS = """| [alpasim](https://github.com/junyang0412/alpasim) ⑂ | AlpaSim：NVIDIA 开源的车端 AV 闭环研究仿真器——微服务 + gRPC 组件化，渲染器可插（默认 NuRec 神经重建，可换 OmniDreams / Cosmos3 Sim-Auto 视频模型），带传感器噪声与状态化视频渲染 | AlpaSim — modular, lightweight, data-driven closed-loop AV simulator |
| [alpagym](https://github.com/junyang0412/alpagym) ⑂ | AlpaGym：端到端驾驶策略的强化学习框架——AlpaSim 当环境、Cosmos-RL 当分布式 rollout 与训练器，策略按自己开出的结果学 | AlpaGym — RL framework for end-to-end AD policies |
| [alpamayo](https://github.com/junyang0412/alpamayo) ⑂ | Alpamayo 1 Nano：10B 推理型 VLA 驾驶模型，轨迹与因果推理（Chain-of-Causation）成对输出 | Alpamayo 1 Nano — 10B reasoning VLA model with Chain-of-Causation |
| [alpamayo1.5](https://github.com/junyang0412/alpamayo1.5) ⑂ | Alpamayo 1.5 Nano：RL 增强推理，加导航引导与视觉问答 | Alpamayo 1.5 Nano — RL-enhanced reasoning, navigation guidance, VQA |
| [alpamayo2](https://github.com/junyang0412/alpamayo2) ⑂ | Alpamayo 2 Super：开放 34B 多任务 AV 基础模型 | Alpamayo 2 Super — open 34B multi-task foundation model |
| [alpamayo2-edge](https://github.com/junyang0412/alpamayo2-edge) ⑂ | Alpamayo 2 Edge：2B 车端推理 VLA，自适应推理产出轨迹与因果解释，面向微调与高效部署 | Alpamayo 2 Edge — 2B in-vehicle reasoning VLA model |
| [alpamayo-recipes](https://github.com/junyang0412/alpamayo-recipes) ⑂ | Alpamayo 开发枢纽：微调、RL 后训练、量化、部署的现成 recipe | Developer hub for Alpamayo recipes (fine-tune / RFT / quantization / deployment) |
| [alpamayo-coc-autolabeler](https://github.com/junyang0412/alpamayo-coc-autolabeler) ⑂ | CoC 自动标注流水线：从原始驾驶片段生成因果推理标签与 meta-action | CoC Autolabeler — autolabeling pipeline for CoC reasoning |"""

REF = "> 上游参考——**AlpaSim / Alpamayo 生成式闭环**：AlpaSim 是外壳（微服务 + gRPC，渲染器可插：默认 [NuRec](https://docs.nvidia.com/nurec/) 神经重建，可切 OmniDreams / Cosmos3 Sim-Auto 视频模型）；Alpamayo 1 → 1.5 → 2 / 2-Edge 是被驱动的 VLA 策略（10B 推理 → RL 增强推理 + 导航 / 问答 → 34B 多任务 → 2B 车端）；AlpaGym 用 AlpaSim 当环境、Cosmos-RL 当训练器把 RL 闭环接起来；[alpamayo-recipes](https://github.com/NVlabs/alpamayo-recipes) 是这几代的微调 / RFT / 量化 / 部署 recipe 集，[alpamayo-coc-autolabeler](https://github.com/NVlabs/alpamayo-coc-autolabeler) 产 CoC 标注喂训练。AlpaSim 除 Alpamayo 系外还支持 VaVAM、LTFv6 等外部策略；与 2.4 的 [autowarefoundation/alpamayo-autoware](https://github.com/autowarefoundation/alpamayo-autoware) 是同一策略在 ROS 2 / Autoware 侧的落地。\n\n"

MARK = "| [alpasim](https://github.com/junyang0412/alpasim) ⑂ |"

INTRO_OLD = "OmniDreams × AlpaSim 闭环、Evaluator 评测；其后是 3DGS / NeRF 的场景重建与渲染栈。"
INTRO_NEW = "OmniDreams × AlpaSim 闭环、Evaluator 评测；另列 AlpaSim / Alpamayo 一档（闭环仿真器、RL 训练台、四代 VLA 策略、微调 recipe、CoC 标注）；其后是 3DGS / NeRF 的场景重建与渲染栈。"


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
    print("keyword_overrides.json 已钉 %d 个 AlpaSim / Alpamayo 库到 2.2" % len(PINNED))


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    anchor = "| [cosmos-dreams-alpasim](https://github.com/junyang0412/cosmos-dreams-alpasim) ⑂ |"
    j = text.find(anchor)
    assert j > 0, "cosmos-dreams-alpasim 行缺失"
    k = text.find("\n", j)
    text = text[: k + 1] + ROWS + "\n" + text[k + 1 :]
    a2 = "#### 2.3 传感器仿真模型"
    m = text.find(a2)
    assert m > 0, "2.3 标题缺失"
    text = text[:m] + REF + text[m:]
    assert INTRO_OLD in text, "2.2 引言缺失"
    return text.replace(INTRO_OLD, INTRO_NEW, 1)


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
        print("README 已补 AlpaSim / Alpamayo 八行")
