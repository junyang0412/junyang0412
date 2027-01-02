#!/usr/bin/env python3
"""一次性改造：1.1 SIL 平台加三级子类（1.1.1 SIL 闭环框架 / 1.1.2 座舱虚拟化 / 1.1.3 虚拟 ECU），
并同步 README 1.1 的分组。幂等：已打补丁则跳过。"""
from __future__ import annotations

import collections
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "scripts", "build_index.py")
README = os.path.join(ROOT, "README.md")

SIL_BLOCK = '''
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
'''

HEAD = "#### 1.1 SIL 平台 / Software-in-the-loop platforms"
NEXT = "#### 1.2 HIL 平台 / Hardware-in-the-loop platforms"
INTRO = "> 本节再分三级：1.1.1 SIL 闭环框架（SIL Kit / OpenXilEnv / DSE / 联合仿真客户端）、1.1.2 座舱虚拟化（AAOS / AOSP / Cuttlefish / VHAL 系）、1.1.3 虚拟 ECU（vECU、Renode / QEMU 虚拟平台、SystemC 模型）；完整分级清单见 [汽车索引 · 仿真与 SIL/HIL 平台](index/automotive.md)。"

EN = {
    "1.1.1 SIL 闭环框架": "SIL closed-loop frameworks",
    "1.1.2 座舱虚拟化": "Cockpit virtualization (AAOS)",
    "1.1.3 虚拟 ECU": "Virtual ECU",
    "1.1.4 其他 SIL 工具": "Other SIL tooling",
}

AAOS_ROWS = [
    "| [docker-android](https://github.com/junyang0412/docker-android) ⑂ | 把 Android 跑在 Docker 里（noVNC 远程桌面 + 录屏），是 CI 里做座舱 UI 自动化的常用底座 | Android in Docker with noVNC and video recording |",
    "| [cuttlefish-wearables](https://github.com/junyang0412/cuttlefish-wearables) ⑂ | Cuttlefish（Android 虚拟设备）在 macOS 与可穿戴设备上的补丁与工具 | Patches and tools for running Android Cuttlefish on macOS and wearables |",
    "| [sil-kit-android-bridge](https://github.com/junyang0412/sil-kit-android-bridge) ⑂ | 把 SIL Kit 网络接到 Android Cuttlefish API 上，让座舱侧应用参与 SIL 闭环 | Connect SIL Kit networks to the Android Cuttlefish APIs |",
]


def patch_build() -> None:
    src = open(BUILD, encoding="utf-8").read()
    if "SIL_SUB: Dict[str, List[str]]" in src:
        print("build_index.py 已含 SIL_SUB，跳过")
        return

    a1 = "TEST_FORCE: Dict[str, str] = {}\n"
    assert a1 in src, "TEST_FORCE 锚点缺失"
    src = src.replace(a1, a1 + SIL_BLOCK, 1)

    a2 = '    TEST_CAT: (TEST_SUB, TEST_FALLBACK, "验证环节（测试框架 / 功能安全 / 数据采集）"),\n}\n'
    assert a2 in src, "SUB_GROUPS 尾部锚点缺失"
    src = src.replace(a2, a2[:-2] + '    "1.1 SIL 平台": (SIL_SUB, SIL_FALLBACK, "SIL 闭环框架 / 座舱虚拟化 / 虚拟 ECU"),\n}\n', 1)

    a3 = "    TEST_CAT: TEST_FORCE,\n}\n"
    assert a3 in src, "SUB_FORCE 尾部锚点缺失"
    src = src.replace(a3, a3[:-2] + '    "1.1 SIL 平台": SIL_FORCE,\n}\n', 1)

    a4 = '    for name, sub in (data.get("test_force") or {}).items():\n        TEST_FORCE[(name or "").lower()] = sub\n'
    assert a4 in src, "apply_overrides 锚点缺失"
    src = src.replace(a4, a4 + '    for name, sub in (data.get("sil_force") or {}).items():\n        SIL_FORCE[(name or "").lower()] = sub\n', 1)

    old_order = '    m = re.match(r"^(\\d+)(?:\\.(\\d+))?", cat)\n    if not m:\n        return (1, 0, 0)\n    return (0, int(m.group(1)), int(m.group(2) or 0))'
    new_order = '    m = re.match(r"^(\\d+)(?:\\.(\\d+))?(?:\\.(\\d+))?", cat)\n    if not m:\n        return (1, 0, 0, 0)\n    return (0, int(m.group(1)), int(m.group(2) or 0), int(m.group(3) or 0))'
    assert old_order in src, "_sub_order 锚点缺失"
    src = src.replace(old_order, new_order, 1)

    old_render = (
        "            for s, v in subs.items():\n"
        '                v.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))\n'
        '                lines += [f"### {s}（{len(v)}）", ""]\n'
        "                lines += repo_table(v)\n"
        '                lines.append("")\n'
        "            continue\n"
    )
    new_render = (
        "            for s, v in subs.items():\n"
        '                v.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))\n'
        '                lines += [f"### {s}（{len(v)}）", ""]\n'
        "                if s in SUB_GROUPS:  # 三级子类（1.1 SIL 平台）\n"
        "                    subs2 = sub_buckets(v, s)\n"
        '                    lines += ["| 子类 | 数量 |", "| --- | --- |"]\n'
        '                    lines += [f"| {s2} | {len(v2)} |" for s2, v2 in subs2.items()]\n'
        '                    lines.append("")\n'
        "                    for s2, v2 in subs2.items():\n"
        '                        v2.sort(key=lambda r: (r.get("fork", False), (r.get("name") or "").lower()))\n'
        '                        lines += [f"#### {s2}（{len(v2)}）", ""]\n'
        "                        lines += repo_table(v2)\n"
        '                        lines.append("")\n'
        "                    continue\n"
        "                lines += repo_table(v)\n"
        '                lines.append("")\n'
        "            continue\n"
    )
    assert old_render in src, "build_domain 渲染锚点缺失"
    src = src.replace(old_render, new_render, 1)

    open(BUILD, "w", encoding="utf-8").write(src)
    print("build_index.py 已打三级子类补丁")


def rebuild_readme(text: str) -> str:
    if "##### 1.1.1 SIL 闭环框架" in text:
        return text
    i = text.find(HEAD)
    j = text.find(NEXT)
    assert i > 0 and j > i, "1.1 章节定位失败"
    block = text[i:j]
    rows, notes = [], []
    for line in block.split("\n"):
        if line.startswith("| ["):
            rows.append(line)
        elif line.startswith(">"):
            notes.append(line)
    assert len(rows) >= 15, "1.1 行数异常"

    import build_index as b

    b.apply_overrides()
    buckets = collections.OrderedDict(
        (k, []) for k in ["1.1.1 SIL 闭环框架", "1.1.2 座舱虚拟化", "1.1.3 虚拟 ECU", "1.1.4 其他 SIL 工具"]
    )
    for line in rows:
        name = line.split("]")[0].replace("| [", "").strip()
        sub = b.sub_of({"name": name, "description": line, "topics": []}, "1.1 SIL 平台")
        buckets.setdefault(sub, []).append(line)
    buckets["1.1.2 座舱虚拟化"] = AAOS_ROWS + buckets["1.1.2 座舱虚拟化"]

    out = [HEAD, "", INTRO, ""]
    for key, items in buckets.items():
        if not items:
            continue
        out += [f"##### {key} / {EN.get(key, key)}", "", "| 仓库 / Repo | 说明（中） | Description (EN) |", "| --- | --- | --- |"]
        out += items
        out.append("")
    out += notes
    out += ["", ""]
    return text[:i] + "\n".join(out) + text[j:]


def apply(text: str) -> str:
    patch_build()
    return rebuild_readme(text)


if __name__ == "__main__":
    t = open(README, encoding="utf-8").read()
    n = apply(t)
    if n != t:
        open(README, "w", encoding="utf-8").write(n)
        print("README 1.1 已按三级子类重组")
