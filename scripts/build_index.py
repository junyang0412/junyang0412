#!/usr/bin/env python3
"""按主题自动归类全部公开仓库，生成 index/automotive.md、index/robotics.md、index/forks.md。

用法：GH_USER=junyang0412 GITHUB_TOKEN=... python scripts/build_index.py
在 GitHub Actions 中由 .github/workflows/build-index.yml 调用，每周自动更新。

归类规则：关键词命中（仓库名 / 描述 / topics），汽车优先于机器人，命中即不重复。
「SDV平台软件」组按《SDV平台软件综述》的章节再分二级子类，个别仓库用 SDV_FORCE 直接指定。
「软件生命周期管理（SDLC）」组分 XaC（一切皆是代码）、需求跟踪管理、AI Native SDLC 三条子线，个别仓库用 SDLC_FORCE 指定。
「机器人」组按《机器人应用综述》的章节组织主分类与二级子类（域边界由 ROBO_DOMAIN 保持）；
个别仓库需要强制归位时，用 overrides 中的 automotive_force / robotics_force。
「仿真与 SIL/HIL 平台」组按《基于VECU的SIL开发综述》《HIL Farm》再分二级子类。
增量调整关键词可写到 scripts/keyword_overrides.json，不必改本文件。
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

USER = os.environ.get("GH_USER", "junyang0412")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "index")
OVERRIDES_PATH = os.path.join(ROOT, "scripts", "keyword_overrides.json")

AUTOMOTIVE: Dict[str, List[str]] = {
    "仿真与 SIL/HIL 平台": [
        "sim", "sil", "hil", "xil", "carla", "esmini", "veos", "carmaker", "cosim", "co-sim",
        "fmi", "fmi2", "openx", "autoware", "msight", "sodasim", "openroad", "sumo", "prescan",
        "vtd", "carsim", "scenario_runner", "testbench", "test bench",
        "jumpstarter", "opendut", "open-dut",
    ],
    "场景生成与传感器仿真": [
        "scenario", "scena", "weather", "sensor", "synthetic", "synth", "digital twin",
        "traffic", "hd map", "map generation", "opendrive", "openscenario",
    ],
    "测试验证与数据记录": [
        "dssad", "sbt", "fuzz", "fault injection", "dspace", "mdf", "coverage", "testcase",
        "adas test", "test drive", "measurement",
    ],
    "SDV平台软件": [
        "someip", "some/ip", "dds", "autosar", "ara::", "soa", "middleware", "edms", "ascet",
        "timpani", "tsn", "ethernet", "flexray", "idl2dds", "vsomeip", "iceoryx",
        "cyclonedds", "zenoh", "can bus", "lin bus", "sovd",
        "kuksa", "leda", "eclipse sdv", "sdv",
        "s-core", "score project",
    ],
    "标准与工具链": [
        "asam", "ods", "mcd", "a2l", "infofile", "ipg", "matlab", "simulink", "kalman",
        "modelica", "ecu", "calibration", "xcp", "uds", "doip",
    ],
    "感知与融合": [
        "fusion", "perception", "lidar", "radar", "camera", "yolo", "tracking", "point cloud",
        "pointcloud", "bev", "detector",
    ],
    "出行应用原型": [
        "erzmobil", "mobil", "ride", "fleet", "charging", "car sharing",
    ],
    "软件生命周期管理（SDLC）": [
        "sdlc", "aspice", "trlc", "lobster", "confugami", "sphinx-needs", "sphinx needs",
        "metaconfigurator", "meta-config", "xac", "cyberllm",
        "requirements engineering", "requirement management", "requirements management",
        "traceab", "traceability",
    ],
}

SDV_CAT = "SDV平台软件"

# 《SDV平台软件综述》的章节 → 二级子类，顺序即优先级，最后一个为兵底项
SDV_SUB: Dict[str, List[str]] = {
    "4.1 中间件 · 应用层接口": [
        "application-framework", "application framework", "vehicle api", "vehicle-api",
        "ara::", "mifsa", "vlapi", "vhal",
    ],
    "4.2 操作系统 OS / Operating systems & RTOS": [
        "operating system", "os kernel", "rtos", "osek", "autosar os", "qnx", "sel4",
        "freertos", "zephyr", "threadx", "nuttx", "rt-thread", "phoenix-rtos", "genode",
        "contiki", "erika", "micrium", "uc-os", "miosix",
    ],
    "4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）": [
        "someip", "some/ip", "dds", "autosar", "capi", "eliv", "idl2dds", "vsomeip",
        "cyclonedds", "iceoryx", "zenoh", "nanomq", "ros", "canopen",
    ],
    "4.4 中间件 · S-CORE 软件栈": [
        "s-core", "score project", "score verified", "eclipse score",
    ],
    "4.5 中间件 · 数据抽象层（KUKSA / VSS）": [
        "kuksa", "vss", "databroker", "vehicle signal",
    ],
    "4.6 中间件 · 车端运行时与编排": [
        "timpani", "edms", "leda", "yocto", "velocitas", "orchestrat", "runtime", "sysmgr",
        "ota", "container", "mobis", "blueprint", "pullpiri",
    ],
    "4.8 车规 Hypervisor 与虚拟化": [
        "hypervisor", "separation kernel", "micro-hypervisor", "microkernel", "sel4", "hvisor",
    ],
    "4.9 标定与诊断": [
        "opensovd", "open-sovd", "sovd", "diagnos", "diagnostic", "odx", "dcm", "xcp",
        "calibrat", "canexus", "标定", "诊断",
    ],
    "4.10 SDV 虚拟验证平台": [
        "taktflow", "v-drivetwin", "virtual ecu", "vecu", "hephaestus", "xverse", "x-verse",
        "sil", "hil", "simulat",
    ],
    "4.11 Rust 生态与车规 Rust": [
        "rust", "bindgen", "bevy", "egui", "rune", "veecle", "tokio", "embassy", "robius", "ssam",
    ],
    "4.12 云端平台与 AI 编排": [
        "symphony", "adaptive-apps", "enclave", "ocx", "aep", "cloud", "telemetry", "fleet management",
    ],
    "4.13 SDV 项目与参考栈": [
        "sdv", "aaos", "horizon", "nexus", "agl", "automotive grade", "automotive-grade",
        "challenge", "hackathon", "demo", "reference", "sdv_lab", "racer", "landscape",
    ],
    "4.14 商用车 SDV 平台": [
        "vamus", "coretura", "traton", "commercial vehicle", "truck",
    ],
    "4.15 自动测试软件": [
        "testrigor", "jelly", "testmanagement", "gtms", "test case", "testing", "tck",
    ],
    "4.7 MBSE 与建模": [
        "mbse", "ascet", "osate", "visure", "sysml", "model-based",
    ],
}
SDV_FALLBACK = "4.16 其他 SDV 资源"

SDLC_CAT = "软件生命周期管理（SDLC）"

# 「8. 软件生命周期管理（SDLC）」组：XaC / 需求跟踪 / AI Native SDLC 三条子线
SDLC_SUB: Dict[str, List[str]] = {
    "8.1 XaC · 一切都是代码": [
        "xac", "as code", "confugami", "metaconfigurator", "meta-config", "sphinx-needs",
        "sphinx needs", "json schema", "cyberllm", "docs-as-code", "doc as code",
    ],
    "8.2 需求跟踪管理": [
        "trlc", "lobster", "requirement", "traceab", "traceability", "trace link",
        "doors", "polarion", "codebeamer", "jama",
    ],
    "8.3 AI Native SDLC": [
        "spec-driven", "spec driven", "spec kit", "openspec", "ai sdlc", "adlc",
        "agentic", "coding agent", "agents.md", "ai-native", "ai native", "ai-assisted",
        "mcp", "llm-driven",
    ],
}
SDLC_FALLBACK = "8.4 其他生命周期工具"

SDLC_FORCE: Dict[str, str] = {
    "confugami": "8.1 XaC · 一切都是代码",
    "meta-configurator": "8.1 XaC · 一切都是代码",
    "sphinx-needs": "8.1 XaC · 一切都是代码",
    "cyberllm": "8.1 XaC · 一切都是代码",
    "trlc": "8.2 需求跟踪管理",
    "lobster": "8.2 需求跟踪管理",
    "spec-kit": "8.3 AI Native SDLC",
    "openspec": "8.3 AI Native SDLC",
    "adlc-discovery-tool": "8.3 AI Native SDLC",
    "agentic-hil": "8.3 AI Native SDLC",
    "simulink-agentic-toolkit": "8.3 AI Native SDLC",
    "agents.md": "8.3 AI Native SDLC",
    "attractor": "8.3 AI Native SDLC",
    "attractor-software-factory": "8.3 AI Native SDLC",
    "forge-c": "8.3 AI Native SDLC",
}

# 综述明确提到的仓库 → 直接指定子类（键为小写仓库名）
SDV_FORCE: Dict[str, str] = {
    "aaos-sdv-demos": "4.13 SDV 项目与参考栈",
    "aaos-sdv-telemetry-simulator": "4.13 SDV 项目与参考栈",
    "horizon-sdv": "4.13 SDV 项目与参考栈",
    "nexus-sdv": "4.13 SDV 项目与参考栈",
    "proposed-buildingblocks": "4.13 SDV 项目与参考栈",
    "vehicle-api": "4.1 中间件 · 应用层接口",
    "application-framework": "4.1 中间件 · 应用层接口",
    "common-api-vhal": "4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "lg-someip": "4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "capi": "4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "eliv-presentation": "4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "s-core-poc": "4.4 中间件 · S-CORE 软件栈",
    "score": "4.4 中间件 · S-CORE 软件栈",
    "reference_integration": "4.4 中间件 · S-CORE 软件栈",
    "tooling": "4.4 中间件 · S-CORE 软件栈",
    "docs-as-code": "4.4 中间件 · S-CORE 软件栈",
    "score_virtualization": "4.4 中间件 · S-CORE 软件栈",
    "tck": "4.4 中间件 · S-CORE 软件栈",
    "s-core_bot": "4.4 中间件 · S-CORE 软件栈",
    "kuksa.val": "4.5 中间件 · 数据抽象层（KUKSA / VSS）",
    "kuksa-databroker": "4.5 中间件 · 数据抽象层（KUKSA / VSS）",
    "kuksa-can-provider": "4.5 中间件 · 数据抽象层（KUKSA / VSS）",
    "timpani": "4.6 中间件 · 车端运行时与编排",
    "edms-examples": "4.6 中间件 · 车端运行时与编排",
    "leda": "4.6 中间件 · 车端运行时与编排",
    "leda-example-applications": "4.6 中间件 · 车端运行时与编排",
    "eclipse-sdv-e2e-demo-blueprint": "4.6 中间件 · 车端运行时与编排",
    "taktflow-embedded-production": "4.10 SDV 虚拟验证平台",
    "taktflow-eclipsesdv-testing": "4.10 SDV 虚拟验证平台",
    "v-drivetwin-virtual-ecu-digital-twin-adas-software-in-the-loop-platform": "4.10 SDV 虚拟验证平台",
    "rust-bindgen": "4.11 Rust 生态与车规 Rust",
    "egui": "4.11 Rust 生态与车规 Rust",
    "bevy": "4.11 Rust 生态与车规 Rust",
    "rune": "4.11 Rust 生态与车规 Rust",
    "veecle-os": "4.11 Rust 生态与车规 Rust",
    "uds_stack": "4.11 Rust 生态与车规 Rust",
    "adlt": "4.11 Rust 生态与车规 Rust",
    "bw-r-drivers-tc37x": "4.11 Rust 生态与车规 Rust",
    "ace": "4.11 Rust 生态与车规 Rust",
    "ssam": "4.11 Rust 生态与车规 Rust",
    "symphony": "4.12 云端平台与 AI 编排",
    "adaptive-apps": "4.12 云端平台与 AI 编排",
    "enclave": "4.12 云端平台与 AI 编排",
    "ocx-fiftyshades": "4.12 云端平台与 AI 编排",
    "ascet": "4.7 MBSE 与建模",
    "ascet-workflows-demo": "4.7 MBSE 与建模",
}

SIM_CAT = "仿真与 SIL/HIL 平台"

# 「仿真与 SIL/HIL 平台」组按《基于VECU的SIL开发综述》与《HIL Farm》再分二级子类
SIM_SUB: Dict[str, List[str]] = {
    "1.1 SIL 平台": [
        # 综述第 1 章 完整 SIL 平台 / 虚拟仿真平台
        "sil", "sil-kit", "silkit", "sil kit", "vda-sil", "xilenv", "openxilenv",
        "vecu", "v-ecu", "virtual ecu", "v-drivetwin", "xverse", "x-verse", "helics",
        "sil-backend", "sil platform", "cosim",
        # 第 2 章 Hypervisor 与虚拟化
        "hypervisor", "gunyah", "gzvm", "crosvm", "virtio", "hexagon-hypervisor", "jailhouse",
        # 第 3 章 Android / AAOS 模拟器
        "android emulator", "android-emulator", "android_world", "cuttlefish",
        "docker-android", "aosp", "aaos", "vhal", "remotive", "remotivelabs", "artemis",
        "emulator",
        # 第 4 章 vECU / 处理器与 SoC 虚拟平台、波形与建模
        "qemu", "qbox", "ocx", "cosim-gen", "renode", "simics", "gvsoc", "vpsim",
        "dbt", "riscv-isa-sim", "gtkwave", "vcd-tracer", "systemc", "vcml",
        # 第 4 章 vECU 上的 OTA / 启动链
        "ota", "rauc", "barebox",
    ],
    "1.2 HIL 平台": [
        # 《HIL Farm》第 1 章 开源 HIL 实现
        "hil", "hardware-in-the-loop", "hil farm", "dutctl", "latchport", "labgrid",
        "jumpstarter", "opendut", "open-dut",
        # 硬件测试框架与台架
        "openhtf", "testbench", "test bench", "test rig", "kvaser", "kria",
        "radar test bench", "rtbessential",
        # 第 1 章实时可视化 / 数据记录
        "nominal", "instro", "daqiri",
        # 第 3 章 RDMA 与远程 IO
        "rdma", "metaroce", "open-rdma",
    ],
}
SIM_FALLBACK = "1.3 其他仿真与场景工具"

# 综述明确点名的仓库 → 直接指定二级子类
SIM_FORCE: Dict[str, str] = {
    "v-drivetwin-virtual-ecu-digital-twin-adas-software-in-the-loop-platform": "1.1 SIL 平台",
    "level4-vecu": "1.1 SIL 平台",
    "xverse": "1.1 SIL 平台",
    "xverse-studio": "1.1 SIL 平台",
    "xverse-platform": "1.1 SIL 平台",
    "xverse-blueprints": "1.1 SIL 平台",
    "helics": "1.1 SIL 平台",
    "hexagon-hypervisor": "1.1 SIL 平台",
    "qemu-gzvm": "1.1 SIL 平台",
    "qemu-gunyah": "1.1 SIL 平台",
    "cuttlefish-wearables": "1.1 SIL 平台",
    "qemu-wearables": "1.1 SIL 平台",
    "docker-android": "1.1 SIL 平台",
    "artemis": "1.1 SIL 平台",
    "vpsim": "1.1 SIL 平台",
    "gvsoc": "1.1 SIL 平台",
    "renode": "1.1 SIL 平台",
    "renode-infrastructure": "1.1 SIL 平台",
    "simics": "1.1 SIL 平台",
    "qbox": "1.1 SIL 平台",
    "qbox2": "1.1 SIL 平台",
    "ocx": "1.1 SIL 平台",
    "ocx-qemu-arm": "1.1 SIL 平台",
    "cosim-gen": "1.1 SIL 平台",
    "vcml": "1.1 SIL 平台",
    "systemc": "1.1 SIL 平台",
    "avp64": "1.1 SIL 平台",
    "gui-vp_kit": "1.1 SIL 平台",
    "dbt-rise-riscv": "1.1 SIL 平台",
    "riscv-isa-sim": "1.1 SIL 平台",
    "cpp-vcd-tracer": "1.1 SIL 平台",
    "rauc": "1.1 SIL 平台",
    "barebox": "1.1 SIL 平台",
    "sdv-ota-platform": "1.1 SIL 平台",
    "jumpstarter": "1.2 HIL 平台",
    "jumpstarter2": "1.2 HIL 平台",
    "jumpstarter-lab-config": "1.2 HIL 平台",
    "jumpstarter-example-cluster": "1.2 HIL 平台",
    "autosd-rpi4-jumpstarter": "1.2 HIL 平台",
    "opendut": "1.2 HIL 平台",
    "opendut-playground": "1.2 HIL 平台",
    "labgrid": "1.2 HIL 平台",
    "labgrid-lxatac": "1.2 HIL 平台",
    "dutctl": "1.2 HIL 平台",
    "latchport": "1.2 HIL 平台",
    "openhtf": "1.2 HIL 平台",
    "nominal-simulink": "1.2 HIL 平台",
    "metaroce": "1.2 HIL 平台",
    "daqiri": "1.2 HIL 平台",
    "open-rdma": "1.2 HIL 平台",
    "easyrdma": "1.2 HIL 平台",
}

# 「1. 算法」组按《机器人应用综述》第 1 章再分二级子类
ROBO_ALGO_SUB: Dict[str, List[str]] = {
    "1.1 嵌入式 LINUX 与实时系统": [
        "xenomai", "rt-linux", "realtime", "real-time", "ethercat", "rtos", "systemd",
        "cactus-rt", "preempt", "soem", "igh", "kernel", "linux", "embedded",
    ],
    "1.2 中间件与 ROS 生态": [
        "ros", "ros2", "rclpy", "rclcpp", "micro-ros", "nav2", "moveit", "dora",
        "aimrt", "zenoh", "dds", "middleware", "k8s", "kubernetes", "bluechi",
        "amqp", "ros package", "orocos", "orogen", "piccolo",
    ],
    "1.3 AI 与边缘基础设施": [
        "cuda", "gpu", "tensorrt", "onnx", "vla", "diffusion", "runai", "pytorch",
        "edge", "llm", "agent", "learning", "rl", "ai", "vision", "perception",
    ],
}
ROBO_ALGO_FALLBACK = "1.4 其他算法"

# 「3. 场景仿真」组按《机器人应用综述》第 3 章再分二级子类
ROBO_SIM_SUB: Dict[str, List[str]] = {
    "3.1 传统物理仿真平台": [
        "gazebo", "bullet", "mujoco", "isaac", "drake", "dart", "openrave", "simbody",
        "choreonoid", "igibson", "cloisim", "simulator", "physics", "pybullet",
        "genesis", "motrixsim", "gym", "engineai_robot_simulation_runtime",
    ],
    "3.2 基于世界模型生成式仿真平台": [
        "world model", "world-model", "cosmos", "genie", "diffusion", "video",
        "decart", "gaussian", "generative",
    ],
    "3.3 传感器仿真": [
        "lidar", "sensor sim", "rendering", "renderer", "render", "camera", "radar", "depth",
    ],
}
ROBO_SIM_FALLBACK = "3.4 其他场景仿真"

# 「4. 数据闭环」组按《机器人应用综述》第 4 章再分二级子类
ROBO_DATA_SUB: Dict[str, List[str]] = {
    "4.1 仿真训练部署平台": [
        "rl", "learning", "training", "robosuite", "lerobot", "robomimic", "rlinf",
        "mjlab", "unilab", "arena", "deploy", "sim2real", "sim-to-real",
    ],
    "4.2 数据层（标注与展示）": [
        "annotation", "deepen-grade", "argus", "rerun", "labeling", "labelling",
        "visualiz", "logging", "replay",
    ],
    "4.3 数据资产": [
        "dataset", "simready", "capture", "isaaccapture", "mcap", "rosbag", "bag",
        "recording", "teleop",
    ],
}
ROBO_DATA_FALLBACK = "4.4 模型生成工具与其他"

# 「2. 场景生成与传感器仿真」组按仿真范式再分二级子类
SCENE_CAT = "场景生成与传感器仿真"
SCENE_SUB: Dict[str, List[str]] = {
    "2.1 传统仿真引擎（UE / Unreal）": [
        "unreal", "ue4", "ue5", "carla", "airsim", "esmini", "sumo2unreal", "open drive",
    ],
    "2.2 生成式仿真（世界模型 / 3DGS）": [
        "cosmos", "world model", "world-model", "alpasim", "omnidreams", "gaussian",
        "splat", "3dgs", "gsplat", "nerf", "generative", "synthetic data", "procedural",
    ],
    "2.3 传感器仿真模型": [
        "sensor model", "sensor sim", "sensor synthesis", "ray trac", "ray-trac",
        "lidar sim", "radar sim", "camera sim", "physics_based", "physics-based",
        "weather model", "isp", "cmos", "sensor coverage", "capacitive", "sensor interface",
    ],
    "2.4 传统和生成式仿真结合": [
        "real2sim", "real-to-sim", "photorealistic", "photo-realistic",
        "hybrid simulation", "splat + carla", "closed-loop render",
    ],
    "2.5 车辆动力学仿真": [
        "differentiable sim", "differentiable physics", "pinn", "physics-informed",
        "reduced order", "reduced-order", "model order reduction", "surrogate model",
        "model-structured", "sindy", "gpu-parallel", "multibody",
        "chrono", "vehicle dynamics", "tire model", "suspension", "powertrain",
    ],
}
SCENE_FALLBACK = "2.6 其他场景、交通与地图工具"
SCENE_FORCE: Dict[str, str] = {}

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

# 「1.1 SIL 平台」下一级：闭环框架 / 座舱虚拟化 / 虚拟 ECU
SIL_SUB: Dict[str, List[str]] = {
    "1.1.2 座舱虚拟化": [
        "aaos", "aosp", "android", "cuttlefish", "vhal", "cockpit", "ivi", "座舱",
        "megler", "apksim", "waydroid", "protopie", "remotivelabs", "remotive",
    ],
    "1.1.1 SIL 闭环框架": [
        "sil-kit", "silkit", "sil kit", "vda-sil", "xilenv", "cosim", "co-simulation",
        "联合仿真", "rslcpp", "hsil", "veos", "sil-backend", "sil-platform", "sil platform",
        "sil-wheel", "omniverse-sil", "scenario_runner", "synchron", "dse",
    ],
    "1.1.3 虚拟 ECU": [
        "vecu", "v-ecu", "virtual ecu", "ecu virtualization", "virtualization",
        "renode", "qemu", "qbox", "systemc", "simics", "vcml", "ocx", "pyvp", "gvsoc",
        "vpsim", "or1k", "avp64", "virtual platform", "instruction set simulator", "level4",
    ],
}
SIL_FALLBACK = "1.1.4 其他 SIL 工具"
SIL_FORCE: Dict[str, str] = {}

# 某组内部再分二级子类的统一登记：组名 -> (子类规则, 兜底子类, 依据文档)
SUB_GROUPS: Dict[str, Tuple[Dict[str, List[str]], str, str]] = {
    SDV_CAT: (SDV_SUB, SDV_FALLBACK, "《SDV平台软件综述》章节"),
    SIM_CAT: (SIM_SUB, SIM_FALLBACK, "《基于VECU的SIL开发综述》《HIL Farm》章节"),
    SDLC_CAT: (SDLC_SUB, SDLC_FALLBACK, "汽车软件生命周期管理分工"),
    "1. 算法": (ROBO_ALGO_SUB, ROBO_ALGO_FALLBACK, "《机器人应用综述》第 1 章"),
    "3. 场景仿真": (ROBO_SIM_SUB, ROBO_SIM_FALLBACK, "《机器人应用综述》第 3 章"),
    "4. 数据闭环": (ROBO_DATA_SUB, ROBO_DATA_FALLBACK, "《机器人应用综述》第 4 章"),
    SCENE_CAT: (SCENE_SUB, SCENE_FALLBACK, "仿真范式（传统 / 生成式 / 传感器模型 / 混合 / 动力学）"),
    TEST_CAT: (TEST_SUB, TEST_FALLBACK, "验证环节（测试框架 / 功能安全 / 数据采集）"),
    "1.1 SIL 平台": (SIL_SUB, SIL_FALLBACK, "SIL 闭环框架 / 座舱虚拟化 / 虚拟 ECU"),
}
SUB_FORCE: Dict[str, Dict[str, str]] = {
    SDV_CAT: SDV_FORCE,
    SIM_CAT: SIM_FORCE,
    SDLC_CAT: SDLC_FORCE,
    "1. 算法": {},
    "3. 场景仿真": {},
    "4. 数据闭环": {},
    SCENE_CAT: SCENE_FORCE,
    TEST_CAT: TEST_FORCE,
    "1.1 SIL 平台": SIL_FORCE,
}

# 按仓库名强制归入指定汽车主分类（优先级高于所有关键词匹配，避免被前序组抢先命中）
AUTO_FORCE: Dict[str, str] = {}

# 关键词会误伤时，按仓库名精确排除（这些仓库不归入汽车/机器人，落回 forks 索引）
EXCLUDE_AUTO: set = set()

# 机器人域判定关键词（沿用原 4 组关键词合并，保证域边界不变）
ROBO_DOMAIN: List[str] = [
    "ros", "ros2", "rclpy", "rclcpp", "micro-ros", "micro_ros", "nav2", "moveit", "gazebo",
    "controller", "wbc", "kinematic", "mujoco", "isaac", "pinocchio", "orocos", "orogen",
    "whole body", "trajectory", "robot arm", "manipulat", "teleop", "urdf", "quadruped",
    "piccolo", "robot", "robotics", "ros package", "rock framework",
    "cuda", "gpu", "runai", "tensorrt", "onnx", "vla", "lerobot", "diffusion policy",
]

# 「机器人」组按《机器人应用综述》章节组织，顺序即优先级（具体→宽泛）
ROBOTICS: Dict[str, List[str]] = {
    "5. 机器人功能安全": [
        "functional safety", "safety-critical", "iso 13482", "iso 13849", "iso 10218",
        "halos-outside-in-safety", "robot safety", "safety standard",
    ],
    "7. 机器人电机": [
        "motor control", "servo motor", "brushless", "bldc", "dynamixel", "robotis",
        "odrive", "actuator", "motor driver", "joint motor", "servo drive",
    ],
    "6. 机器人控制器": [
        "controller", "ros2_control", "ros2-control", "whole body", "whole-body", "wbc",
        "mpc", "kinematic", "trajectory", "impedance", "cartesian", "planner", "planning",
        "control library", "control-lib", "dlqr", "lqr", "pid controller", "ros_control",
    ],
    "4. 数据闭环": [
        "dataset", "annotation", "deepen-grade", "argus", "rerun", "mcap", "rosbag",
        "data flywheel", "data-flywheel", "data collection", "data pipeline",
        "isaaccapture", "capture", "teleop", "lerobot", "robomimic", "recording",
        "replay", "logging", "labeling", "labelling", "data loader", "bag",
    ],
    "3. 场景仿真": [
        "simulation", "simulator", "gazebo", "isaac", "mujoco", "genesis", "maniskill",
        "robosuite", "gym", "cloisim", "bullet3", "drake", "openrave", "igibson",
        "pybullet", "renderer", "rendering", "lidar", "sensor sim", "world model",
        "world-model", "sim2real", "sim-to-real", "sim", "arena", "benchmark",
        "cosmos", "motrixsim", "engineai_robot_simulation_runtime",
    ],
    "2. 机器人动力学仿真": [
        "newton physics", "pinocchio", "rigid body", "multibody", "dynamics toolkit",
        "dynamic animation", "robot dynamics", "simbody", "physics engine",
        "sph", "physics backends", "multi-physics", "agx", "dart",
    ],
    "1. 算法": [
        "ros", "rclpy", "rclcpp", "nav2", "moveit", "piccolo", "robot", "cuda", "gpu",
        "runai", "tensorrt", "onnx", "vla", "diffusion", "orocos", "orogen", "urdf",
        "quadruped", "manipulat", "ethercat", "xenomai", "rt-linux", "realtime",
        "real-time", "dora", "agent", "behavior", "slam", "localization", "perception",
        "grasp", "embodied", "ai", "learning", "rl", "llm", "skill", "framework",
        "middleware", "systemd",
    ],
}
ROBO_FORCE: Dict[str, str] = {
    # 关键词易误伤，按仓库名精确归位
    "bluechi": "1. 算法",
    "cruise_control": "6. 机器人控制器",
    "safe_drive": "1. 算法",
    "spot_ros2": "1. 算法",
    "warp": "2. 机器人动力学仿真",
}


# 其余仓库（大多数是 fork）的主题分组，顺序即优先级
FORKS: Dict[str, List[str]] = {
    "车载生态、SDV 与 V2X": [
        "v2x", "sdv", "kuksa", "carma", "automotive", "autodrive", "autonomous driving", "vehicle",
        "matsim", "adore", "openads", "adas", "ecu", "canopen", "traffic", "intersection", "platooning",
        "apollo", "caros", "cybertron", "scenario", "opendrive", "autoware", "carla", "sumo", "co-sim",
        "driving", "bev", "hmi", "navigation", "inertial", "localization", "odometry",
    ],
    "仿真、渲染与 3D": [
        "simul", "simulator", "unreal", "ue4", "ue5", "unity", "blender", "vulkan", "render", "gaussian",
        "3d", "mesh", "chrono", "physics", "gazebo", "fmu", "fmi", "animation", "raytracing", "ray tracing",
        "splatting", "opengl", "shader", "texture", "systemc", "virtual platform", "game", "d3d",
        "directx", "digital twin", "modelica",
    ],
    "AI、LLM 与智能体": [
        "llm", "agent", "claude", "gpt", "mcp", "vlm", "rag", "transformer", "diffusion", "langchain",
        "openai", "copilot", "prompt", "inference", "embedding", "finetun", "lora", "ollama", "chat",
        "neural", "knowledge graph", "skill", "maxkb", "flowise",
    ],
    "嵌入式、内核与虚拟化": [
        "linux", "kernel", "zephyr", "riscv", "qemu", "rtos", "firmware", "driver", "android", "bsp",
        "mcu", "embedded", "hal", "bootloader", "uboot", "yocto", "virtualization", "hypervisor", "uefi",
        "nvdla", "npu", "fpga", "soc", "openocd",
    ],
    "通信与网络": [
        "network", "protocol", "socket", "ethernet", "wifi", "bluetooth", "nanomsg", "zenoh", "dds",
        "someip", "signal analysis", "gnu radio", "modem", "5g", "lte", "transport",
    ],
    "云原生、数据与基础设施": [
        "docker", "k8s", "kubernetes", "cloud", "grpc", "server", "telemetry", "database", "redis",
        "kafka", "helm", "terraform", "prometheus", "grafana", "microservice", "mqtt", "backend",
        "storage", "distributed", "cluster", "pipeline",
    ],
    "编程语言与基础库": [
        "library", "lib", "sdk", "cpp", "python", "rust", "java", "typescript", "golang", "runtime",
        "compiler", "parser", "binding", "header-only", "framework", "toolkit", "template library",
    ],
    "数学、算法与建模": [
        "math", "numeric", "solver", "optimization", "modeling", "kalman", "geometry", "dsp",
        "estimation", "regression", "statistic", "matrix", "linear algebra", "signal processing",
    ],
    "前端、应用与工具链": [
        "app", "cli", "editor", "extension", "plugin", "ui", "web", "frontend",
        "template", "generator", "studio", "vscode", "dashboard", "visualiz", "suite", "tools", "tool",
        "gui", "electron",
    ],
    "教程、数据集与学习资料": [
        "awesome", "tutorial", "course", "book", "dataset", "docs", "examples", "samples", "paper",
        "learning", "guide", "reference", "challenge", "cheatsheet", "notes", "handbook", "lecture",
        "workshop", "benchmark",
    ],
}


def _merge(rules: Dict[str, List[str]], extra: Dict[str, List[str]]) -> None:
    for group, tokens in (extra or {}).items():
        cur = rules.setdefault(group, [])
        for tok in tokens:
            t = (tok or "").lower().strip()
            if t and t not in cur:
                cur.append(t)


def apply_overrides() -> None:
    """合并 scripts/keyword_overrides.json 里的增量关键词与强制归类。"""
    if not os.path.exists(OVERRIDES_PATH):
        return
    with open(OVERRIDES_PATH, encoding="utf-8") as fh:
        data = json.load(fh)
    _merge(AUTOMOTIVE, data.get("automotive", {}))
    _merge(ROBOTICS, data.get("robotics", {}))
    _merge(FORKS, data.get("forks", {}))
    _merge(SDV_SUB, data.get("sdv_sub", {}))
    _merge(SIM_SUB, data.get("sim_sub", {}))
    _merge(SDLC_SUB, data.get("sdlc_sub", {}))
    for name, sub in (data.get("sdv_force") or {}).items():
        SDV_FORCE[(name or "").lower()] = sub
    for name, sub in (data.get("sim_force") or {}).items():
        SIM_FORCE[(name or "").lower()] = sub
    for name, sub in (data.get("sdlc_force") or {}).items():
        SDLC_FORCE[(name or "").lower()] = sub
    for name, sub in (data.get("scene_force") or {}).items():
        SCENE_FORCE[(name or "").lower()] = sub
    for name, sub in (data.get("test_force") or {}).items():
        TEST_FORCE[(name or "").lower()] = sub
    for name, sub in (data.get("sil_force") or {}).items():
        SIL_FORCE[(name or "").lower()] = sub
    for name, cat in (data.get("automotive_force") or {}).items():
        AUTO_FORCE[(name or "").lower()] = cat
    for name, cat in (data.get("robotics_force") or {}).items():
        ROBO_FORCE[(name or "").lower()] = cat
    for name in data.get("exclude_auto") or []:
        EXCLUDE_AUTO.add((name or "").lower())


def api_get(url: str) -> List[dict]:
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("User-Agent", "profile-index-builder")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def fetch_repos() -> List[dict]:
    repos: List[dict] = []
    page = 1
    while page <= 100:
        batch = api_get(
            f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner&sort=updated"
        )
        if not batch:
            break
        repos.extend(r for r in batch if not r.get("private"))
        page += 1
    # 分页按 updated 排序时同一仓库可能落在两页边界上，按名字去重避免索引里出现重复行
    seen: Dict[str, dict] = {}
    for r in repos:
        seen.setdefault((r.get("name") or "").lower(), r)
    return list(seen.values())


def haystack(repo: dict) -> str:
    return " ".join(
        [repo.get("name") or "", repo.get("description") or "", " ".join(repo.get("topics") or [])]
    ).lower()


def _hit_one(text: str, t: str) -> bool:
    if len(t) <= 5:
        return re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", text) is not None
    return t in text


def hit(text: str, token: str) -> bool:
    t = token.lower().strip()
    if not t:
        return False
    return _hit_one(text, t) or _hit_one(text, t + "s")


def match_cat(repo: dict, rules: Dict[str, List[str]]) -> Optional[str]:
    text = haystack(repo)
    for cat, tokens in rules.items():
        if any(hit(text, tok) for tok in tokens):
            return cat
    return None


def sub_of(repo: dict, cat: str) -> str:
    """返回某仓库在指定组内的二级子类。"""
    rules, fallback, _doc = SUB_GROUPS[cat]
    forced = SUB_FORCE[cat].get((repo.get("name") or "").lower())
    if forced:
        return forced
    text = haystack(repo)
    for sub, tokens in rules.items():
        if any(hit(text, tok) for tok in tokens):
            return sub
    return fallback


def classify_all(repos: List[dict]) -> Dict[str, Tuple[str, str]]:
    """name -> (domain, category)，汽车优先，一个仓库只出现一次。"""
    out: Dict[str, Tuple[str, str]] = {}
    for r in repos:
        name = (r.get("name") or "").lower()
        if name in AUTO_FORCE:
            out[r["name"]] = ("auto", AUTO_FORCE[name])
            continue
        if name in SDLC_FORCE:
            out[r["name"]] = ("auto", SDLC_CAT)
            continue
        if name in SDV_FORCE:
            out[r["name"]] = ("auto", SDV_CAT)
            continue
        if name in SIM_FORCE:
            out[r["name"]] = ("auto", SIM_CAT)
            continue
        if name in EXCLUDE_AUTO:
            continue
        cat = match_cat(r, AUTOMOTIVE)
        if cat:
            out[r["name"]] = ("auto", cat)
            continue
        # 机器人域边界沿用 ROBO_DOMAIN（保持数量稳定），内部按《机器人应用综述》分章
        if name in ROBO_FORCE:
            out[r["name"]] = ("robo", ROBO_FORCE[name])
            continue
        text = haystack(r)
        if any(hit(text, tok) for tok in ROBO_DOMAIN):
            cat = match_cat(r, ROBOTICS) or "1. 算法"
            out[r["name"]] = ("robo", cat)
    return out


def clean_desc(repo: dict, limit: int = 120) -> str:
    desc = (repo.get("description") or "").replace("\n", " ").replace("|", "\\|").strip()
    if not desc:
        desc = "—"
    return desc if len(desc) <= limit else desc[: limit - 1].rstrip() + "…"


def link(repo: dict) -> str:
    return f"[{repo.get('name') or ''}]({repo.get('html_url') or ''})" + (" ⑂" if repo.get("fork") else "")


def write(path: str, lines: List[str]) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines).rstrip() + "\n")


def repo_table(items: List[dict], limit: int = 120) -> List[str]:
    if not items:
        return ["_暂无_"]
    lines = ["| 仓库 / Repo | 说明 |", "| --- | --- |"]
    lines += [f"| {link(r)} | {clean_desc(r, limit)} |" for r in items]
    return lines


def _sub_order(cat: str):
    m = re.match(r"^(\d+)(?:\.(\d+))?(?:\.(\d+))?", cat)
    if not m:
        return (1, 0, 0, 0)
    return (0, int(m.group(1)), int(m.group(2) or 0), int(m.group(3) or 0))


def sub_buckets(items: List[dict], cat: str) -> Dict[str, List[dict]]:
    rules, fallback, _doc = SUB_GROUPS[cat]
    # 按章节编号正序展示（新增子类不用插到字典中间），兜底项放最后
    subs: Dict[str, List[dict]] = {s: [] for s in sorted(rules, key=_sub_order)}
    subs[fallback] = []
    for r in items:
        subs[sub_of(r, cat)].append(r)
    return subs


def build_domain(name: str, title: str, rules: Dict[str, List[str]], repos: List[dict],
                 assigned: Dict[str, Tuple[str, str]], domain: str) -> int:
    # 展示按章节编号正序（无编号的保持原插入顺序），匹配优先级仍由 rules 插入顺序决定
    pos = {cat: i for i, cat in enumerate(rules)}
    def _order(cat: str):
        head = cat.split(".", 1)[0]
        return (0, int(head), pos[cat]) if head.isdigit() else (1, 0, pos[cat])
    cats = sorted(rules, key=_order)
    buckets: Dict[str, List[dict]] = {cat: [] for cat in cats}
    for r in repos:
        info = assigned.get(r["name"])
        if info and info[0] == domain:
            buckets[info[1]].append(r)
    total = sum(len(v) for v in buckets.values())
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines = [
        f"# {title}",
        "",
        "> 由 `scripts/build_index.py` 自动生成（按仓库名 / 描述 / topics 关键词归类），请勿手工编辑。",
        f"> 收录 {total} 个公开仓库，其中 fork 以 ⑂ 标记。上次更新：{stamp}",
        "",
        "[← 返回主页 / Back to profile](../README.md)",
        "",
    ]
    for cat, items in buckets.items():
        items.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))
        lines += [f"## {cat}（{len(items)}）", ""]
        if cat in SUB_GROUPS:
            subs = sub_buckets(items, cat)
            doc = SUB_GROUPS[cat][2]
            lines += [f"| 子类（按{doc}） | 数量 |", "| --- | --- |"]
            lines += [f"| {s} | {len(v)} |" for s, v in subs.items()]
            lines.append("")
            for s, v in subs.items():
                v.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))
                lines += [f"### {s}（{len(v)}）", ""]
                if s in SUB_GROUPS:  # 三级子类（1.1 SIL 平台）
                    subs2 = sub_buckets(v, s)
                    lines += ["| 子类 | 数量 |", "| --- | --- |"]
                    lines += [f"| {s2} | {len(v2)} |" for s2, v2 in subs2.items()]
                    lines.append("")
                    for s2, v2 in subs2.items():
                        v2.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))
                        lines += [f"#### {s2}（{len(v2)}）", ""]
                        lines += repo_table(v2)
                        lines.append("")
                    continue
                lines += repo_table(v)
                lines.append("")
            continue
        lines += repo_table(items)
        lines.append("")
    write(os.path.join(OUT_DIR, f"{name}.md"), lines)
    return total


def fork_category(repo: dict) -> str:
    text = haystack(repo)
    for cat, tokens in FORKS.items():
        if any(hit(text, tok) for tok in tokens):
            return cat
    return "其他 / 未分类"


def build_forks(repos: List[dict], assigned: Dict[str, Tuple[str, str]]) -> int:
    unmatched = [r for r in repos if r["name"] not in assigned]
    buckets: Dict[str, List[dict]] = {cat: [] for cat in FORKS}
    buckets["其他 / 未分类"] = []
    for r in unmatched:
        buckets[fork_category(r)].append(r)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    n_fork = sum(1 for r in unmatched if r.get("fork"))
    lines = [
        "# 其余仓库分类索引 / Others (mostly forks)",
        "",
        "> 由 `scripts/build_index.py` 自动生成，请勿手工编辑。",
        f"> 收录 {len(unmatched)} 个未进入汽车 / 机器人索引的公开仓库（其中 {n_fork} 个为 fork，⑂ 标记），按仓库名 / 描述 / topics 关键词分为 {len(FORKS)} 组。上次更新：{stamp}",
        "",
        "[← 返回主页 / Back to profile](../README.md)",
        "",
        "| 分组 | 数量 |",
        "| --- | --- |",
    ]
    lines += [f"| {cat} | {len(items)} |" for cat, items in buckets.items()]
    lines.append("")
    for cat, items in buckets.items():
        items.sort(key=lambda r: (r.get("name") or "").lower())
        lines += [f"## {cat}（{len(items)}）", ""]
        if items:
            lines += [f"- {link(r)} — {clean_desc(r, 100)}" for r in items]
        else:
            lines.append("_暂无_")
        lines.append("")
    write(os.path.join(OUT_DIR, "forks.md"), lines)
    return len(unmatched)


def main() -> None:
    apply_overrides()
    repos = fetch_repos()
    assigned = classify_all(repos)
    n_auto = build_domain("automotive", "汽车相关仓库索引 / Automotive index", AUTOMOTIVE, repos, assigned, "auto")
    n_robo = build_domain("robotics", "机器人相关仓库索引 / Robotics index", ROBOTICS, repos, assigned, "robo")
    n_forks = build_forks(repos, assigned)
    print(f"repos={len(repos)} automotive={n_auto} robotics={n_robo} forks={n_forks}")


if __name__ == "__main__":
    main()
