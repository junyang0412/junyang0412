#!/usr/bin/env python3
"""一次性迁移：在 README 第 3.1 节补 Determinon Solutions 厂商参考链接（幂等）。"""
from __future__ import annotations

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")

ANCHOR = (
    "> 上游参考：[ast-fortiss-tum/simfusion](https://github.com/ast-fortiss-tum/simfusion) — "
    "fortiss 与 TUM 自动化软件测试组（AST）的 SimFusion 复现包，论文见 ICSE'27。"
)

LINE = (
    "> 厂商方案：[Determion GmbH — Solutions](https://determion.com/solutions) — nexosim 背后的德国公司"
    "（「Open Source. Safety-Critical. AI-Enabled.」）解决方案页：以开源实时仿真内核支撑安全关键系统的"
    "验证与虚拟测试（开源内核 nexosim 本体收录在 4.10 SDV 虚拟验证平台）。"
)


def apply(text: str) -> str:
    if "determion.com/solutions" in text:
        return text
    if ANCHOR not in text:
        return text
    return text.replace(ANCHOR, ANCHOR + "\n\n" + LINE, 1)


def main() -> None:
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 3.1 已补 Determinon Solutions 链接")


if __name__ == "__main__":
    main()
