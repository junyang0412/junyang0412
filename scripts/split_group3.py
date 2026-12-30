#!/usr/bin/env python3
"""一次性迁移：把「3. 测试验证与数据记录」拆成 3.1 / 3.2 / 3.3 子类，并把 opensbt-core 拉进本组（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BI = os.path.join(ROOT, "scripts", "build_index.py")
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

TEST_CAT = "测试验证与数据记录"
S31 = "3.1 测试验证框架"
S32 = "3.2 功能安全与预期功能安全"
S33 = "3.3 数据采集"

PIN_31 = ["opensbt-core", "simfusion", "autonomy_evaluation", "coverage-emse-24",
          "oss-fuzz", "efmi-testcases", "testcases"]
PIN_32 = ["halos-safe", "halos-outside-in-safety", "pytorchalfi"]
PIN_33 = ["asammdf", "mdflib", "dssad-host", "openxcp", "pytrace",
          "fast-dds-statistics-backend", "autonomy_datasets", "halos-data-science",
          "frequencyresponseautomation", "mimicnow"]

TEST_BLOCK = '''
# 「3. 测试验证与数据记录」组按验证环节再分二级子类
TEST_CAT = "测试验证与数据记录"
TEST_SUB: Dict[str, List[str]] = {
    "3.2 功能安全与预期功能安全": [
        "functional safety", "sotif", "iso 26262", "iso26262", "iso 21448", "iso21448",
        "safety case", "safety evaluation", "safety blueprint", "fault injection", "outside-in", "halos",
    ],
    "3.3 数据采集": [
        "mdf", "mf4", "measurement data", "data acquisition", "xcp", "trace", "dataset",
        "data recording", "dssad", "logging", "rosbag", "statistics", "motion tracking",
    ],
    "3.1 测试验证框架": [
        "test", "testing", "fuzz", "coverage", "test case", "testcase", "verification",
        "validation", "benchmark", "evaluation", "evidence",
    ],
}
TEST_FALLBACK = "3.1 测试验证框架"
TEST_FORCE: Dict[str, str] = {}
'''

ROWS_31 = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [opensbt-core](https://github.com/junyang0412/opensbt-core) | OpenSBT：模块化的搜索式测试框架，对自动驾驶系统做基于搜索的测试（可对接 CARLA / Prescan） | OpenSBT — modular framework for search-based testing of AD systems |
| [simfusion](https://github.com/junyang0412/simfusion) ⑂ | SimFusion：低保真度（LoFi）与高保真度（HiFi）仿真协同的 ADS 测试框架，用预测器编排测试放在哪一级保真度上执行（fortiss / TUM AST 组，ICSE'27 复现包） | Multi-fidelity simulation-based testing of automated driving systems |
| [autonomy_evaluation](https://github.com/junyang0412/autonomy_evaluation) ⑂ | Autonomy.Evaluation：按场景算出 3D 检测、轨迹偏差、临界度（TTC / THW / PET）、规则符合度、进度与舒适度等指标，产出基准证据 | Metrics-based evidence generation for benchmarking AD deployments |
| [coverage-emse-24](https://github.com/junyang0412/coverage-emse-24) ⑂ | EMSE 2024 论文《Can Search-Based Testing with Pareto Optimization Effectively Cover Failure-Revealing Test Inputs?》的复现包与评测结果 | Replication package of the EMSE'24 study on search-based testing coverage |
| [oss-fuzz](https://github.com/junyang0412/oss-fuzz) ⑂ | OSS-Fuzz：开源软件的持续模糊测试基础设施（把 fuzzing 做成 CI 里的常态） | Continuous fuzzing for open source software |
| [efmi-testcases](https://github.com/junyang0412/efmi-testcases) ⑂ | eFMI 官方测试用例集：用于演示与评估 eFMI 工具链的一致性 | Official eFMI test cases for evaluating eFMI tooling |
| [TestCases](https://github.com/junyang0412/TestCases) ⑂ | SU2（CFD 求解器）的回归测试用例集 | Test cases for SU2 |
| [FC-Planner](https://github.com/junyang0412/FC-Planner) ⑂ | FC-Planner：面向空中覆盖的高效全局规划器（ICRA 2024 UAV 最佳论文提名）——注意是「覆盖路径规划」，与测试覆盖率同名不同义，暂列此处待归位 | Efficient global planner for aerial coverage |
| [EA_Battery_SPMparameterization](https://github.com/junyang0412/EA_Battery_SPMparameterization) ⑂ | 降阶电化学锂电池模型：为快充控制预测不可测的电池内部状态（建模 / 参数化向，暂列此处） | Reduced-order electrochemical Li-ion battery model for fast-charging control |"""

ROWS_32 = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [halos-safe](https://github.com/junyang0412/halos-safe) ⑂ | NVIDIA Halos SAFE：加速自动驾驶安全验证的安全评估框架，把 FuSa / SOTIF 的要求落成可审计的证据生产流程 | NVIDIA Halos SAFE — safety evaluation framework accelerating AV validation |
| [halos-outside-in-safety](https://github.com/junyang0412/halos-outside-in-safety) ⑂ | NVIDIA Halos Outside-In Safety：用路侧 / 外部传感器扩展车端感知的安全蓝图，典型 SOTIF 思路（补足单车感知的盲区） | Halos Outside-In Safety Blueprint — extends perception with infrastructure sensors |
| [PyTorchALFI](https://github.com/junyang0412/PyTorchALFI) ⑂ | PyTorch 应用级故障注入（ALFI）：在算子 / 模型层注入故障，验证 AI 组件的鲁棒性与安全边界 | Application-level fault injection for PyTorch |"""

ROWS_33 = """| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [asammdf](https://github.com/junyang0412/asammdf) ⑂ | ASAM MDF / MF4 测量数据文件的快速读写与编辑（Python） | Fast Python reader and editor for ASAM MDF / MF4 files |
| [mdflib](https://github.com/junyang0412/mdflib) ⑂ | ASAM MDF 数据格式的 C++ 实现 | Implementation of the ASAM MDF data file |
| [OpenXCP](https://github.com/junyang0412/OpenXCP) ⑂ | 开源 XCP 测量与标定系统，面向汽车 ECU | Open-source XCP measurement and calibration system for automotive ECUs |
| [pytrace](https://github.com/junyang0412/pytrace) ⑂ | SEGGER J-Link / J-Trace 的 Python SDK：ETM 指令追踪、代码覆盖率、RTT / SWO 与目标控制 | Python SDK for J-Link / J-Trace — ETM trace, code coverage, RTT/SWO |
| [dssad-host](https://github.com/junyang0412/dssad-host) | GB 44497-2024 的 L3+ 自动驾驶数据记录系统（DSSAD）上位机 | Host tool for DSSAD per GB 44497-2024 |
| [Fast-DDS-statistics-backend](https://github.com/junyang0412/Fast-DDS-statistics-backend) ⑂ | eProsima Fast DDS 统计后端：采集并处理 DDS 通信的统计测量 | Fast DDS Statistics Backend — collection and procession of statistics |
| [autonomy_datasets](https://github.com/junyang0412/autonomy_datasets) ⑂ | Autonomy.Datasets：把 Waymo、nuScenes、MAN TruckScenes、NVIDIA Alpamayo、Zenseact 等异构数据集统一成 ROS 2 接口（预切 Rosbag） | Unified ROS 2 interface for heterogeneous driving datasets |
| [halos-data-science](https://github.com/junyang0412/halos-data-science) ⑂ | NVIDIA Halos Data Science：把仿真与验证数据结合起来的统计分析工具，用于压缩不确定度 | Halos Data Science — statistical tools combining simulation and validation data |
| [FrequencyResponseAutomation](https://github.com/junyang0412/FrequencyResponseAutomation) ⑂ | 用 TAM API 自动化扫频（频率响应）测量的最小示例 | Minimal example automating frequency-response measurement via TAM API |
| [MimicNow](https://github.com/junyang0412/MimicNow) ⑂ | MimicNow：借世界模型课程在数分钟内完成大规模、全覆盖的动作捕捉 | Full-coverage large-scale motion tracking via world-model curricula |"""

NOTE_TC = (
    "> 上游参考：thinking-cars 的 [autonomy_evaluation](https://github.com/thinking-cars/autonomy_evaluation)"
    "（指标驱动的 AD 基准评测，3.1）与 [autonomy_datasets](https://github.com/thinking-cars/autonomy_datasets)"
    "（异构数据集统一 ROS 2 接口，3.3）；该组织另有 4 个仓（autoware_multi_object_tracker、"
    "autoware_lidar_centerpoint、focalformer3d_detector、alpamayo2_foundation_model）尚未 fork。"
)
NOTE_SF = (
    "> 上游参考：[ast-fortiss-tum/simfusion](https://github.com/ast-fortiss-tum/simfusion) — "
    "fortiss 与 TUM 自动化软件测试组（AST）的 SimFusion 复现包，论文见 ICSE'27。"
)


def patch_build_index() -> None:
    src = open(BI, encoding="utf-8").read()
    if "TEST_SUB" in src:
        return
    anchor = "SCENE_FORCE: Dict[str, str] = {}\n"
    src = src.replace(anchor, anchor + TEST_BLOCK, 1)
    g_anchor = '    SCENE_CAT: (SCENE_SUB, SCENE_FALLBACK, "仿真范式（传统引擎 / 生成式 / 传感器模型）"),\n}'
    src = src.replace(
        g_anchor,
        '    SCENE_CAT: (SCENE_SUB, SCENE_FALLBACK, "仿真范式（传统引擎 / 生成式 / 传感器模型）"),\n'
        '    TEST_CAT: (TEST_SUB, TEST_FALLBACK, "验证环节（测试框架 / 功能安全 / 数据采集）"),\n}',
        1,
    )
    f_anchor = "    SCENE_CAT: SCENE_FORCE,\n}"
    src = src.replace(f_anchor, "    SCENE_CAT: SCENE_FORCE,\n    TEST_CAT: TEST_FORCE,\n}", 1)
    o_anchor = '    for name, sub in (data.get("scene_force") or {}).items():\n        SCENE_FORCE[(name or "").lower()] = sub\n'
    src = src.replace(
        o_anchor,
        o_anchor
        + '    for name, sub in (data.get("test_force") or {}).items():\n'
        + '        TEST_FORCE[(name or "").lower()] = sub\n',
        1,
    )
    open(BI, "w", encoding="utf-8").write(src)
    print("build_index.py 已加入 TEST 子类规则")


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    if "test_force" in data:
        return
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    auto["opensbt-core"] = TEST_CAT
    tf = collections.OrderedDict()
    for n in PIN_31:
        tf[n] = S31
    for n in PIN_32:
        tf[n] = S32
    for n in PIN_33:
        tf[n] = S33
    data["test_force"] = tf
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已补 test_force（%d 条）" % len(tf))


def patch_readme(text: str) -> str:
    if "#### 3.1 测试验证框架" in text:
        return text
    start = text.find("### 3. 测试验证与数据记录")
    end = text.find("### 4. SDV 平台软件")
    if start < 0 or end < 0 or end < start:
        return text
    new = (
        "### 3. 测试验证与数据记录 / Validation & data recording\n\n"
        "> 按验证环节分三档：3.1 测试验证框架（用例、覆盖率、评测与证据生成）、"
        "3.2 功能安全与预期功能安全（FuSa / SOTIF 的安全评估与故障注入）、"
        "3.3 数据采集（MDF / XCP / 追踪设备与数据集接入）。"
        "完整清单见 [汽车索引 · 测试验证与数据记录](index/automotive.md)。\n\n"
        "#### 3.1 测试验证框架 / Test & validation frameworks\n\n"
        + ROWS_31
        + "\n\n" + NOTE_SF + "\n\n"
        + "#### 3.2 功能安全与预期功能安全 / Functional safety & SOTIF\n\n"
        + ROWS_32
        + "\n\n"
        + "#### 3.3 数据采集 / Data acquisition & recording\n\n"
        + ROWS_33
        + "\n\n" + NOTE_TC + "\n\n"
    )
    return text[:start] + new + text[end:]


def apply(text: str) -> str:
    patch_build_index()
    patch_overrides()
    return patch_readme(text)
