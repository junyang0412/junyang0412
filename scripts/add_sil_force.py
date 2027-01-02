#!/usr/bin/env python3
"""一次性：把 riscv-isa-sim 钉到 1.1.3 虚拟 ECU（写入 keyword_overrides.json 的 sil_force）。"""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVR = os.path.join(ROOT, "scripts", "keyword_overrides.json")
PINS = {"riscv-isa-sim": "1.1.3 虚拟 ECU"}


def apply() -> None:
    with open(OVR, encoding="utf-8") as fh:
        data = json.load(fh)
    sf = data.get("sil_force") or {}
    if all(sf.get(k) == v for k, v in PINS.items()):
        print("sil_force 已存在，跳过")
        return
    sf.update(PINS)
    data["sil_force"] = sf
    with open(OVR, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("已写入 sil_force:", PINS)


if __name__ == "__main__":
    apply()
