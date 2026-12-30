#!/usr/bin/env python3
"""一次性迁移：把 ssam 从 4.11 Rust 生态挪到 4.6 中间件 · 车端运行时与编排（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

TARGET = "4.6 中间件 · 车端运行时与编排"
NAME = "ssam"

ROW = (
    "| [ssam](https://github.com/junyang0412/ssam) ⑂ | SSAM：面向 OCI 容器的快速启动与持续运行时完整性校验"
    "（现代摩比斯 Hyundai Mobis 开源） | Solution for fast execution of container-native apps and "
    "continuous runtime integrity verification |"
)
ANCHOR = "| [eclipse-sdv-e2e-demo-blueprint]("
UPSTREAM = (
    "> 上游参考：[mobis-oss/ssam](https://github.com/mobis-oss/ssam) — 现代摩比斯（Hyundai Mobis）开源，"
    "容器原生应用快速启动 + 运行时完整性校验；本页 ssam 即其 fork。"
)
EXTREF = "> 外部参考（本账号暂无对应仓库）：[Eclipse BlueChi]"


def patch_overrides() -> None:
    with open(KO, encoding="utf-8") as fh:
        data = json.load(fh, object_pairs_hook=collections.OrderedDict)
    force = data.setdefault("sdv_force", collections.OrderedDict())
    if force.get(NAME) == TARGET:
        return
    force[NAME] = TARGET
    with open(KO, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已把 ssam 固定到 4.6")


def patch_readme(text: str) -> str:
    if "| [ssam](https://github.com/junyang0412/ssam) ⑂ | SSAM" in text:
        return text

    # 1) 从 4.11 表里摘掉 ssam 行，并移走「容器 OCI」主题块
    kept: list[str] = []
    drop_oci = False
    for line in text.splitlines():
        if line.strip() == "**容器 OCI**":
            drop_oci = True
            continue
        if drop_oci:
            if line.strip() == "" or line.strip().startswith("- [mobis-oss/ssam]"):
                continue
            drop_oci = False
        if line.startswith("| [ssam](https://github.com/junyang0412/ssam)"):
            continue
        kept.append(line)
    text = "\n".join(kept) + "\n"

    # 2) 4.11 的「共 13 个」改成 12
    text = text.replace("> 索引里共 13 个，下面全列；", "> 索引里共 12 个，下面全列；", 1)

    # 3) 在 4.6 表末插 ssam 行，并在外部参考段落后再补一条上游说明
    out: list[str] = []
    for line in text.splitlines():
        out.append(line)
        if line.startswith(ANCHOR):
            out.append(ROW)
        elif line.startswith(EXTREF):
            out.append("")
            out.append(UPSTREAM)
    text = "\n".join(out)
    if text and not text.endswith("\n"):
        text += "\n"
    return text


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)
