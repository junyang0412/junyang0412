#!/usr/bin/env python3
"""一次性迁移：把 SOTIF / 验证 copilot 相关 7 个仓库钉进「3.2 功能安全与预期功能安全」（幂等）。"""
from __future__ import annotations

import collections
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO = os.path.join(ROOT, "scripts", "keyword_overrides.json")
README = os.path.join(ROOT, "README.md")

TEST_CAT = "测试验证与数据记录"
S32 = "3.2 功能安全与预期功能安全"

# 从 forks 拉进汽车索引的三个
PULL = ["llm-sotif", "evidently", "adas-validation-agent"]
# 全部钉进 3.2
PIN_32 = [
    "adas-sotif-validation-copilot",
    "adas-validation-agent",
    "llm-sotif",
    "seeunsafe",
    "automotive-claude-code-agents",
    "deepeval",
    "evidently",
]

ROWS = """| [adas-sotif-validation-copilot](https://github.com/junyang0412/adas-sotif-validation-copilot) ⑂ | 闭环 AI copilot：自动做 SOTIF 失效分诊、给 OpenSCENARIO 场景打 schema 补丁，并驱动容器化的 esmini C++ 仿真跑回归 | Closed-loop AI copilot for automated SOTIF failure triage, OpenSCENARIO schema patching, and Dockerized esmini simulation |
| [adas-validation-agent](https://github.com/junyang0412/adas-validation-agent) ⑂ | 对学习型 SAE L2 ACC 做 SOTIF 式仿真验证：测试前先冻结验收准则、按曝光加权估计风险，用 LLM agent 找失效并与随机搜索 / 网格搜索对标 | SOTIF-style validation of a learned L2 ACC with LLM-agent failure discovery benchmarked against random and grid search |
| [LLM-SOTIF](https://github.com/junyang0412/LLM-SOTIF) ⑂ | 论文《A Comparative Evaluation of Large Vision-Language Models for 2D Object Detection under SOTIF Conditions》官方实现：比较 LVLM 在 SOTIF 条件下的 2D 检测能力 | Official implementation of the LVLM 2D detection comparison under SOTIF conditions |
| [SeeUnsafe](https://github.com/junyang0412/SeeUnsafe) ⑂ | 融合语言与视觉做交通事故识别、推理与视觉定位——把真实事故场景转成 SOTIF 触发条件的语料来源 | Language + vision for traffic accident identification, reasoning, and visual grounding |
| [automotive-claude-code-agents](https://github.com/junyang0412/automotive-claude-code-agents) ⑂ | 面向汽车软件工程的 Claude Code 子代理集合：ISO 26262、AUTOSAR、MISRA、网络安全与实时嵌入式约束（中文版见上游 `_CN` 仓） | Claude Code agents for automotive software engineering (ISO 26262 / AUTOSAR / MISRA / cybersecurity) |
| [deepeval](https://github.com/junyang0412/deepeval) ⑂ | LLM 评测框架：把「模型输出是否符合预期」写成可回归的评测用例，用于安全证据与失效分诊结论的自动核对 | The LLM evaluation framework |
| [evidently](https://github.com/junyang0412/evidently) ⑂ | 开源 ML / LLM 可观测性框架：评估、测试并监控模型输出与数据漂移 | Open-source ML and LLM observability — evaluate, test, and monitor |"""

NOTE = """> 上游与外部参考：`adas-sotif-validation-copilot` 原仓 [vibhavpan/adas-sotif-validation-copilot](https://github.com/vibhavpan/adas-sotif-validation-copilot)（SOTIF 失效分诊 copilot）；`adas-validation-agent` 原仓 [janlucakaestle/adas-validation-agent](https://github.com/janlucakaestle/adas-validation-agent)；`automotive-claude-code-agents` 中文版上游 [BrianSong123/automotive-claude-code-agents_CN](https://github.com/BrianSong123/automotive-claude-code-agents_CN)；[AutoZYX-Labs](https://github.com/AutoZYX-Labs)（ADS 安全 / FuSa / SOTIF 组织，17 个仓）；[Evidently AI](https://github.com/evidentlyai)（ML/LLM 可观测性工具组织）；[DeepEval 官网](https://deepeval.com/)（LLM 评测指标与文档）。"""


def patch_overrides() -> None:
    data = json.loads(open(KO, encoding="utf-8").read(), object_pairs_hook=collections.OrderedDict)
    tf = data.setdefault("test_force", collections.OrderedDict())
    if "seeunsafe" in tf:
        return
    auto = data.setdefault("automotive_force", collections.OrderedDict())
    for n in PULL:
        auto[n] = TEST_CAT
    for n in PIN_32:
        tf[n] = S32
    open(KO, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("keyword_overrides.json 已钉 %d 条 3.2 + %d 条拉入汽车" % (len(PIN_32), len(PULL)))


def patch_readme(text: str) -> str:
    if "adas-sotif-validation-copilot](https://github.com/junyang0412/adas-sotif-validation-copilot) ⑂ | 闭环" in text:
        return text
    # 1) 3.2 表格补行 + 参考块
    a32 = "| [PyTorchALFI](https://github.com/junyang0412/PyTorchALFI) ⑂ | PyTorch 应用级故障注入（ALFI）：在算子 / 模型层注入故障，验证 AI 组件的鲁棒性与安全边界 | Application-level fault injection for PyTorch |"
    if a32 in text:
        text = text.replace(a32, a32 + "\n" + ROWS, 1)
    else:
        tail = "#### 3.2 功能安全与预期功能安全 / Functional safety & SOTIF"
        j = text.find(tail)
        if j >= 0:
            table = "| 仓库 / Repo | 说明（中） | Description (EN) |\n| --- | --- | --- |\n" + ROWS
            text = text[:j] + tail + "\n\n" + table + text[j + len(tail):]
    # 参考块插到 3.3 之前
    if NOTE not in text:
        a33 = "#### 3.3 数据采集 / Data acquisition & recording"
        if a33 in text:
            text = text.replace(a33, NOTE + "\n\n" + a33, 1)
    # 2) 第 9 章去掉 deepeval 行、改计数
    row9 = "| [deepeval](https://github.com/junyang0412/deepeval) ⑂ | LLM 评测框架：指标、测试用例与 CI 化评测 | The LLM evaluation framework |\n"
    text = text.replace(row9, "", 1)
    text = text.replace(
        "索引当前收录 11 个——下面是点名的 7 个",
        "索引当前收录 10 个——下面是点名的 6 个（`deepeval` 已按 LLM 失效分诊的用法迁到 3.2）",
        1,
    )
    return text


def apply(text: str) -> str:
    patch_overrides()
    return patch_readme(text)


if __name__ == "__main__":
    with open(README, encoding="utf-8") as fh:
        t = fh.read()
    n = apply(t)
    if n != t:
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(n)
        print("README 已更新 3.2 与第 9 章")
