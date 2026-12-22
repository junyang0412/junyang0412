#!/usr/bin/env python3
"""按主题自动归类全部公开仓库，生成 index/automotive.md、index/robotics.md、index/forks.md。

用法：GH_USER=junyang0412 GITHUB_TOKEN=... python scripts/build_index.py
在 GitHub Actions 中由 .github/workflows/build-index.yml 调用，每周自动更新。

归类规则：关键词命中（仓库名 / 描述 / topics），汽车优先于机器人，命中即不重复。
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

AUTOMOTIVE: Dict[str, List[str]] = {
    "仿真与 SIL/HIL 平台": [
        "sim", "sil", "hil", "xil", "carla", "esmini", "veos", "carmaker", "cosim", "co-sim",
        "fmi", "fmi2", "openx", "autoware", "msight", "sodasim", "openroad", "sumo", "prescan",
        "vtd", "carsim", "scenario_runner", "testbench", "test bench",
    ],
    "场景生成与传感器仿真": [
        "scenario", "scena", "weather", "sensor", "synthetic", "synth", "digital twin",
        "traffic", "hd map", "map generation", "opendrive", "openscenario",
    ],
    "测试验证与数据记录": [
        "dssad", "sbt", "fuzz", "fault injection", "dspace", "mdf", "coverage", "testcase",
        "adas test", "test drive", "measurement",
    ],
    "中间件与电子电气架构": [
        "someip", "some/ip", "dds", "autosar", "ara::", "soa", "middleware", "edms", "ascet",
        "timpani", "tsn", "ethernet", "flexray", "idl2dds", "vsomeip", "iceoryx",
        "cyclonedds", "zenoh", "can bus", "lin bus", "sovd",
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


def hit(text: str, token: str) -> bool:
    t = token.lower().strip()
    if not t:
        return False
    if len(t) <= 5:
        return re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", text) is not None
    return t in text


def match_cat(repo: dict, rules: Dict[str, List[str]]) -> Optional[str]:
    text = haystack(repo)
    for cat, tokens in rules.items():
        if any(hit(text, tok) for tok in tokens):
            return cat
    return None


def classify_all(repos: List[dict]) -> Dict[str, Tuple[str, str]]:
    """name -> (domain, category)，汽车优先，一个仓库只出现一次。"""
    out: Dict[str, Tuple[str, str]] = {}
    for r in repos:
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
        if items:
            lines += ["| 仓库 / Repo | 说明 |", "| --- | --- |"]
            lines += [f"| {link(r)} | {clean_desc(r)} |" for r in items]
        else:
            lines.append("_暂无_")
        lines.append("")
    write(os.path.join(OUT_DIR, f"{name}.md"), lines)
    return total


def bucket_key(repo: dict) -> str:
    lang = repo.get("language")
    if lang:
        return lang
    ch = (repo.get("name") or "#")[0].upper()
    return ch if ch.isalnum() else "#"


def build_forks(repos: List[dict], assigned: Dict[str, Tuple[str, str]]) -> int:
    unmatched = [r for r in repos if r["name"] not in assigned]
    others = [r for r in unmatched if r.get("fork")]
    originals = [r for r in unmatched if not r.get("fork")]
    groups: Dict[str, List[dict]] = {}
    for r in others:
        groups.setdefault(bucket_key(r), []).append(r)
    # 语言优先按数量，字母桶按字母序排在后面
    languages = {r.get("language") for r in others if r.get("language")}
    lang_keys = sorted([k for k in groups if k in languages], key=lambda k: len(groups[k]), reverse=True)
    letter_keys = sorted([k for k in groups if k not in lang_keys])
    ordered = [(k, groups[k]) for k in lang_keys + letter_keys]
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines = [
        "# Fork 与参考仓库索引 / Forks & references",
        "",
        "> 由 `scripts/build_index.py` 自动生成，请勿手工编辑。",
        f"> 共收录 {len(unmatched)} 个未被汽车 / 机器人关键词命中的公开仓库：{len(others)} 个 fork（有主语言的按语言分组，其余按首字母分组）+ {len(originals)} 个原创仓库。上次更新：{stamp}",
        "",
        "[← 返回主页 / Back to profile](../README.md)",
        "",
    ]
    for key, items in ordered:
        items.sort(key=lambda r: (r.get("name") or "").lower())
        lines += [f"## {key}（{len(items)}）", ""]
        lines += [f"- {link(r)} — {clean_desc(r, 100)}" for r in items]
        lines.append("")
    if originals:
        originals.sort(key=lambda r: (r.get("name") or "").lower())
        lines += [f"## 原创仓库（未归类）（{len(originals)}）", ""]
        lines += [f"- {link(r)} — {clean_desc(r, 100)}" for r in originals]
        lines.append("")
    write(os.path.join(OUT_DIR, "forks.md"), lines)
    return len(unmatched)


def main() -> None:
    repos = fetch_repos()
    assigned = classify_all(repos)
    n_auto = build_domain("automotive", "汽车相关仓库索引 / Automotive index", AUTOMOTIVE, repos, assigned, "auto")
    n_robo = build_domain("robotics", "机器人相关仓库索引 / Robotics index", ROBOTICS, repos, assigned, "robo")
    n_forks = build_forks(repos, assigned)
    print(f"repos={len(repos)} automotive={n_auto} robotics={n_robo} forks={n_forks}")


if __name__ == "__main__":
    main()
