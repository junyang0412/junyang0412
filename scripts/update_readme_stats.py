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


_FLYNC_ROW = (
    "| [FLYNC](https://github.com/junyang0412/FLYNC) ⑂ "
    "| Technica Engineering 的 FLYNC（FLexible YAML-based Network Configuration）：用 YAML 描述整车网络配置，"
    "配套 schema 与 SDK，做分层校验、配置即代码与 CI 集成 "
    "| FLYNC — FLexible Yaml-based Network Configuration: repository-native, configuration-as-code model and SDK for vehicle networks |"
)

_FLYNC_ANCHOR = "\n\n#### 4.4 中间件 · S-CORE 软件栈"


def _add_flync_rules() -> None:
    """一次性迁移：FLYNC 落入 4.3 通信中间件（幂等）。"""
    path = os.path.join(ROOT, "scripts/keyword_overrides.json")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    if '"FLYNC": "4.3 中间件 · 通信' in src:
        return
    sub_anchor = '      "up-cpp"\n    ],'
    sub_new = '      "up-cpp",\n      "flync"\n    ],'
    force_anchor = '    "mbse-handbook": "4.7 MBSE 与建模"\n  }, '
    force_anchor = force_anchor.rstrip()
    force_new = (
        '    "mbse-handbook": "4.7 MBSE 与建模",\n'
        '    "FLYNC": "4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）"\n  },'
    )
    if sub_anchor in src and force_anchor in src:
        src = src.replace(sub_anchor, sub_new, 1).replace(force_anchor, force_new, 1)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(src)
        print("keyword_overrides.json 已补 FLYNC 规则")


def patch_flync(text: str) -> str:
    """一次性迁移：把 FLYNC 补进 4.3 通信策展表（幂等）。"""
    if "FLYNC" in text or _FLYNC_ANCHOR not in text:
        return text
    return text.replace(_FLYNC_ANCHOR, "\n" + _FLYNC_ROW + _FLYNC_ANCHOR, 1)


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
    _add_flync_rules()
    new = patch_flync(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
