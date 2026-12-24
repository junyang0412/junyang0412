# Jun Yang

> 汽车电子 / 自动驾驶仿真测试 / 机器人软件
> Automotive E/E · AD simulation & test · Robotics software

主页只策展 **50 个原创仓库**（48 公开 + 2 私有）：汽车 36 · 机器人 7 · 工具与实验 7，另附 23 个重点 fork（SIL/HIL、测试验证、SDV、S-CORE 与 E-E 方向）。
其余全部公开仓库由脚本按主题自动归类，三份索引每周一自动重建：

> 🗂 [汽车索引](index/automotive.md) · [机器人索引](index/robotics.md) · [其余仓库索引](index/forks.md) · 生成脚本 [scripts/build_index.py](scripts/build_index.py)

<!-- STATS:START -->
| 索引 | 收录 | 覆盖主题 |
| --- | --- | --- |
| [汽车 / Automotive](index/automotive.md) | 1081 | 仿真与 SIL/HIL（SIL 平台 / HIL 平台 / 其他）、场景生成与传感器仿真、测试验证、SDV 平台软件（14 个子类）、标准与工具链、感知与融合、出行原型（7 组） |
| [机器人 / Robotics](index/robotics.md) | 319 | 按《机器人应用综述》分 7 章：算法、动力学仿真、场景仿真、数据闭环、功能安全、控制器、电机 |
| [其余 / Others](index/forks.md) | 2575 | 车载生态与 V2X、仿真渲染与 3D、AI/LLM、嵌入式与虚拟化、通信网络、云原生、基础库、数学算法、前端工具、教程资料（10 组） |
| **合计** | **3975** | 全部公开仓库（含 fork），自动归类、每周重建 |
<!-- STATS:END -->

This page curates the **50 original repos**; all remaining public repos (incl. forks) are auto-classified into the three index files above and rebuilt weekly.

---

## 🚗 汽车 / Automotive

### 1. 仿真与 SIL/HIL 平台 / Simulation & SIL-HIL platforms

> 本节按《基于VECU的SIL开发综述》《HIL Farm》的章节设二级子类，完整清单见 [汽车索引 · 仿真与 SIL/HIL 平台](index/automotive.md)。

#### 1.1 SIL 平台 / Software-in-the-loop platforms

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [openxilenv](https://github.com/junyang0412/openxilenv) | Eclipse OpenXilEnv 的 XIL 环境（vECU + 残余总线仿真） | Eclipse OpenXilEnv (XIL) workspace for vECU / residual-bus simulation |
| [openxilenv-2](https://github.com/junyang0412/openxilenv-2) ⑂ | OpenXilEnv 工作分支 | OpenXilEnv working copy |
| [veos-cosim-client](https://github.com/junyang0412/veos-cosim-client) | dSPACE VEOS 联合仿真客户端库 | Shared library for dSPACE VEOS co-simulation clients |
| [sil-backend](https://github.com/junyang0412/sil-backend) | SIL 云端仿真后端（FastAPI + PostgreSQL + MinIO） | SIL cloud simulation backend (FastAPI + PostgreSQL + MinIO) |
| [dongxin-sil-platform](https://github.com/junyang0412/dongxin-sil-platform) | SIL 平台前端 | SIL platform front-end |

#### 1.2 HIL 平台 / Hardware-in-the-loop platforms

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [jumpstarter](https://github.com/junyang0412/jumpstarter) ⑂ | 硬件在环测试与刷写自动化框架（CNCF Sandbox） | Hardware-in-the-loop testing & flashing automation (CNCF Sandbox) |
| [jumpstarter2](https://github.com/junyang0412/jumpstarter2) ⑂ | Jumpstarter 项目工作分支 | Jumpstarter project working copy |
| [jumpstarter-lab-config](https://github.com/junyang0412/jumpstarter-lab-config) ⑂ | Jumpstarter 实验台配置 | Lab configuration for Jumpstarter |
| [autosd-rpi4-jumpstarter](https://github.com/junyang0412/autosd-rpi4-jumpstarter) ⑂ | 用 Jumpstarter 在树莓派 4 上刷写与测试 AutoSD | Flashing & testing AutoSD on Raspberry Pi 4 with Jumpstarter |
| [opendut](https://github.com/junyang0412/opendut) ⑂ | Eclipse openDuT：跨网络透明测试 ECU | Eclipse openDuT — test ECUs across networks transparently |
| [openDuT-playground](https://github.com/junyang0412/openDuT-playground) ⑂ | openDuT 试验场 | openDuT playground |

#### 1.3 其他仿真与场景工具 / Simulation & scenario tools

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [esmini](https://github.com/junyang0412/esmini) | OpenX（OpenDRIVE/OpenSCENARIO）场景仿真的封装 | Wrapper around esmini for OpenX scenario simulation |
| [FMIKit-Simulink_fork_CarMaker](https://github.com/junyang0412/FMIKit-Simulink_fork_CarMaker) | Simulink FMI 与 CarMaker 联仿的定制分支 | FMIKit-Simulink fork for CarMaker co-simulation |
| [carla-RGL](https://github.com/junyang0412/carla-RGL) | CARLA 接入 RGL 渲染器 | CARLA with the RGL renderer |
| [carla_autoware_bridge](https://github.com/junyang0412/carla_autoware_bridge) | Autoware.ai 与 CARLA 的桥接 | Integration of Autoware.ai with CARLA |
| [openroadsim](https://github.com/junyang0412/openroadsim) | 车载信息娱乐与信号级测试的模块化仿真框架 | Modular simulation framework for automotive infotainment and signal-level testing |
| [SodaSimProto](https://github.com/junyang0412/SodaSimProto) | SodaSim 仿真的接口定义（proto） | Protobuf interfaces for SodaSim |
| [MSight](https://github.com/junyang0412/MSight) | MSight 各组件的集成仓库 | Umbrella repo bringing all MSight pieces together |

### 2. 场景生成与传感器仿真 / Scenario generation & sensor simulation

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [SynTiSC](https://github.com/junyang0412/SynTiSC) | 交通场景合成与生成实验 | Synthetic traffic scenario experiments |
| [procedure-world-sim](https://github.com/junyang0412/procedure-world-sim) | 程序化生成世界/场景的仿真 | Procedural world simulation |
| [FM-for-Scenario-Generation-Analysis](https://github.com/junyang0412/FM-for-Scenario-Generation-Analysis) | 自动驾驶场景生成与分析的大模型论文清单（持续更新） | Curated papers on foundation models for driving-scenario generation |
| [Physics_Based_Weather_Models](https://github.com/junyang0412/Physics_Based_Weather_Models) | 物理驱动的天气模型（用于传感器仿真） | Physics-based weather models for sensor simulation |
| [Physics_Based_Weather_Models2](https://github.com/junyang0412/Physics_Based_Weather_Models2) | 天气模型工作的续作 | Successor of the weather-model work |

### 3. 测试验证与数据记录 / Validation & data recording

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [opensbt-core](https://github.com/junyang0412/opensbt-core) | 基于搜索的自动驾驶系统测试框架 | Search-based testing framework for automated driving |
| [SAInT](https://github.com/junyang0412/SAInT) | 在环灵敏度分析交互工具 | Interactive tool for sensitivity analysis in the loop |
| [dssad-host](https://github.com/junyang0412/dssad-host) | GB 44497-2024 的 L3+ 自动驾驶数据记录系统（DSSAD）上位机 | Host tool for DSSAD per GB 44497-2024 |
| [halos-safe](https://github.com/junyang0412/halos-safe) ⑂ | NVIDIA Halos SAFE：加速自动驾驶安全验证的安全评估框架 | NVIDIA Halos SAFE — safety evaluation framework that accelerates AV validation |
| [halos-outside-in-safety](https://github.com/junyang0412/halos-outside-in-safety) ⑂ | NVIDIA Halos Outside-In Safety：用路侧 / 外部传感器扩展车端感知的安全蓝图 | NVIDIA Halos Outside-In Safety Blueprint — extends vehicle perception with external infrastructure sensors |
| [halos-data-science](https://github.com/junyang0412/halos-data-science) ⑂ | NVIDIA Halos Data Science：把仿真与验证数据结合的统计分析工具 | NVIDIA Halos Data Science — statistical tools combining simulation and validation data |

### 4. SDV 平台软件 / SDV platform software

> 本节按《SDV平台软件综述》章节设二级子类，完整清单见 [汽车索引 · SDV 平台软件](index/automotive.md)。

#### 4.1 中间件 · 应用层接口 / Application-layer APIs

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [mifsa](https://github.com/junyang0412/mifsa) | 面向 SOA 的车载中间件框架 | Middleware framework for SOA-based automotive |

#### 4.2 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）/ Communication middleware

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [someip-video-streaming-app](https://github.com/junyang0412/someip-video-streaming-app) | 基于 SOME/IP 的摄像头视频流示例 | Stream webcam video between two SOME/IP apps |
| [IDL2DDS](https://github.com/junyang0412/IDL2DDS) | IDL 到 DDS 的接口转换 | IDL to DDS tooling |

#### 4.3 中间件 · S-CORE 软件栈 / Eclipse S-CORE stack

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [s-core-poc](https://github.com/junyang0412/s-core-poc) | Eclipse S-CORE 模块与 Pullpiri/Timpani 集成 PoC | PoC integrating S-CORE modules with Pullpiri/Timpani |
| [score](https://github.com/junyang0412/score) ⑂ | Eclipse S-CORE 主仓库（软件定义汽车的 Rust 核心栈） | Eclipse S-CORE main repository |
| [reference_integration](https://github.com/junyang0412/reference_integration) ⑂ | S-CORE 参考集成仓库（各组件整合） | S-CORE reference integration repository |
| [tooling](https://github.com/junyang0412/tooling) ⑂ | Eclipse S-CORE 工具链仓库 | Tooling for Eclipse S-CORE |
| [docs-as-code](https://github.com/junyang0412/docs-as-code) ⑂ | Eclipse S-CORE 文档即代码工具 | Docs-as-code tooling for Eclipse S-CORE |
| [score_virtualization](https://github.com/junyang0412/score_virtualization) ⑂ | S-CORE 的 QEMU 虚拟化运行环境 | QEMU virtualization for S-CORE |
| [TCK](https://github.com/junyang0412/TCK) ⑂ | S-CORE Verified 技术兼容性测试套件 | Eclipse S-CORE Verified — Technology Compatibility Kit |
| [s-core_bot](https://github.com/junyang0412/s-core_bot) ⑂ | S-CORE 聊天机器人 | Chat bot for S-CORE |

#### 4.4 中间件 · 数据抽象层（KUKSA / VSS）/ Data abstraction layer

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [kuksa.val](https://github.com/junyang0412/kuksa.val) ⑂ | KUKSA.val：基于 VSS 的车辆信号数据代理 | KUKSA.val — VSS-based vehicle signal data broker |
| [kuksa-databroker](https://github.com/junyang0412/kuksa-databroker) ⑂ | KUKSA databroker 服务 | KUKSA databroker service |
| [kuksa-can-provider](https://github.com/junyang0412/kuksa-can-provider) ⑂ | CAN 信号到 KUKSA/VSS 的映射 | Maps CAN signals into KUKSA/VSS |

#### 4.5 中间件 · 运行时与编排 / Runtime & orchestration

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [TIMPANI](https://github.com/junyang0412/TIMPANI) | 时间触发的工作负载调度器 | Time-triggered workload scheduler |
| [edms-examples](https://github.com/junyang0412/edms-examples) | ETAS 确定性中间件（EDMS）入门示例 | Tutorials for the ETAS Deterministic Middleware Solution |
| [leda](https://github.com/junyang0412/leda) ⑂ | Eclipse Leda：基于 Yocto 的 SDV.EDGE 发行版 | Eclipse Leda — Yocto-based SDV.EDGE image |
| [leda-example-applications](https://github.com/junyang0412/leda-example-applications) ⑂ | Leda / Velocitas / Kuksa 的车载应用示例 | Vehicle app examples for Leda, Velocitas and Kuksa |
| [eclipse-sdv-e2e-demo-blueprint](https://github.com/junyang0412/eclipse-sdv-e2e-demo-blueprint) ⑂ | Eclipse SDV 端到端演示蓝图 | Eclipse SDV end-to-end demo blueprint |

#### 4.6 MBSE 与建模 / MBSE & modeling

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [ascet](https://github.com/junyang0412/ascet) | ASCET-DEVELOPER 社区资料 | ASCET-DEVELOPER community |
| [ascet-workflows-demo](https://github.com/junyang0412/ascet-workflows-demo) | ASCET 在 CI/CD 流水线中的用法 | Using ASCET-DEVELOPER in a CI/CD pipeline |

### 5. 标准、数据与工具链 / Standards, data & toolchain

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [ASAM-ODS-Interfaces](https://github.com/junyang0412/ASAM-ODS-Interfaces) | ASAM ODS 标准的 Protobuf 接口 | Protocol Buffer files from the ASAM ODS standard |
| [infofile-utils](https://github.com/junyang0412/infofile-utils) | IPG infofile 的读写工具 | Reader/writer utilities for IPG Automotive infofiles |
| [matlab-kalman-filters](https://github.com/junyang0412/matlab-kalman-filters) | 支持代码生成的 MATLAB 卡尔曼滤波实现 | Kalman filters in MATLAB with code generation |
| [linux](https://github.com/junyang0412/linux) | 高通车载平台 Linux BSP 镜像 | Mirror of the Qualcomm automotive Linux BSP |

### 6. 感知与融合 / Perception & fusion

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [cm_Camera_LiDAR_Fusion](https://github.com/junyang0412/cm_Camera_LiDAR_Fusion) | 相机–激光雷达融合（SKKU × IPG 项目） | Camera–LiDAR fusion (SKKU × IPG project) |
| [CM_Camera_Radar_Fusion](https://github.com/junyang0412/CM_Camera_Radar_Fusion) | 相机–毫米波雷达融合（2022 Co-Deep） | Camera–radar fusion (2022 Co-Deep) |

### 7. 出行应用原型 / Mobility app prototypes

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [erzmobil-directus](https://github.com/junyang0412/erzmobil-directus) | 出行服务的 Directus 内容后端 | Directus backend for the ErzMobil service |
| [erzmobil-driver-app](https://github.com/junyang0412/erzmobil-driver-app) | 司机端应用 | Driver app |
| [wayve_avl](https://github.com/junyang0412/wayve_avl) | Wayve 相关的自动驾驶实验 | Wayve-related autonomous driving experiments |

---

## 🤖 机器人 / Robotics

> 本节按《机器人应用综述》章节组织（算法 / 动力学仿真 / 场景仿真 / 数据闭环 / 功能安全 / 控制器 / 电机），完整清单见 [机器人索引](index/robotics.md)。

### 1. 算法 / Algorithms

#### 1.2 中间件与 ROS 生态 / Middleware & ROS ecosystem

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [rai](https://github.com/junyang0412/rai) | ROS 2 中的自然语言智能体：场景编排与实时控制 | Conversational agents in ROS 2 with scenario building and real-time control |
| [event_detector](https://github.com/junyang0412/event_detector) | ROS 2 的模块化事件检测框架 | Modular event detection framework for ROS 2 |
| [meta-piccolo](https://github.com/junyang0412/meta-piccolo) | Piccolo 机器人软件框架的元仓库 | Meta repository for the Piccolo framework |
| [Piccolo-Examples](https://github.com/junyang0412/Piccolo-Examples) | Piccolo 示例集合 | Piccolo examples |

#### 1.3 AI 与边缘基础设施 / AI & edge infrastructure

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [runai-samples](https://github.com/junyang0412/runai-samples) | Run:ai GPU 编排示例 | Run:ai GPU orchestration samples |
| [xserver](https://github.com/junyang0412/xserver) | C++ 高并发服务器框架 | High-concurrency C++ server framework |

### 6. 机器人控制器 / Robot controllers

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [orogen-ctrl_lib](https://github.com/junyang0412/orogen-ctrl_lib) | Rock 框架下 WBC 控制器库的 orogen 接口 | Rock (orogen) interface for the WBC controller library |

---

## 🧰 工具与实验 / Toolbox

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [work_ppt](https://github.com/junyang0412/work_ppt) | AI 生成 PPT 的 Web 应用 | AI PPT web app |
| [design-system](https://github.com/junyang0412/design-system) | Voxel 设计系统的组件库 | Component library for the Voxel design system |
| [rag-skill](https://github.com/junyang0412/rag-skill) | 基于 Obsidian 知识库的 RAG 技能实验 | RAG skill experiments over an Obsidian vault |
| [skills-create-applications-with-the-copilot-cli](https://github.com/junyang0412/skills-create-applications-with-the-copilot-cli) | Copilot CLI 练习项目 | Exercise: apps with the Copilot CLI |
| [flake-pilot](https://github.com/junyang0412/flake-pilot) | 容器化应用的运行时注册与控制工具 | Registration/control utility for apps launched by a runtime engine |
| [testdemo](https://github.com/junyang0412/testdemo) | 早期 Web 实验 | Early web experiment |
| [agent](https://github.com/junyang0412/agent) | Agent 方向草稿仓库 | Draft repo for agent experiments |

---

## 关于分类 / About this index

- 本页是人工策展的原创项目清单，共 50 个（含 2 个私有仓库），另外附了 23 个重点 fork（SIL/HIL、测试验证、SDV、S-CORE 与 E-E 方向）。
- 其余公开仓库（绝大多数是 fork）在 [`index/`](index/) 下按主题自动归类：汽车 7 组（第 1 组「仿真与 SIL/HIL 平台」按《基于VECU的SIL开发综述》《HIL Farm》分「SIL 平台」「HIL 平台」，另加「其他仿真与场景工具」；第 4 组「SDV平台软件」按《SDV平台软件综述》再分 14 个二级子类，另加「其他 SDV 资源」）、机器人 7 组（按《机器人应用综述》章节，其中「算法」「场景仿真」「数据闭环」再分二级子类）、其余 10 组（车载生态与 V2X、仿真渲染与 3D、AI/LLM、嵌入式与虚拟化、通信网络、云原生、基础库、数学算法、前端工具、教程资料）；关键词没命中的归入「其他 / 未分类」。fork 以 ⑂ 标记。
- This page is a hand-curated list of 50 original projects plus 23 key forks. All other public repos (mostly forks) are auto-classified under [`index/`](index/) by `scripts/build_index.py`.
- 上表的统计数字由 `scripts/update_readme_stats.py` 在每次工作流运行时写回，不需要手改。
- 改分类不需要改文档，只需调整脚本里的关键词表，下一次工作流运行会自动重建。
- To reclassify, edit the keyword tables in the script; the next workflow run rebuilds the index and the stats above.

_Last updated: 2026-12-24_
