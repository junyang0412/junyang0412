#!/usr/bin/env python3
"""一次性迁移：hsil-lib 归入 1.1 SIL 平台（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

NAME = "hsil-lib"
CAT = "仿真与 SIL/HIL 平台"
SUB = "1.1 SIL 平台"

ROW = "| [hsil-lib](https://github.com/junyang0412/hsil-lib) ⑂ | dSPACE 的轻量 C 语言联合仿真库：实现 HSIL 联合仿真规范，用于 SIL / HIL 环境 | Lightweight C library for Co-Simulation in SIL and HIL (HSIL spec) |"

MARK = "| [hsil-lib](https://github.com/junyang0412/hsil-lib) ⑂ |"


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    sim = data.setdefault("sim_force", collections.OrderedDict())
    if auto.get(NAME) == CAT and sim.get(NAME) == SUB:
        return
    auto[NAME] = CAT
    sim[NAME] = SUB
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 hsil-lib → 1.1 SIL 平台")


def patch_readme(text: str) -> str:
    if MARK in text:
        return text
    anchor = "| [veos-cosim-client](https://github.com/junyang0412/veos-cosim-client) |"
    j = text.find(anchor)
    assert j > 0, "veos-cosim-client 行缺失"
    k = text.find("\n", j)
    return text[: k + 1] + ROW + "\n" + text[k + 1 :]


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
        print("README 已补 hsil-lib 行")
