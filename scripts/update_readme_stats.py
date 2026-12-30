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


_CAP_ROWS = """
| [capella](https://github.com/junyang0412/capella) ⑂ | Eclipse Capella：基于 Arcadia 方法的开源 MBSE 建模工具（模型、图与属性全在平台内） | Eclipse Capella — open-source MBSE modeling workbench based on Arcadia |
| [py-capellambse](https://github.com/junyang0412/py-capellambse) ⑂ | Capella 模型的 Python 无界面（headless）读写库：不开客户端也能遍历 / 校验 / 导出模型 | Python-Capellambse — headless access to Capella models |
| [capella-collab-manager](https://github.com/junyang0412/capella-collab-manager) ⑂ | Capella 项目多人协作平台：模型库 + 按需会话容器 + 权限管理 | Capella Collaboration Manager — web app for collaborating on Capella projects |
| [capella-dockerimages](https://github.com/junyang0412/capella-dockerimages) ⑂ | Capella 及配套工具的 Docker 镜像集合，一键搭出可复现的建模 / CI 环境 | Docker images for MBSE tooling around Capella |
| [capella-model-explorer](https://github.com/junyang0412/capella-model-explorer) ⑂ | 把 Capella 模型渲染成「文档式」文本与图形视图的 Web 应用，给非 MBSE 干系人看模型 | Web app exposing Capella models through auto-generated textual and graphical views |
| [capella-context-diagrams-demonstrator](https://github.com/junyang0412/capella-context-diagrams-demonstrator) ⑂ | Capella 上下文图（Context Diagram）生成的演示器，Docker 一键起服务 | Demonstrator for Capella context diagrams |
| [capella-polarion](https://github.com/junyang0412/capella-polarion) ⑂ | capella2polarion：Capella 模型与 Polarion 需求工作项的双向同步 | capella2polarion — bi-directional integration of Capella and Polarion |
| [mbse-handbook](https://github.com/junyang0412/mbse-handbook) ⑂ | DBS 的 MBSE 手册：用 Eclipse Capella 做建模的方法与工程实践 | DBS MBSE Handbook — modeling with Eclipse Capella |"""  # noqa: E501

_CAP_ANCHOR = "\n\n#### 4.8 车规 Hypervisor 与虚拟化"

_CAP_FORCE = [
    "capella",
    "py-capellambse",
    "capella-collab-manager",
    "capella-dockerimages",
    "capella-model-explorer",
    "capella-context-diagrams-demonstrator",
    "capella-polarion",
    "mbse-handbook",
]


def _add_capella_rules() -> None:
    """一次性迁移：Capella 生态落入 4.7 MBSE 与建模（幂等）。"""
    path = os.path.join(ROOT, "scripts/keyword_overrides.json")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    if '"capella-model-explorer": "4.7 MBSE 与建模"' in src:
        return
    sub_anchor = '      "determion"\n    ]\n  },\n  "sdv_force": {'
    sub_new = (
        '      "determion"\n    ],\n'
        '    "4.7 MBSE 与建模": [\n'
        '      "capella",\n'
        '      "capellambse"\n'
        '    ]\n  },\n  "sdv_force": {'
    )
    force_anchor = '    "openvehicle-api": "4.1 中间件 · 应用层接口"\n  },'
    force_new = '    "openvehicle-api": "4.1 中间件 · 应用层接口",\n' + ",\n".join(
        f'    "{name}": "4.7 MBSE 与建模"' for name in _CAP_FORCE
    ) + '\n  },'
    if sub_anchor in src and force_anchor in src:
        src = src.replace(sub_anchor, sub_new, 1).replace(force_anchor, force_new, 1)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(src)
        print("keyword_overrides.json 已补 Capella 规则")


def patch_capella(text: str) -> str:
    """一次性迁移：把 Capella 生态补进 4.7 策展表（幂等）。"""
    if "capella-collab-manager" in text or _CAP_ANCHOR not in text:
        return text
    return text.replace(_CAP_ANCHOR, _CAP_ROWS + _CAP_ANCHOR, 1)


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
    _add_capella_rules()
    new = patch_capella(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
