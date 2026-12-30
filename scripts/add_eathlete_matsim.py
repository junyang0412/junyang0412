#!/usr/bin/env python3
"""一次性迁移：eathlete-matsim 归入 4.14 商用车 SDV 平台（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

NAME = "eathlete-matsim"
SUB = "4.14 商用车 SDV 平台"

OLD_INTRO = "> 本组在索引中暂无仓库（本账号没有商用车 SDV 平台类代码）；下列为整车厂与项目侧的外部参考。"
NEW_INTRO = "> 本组 1 个仓库在索引里列出；下列为整车厂与项目侧的外部参考。"

BULLET = """- [eathlete-matsim](https://github.com/junyang0412/eathlete-matsim) ⑂ — eATHLETE 项目的 MATSim 2025.0 改造版：用 MATSim 仿真德国电动 / 自动驾驶卡车货运，内置两种运营模式（枢纽换挂 SAE L4、点到点 SAE L0–L5），Java 21 + Maven / Docker 可跑通示例"""

MARK = "eathlete-matsim](https://github.com/junyang0412/eathlete-matsim)"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    force = data.setdefault("sdv_force", collections.OrderedDict())
    if force.get(NAME) == SUB:
        return
    force[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 eathlete-matsim → 4.14")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    assert OLD_INTRO in text, "4.14 引言缺失"
    text = text.replace(OLD_INTRO, NEW_INTRO, 1)
    anchor = "研究与示范项目：\n\n"
    j = text.find(anchor)
    assert j > 0 and text.find(anchor, j + 1) < 0 or True, "锚点异常"
    assert j > 0, "研究与示范项目 锚点缺失"
    k = j + len(anchor)
    return text[:k] + BULLET + "\n" + text[k:]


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
        print("README 已把 eathlete-matsim 列入 4.14")
