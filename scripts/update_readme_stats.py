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


# === 一次性迁移：新增 4.15 自动测试软件 策展块（可重复执行，完成后删除本段） ===
README_4_15_ANCHOR = "### 5. 标准、数据与工具链 / Standards, data & toolchain"
README_4_15_OLD = "人工策展 4.1–4.9；4.10–4.15（SDV 虚拟验证平台、Rust 生态、云端 AI 编排、SDV 项目与参考栈、商用车平台、自动测试软件）与 4.16 其他 SDV 资源仅在索引中列出。"
README_4_15_NEW = "人工策展 4.1–4.9 与 4.15；4.10–4.14（SDV 虚拟验证平台、Rust 生态、云端 AI 编排、SDV 项目与参考栈、商用车平台）与 4.16 其他 SDV 资源仅在索引中列出。"
README_4_15_BLOCK = """#### 4.15 自动测试软件 / Test automation software

> 本组唯一的人工策展块（4.10–4.14 与 4.16 只在索引里列出）。本仓只有 openDuT 试验场一个仓库，其余是外部工具与参考。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [openDuT-playground](https://github.com/junyang0412/openDuT-playground) ⑂ | Eclipse SDV HackFest Esslingen 2026 的 openDuT 试验场：把 DUT、测试机与网络拓扑拼成可复用的 HIL 测试环境 | Eclipse openDuT playground from the Eclipse SDV HackFest |

外部工具与参考 / External tools：

- [testRigor](https://testrigor.com/) — 用自然语言写用例的无代码 AI 测试平台
- [Zephyr（SmartBear）](https://www.testmanagement.com/zephyr/) — Jira 生态里的测试管理（Zephyr Squad / Scale）
- [TestRail](https://www.testrail.com/platform/) — 测试用例、执行与报告管理
- [Testmo](https://www.testmo.com/) — 测试管理一体化（用例、执行、里程碑）
- [Testmu AI（原 LambdaTest）](https://www.testmuai.com/) — AI 驱动的跨浏览器 / 真机测试云
- [ast-fortiss-tum](https://github.com/ast-fortiss-tum) — fortiss / TUM 自动化软件测试组的 GitHub 组织（车载测试研究代码）
- [AiTestManagement](https://github.com/AiTestManagement) — 测试管理方向的 GitHub 账号（3 个仓库）
- [Wirasm/jelly](https://github.com/Wirasm/jelly) — 实际定位是「让 agent 给人类演示 live app、等人类决策」，不是测试自动化，暂列此处备查

"""


def patch_4_15(text: str) -> str:
    if "#### 4.15 自动测试软件" in text:
        return text
    if README_4_15_ANCHOR not in text:
        return text
    text = text.replace(README_4_15_ANCHOR, README_4_15_BLOCK + README_4_15_ANCHOR, 1)
    text = text.replace(README_4_15_OLD, README_4_15_NEW, 1)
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
    new = patch_4_15(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
