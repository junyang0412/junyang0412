#!/usr/bin/env python3
"""按主题自动归类全部公开仓库，生成 index/automotive.md、index/robotics.md、index/forks.md。

用法：GH_USER=junyang0412 python scripts/build_index.py
在 GitHub Actions 中由 .github/workflows/build-index.yml 调用，每周自动更新。
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from typing import Dict, Iterable, List, Optional

USER = os.environ.get("GH_USER", "junyang0412")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "index")

AUTOMOTIVE: Dict[str, List[str]] = {
    "仿真与 SIL/HIL 平台": [
        "sim", "sil", "hil", "xil", "carla", "esmini", "veos", "carmaker", "cosim", "co-sim",
        "fmi", "fmi2", "openx", "autoware", "msight", "sodasim", "openroad", "unreal", "ue4",
        "sumo", "prescan", "vtd", "carsim", "scenario_runner",
    ],
    "场景生成与传感器仿真": [
        "scenario", "scena", "weather", "rain", "fog", "sensor", "synthetic", "synth",
        "digital twin", "traffic flow", "world sim", "map generation", "hd map", "opendrive",
        "openscenario",
    ],
    "测试验证与数据记录": [
        "test", "testing", "sbt", "fuzz", "dssad", "coverage", "validation", "verify",
        "record", "recorder", "mdf", "fault injection", "dspace",
    ],
    "中间件与电子电气架构": [
        "someip", "some/ip", "dds", "autosar", "ara::", "soa", "middleware", "edms", "ascet",
        "timpani", "tsn", "ethernet", "flexray", "idl2dds",
        "vsomeip", "iceoryx", "cyclonedds", "zenoh",
    ],
    "标准与工具链": [
        "asam", "ods", "mcd", "a2l", "infofile", "ipg", "matlab", "simulink", "kalman",
        "modelica", "ecu", "calibration", "xcp", "uds", "doip",
    ],
    "感知与融合": [
        "fusion", "perception", "detection", "yolo", "camera", "lidar", "radar", "tracking",
        "point cloud", "pointcloud", "bev",
    ],
    "出行应用原型": [
        "mobil", "ride", "fleet", "sharing", "driver app", "charging", "navigation app",
    ],
}

ROBOTICS: Dict[str, List[str]] = {
    "ROS 2 与智能体": [
        "ros", "ros2", "rclpy", "rclcpp", "micro-ros", "nav2", "moveit", "gazebo",
        "agent", "llm", "vlm", "mcp",
    ],
    "运动控制": [
        "control", "controller", "wbc", "kinematic", "dynamic", "mujoco", "isaac",
        "pinocchio", "orocos", "orogen", "rock", "whole body", "trajectory",
    ],
    "机器人软件框架": [
        "piccolo", "robot", "robotics", "framework", "sdk", "urdf", "teleop", "manipulat",
    ],
    "AI 与边缘基础设施": [
        "cuda", "gpu", "runai", "kubernetes", "k8s", "docker", "edge", "tensorrt", "onnx",
        "vla", "lerobot", "diffusion policy", "inference",
    ],
}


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
    parts = [
        repo.get("name") or "",
        repo.get("description") or "",
        " ".join(repo.get("topics") or []),
    ]
    return " ".join(parts).lower()


def hit(text: str, token: str) -> bool:
    t = token.lower().strip()
    if not t:
        return False
    if len(t) <= 5:
        return re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", text) is not None
    return t in text


def classify(repo: dict, rules: Dict[str, List[str]]) -> Optional[str]:
    text = haystack(repo)
    for cat, tokens in rules.items():
        if any(hit(text, tok) for tok in tokens):
            return cat
    return None


def clean_desc(repo: dict, limit: int = 120) -> str:
    desc = (repo.get("description") or "").replace("\n", " ").replace("|", "\\|").strip()
    if not desc:
        desc = "—"
    return desc if len(desc) <= limit else desc[: limit - 1].rstrip() + "…"


def link(repo: dict) -> str:
    name = repo.get("name") or ""
    url = repo.get("html_url") or ""
    return f"[{name}]({url})" + (" ⑂" if repo.get("fork") else "")


def table(entries: Iterable[dict]) -> str:
    rows = ["| 仓库 / Repo | 语言 | 说明 |", "| --- | --- | --- |"]
    for r in entries:
        rows.append(f"| {link(r)} | {r.get('language') or '—'} | {clean_desc(r)} |")
    return "\n".join(rows)


def write(path: str, lines: List[str]) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines).rstrip() + "\n")


def build_domain(name: str, title: str, rules: Dict[str, List[str]], repos: List[dict]) -> int:
    buckets: Dict[str, List[dict]] = {cat: [] for cat in rules}
    for r in repos:
        cat = classify(r, rules)
        if cat:
            buckets[cat].append(r)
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
        lines += [table(items) if items else "_暂无_", ""]
    write(os.path.join(OUT_DIR, f"{name}.md"), lines)
    return total


def build_forks(repos: List[dict], auto_names: set, robo_names: set) -> int:
    others = [r for r in repos if r.get("fork") and r.get("name") not in auto_names and r.get("name") not in robo_names]
    groups: Dict[str, List[dict]] = {}
    for r in others:
        groups.setdefault(r.get("language") or "未标注语言 / Unknown", []).append(r)
    ordered = sorted(groups.items(), key=lambda kv: len(kv[1]), reverse=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines = [
        "# Fork 与参考仓库索引 / Forks & references",
        "",
        "> 由 `scripts/build_index.py` 自动生成，请勿手工编辑。",
        f"> 收录 {len(others)} 个未被汽车 / 机器人关键词命中的 fork，按主语言分组。上次更新：{stamp}",
        "",
        "[← 返回主页 / Back to profile](../README.md)",
        "",
    ]
    for lang, items in ordered:
        items.sort(key=lambda r: (r.get("name") or "").lower())
        lines += [f"## {lang}（{len(items)}）", ""]
        for r in items:
            lines.append(f"- {link(r)} — {clean_desc(r, 100)}")
        lines.append("")
    write(os.path.join(OUT_DIR, "forks.md"), lines)
    return len(others)


def main() -> None:
    repos = fetch_repos()
    auto_names = {r["name"] for r in repos if classify(r, AUTOMOTIVE)}
    robo_names = {r["name"] for r in repos if classify(r, ROBOTICS) and r["name"] not in auto_names}
    n_auto = build_domain("automotive", "汽车相关仓库索引 / Automotive index", AUTOMOTIVE, repos)
    n_robo = build_domain("robotics", "机器人相关仓库索引 / Robotics index", ROBOTICS, repos)
    n_forks = build_forks(repos, auto_names, robo_names)
    print(f"repos={len(repos)} automotive={n_auto} robotics={n_robo} forks={n_forks}")


if __name__ == "__main__":
    main()
