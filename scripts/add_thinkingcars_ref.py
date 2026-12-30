#!/usr/bin/env python3
"""一次性迁移：README 3.1 补 thinking-cars 官网数据板块参考（幂等）。"""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")

ANCHOR = "> 厂商方案：[Determion GmbH — Solutions]"
LINE = (
    "> 厂商数据板块：[thinking-cars — Data](https://www.thinking-cars.de/index.html#data) — Thinking Cars 官网的数据板块："
    "把指标驱动的 AD 基准评测与异构驾驶数据集（Waymo / nuScenes / MAN TruckScenes 等）做成可交付的产品形态，"
    "对应 3.1 的 autonomy_evaluation 与 3.3 的 autonomy_datasets。"
)


def apply(text: str) -> str:
    if "thinking-cars.de/index.html#data" in text:
        return text
    j = text.find(ANCHOR)
    if j < 0:
        return text
    e = text.find("\n", j)
    return text[: e + 1] + LINE + "\n" + text[e + 1:]


def main() -> None:
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 3.1 已补 thinking-cars 数据板块链接")


if __name__ == "__main__":
    main()
