#!/usr/bin/env python3
"""一次性：把 arche 从 forks 提到汽车 4.7 MBSE 与建模。"""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVR = os.path.join(ROOT, "scripts", "keyword_overrides.json")
NAME = "arche"
DOMAIN = "SDV平台软件"
SUB = "4.7 MBSE 与建模"


def apply() -> None:
    with open(OVR, encoding="utf-8") as fh:
        data = json.load(fh)
    af = data.get("automotive_force") or {}
    sf = data.get("sdv_force") or {}
    if af.get(NAME) == DOMAIN and sf.get(NAME) == SUB:
        print("钉已存在，跳过")
        return
    af[NAME] = DOMAIN
    sf[NAME] = SUB
    data["automotive_force"] = af
    data["sdv_force"] = sf
    with open(OVR, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("已写入 automotive_force / sdv_force:", NAME, SUB)


if __name__ == "__main__":
    apply()
