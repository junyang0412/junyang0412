#!/usr/bin/env python3
"""按主题自动归类全部公开仓库，生成 index/automotive.md、index/robotics.md、index/forks.md。

用法：GH_USER=junyang0412 GITHUB_TOKEN=... python scripts/build_index.py
在 GitHub Actions 中由 .github/workflows/build-index.yml 调用，每周自动更新。

归类规则：关键词命中（仓库名 / 描述 / topics），汽车优先于机器人，命中即不重复。
「SDV平台软件」组按《SDV平台软件综述》的章节再分二级子类，个别仓库用 SDV_FORCE 直接指定。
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
}

SDV_CAT = "SDV平台软件"

# 《SDV平台软件综述》的章节 → 二级子类，顺序即优先级，最后一个为兵底项
SDV_SUB: Dict[str, List[str]] = {
    "4.1 中间件 · 应用层接口": [
        "application-framework", "application framework", "vehicle api", "vehicle-api",
        "ara::", "mifsa", "vlapi", "vhal",
    ],
    "4.2 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）": [
        "someip", "some/ip", "dds", "autosar", "capi", "eliv", "idl2dds", "vsomeip",
        "cyclonedds", "iceoryx", "zenoh", "nanomq", "ros", "canopen",
    ],
    "4.3 中间件 · S-CORE 软件栈": [
        "s-core", "score project", "score verified", "eclipse score",
    ],
    "4.4 中间件 · 数据抽象层（KUKSA / VSS）": [
        "kuksa", "vss", "databroker", "vehicle signal",
    ],
    "4.5 中间件 · 运行时与编排": [
        "timpani", "edms", "leda", "yocto", "velocitas", "orchestrat", "runtime", "sysmgr",
        "ota", "container", "mobis", "blueprint", "pullpiri",
    ],
    "4.6 SDV 虚拟验证平台": [
        "taktflow", "v-drivetwin", "virtual ecu", "vecu", "hephaestus", "xverse", "x-verse",
        "sil", "hil", "simulat",
    ],
    "4.7 基于 AI 的 Dark Factory": [
        "attractor", "dark factory", "adlc", "software factory", "forge-c", "sw_fabric",
        "agentic", "strongdm",
    ],
    "4.8 Rust 生态与车规 Rust": [
        "rust", "bindgen", "bevy", "egui", "rune", "veecle", "tokio", "embassy", "robius", "ssam",
    ],
    "4.9 云端平台与 AI 编排": [
        "symphony", "adaptive-apps", "enclave", "ocx", "aep", "cloud", "telemetry", "fleet management",
    ],
    "4.10 SDV 项目与参考栈": [
        "sdv", "aaos", "horizon", "nexus", "agl", "automotive grade", "automotive-grade",
        "challenge", "hackathon", "demo", "reference", "sdv_lab", "racer", "landscape",
    ],
    "4.11 商用车 SDV 平台": [
        "vamus", "coretura", "traton", "commercial vehicle", "truck",
    ],
    "4.12 XaC · 一切都是代码": [
        "xac", "confugami", "metaconfigurator", "meta-config", "sphinx", "cyberllm", "docs-as-code",
    ],
    "4.13 自动测试软件": [
        "testrigor", "jelly", "testmanagement", "gtms", "test case", "testing", "tck",
    ],
    "4.14 MBSE 与建模": [
        "mbse", "ascet", "osate", "visure", "sysml", "model-based",
    ],
}
SDV_FALLBACK = "4.15 其他 SDV 资源"

# 综述明确提到的仓库 → 直接指定子类（键为小写仓库名）
SDV_FORCE: Dict[str, str] = {
    "aaos-sdv-demos": "4.10 SDV 项目与参考栈",
    "aaos-sdv-telemetry-simulator": "4.10 SDV 项目与参考栈",
    "horizon-sdv": "4.10 SDV 项目与参考栈",
    "nexus-sdv": "4.10 SDV 项目与参考栈",
    "proposed-buildingblocks": "4.10 SDV 项目与参考栈",
    "vehicle-api": "4.1 中间件 · 应用层接口",
    "application-framework": "4.1 中间件 · 应用层接口",
    "common-api-vhal": "4.2 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "lg-someip": "4.2 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "capi": "4.2 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "eliv-presentation": "4.2 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）",
    "s-core-poc": "4.3 中间件 · S-CORE 软件栈",
    "score": "4.3 中间件 · S-CORE 软件栈",
    "reference_integration": "4.3 中间件 · S-CORE 软件栈",
    "tooling": "4.3 中间件 · S-CORE 软件栈",
    "docs-as-code": "4.3 中间件 · S-CORE 软件栈",
    "score_virtualization": "4.3 中间件 · S-CORE 软件栈",
    "tck": "4.3 中间件 · S-CORE 软件栈",
    "s-core_bot": "4.3 中间件 · S-CORE 软件栈",
    "kuksa.val": "4.4 中间件 · 数据抽象层（KUKSA / VSS）",
    "kuksa-databroker": "4.4 中间件 · 数据抽象层（KUKSA / VSS）",
    "kuksa-can-provider": "4.4 中间件 · 数据抽象层（KUKSA / VSS）",
    "timpani": "4.5 中间件 · 运行时与编排",
    "edms-examples": "4.5 中间件 · 运行时与编排",
    "leda": "4.5 中间件 · 运行时与编排",
    "leda-example-applications": "4.5 中间件 · 运行时与编排",
    "eclipse-sdv-e2e-demo-blueprint": "4.5 中间件 · 运行时与编排",
    "taktflow-embedded-production": "4.6 SDV 虚拟验证平台",
    "taktflow-eclipsesdv-testing": "4.6 SDV 虚拟验证平台",
    "v-drivetwin-virtual-ecu-digital-twin-adas-software-in-the-loop-platform": "4.6 SDV 虚拟验证平台",
    "attractor": "4.7 基于 AI 的 Dark Factory",
    "attractor-software-factory": "4.7 基于 AI 的 Dark Factory",
    "adlc-discovery-tool": "4.7 基于 AI 的 Dark Factory",
    "forge-c": "4.7 基于 AI 的 Dark Factory",
    "rust-bindgen": "4.8 Rust 生态与车规 Rust",
    "egui": "4.8 Rust 生态与车规 Rust",
    "bevy": "4.8 Rust 生态与车规 Rust",
    "rune": "4.8 Rust 生态与车规 Rust",
    "veecle-os": "4.8 Rust 生态与车规 Rust",
    "uds_stack": "4.8 Rust 生态与车规 Rust",
    "adlt": "4.8 Rust 生态与车规 Rust",
    "bw-r-drivers-tc37x": "4.8 Rust 生态与车规 Rust",
    "ace": "4.8 Rust 生态与车规 Rust",
    "ssam": "4.8 Rust 生态与车规 Rust",
    "symphony": "4.9 云端平台与 AI 编排",
    "adaptive-apps": "4.9 云端平台与 AI 编排",
    "enclave": "4.9 云端平台与 AI 编排",
    "ocx-fiftyshades": "4.9 云端平台与 AI 编排",
    "cyberllm": "4.12 XaC · 一切都是代码",
    "ascet": "4.14 MBSE 与建模",
    "ascet-workflows-demo": "4.14 MBSE 与建模",
}

ROBOTICS: Dict[str, List[str]] = {
    "ROS 2 与智能体": [
        "ros", "ros2", "rclpy", "rclcpp", "micro-ros", "micro_ros", "nav2", "moveit", "gazebo",
    ],
    "运动控制": [
        "controller", "wbc", "kinematic", "mujoco", "isaac", "pinocchio", "orocos", "orogen",
        "whole body", "trajectory", "robot arm", "manipulat", "teleop", "urdf", "quadruped",
    ],
    "机器人软件框架": [
        "piccolo", "robot", "robotics", "ros package", "rock framework",
    ],
    "AI 与边缘基础设施": [
        "cuda", "gpu", "runai", "tensorrt", "onnx", "vla", "lerobot", "diffusion policy",
    ],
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
        "app", "cli", "editor", "extension", "plugin", "tools", "tool", "ui", "web", "frontend",
        "template", "generator", "desktop", "studio", "vscode", "dashboard", "visualiz", "suite",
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
    for name, sub in (data.get("sdv_force") or {}).items():
        SDV_FORCE[(name or "").lower()] = sub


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
    return repos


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


def sdv_sub(repo: dict) -> str:
    forced = SDV_FORCE.get((repo.get("name") or "").lower())
    if forced:
        return forced
    text = haystack(repo)
    for sub, tokens in SDV_SUB.items():
        if any(hit(text, tok) for tok in tokens):
            return sub
    return SDV_FALLBACK


def classify_all(repos: List[dict]) -> Dict[str, Tuple[str, str]]:
    """name -> (domain, category)，汽车优先，一个仓库只出现一次。"""
    out: Dict[str, Tuple[str, str]] = {}
    for r in repos:
        if (r.get("name") or "").lower() in SDV_FORCE:
            out[r["name"]] = ("auto", SDV_CAT)
            continue
        cat = match_cat(r, AUTOMOTIVE)
        if cat:
            out[r["name"]] = ("auto", cat)
            continue
        cat = match_cat(r, ROBOTICS)
        if cat:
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


def sub_buckets(items: List[dict]) -> Dict[str, List[dict]]:
    subs: Dict[str, List[dict]] = {s: [] for s in SDV_SUB}
    subs[SDV_FALLBACK] = []
    for r in items:
        subs[sdv_sub(r)].append(r)
    return subs


def build_domain(name: str, title: str, rules: Dict[str, List[str]], repos: List[dict],
                 assigned: Dict[str, Tuple[str, str]], domain: str) -> int:
    buckets: Dict[str, List[dict]] = {cat: [] for cat in rules}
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
        if cat == SDV_CAT:
            subs = sub_buckets(items)
            lines += ["| 子类（按《SDV平台软件综述》章节） | 数量 |", "| --- | --- |"]
            lines += [f"| {s} | {len(v)} |" for s, v in subs.items()]
            lines.append("")
            for s, v in subs.items():
                v.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))
                lines += [f"### {s}（{len(v)}）", ""]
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
