#!/usr/bin/env python3
"""一次性迁移：WorldEngine 归入 2.2 生成式仿真（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

NAME = "worldengine"
CAT = "场景生成与传感器仿真"
SUB = "2.2 生成式仿真（世界模型 / 3DGS）"

ROW = "| [WorldEngine](https://github.com/junyang0412/WorldEngine) ⑂ | OpenDriveLab 的 Physical AI 后训练框架：用 3DGS 将真实日志里的长尾场景重建为可交互实时仿真，行为世界模型 BWM 扩增场景，SimEngine / AlgEngine 支撑闭环 RL 后训练（arXiv 2606.19836） | WorldEngine — post-training framework for AD with 3DGS closed-loop simulation |"

NOTE = "> 上游参考——**WorldEngine**：[OpenDriveLab/WorldEngine](https://github.com/OpenDriveLab/WorldEngine)，Apache 2.0，论文 arXiv 2606.19836，数据集发布在 [Hugging Face](https://huggingface.co/datasets/OpenDriveLab/WorldEngine) 与 ModelScope。它把「长尾发现（预训代理自动挖失败场景）→ 3DGS 重建（MTGS）→ BWM 行为世界模型扩增 → 闭环 RL 后训练」串成流水线，官方称在 8 万小时实车日志训练的量产 ADAS 平台上把仿真碰撞率降低 45.5%，并做到 200 km 实车零接管。\n\n"

MARK = "| [WorldEngine](https://github.com/junyang0412/WorldEngine) ⑂ |"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    scene = data.setdefault("scene_force", collections.OrderedDict())
    if auto.get(NAME) == CAT and scene.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    scene[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 worldengine → 2.2")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    anchor = "| [cosmos-evaluator](https://github.com/junyang0412/cosmos-evaluator) ⑂ |"
    j = text.find(anchor)
    assert j > 0, "cosmos-evaluator 行缺失"
    k = text.find("\n", j)
    text = text[: k + 1] + ROW + "\n" + text[k + 1 :]
    head = "#### 2.3 传感器仿真模型"
    m = text.find(head)
    assert m > 0, "2.3 标题缺失"
    return text[:m] + NOTE + text[m:]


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
        print("README 已补 WorldEngine 行与上游参考")
