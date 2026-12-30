#!/usr/bin/env python3
"""把 index/*.md 的实际收录数量写回 README 的 STATS 区块，避免主页数字与索引脱节。"""
from __future__ import annotations

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
START, END = "<!-- STATS:START -->", "<!-- STATS:END -->"

FILES = [
    (
        "automotive.md",
        "汽车 / Automotive",
        "仿真与 SIL/HIL（SIL 平台 / HIL 平台 / 其他）、场景生成与传感器仿真、测试验证、SDV 平台软件（16 个子类）、标准与工具链、感知与融合、出行原型、软件生命周期管理（8.1–8.4）、AI 安全与测评",
    ),
    (
        "robotics.md",
        "机器人 / Robotics",
        "按《机器人应用综述》分 7 章：算法、动力学仿真、场景仿真、数据闭环、功能安全、控制器、电机",
    ),
    (
        "forks.md",
        "其余 / Others",
        "车载生态与 V2X、仿真渲染与 3D、AI/LLM、嵌入式与虚拟化、通信网络、云原生、基础库、数学算法、前端工具、教程资料（10 组）",
    ),
]


def count(path: str) -> int:
    if not os.path.exists(path):
        return 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"> (?:共)?收录 (\d+)", line.strip())
            if m:
                return int(m.group(1))
    return 0


# --- 一次性迁移：nexum-e2e-sandbox 补入 8.3 表格 -------------------------------------
SDLC_COUNT_OLD = "索引当前收录 10 个（含原 4.11「基于 AI 的 Dark Factory」整组并入）。"
SDLC_COUNT_NEW = "索引当前收录 11 个（含原 4.11「基于 AI 的 Dark Factory」整组并入）。"

NEXUM_ANCHOR = "| [forge-c](https://github.com/junyang0412/forge-c) ⑂ | jnsagai/forge-c 的上游 fork（Python，仓库本身没写描述），Dark Factory 整组并入 8.3 时随之迁来 | Fork of jnsagai/forge-c (no description upstream) |\n"
NEXUM_ROW = "| [nexum-e2e-sandbox](https://github.com/junyang0412/nexum-e2e-sandbox) ⑂ | nexum-next/nexum-e2e-sandbox 的 fork：Hub + Client 端到端验收沙箱，`node scripts/verify.mjs` 跑完全部 e2e 用例，为代理编排链路的交付做验收兜底 | Sandbox repository for Hub + Client end-to-end acceptance |\n"


def patch_nexum(text: str) -> str:
    if "nexum-e2e-sandbox](https://github.com/junyang0412/nexum-e2e-sandbox)" in text:
        return text
    if SDLC_COUNT_OLD in text:
        text = text.replace(SDLC_COUNT_OLD, SDLC_COUNT_NEW)
    if NEXUM_ANCHOR in text:
        text = text.replace(NEXUM_ANCHOR, NEXUM_ANCHOR + NEXUM_ROW)
    return text


def main() -> None:
    lines = ["| 索引 | 收录 | 覆盖主题 |", "| --- | --- | --- |"]
    total = 0
    for filename, name, note in FILES:
        n = count(os.path.join(ROOT, "index", filename))
        total += n
        lines.append(f"| [{name}](index/{filename}) | {n} | {note} |")
    lines.append(f"| **合计** | **{total}** | 全部公开仓库（含 fork），自动归类、每周重建 |")
    block = START + "\n" + "\n".join(lines) + "\n" + END

    with open(README, encoding="utf-8") as fh:
        text = fh.read()
    if START not in text or END not in text:
        print("README 缺少 STATS 标记，跳过")
        return
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, flags=re.S)
    new = patch_nexum(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
