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


# ---- 一次性迁移块：为 4.10 SDV 虚拟验证平台 补小节（幂等，跑完一次后可删） ----
_S4_INTRO_OLD = (
    "人工策展 4.1–4.9；4.10–4.15（SDV 虚拟验证平台、Rust 生态、云端 AI 编排、SDV 项目与参考栈、"
    "商用车平台、自动测试软件）与 4.16 其他 SDV 资源随索引列出（4.13–4.15 小节另附外部参考链接）。"
)
_S4_INTRO_NEW = (
    "人工策展 4.1–4.10；4.11–4.15（Rust 生态、云端 AI 编排、SDV 项目与参考栈、商用车平台、"
    "自动测试软件）与 4.16 其他 SDV 资源随索引列出（4.10、4.13–4.15 小节另附外部参考链接）。"
)

_S410_ANCHOR = "#### 4.13 SDV 项目与参考栈 / SDV projects & reference stacks"

_S410_BLOCK = """#### 4.10 SDV 虚拟验证平台 / SDV virtual validation platforms

> 虚拟 ECU、数字孪生与 MIL/SIL 下的系统级验证：X-Verse 三件套（平台 / 蓝图 / 工作室）、Taktflow 的 QNX 产线与测试栈、V-DriveTwin 的 ADAS SIL 平台、sdv_lab，以及 nexosim、VEW 两个通用仿真基座。索引里共 10 个，下面全部列出；外部平台与厂商（本账号没有对应仓库）另附参考链接。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [Masonry](https://github.com/junyang0412/Masonry) ⑂ | 砌体结构多体仿真（Chrono::Engine 中间件）；本质是通用多体仿真示例，暂随本组列出 | Multibody simulation of masonry structures using Chono::Engine middleware |
| [nexosim](https://github.com/junyang0412/nexosim) ⑂ | 高性能异步离散事件仿真框架（Determion，Rust） | High-performance asynchronous computation framework for system simulation |
| [sdv_lab](https://github.com/junyang0412/sdv_lab) ⑂ | 可模块化组装、贴近真实的赛博物理 SDV 开发环境 | Simulate a realistic, modular, and cyber-physical Software-Defined Vehicle (SDV) development environment |
| [taktflow-eclipsesdv-testing](https://github.com/junyang0412/taktflow-eclipsesdv-testing) ⑂ | Taktflow 基于 QNX 的 Pi 平台 + Eclipse SDV 工具链测试框架 | Eclipse SDV testing framework for Taktflow Systems — QNX-based Pi platform testing |
| [taktflow-embedded-production](https://github.com/junyang0412/taktflow-embedded-production) ⑂ | ARXML 架构、代码生成工具链与量产配置 | Taktflow Embedded Production — ARXML architecture, codegen tooling, production configs |
| [V-DriveTwin](https://github.com/junyang0412/V-DriveTwin-Virtual-ECU-Digital-Twin-ADAS-Software-in-the-Loop-Platform) ⑂ | 虚拟 ECU + 虚拟 CAN + 数字孪生的 ADAS SIL 平台 | Virtual ECUs, virtual CAN communication and digital twin ADAS software-in-the-loop platform |
| [virtual-engineering-workbench](https://github.com/junyang0412/virtual-engineering-workbench) ⑂ | awslabs VEW：在 AWS 上部署与管理自助式虚拟工程工作台 | Platform for deploying and managing self-service virtual engineering workbenches on AWS |
| [xverse-blueprints](https://github.com/junyang0412/xverse-blueprints) ⑂ | X-Verse 蓝图：用描述文件定义赛博物理系统与实验 | X-Verse blueprints for describing cyber-physical systems and experiments |
| [xverse-platform](https://github.com/junyang0412/xverse-platform) ⑂ | X-Verse 平台本体：从系统描述到实验证据 | X-Verse platform — from system description to experiment evidence |
| [xverse-studio](https://github.com/junyang0412/xverse-studio) ⑂ | 操作 X-Verse 的图形化工具 | User friendly tool to operate X-Verse |

外部平台与厂商 / External platforms & vendors：

- [The-Xverse（GitHub 组织）](https://github.com/The-Xverse) — 「A Virtual, Software-Defined Platform for Everything」：X-Verse 项目主组织
- [X-Verse Platform 站点](https://the-xverse.github.io/xverse-platform/) — 描述赛博物理系统、连接其实现、沉淀实验证据
- [HELICS](https://github.com/GMLC-TDC/HELICS) — Hierarchical Engine for Large-scale Infrastructure Co-Simulation：大规模基础设施联合仿真引擎
- [Virtual Engineering Workbench（awslabs）](https://github.com/awslabs/virtual-engineering-workbench) — 上游原仓库，VEW 自助式虚拟工程工作台
- [Determion GmbH](https://github.com/determion/) — nexosim 背后的德国公司：「Open Source. Safety-Critical. AI-Enabled.」
- [vioLis（Bertrandt）](https://violis.io/en) — Software-Defined Testing 平台：可扩展、自动化，不受硬件台架数量限制
- [DEVlink DEP](https://devlink.se/products/dep/) — 瑞典 DEVlink 的模型 + ECU 软件 MIL / SIL 联合运行工具
- [DEVlink ChargeLink](https://devlink.se/products/chargelink/) — 以充电桩或整车角色测试 EV 充电通信
- [Motodemy](https://motodemy.com/) — AUTOSAR、ECU 开发、UDS 诊断与 SDV 架构的在线课程平台

"""


def patch_sdv_410(text: str) -> str:
    text = text.replace(_S4_INTRO_OLD, _S4_INTRO_NEW)
    if "#### 4.10 SDV 虚拟验证平台" not in text and _S410_ANCHOR in text:
        text = text.replace(_S410_ANCHOR, _S410_BLOCK + _S410_ANCHOR, 1)
    return text


# ---- 一次性迁移块 2：4.10 增加 hephaestus 行（幂等，跑完一次后可删） ----
_H10_ROW = (
    "| [hephaestus](https://github.com/junyang0412/hephaestus) ⑂ | "
    "Eclipse SDV Hephaestus 项目官网（Hugo + GitHub Pages，SDV 工具链） | "
    "Eclipse SDV Hephaestus website — Hugo-based site for the Hephaestus SDV tooling project |\n"
)
_H10_ANCHOR = "| [Masonry](https://github.com/junyang0412/Masonry) ⑂ |"


def patch_sdv_410_hephaestus(text: str) -> str:
    text = text.replace("索引里共 10 个，下面全部列出", "索引里共 11 个，下面全部列出")
    if "hephaestus](https://github.com/junyang0412/hephaestus)" not in text and _H10_ANCHOR in text:
        text = text.replace(_H10_ANCHOR, _H10_ROW + _H10_ANCHOR, 1)
    return text


# ---- 一次性迁移块 3：4.10 外部参考补 eclipse-hephaestus 组织（幂等，跑完一次后可删） ----
_H10_EXT_ANCHOR = (
    "- [Motodemy](https://motodemy.com/) — AUTOSAR、ECU 开发、UDS 诊断与 SDV 架构的在线课程平台\n"
)
_H10_EXT_ROWS = (
    "- [Eclipse SDV Hephaestus（GitHub 组织）](https://github.com/eclipse-hephaestus) — Hephaestus 项目的代码组织："
    "官网、Automotive API Framework、rules_bdeg、OpenSOVD Core 等 4 个仓（另含 .github / .eclipsefdn 基建）\n"
    "- [hephaestus（上游官网仓）](https://github.com/eclipse-hephaestus/hephaestus) — 本页第一个仓库的上游：Hugo + Solstice 主题的官网源\n"
    "- [autoapiframework](https://github.com/eclipse-hephaestus/autoapiframework) — Eclipse Automotive API Framework：SOA 接口基座，由 Chips JU / Shift2SDV（GA 101194245）资助\n"
    "- [rules_bdeg](https://github.com/eclipse-hephaestus/rules_bdeg) — Bazel Dependency Export Generator：把 Bazel 的 C++ 依赖导出成 CMake 包\n"
    "- [opensovd-core](https://github.com/eclipse-hephaestus/opensovd-core) — Eclipse OpenSOVD Core 诊断底座（SOVD 服务端核心；本人 opensovd 三仓在 4.9，此处因同属本组织而列出）\n"
)


def patch_sdv_410_hephaestus_org(text: str) -> str:
    if "github.com/eclipse-hephaestus" not in text and _H10_EXT_ANCHOR in text:
        text = text.replace(_H10_EXT_ANCHOR, _H10_EXT_ANCHOR + _H10_EXT_ROWS, 1)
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
    new = patch_sdv_410(new)
    new = patch_sdv_410_hephaestus(new)
    new = patch_sdv_410_hephaestus_org(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
