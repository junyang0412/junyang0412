#!/usr/bin/env python3
"""一次性：把 androidVehicleConnectApp / androidVehicleConnectSDK 从 forks 提到汽车 4.1 中间件·应用层接口。"""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVR = os.path.join(ROOT, "scripts", "keyword_overrides.json")
NAMES = ["androidVehicleConnectApp", "androidVehicleConnectSDK"]
DOMAIN = "SDV平台软件"
SUB = "4.1 中间件 · 应用层接口"


def apply() -> None:
    with open(OVR, encoding="utf-8") as fh:
        data = json.load(fh)
    af = data.get("automotive_force") or {}
    sf = data.get("sdv_force") or {}
    changed = False
    for n in NAMES:
        if af.get(n) != DOMAIN:
            af[n] = DOMAIN
            changed = True
        if sf.get(n) != SUB:
            sf[n] = SUB
            changed = True
    if not changed:
        print("钉已存在，跳过")
        return
    data["automotive_force"] = af
    data["sdv_force"] = sf
    with open(OVR, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("已写入 automotive_force / sdv_force:", NAMES)


if __name__ == "__main__":
    apply()
