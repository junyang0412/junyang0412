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


# --- 一次性迁移：原 4.11「基于 AI 的 Dark Factory」整组并入 8.3 AI Native SDLC --------
SDV_NOTE_OLD = "人工策展 4.1–4.9；4.10–4.16（SDV 虚拟验证平台、Dark Factory、Rust 生态、云端 AI 编排、SDV 项目与参考栈、商用车平台、自动测试软件）与 4.17 其他 SDV 资源仅在索引中列出。XaC（一切皆是代码）已从这里迁到第 8 组 8.1。"
SDV_NOTE_NEW = "人工策展 4.1–4.9；4.10–4.15（SDV 虚拟验证平台、Rust 生态、云端 AI 编排、SDV 项目与参考栈、商用车平台、自动测试软件）与 4.16 其他 SDV 资源仅在索引中列出。XaC（一切皆是代码）已从这里迁到第 8 组 8.1；原 4.11「基于 AI 的 Dark Factory」整组已并入 8.3 AI Native SDLC。"

ABOUT_OLD = "再分 17 个二级子类（4.1–4.17，含 4.2 操作系统 OS / RTOS、4.7 MBSE、4.8 车规 Hypervisor、4.9 标定与诊断与兜底的 4.17）"
ABOUT_NEW = "再分 16 个二级子类（4.1–4.16，含 4.2 操作系统 OS / RTOS、4.7 MBSE、4.8 车规 Hypervisor、4.9 标定与诊断与兜底的 4.16）"

SDLC_COUNT_OLD = "索引当前收录 7 个。"
SDLC_COUNT_NEW = "索引当前收录 10 个（含原 4.11「基于 AI 的 Dark Factory」整组并入）。"

SDLC_ANCHOR = "| [agents.md](https://github.com/junyang0412/agents.md) ⑂ | AGENTS.md：给编码代理看的开放格式说明文件（构建、测试、约定），代理换人也能照做 | AGENTS.md — a simple, open format for guiding coding agents |\n"
SDLC_ROWS = (
    "| [attractor](https://github.com/junyang0412/attractor) ⑂ | StrongDM 思路的 AI 驱动软件工厂：把规格、流水线与校验点写成可执行图（DOT），代理按图产出代码，人只看结果与校验点 | A Software Factory for AI-driven development, based on StrongDM's approach |\n"
    "| [attractor-software-factory](https://github.com/junyang0412/attractor-software-factory) ⑂ | strongdm/attractor 的克隆，外加 5 条新 DOT 流水线蓝图与成套文档，用来讲清「软件工厂」怎么搭、怎么验收 | Clone of strongdm/attractor with 5 new DOT pipelines and extensive documentation |\n"
    "| [forge-c](https://github.com/junyang0412/forge-c) ⑂ | jnsagai/forge-c 的上游 fork（Python，仓库本身没写描述），Dark Factory 整组并入 8.3 时随之迁来 | Fork of jnsagai/forge-c (no description upstream) |\n"
)


def patch_dark_factory(text: str) -> str:
    if "attractor-software-factory](https://github.com/junyang0412/attractor-software-factory)" in text:
        return text
    if SDV_NOTE_OLD in text:
        text = text.replace(SDV_NOTE_OLD, SDV_NOTE_NEW)
    if ABOUT_OLD in text:
        text = text.replace(ABOUT_OLD, ABOUT_NEW)
    if SDLC_COUNT_OLD in text:
        text = text.replace(SDLC_COUNT_OLD, SDLC_COUNT_NEW)
    if SDLC_ANCHOR in text:
        text = text.replace(SDLC_ANCHOR, SDLC_ANCHOR + SDLC_ROWS)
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
    new = patch_dark_factory(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
