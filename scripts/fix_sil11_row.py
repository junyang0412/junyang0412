#!/usr/bin/env python3
"""一次性修正：把 README 1.1 里的 sil-ecu-virtualization 从 1.1.1 表移到 1.1.3 表（幂等）。"""
from __future__ import annotations

ROW_START = "| [sil-ecu-virtualization](https://github.com/junyang0412/sil-ecu-virtualization) ⑂ |"
H3 = "##### 1.1.3 虚拟 ECU / Virtual ECU"


def apply(text: str) -> str:
    k = text.find(H3)
    if k < 0:
        return text
    i = text.find(ROW_START)
    if i < 0 or i > k:
        return text  # 已不在 1.1.1 段
    j = text.find("\n", i)
    row = text[i:j]
    text = text[:i] + text[j + 1 :]
    # 重新定位 1.1.3 表头分隔行
    k = text.find(H3)
    sep = text.find("| --- | --- | --- |", k)
    assert sep > k, "1.1.3 表头缺失"
    e = text.find("\n", sep)
    return text[: e + 1] + row + "\n" + text[e + 1 :]


if __name__ == "__main__":
    p = "README.md"
    t = open(p, encoding="utf-8").read()
    n = apply(t)
    if n != t:
        open(p, "w", encoding="utf-8").write(n)
        print("README 已把 sil-ecu-virtualization 移到 1.1.3")
