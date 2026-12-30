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


_DSE_ROWS = """
| [dse.sdp](https://github.com/junyang0412/dse.sdp) ⑂ | DSE 的仿真开发平台：把模型、网络与工具链组装成一体化的系统级仿真 | Simulation Development Platform of the Dynamic Simulation Environment Core Platform |
| [dse.fmi](https://github.com/junyang0412/dse.fmi) ⑂ | DSE 的 FMI 支持库（FMU 导入 / 导出与联合仿真） | FMI Libraries of the Dynamic Simulation Environment Core Platform |
| [dse.modelc](https://github.com/junyang0412/dse.modelc) ⑂ | DSE 的 Model C 库：模型描述的 C 侧接口与模型运行支撑 | Model C Library of the Dynamic Simulation Environment Core Platform |
| [dse.clib](https://github.com/junyang0412/dse.clib) ⑂ | DSE 的 C 基础库：各模块共用的数据结构与工具函数 | C Library of the Dynamic Simulation Environment Core Platform |
| [dse.network](https://github.com/junyang0412/dse.network) ⑂ | DSE 的网络模型：描述总线 / 拓扑与节点连接关系 | Network Model of the Dynamic Simulation Environment Core Platform |
| [dse.ncodec](https://github.com/junyang0412/dse.ncodec) ⑂ | DSE 的网络编解码库：报文的打包与解析 | Network Codec Library of the Dynamic Simulation Environment (DSE) Core Platform |
| [dse.standards](https://github.com/junyang0412/dse.standards) ⑂ | DSE 的标准扩展：对接 FMI 之外的行业标准 | Standards Extensions supporting the Dynamic Simulation Environment Core Platform |
| [dse.schemas](https://github.com/junyang0412/dse.schemas) ⑂ | DSE 配置与模型描述文件的 schema 定义 | Schemas of the Dynamic Simulation Environment Core Platform |
| [dse.agents](https://github.com/junyang0412/dse.agents) ⑂ | DSE 的代理工具与 MCP 服务器：用 AI 代理驱动仿真环境的运维 | Agentic tools and MCP servers of the Dynamic Simulation Environment (DSE) Core Platform |
| [dse.doc](https://github.com/junyang0412/dse.doc) ⑂ | DSE 的官方文档 | Documentation of the Dynamic Simulation Environment Core Platform |"""  # noqa: E501

_DSE_ANCHOR = "\n\n#### 1.2 HIL 平台"

_DSE_FORCE = [
    "dse.sdp",
    "dse.fmi",
    "dse.modelc",
    "dse.clib",
    "dse.network",
    "dse.ncodec",
    "dse.standards",
    "dse.schemas",
    "dse.agents",
    "dse.doc",
]

_DSE_DROP = '    "dse.agents": "8.3 AI Native SDLC",\n'


def _add_dse_rules() -> None:
    """一次性迁移：DSE 全家族落入 1.1 SIL 平台（幂等）。"""
    for rel in ("scripts/build_index.py", "scripts/keyword_overrides.json"):
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            src = fh.read()
        if _DSE_DROP in src:
            src = src.replace(_DSE_DROP, "", 1)
        if rel.endswith(".json"):
            anchor = '    "autra": "1.1 SIL 平台"\n  },'
            added = '    "autra": "1.1 SIL 平台",\n' + ",\n".join(
                f'    "{name}": "1.1 SIL 平台"' for name in _DSE_FORCE
            ) + "\n  },"
            if anchor in src:
                src = src.replace(anchor, added, 1)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(src)
    print("DSE 规则已写入分类脚本")


def patch_dse(text: str) -> str:
    """一次性迁移：DSE 家族补进 1.1 策展表，并从 8.3 表里摘掉 dse.agents（幂等）。"""
    if "dse.sdp" in text or _DSE_ANCHOR not in text:
        return text
    text = re.sub(
        r"^\| \[dse\.agents\][^\n]*Agentic tools and MCP servers of the Dynamic Simulation Environment \(DSE\) Core Platform \|\n",
        "",
        text,
        count=1,
        flags=re.M,
    )
    return text.replace(_DSE_ANCHOR, _DSE_ROWS + _DSE_ANCHOR, 1)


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
    _add_dse_rules()
    new = patch_dse(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
