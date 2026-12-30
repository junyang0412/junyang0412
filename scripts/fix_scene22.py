#!/usr/bin/env python3
"""修复 keyword_overrides.json 中 2.2 子类名：必须是 SCENE_SUB 的完整 key，否则 build_domain 会 KeyError。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
FULL = "2.2 生成式仿真（世界模型 / 3DGS）"


def main() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    scene = data.get("scene_force") or collections.OrderedDict()
    n = 0
    for name, sub in list(scene.items()):
        if sub in ("2.2 生成式仿真", FULL):
            if sub != FULL:
                scene[name] = FULL
                n += 1
    if n == 0:
        print("scene_force 无需修正")
        return
    data["scene_force"] = scene
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"scene_force 已修正 {n} 条 → {FULL}")


if __name__ == "__main__":
    main()
