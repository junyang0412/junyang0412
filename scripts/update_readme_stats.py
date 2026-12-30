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
        "仿真与 SIL/HIL（SIL 平台 / HIL 平台 / 其他）、场景生成与传感器仿真、测试验证、SDV 平台软件（17 个子类）、标准与工具链、感知与融合、出行原型、软件生命周期管理（8.1–8.4）、AI 安全与测评",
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


# --- 一次性迁移：README 补「8.3 AI Native SDLC」小节，兜底组顺延为 8.4 -------------
SDLC_INTRO_OLD = "> 本节按两条子线组织：**XaC（一切皆是代码）** 把配置、文档、模型都当作可版本化、可 CI 的代码资产；**需求跟踪管理** 负责需求与测试之间的可追溯链路。完整清单见 [汽车索引 · 软件生命周期管理](index/automotive.md)。"
SDLC_INTRO_NEW = "> 本节按三条子线组织：**XaC（一切皆是代码）** 把配置、文档、模型都当作可版本化、可 CI 的代码资产；**需求跟踪管理** 负责需求与测试之间的可追溯链路；**AI Native SDLC** 把 AI 编码代理接进生命周期——规格先行、代理编排、规范文件与 MCP 工具链。完整清单见 [汽车索引 · 软件生命周期管理](index/automotive.md)。"

SDLC_NOTE_OLD = "> 索引里另有「8.3 其他生命周期工具」作为兜底子类（当前 0 个），用于承接 ASPICE、进程与发布管理等暂未细分的内容。"
SDLC_NOTE_NEW = "> 索引里另有「8.4 其他生命周期工具」作为兜底子类（当前 0 个），用于承接 ASPICE、进程与发布管理等暂未细分的内容。"

SDLC_SECTION = """#### 8.3 AI Native SDLC / AI-native software lifecycle

接下来不写代码、先写规格：代理在规格、任务清单与仓库约定（规范文件、MCP 工具）约束下改动代码，评审变成「规格是否对齐」而不是「代码是否好看」。索引当前收录 7 个。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [spec-kit](https://github.com/junyang0412/spec-kit) ⑂ | GitHub 官方的 Spec-Driven Development 工具包：先落规格（spec → plan → tasks），再让 AI 代理按规格实现，把「先对齐再编码」固化成可执行流程 | Toolkit to help you get started with Spec-Driven Development |
| [OpenSpec](https://github.com/junyang0412/OpenSpec) ⑂ | 面向 AI 编码助手的规格驱动开发（SDD）工作流：变更提案与规格差异先落档，代理据此改代码 | Spec-driven development (SDD) for AI coding assistants |
| [adlc-discovery-tool](https://github.com/junyang0412/adlc-discovery-tool) ⑂ | DataArt 的 AI SDLC 落地脚手架：一次 bootstrap 生成客户化的 AI-SDLC 发现与交付工作流，免去每次从零搭 | Client-agnostic starter kit for AI SDLC discovery engagements |
| [agentic-hil](https://github.com/junyang0412/agentic-hil) ⑂ | 让编码代理直接在被测硬件上开发固件：真实板卡作为验收门禁，把 HIL 变成代理链路的最后一环 | Let your coding agent develop firmware on the real board, with the hardware as the gate |
| [simulink-agentic-toolkit](https://github.com/junyang0412/simulink-agentic-toolkit) ⑂ | Simulink 的 Agentic Toolkit：给 AI 代理配齐操作 Simulink 模型所需的工具与领域知识 | The Simulink Agentic Toolkit gives AI agents the tools and expertise to work with Simulink |
| [dse.agents](https://github.com/junyang0412/dse.agents) ⑂ | DSE Core Platform（动态仿真环境）的代理工具与 MCP 服务器，用代理驱动仿真环境运维 | Agentic tools and MCP servers of the Dynamic Simulation Environment (DSE) Core Platform |
| [agents.md](https://github.com/junyang0412/agents.md) ⑂ | AGENTS.md：给编码代理看的开放格式说明文件（构建、测试、约定），代理换人也能照做 | AGENTS.md — a simple, open format for guiding coding agents |

"""

ABOUT_OLD = "第 8 组「软件生命周期管理（SDLC）」分「8.1 XaC · 一切都是代码」「8.2 需求跟踪管理」，另配兜底的「8.3 其他生命周期工具」"
ABOUT_NEW = "第 8 组「软件生命周期管理（SDLC）」分「8.1 XaC · 一切都是代码」「8.2 需求跟踪管理」「8.3 AI Native SDLC」，另配兜底的「8.4 其他生命周期工具」"


def patch_sdlc(text: str) -> str:
    if "#### 8.3 AI Native SDLC" in text:
        return text
    if SDLC_INTRO_OLD in text:
        text = text.replace(SDLC_INTRO_OLD, SDLC_INTRO_NEW)
    if SDLC_NOTE_OLD in text:
        text = text.replace(SDLC_NOTE_OLD, SDLC_SECTION + SDLC_NOTE_NEW)
    if ABOUT_OLD in text:
        text = text.replace(ABOUT_OLD, ABOUT_NEW)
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
    new = patch_sdlc(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
