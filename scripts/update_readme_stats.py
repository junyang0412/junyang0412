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


# === 一次性迁移：新增 4.13 SDV 项目与参考栈 参考块 ===
README_4_13_ANCHOR = "#### 4.14 商用车 SDV 平台 / Commercial-vehicle SDV platforms"
README_4_13_BLOCK = '#### 4.13 SDV 项目与参考栈 / SDV projects & reference stacks\n\n> 本组 10 个仓库在索引里列出；下面另附 Eclipse SDV Hackathon 各届的 GitHub 组织作为参考（这些仓库都不在本账号下，不进索引）。\n\n- [Eclipse-SDV-Hackathon-Chapter-Two](https://github.com/Eclipse-SDV-Hackathon-Chapter-Two) — 第二届（25 个仓库）：官方赛题 + 参赛作品，如 challenge-maestro、challenge-play-by-wire、maestro\n- [Eclipse-SDV-Hackathon-Chapter-Three](https://github.com/Eclipse-SDV-Hackathon-Chapter-Three) — 第三届（32 个仓库）：赛题、SolutionPlan 模板与各队作品\n- [Eclipse-SDV-Hackathon-Chapter-Four](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four) — 第四届（26 个仓库）：含 OpenSOVD-CDA、commercial-sdv-stack、opendut 等赛题与作品\n- [Eclipse-SDV-Hackathon-Accenture](https://github.com/Eclipse-SDV-Hackathon-Accenture) — Accenture 主办的场次（21 个仓库）：HackTheCar 系列、FleetFlow、fleet-management 等\n\n'
README_4_13_OLD_STAT = "（4.14 与 4.15 小节只列外部参考链接）"
README_4_13_NEW_STAT = "（4.13–4.15 小节另附外部参考链接）"


def patch_4_13(text: str) -> str:
    if "#### 4.13 SDV 项目与参考栈" in text:
        return text
    if README_4_13_ANCHOR not in text:
        return text
    text = text.replace(README_4_13_ANCHOR, README_4_13_BLOCK + README_4_13_ANCHOR, 1)
    text = text.replace(README_4_13_OLD_STAT, README_4_13_NEW_STAT, 1)
    return text
# === 迁移段结束 ===

def count(path: str) -> int:
    if not os.path.exists(path):
        return 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"> (?:共)?收录 (\d+)", line.strip())
            if m:
                return int(m.group(1))
    return 0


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
    new = patch_4_13(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
