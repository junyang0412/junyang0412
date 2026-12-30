#!/usr/bin/env python3
"""一次性迁移：把 8 个采集 / 记录类仓库钉进「3.3 数据采集」，并在 README 3.3 补参考链接（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

TEST_CAT = "测试验证与数据记录"
S33 = "3.3 数据采集"

MOVE = [
    "databeam",  # 原 2.4
    "kura",  # 原 forks 未分类
    "jblambda",  # 原 robotics 4.1
    "omega-prime",  # 原 2.4
    "asam-cmp-modules",  # 原 标准与工具链
    "event_detector_db_recording",  # 原 感知与融合
    "event_detector_examples",  # 原 感知与融合
    "event_detector_recording_trigger",  # 原 感知与融合
]

ROWS = """| [databeam](https://github.com/junyang0412/databeam) ⑂ | DataBeam：面向复杂测量场景的 DAQ 框架（多源测量任务的采集编排） | A DAQ framework to enable complex measurement scenarios |
| [kura](https://github.com/junyang0412/kura) ⑂ | Kura：以 VSS 为中心的车载信号处理、数据管理与 C/S 通信平台（Rust，gRPC 服务 + 可插拔数据库后端） | VSS-centred vehicle signal processing, data management and client/server platform (Rust, gRPC) |
| [jblambda](https://github.com/junyang0412/jblambda) ⑂ | 边缘部署的 ROS 2 lambda：按事件智能触发自动驾驶数据记录的轻量构件 | Edge-deployed ROS 2 lambdas for event-based data recording |
| [omega-prime](https://github.com/junyang0412/omega-prime) ⑂ | Omega-Prime：真值交通数据的数据模型、数据格式与 Python 库（MCAP 容器） | Data model, data format and Python library for ground-truth traffic data |
| [ASAM-CMP-Modules](https://github.com/junyang0412/ASAM-CMP-Modules) ⑂ | ASAM CMP 的 Capture Module 与 Data Sink 参考实现（openDAQ 功能块形式） | ASAM CMP Capture Module and Data Sink openDAQ function blocks |
| [event_detector_db_recording](https://github.com/junyang0412/event_detector_db_recording) ⑂ | ROS 2 event detector 框架的 action 插件：把缓冲区数据写入数据库 | Action plugin writing buffered data from the event detector into a database |
| [event_detector_recording_trigger](https://github.com/junyang0412/event_detector_recording_trigger) ⑂ | ROS 2 event detector 的 action 插件：命中事件时触发一个或多个节点的 rosbag 录制 | Action plugin triggering rosbag recording on one or more nodes |
| [event_detector_examples](https://github.com/junyang0412/event_detector_examples) ⑂ | ROS 2 event detector 框架的使用示例 | Examples for using the ROS 2 event detector framework |"""

NOTE = """> 外部参考——**ASAM CMP**：[ASAM CMP 标准页](https://www.asam.net/standards/detail/cmp/)（Capture Module Protocol，采集模块与接收端的统一协议，AUTOSAR / SOME-IP 时代的测量采集底座）。
>
> 外部参考——**数据格式**：[omega-prime-trajdata](https://github.com/ika-rwth-aachen/omega-prime-trajdata)（基于 betterproto2 的 trajdata fork + 转 Omega-Prime 的转换器）、[omega-prime-ros](https://github.com/ika-rwth-aachen/omega-prime-ros)（Docker 化的 ROS 2 Bag → Omega-Prime MCAP 转换）、原仓 [ika-rwth-aachen/omega-prime](https://github.com/ika-rwth-aachen/omega-prime)。
>
> 外部参考——**ROS 下事件记录软件**：[ika-rwth-aachen/event_detector](https://github.com/ika-rwth-aachen/event_detector)（ROS 2 事件检测框架本体，本账号 fork 在「感知与融合」组）。
>
> 外部参考——**采集与日志平台**：[Kvaser Edge Platform](https://www.kvaser.cn/kvaser-edge-platform/)（车载数据记录与远程诊断的边缘平台）、[Sonatus FastLane](https://www.sonatus.com/products/fastlane-platform/)（车端数据采集与云端分发平台）、[virtual-vehicle/databeam](https://github.com/virtual-vehicle/databeam) 原仓。"""


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    tf = data.setdefault("test_force", collections.OrderedDict())
    if all(auto.get(n) == TEST_CAT and tf.get(n) == S33 for n in MOVE):
        return
    for n in MOVE:
        auto[n] = TEST_CAT
        tf[n] = S33
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 %d 个仓库到 3.3" % len(MOVE))


def patch_readme(text: str) -> str:
    if "junyang0412/ASAM-CMP-Modules" in text:
        return text
    anchor = "| [MimicNow](https://github.com/junyang0412/MimicNow) ⑂ | MimicNow：借世界模型课程在数分钟内完成大规模、全覆盖的动作捕捉 | Full-coverage large-scale motion tracking via world-model curricula |"
    if anchor in text:
        text = text.replace(anchor, anchor + "\n" + ROWS, 1)
    tc = "> 上游参考：thinking-cars 的"
    j = text.find(tc)
    if j >= 0:
        e = text.find("\n", j)
        text = text[: e + 1] + "\n" + NOTE + "\n" + text[e + 1:]
    return text


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)


if __name__ == "__main__":
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 3.3 已补行与参考")
