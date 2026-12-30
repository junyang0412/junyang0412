#!/usr/bin/env python3
"""一次性修正：2.3 参考行错字（光红追踪 → 光线追踪）。"""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")


def apply(text: str) -> str:
    return text.replace("基于光红追踪的汽车雷达仿真器", "基于光线追踪的汽车雷达仿真器")


if __name__ == "__main__":
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("2.3 错字已修正")
