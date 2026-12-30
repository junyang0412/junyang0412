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


# === 一次性迁移：新增 4.14 商用车 SDV 平台 参考块 ===
README_4_14_ANCHOR = "#### 4.15 自动测试软件 / Test automation software"
README_4_14_BLOCK = '#### 4.14 商用车 SDV 平台 / Commercial-vehicle SDV platforms\n\n> 本组在索引中暂无仓库（本账号没有商用车 SDV 平台类代码）；下列为整车厂与项目侧的外部参考。\n\n卡车厂的 OS 与平台底座：\n\n- [TRATON ONE OS](https://traton.com/en/newsroom/press-releases/the-traton-group-and-applied-intuition-announce-traton-one-os.html) — 2026-03-31 慕尼黑 / 桑尼维尔发布，TRATON 四品牌（Scania、MAN、International、Volkswagen Truck & Bus）新车的 SDV 平台，与 Applied Intuition 联合开发\n- [Coretura](https://www.coretura.com/) — Volvo 与 Daimler Truck 合资的商用车软件公司，一套可跨卡车、工程机械、客车的基座（硬件 + 中间件 + 开发套件 + API 框架）\n- [Eclipse VAMUS](https://projects.eclipse.org/proposals/eclipse-vamus) — Cummins 发起、Eclipse 基金会孵化的 Vehicle Adaptive Motion Unification System：为跨域车辆运动协同定义可复用应用框架与标准接口，同时保留各子系统独立保护与供应商私有控制算法\n\n研究与示范项目：\n\n- [helyOS Framework](https://github.com/helyOSFramework) — Fraunhofer IVI 的微服务与任务编排器（helyos_core、agent SDK、JS SDK、Slim 仿真器、logistics-center-demo 等 6 个仓库）\n- [Fraunhofer IVI](https://github.com/FraunhoferIVI) — 弗劳恩霍夫交通与基础设施研究所的 GitHub 组织（20 个仓库）\n- [ZEFES](https://zefes.eu/project/) — EU 42 个月示范项目（2023-01 起，预算 €3901 万、EU 资助 €2319 万）：长途重载 BEV / FCEV 的跨边境真实运营示范\n\n'
README_4_14_OLD_STAT = "（4.15 小节只列外部工具参考）"
README_4_14_NEW_STAT = "（4.14 与 4.15 小节只列外部参考链接）"


def patch_4_14(text: str) -> str:
    if "#### 4.14 商用车 SDV 平台" in text:
        return text
    if README_4_14_ANCHOR not in text:
        return text
    text = text.replace(README_4_14_ANCHOR, README_4_14_BLOCK + README_4_14_ANCHOR, 1)
    text = text.replace(README_4_14_OLD_STAT, README_4_14_NEW_STAT, 1)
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
    new = patch_4_14(new)
    if new != text:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(new)
        print(f"README 统计已更新：合计 {total}")
    else:
        print("README 统计无变化")


if __name__ == "__main__":
    main()
