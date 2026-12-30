#!/usr/bin/env python3
"""一次性迁移：CREAD（协同红队 ADS 测试）钉入 3.1 测试验证框架，并补 README 行（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

NAME = "cread"
CAT = "测试验证与数据记录"
SUB = "3.1 测试验证框架"

ROW = "| [CREAD](https://github.com/junyang0412/CREAD) ⑂ | CREAD：协同红队的 ADS 测试研究原型——在 HighwayEnv 里用多智能体（感知模糊器 + 变形验证器 + QD 式黑板编排）对比不同测试架构，做可归因的消融 | CREAD — collaborative red teaming for ADS testing in HighwayEnv (multi-agent, metamorphic validation, ablation) |"
NOTE = "> 上游参考：[ruizhengu/CREAD](https://github.com/ruizhengu/CREAD) — 研究原型，当前重点是多智能体协同测试器（黑板共享 + QD 式调度）与简单非协同基线的消融对比。"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    tf = data.setdefault("test_force", collections.OrderedDict())
    if auto.get(NAME) == CAT and tf.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    tf[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 CREAD -> 3.1")


def patch_readme(text: str) -> str:
    if "junyang0412/CREAD" in text:
        return text
    anchor = "| [EA_Battery_SPMparameterization](https://github.com/junyang0412/EA_Battery_SPMparameterization) ⑂ |"
    j = text.find(anchor)
    if j >= 0:
        e = text.find("\n", j)
        text = text[: e + 1] + ROW + "\n" + text[e + 1:]
    tc = "> 上游参考：[ast-fortiss-tum/simfusion]"
    k = text.find(tc)
    if k >= 0:
        text = text[:k] + NOTE + "\n\n" + text[k:]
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
        print("README 3.1 已补 CREAD")
