# Jun Yang

> 汽车电子 / 自动驾驶仿真测试 / 机器人软件
> Automotive E/E · AD simulation & test · Robotics software

主页只策展 **50 个原创仓库**（48 公开 + 2 私有）：汽车 36 · 机器人 7 · 工具与实验 7，另附 51 个重点 fork（SIL/HIL、测试验证、SDV、S-CORE 与 E-E 方向）。
其余全部公开仓库由脚本按主题自动归类，三份索引每周一自动重建：

> 🗂 [汽车索引](index/automotive.md) · [机器人索引](index/robotics.md) · [其余仓库索引](index/forks.md) · 生成脚本 [scripts/build_index.py](scripts/build_index.py)

<!-- STATS:START -->
| 索引 | 收录 | 覆盖主题 |
| --- | --- | --- |
| [汽车 / Automotive](index/automotive.md) | 1324 | 仿真与 SIL/HIL（SIL 平台 / HIL 平台 / 其他）、场景生成与传感器仿真（2.1–2.6）、测试验证（3.1–3.3）、SDV 平台软件（16 个子类）、标准与工具链、感知与融合、出行原型、软件生命周期管理（8.1–8.4）、AI 安全与测评 |
| [机器人 / Robotics](index/robotics.md) | 316 | 按《机器人应用综述》分 7 章：算法、动力学仿真、场景仿真、数据闭环、功能安全、控制器、电机 |
| [其余 / Others](index/forks.md) | 2397 | 车载生态与 V2X、仿真渲染与 3D、AI/LLM、嵌入式与虚拟化、通信网络、云原生、基础库、数学算法、前端工具、教程资料（10 组） |
| **合计** | **4037** | 全部公开仓库（含 fork），自动归类、每周重建 |
<!-- STATS:END -->

This page curates the **50 original repos**; all remaining public repos (incl. forks) are auto-classified into the three index files above and rebuilt weekly.

---

## 🚗 汽车 / Automotive

### 1. 仿真与 SIL/HIL 平台 / Simulation & SIL-HIL platforms

> 本节按《基于VECU的SIL开发综述》《HIL Farm》的章节设二级子类，完整清单见 [汽车索引 · 仿真与 SIL/HIL 平台](index/automotive.md)。

#### 1.1 SIL 平台 / Software-in-the-loop platforms

> 本节再分三级：1.1.1 SIL 闭环框架（SIL Kit / OpenXilEnv / DSE / 联合仿真客户端）、1.1.2 座舱虚拟化（AAOS / AOSP / Cuttlefish / VHAL 系）、1.1.3 虚拟 ECU（vECU、Renode / QEMU 虚拟平台、SystemC 模型）；完整分级清单见 [汽车索引 · 仿真与 SIL/HIL 平台](index/automotive.md)。

##### 1.1.1 SIL 闭环框架 / SIL closed-loop frameworks

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [openxilenv](https://github.com/junyang0412/openxilenv) | Eclipse OpenXilEnv 的 XIL 环境（vECU + 残余总线仿真） | Eclipse OpenXilEnv (XIL) workspace for vECU / residual-bus simulation |
| [openxilenv-2](https://github.com/junyang0412/openxilenv-2) ⑂ | OpenXilEnv 工作分支 | OpenXilEnv working copy |
| [veos-cosim-client](https://github.com/junyang0412/veos-cosim-client) | dSPACE VEOS 联合仿真客户端库 | Shared library for dSPACE VEOS co-simulation clients |
| [hsil-lib](https://github.com/junyang0412/hsil-lib) ⑂ | dSPACE 的轻量 C 语言联合仿真库：实现 HSIL 联合仿真规范，用于 SIL / HIL 环境 | Lightweight C library for Co-Simulation in SIL and HIL (HSIL spec) |
| [rslcpp](https://github.com/junyang0412/rslcpp) ⑂ | TUMFTM 的 ROS 2 确定性仿真库：把一组常规 `rclcpp::Node` 放进单线程仿真循环 + 显式仿真时钟跑，现有节点零改造，时序可复现；支持快于 / 慢于实时的时间缩放、CSV 注入确定性网络时延与抖动，适合 CI 与 RL / Gym 原子步进 | rslcpp — deterministic simulations using ROS 2 |
| [sil-backend](https://github.com/junyang0412/sil-backend) | SIL 云端仿真后端（FastAPI + PostgreSQL + MinIO） | SIL cloud simulation backend (FastAPI + PostgreSQL + MinIO) |
| [dongxin-sil-platform](https://github.com/junyang0412/dongxin-sil-platform) | SIL 平台前端 | SIL platform front-end |
| [SilKit_py](https://github.com/junyang0412/SilKit_py) ⑂ | Vector SIL Kit 的 Python 绑定（pybind11）：用 Python 写仿真参与者、交换数据、跑自动化仿真测试 | Python bindings for Vector SIL Kit via pybind11 |
| [SilKit_py_scenario_runner](https://github.com/junyang0412/SilKit_py_scenario_runner) ⑂ | 基于 SilKit_py 的场景运行器：仿真时间调度 + pytest 断言校验参与者行为（ECU 无关） | ECU-independent Python scenario runner for SIL Kit on top of SilKit_py, with pytest assertions |
| [dse.sdp](https://github.com/junyang0412/dse.sdp) ⑂ | DSE 的仿真开发平台：把模型、网络与工具链组装成一体化的系统级仿真 | Simulation Development Platform of the Dynamic Simulation Environment Core Platform |
| [dse.fmi](https://github.com/junyang0412/dse.fmi) ⑂ | DSE 的 FMI 支持库（FMU 导入 / 导出与联合仿真） | FMI Libraries of the Dynamic Simulation Environment Core Platform |
| [dse.modelc](https://github.com/junyang0412/dse.modelc) ⑂ | DSE 的 Model C 库：模型描述的 C 侧接口与模型运行支撑 | Model C Library of the Dynamic Simulation Environment Core Platform |
| [dse.clib](https://github.com/junyang0412/dse.clib) ⑂ | DSE 的 C 基础库：各模块共用的数据结构与工具函数 | C Library of the Dynamic Simulation Environment Core Platform |
| [dse.network](https://github.com/junyang0412/dse.network) ⑂ | DSE 的网络模型：描述总线 / 拓扑与节点连接关系 | Network Model of the Dynamic Simulation Environment Core Platform |
| [dse.ncodec](https://github.com/junyang0412/dse.ncodec) ⑂ | DSE 的网络编解码库：报文的打包与解析 | Network Codec Library of the Dynamic Simulation Environment (DSE) Core Platform |
| [dse.standards](https://github.com/junyang0412/dse.standards) ⑂ | DSE 的标准扩展：对接 FMI 之外的行业标准 | Standards Extensions supporting the Dynamic Simulation Environment Core Platform |
| [dse.schemas](https://github.com/junyang0412/dse.schemas) ⑂ | DSE 配置与模型描述文件的 schema 定义 | Schemas of the Dynamic Simulation Environment Core Platform |
| [dse.agents](https://github.com/junyang0412/dse.agents) ⑂ | DSE 的代理工具与 MCP 服务器：用 AI 代理驱动仿真环境的运维 | Agentic tools and MCP servers of the Dynamic Simulation Environment (DSE) Core Platform |
| [dse.doc](https://github.com/junyang0412/dse.doc) ⑂ | DSE 的官方文档 | Documentation of the Dynamic Simulation Environment Core Platform |

##### 1.1.2 座舱虚拟化 / Cockpit virtualization (AAOS)

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [docker-android](https://github.com/junyang0412/docker-android) ⑂ | 把 Android 跑在 Docker 里（noVNC 远程桌面 + 录屏），是 CI 里做座舱 UI 自动化的常用底座 | Android in Docker with noVNC and video recording |
| [cuttlefish-wearables](https://github.com/junyang0412/cuttlefish-wearables) ⑂ | Cuttlefish（Android 虚拟设备）在 macOS 与可穿戴设备上的补丁与工具 | Patches and tools for running Android Cuttlefish on macOS and wearables |
| [sil-kit-android-bridge](https://github.com/junyang0412/sil-kit-android-bridge) ⑂ | 把 SIL Kit 网络接到 Android Cuttlefish API 上，让座舱侧应用参与 SIL 闭环 | Connect SIL Kit networks to the Android Cuttlefish APIs |

##### 1.1.3 虚拟 ECU / Virtual ECU

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [sil-ecu-virtualization](https://github.com/junyang0412/sil-ecu-virtualization) ⑂ | 纯开源 SIL ECU 虚拟化栈：桩 RTE → 队列 RTE → 真实 CAN → FMI 3.0 / FMU 联合仿真七级演进 | Open-source SIL ECU virtualization stack: stub RTE → queue RTE → real CAN → FMI 3.0 / FMU co-simulation |
| [vecu-core](https://github.com/junyang0412/vecu-core) ⑂ | 确定性 vECU 运行时：AUTOSAR ECU 的 C 代码编成共享库，在 tick 驱动的 Rust 运行时里执行，自带 24 个 BSW 模块桩 | Deterministic virtual ECU runtime — runs AUTOSAR ECU C-code as a shared library inside a tick-based Rust runtime |

> 外部参考——**rslcpp（TUMFTM）**：上游 [TUMFTM/rslcpp](https://github.com/TUMFTM/rslcpp)，Apache 2.0，ROS 2 Jazzy / C++17 / Ubuntu 24.04，论文 DOI [10.1109/RAP.2026.3704080](https://doi.org/10.1109/RAP.2026.3704080)、软件归档 [10.5281/zenodo.21894045](https://doi.org/10.5281/zenodo.21894045)。它的做法是把整张 ROS 2 节点图收进单进程、单线程步进：显式仿真时钟 + 确定性调度保证同一场景每次跑出同一结果（本机 / CI 一致），且不用改代码就能给通信注入固定或概率化的时延与抖动；与 1.1 里的 vECU / SIL Kit / OpenXilEnv 是同一层的问题——一个管「虚拟 ECU」，它管「ROS 2 节点图的确定性时间」。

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

> 按仿真范式分五档策展：2.1 传统引擎（Unreal / UE 生态）、2.2 生成式（世界模型 / 3DGS / NeRF）、2.3 传感器仿真模型、2.4 传统与生成式结合（实时照片级重建 + 确定性仿真闭环）、2.5 车辆动力学仿真（Chrono 多体 / 可微仿真 / 降阶与代理模型 / PINN）；交通流、地图与场景库工具收在 2.6。完整清单见 [汽车索引 · 场景生成与传感器仿真](index/automotive.md)。

#### 2.1 传统仿真引擎（UE / Unreal）/ Conventional simulation engines

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [carla](https://github.com/junyang0412/carla) ⑂ | CARLA：基于 Unreal Engine 的开源城市驾驶仿真器，自动驾驶研究里最常用的开源场景源 | Open-source simulator for autonomous driving research |
| [scenario_runner](https://github.com/junyang0412/scenario_runner) ⑂ | CARLA 的场景定义与执行引擎（按 OpenSCENARIO 描述跑交通场景） | Traffic scenario definition and execution engine |
| [AirSim](https://github.com/junyang0412/AirSim) ⑂ | 微软 AirSim：跑在 Unreal / Unity 上的车辆与无人机仿真器 | Open source simulator for autonomous vehicles built on Unreal Engine / Unity |
| [Cosys-AirSim](https://github.com/junyang0412/Cosys-AirSim) ⑂ | AirSim 的社区续作（Cosys-Lab），补齐传感器模型与场景资产 | AirSim fork expanded with new sensors and environments |
| [matrix](https://github.com/junyang0412/matrix) ⑂ | Matrix：把 MuJoCo、UE5 与 CARLA 缝在一起的一体化仿真平台 | Simulation platform integrating MuJoCo, Unreal Engine 5 and CARLA |
| [deepdrive-sim](https://github.com/junyang0412/deepdrive-sim) ⑂ | Deepdrive：Unreal 工程 + Python 绑定，做端到端驾驶实验 | Deepdrive Unreal project and Python bindings |
| [ue_esmini_feature](https://github.com/junyang0412/ue_esmini_feature) ⑂ | GEMSTAR：DLR 的 esmini × Unreal Engine 特性实现 | GEMSTAR — Unreal Engine esmini feature |
| [Sumo2Unreal](https://github.com/junyang0412/Sumo2Unreal) ⑂ | 把 SUMO 的路网文件转成 Unreal 内的道路几何 | Convert SUMO road network into Unreal geometry |
| [eg4u](https://github.com/junyang0412/eg4u) ⑂ | EG4U：为 UE4 生成虚拟环境的插件 | Environment generator for Unreal |
| [es4u](https://github.com/junyang0412/es4u) ⑂ | ES4U：在 UE5 里搭建与回放仿真场景的插件 | Environment simulator for Unreal Engine 5 |
| [OpenDRIVE-1](https://github.com/junyang0412/OpenDRIVE-1) ⑂ | UE 的 OpenDRIVE 路网插件 | Unreal Engine OpenDRIVE plugin |
| [dynamic-obstacle-parking-env](https://github.com/junyang0412/dynamic-obstacle-parking-env) ⑂ | DOPE：基于 CARLA 的端到端自动泊车评测环境——用动态障碍 NPC（驶出车位 / 跟随 / 对向逼近）构造对抗式泊车场景（Bosch Research，ICRA 2026 Workshop） | DOPE — CARLA-based evaluation framework for end-to-end autonomous parking with dynamic obstacle NPCs |

> 上游参考：[boschresearch/dynamic-obstacle-parking-env](https://github.com/boschresearch/dynamic-obstacle-parking-env) — Bosch Research 的 DOPE，思路源自 [e2e-parking-carla](https://github.com/qintonguav/e2e-parking-carla)，但为独立重实现并扩展了动态障碍评测流程。

#### 2.2 生成式仿真（世界模型 / 3DGS）/ Generative simulation

> NVIDIA Cosmos 系列单独成串：平台与推理框架、Transfer1 世界到世界转换、AV 样例工具包、cookbook、Drive-Dreams 合成数据、OmniDreams × AlpaSim 闭环、Evaluator 评测；另列 AlpaSim / Alpamayo 一档（闭环仿真器、RL 训练台、四代 VLA 策略、微调 recipe、CoC 标注）；其后是 3DGS / NeRF 的场景重建与渲染栈。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [cosmos2](https://github.com/junyang0412/Cosmos2) ⑂ | NVIDIA Cosmos：世界基础模型 + tokenizer 的开发平台（世界模型主力仓库） | Cosmos — world model development platform |
| [cosmos-framework](https://github.com/junyang0412/cosmos-framework) ⑂ | Cosmos 模型的推理与训练框架 | Inference and training framework for Cosmos models |
| [cosmos-transfer1](https://github.com/junyang0412/cosmos-transfer1) ⑂ | Cosmos-Transfer1：世界到世界（world-to-world）转换模型，弥合仿真与真实的感知差 | Cosmos-Transfer1 — world-to-world transfer model |
| [cosmos-av-sample-toolkits](https://github.com/junyang0412/cosmos-av-sample-toolkits) ⑂ | Cosmos-Transfer1-7B 的 AV 样例工具包 | Cosmos-Transfer1-7B sample AV toolkits |
| [cosmos-cookbook](https://github.com/junyang0412/cosmos-cookbook) ⑂ | Cosmos 生态的后训练脚本与样例 | Post-training scripts and samples for NVIDIA Cosmos |
| [cosmos-drive-dreams](https://github.com/junyang0412/cosmos-drive-dreams) ⑂ | Cosmos-Drive-Dreams：用世界基础模型规模化生成驾驶合成数据 | Scalable synthetic driving data generation with world foundation models |
| [cosmos-dreams-alpasim](https://github.com/junyang0412/cosmos-dreams-alpasim) ⑂ | OmniDreams × AlpaSim：基于真实数据 rollout 的闭环自动驾驶仿真 | Closed-loop AD simulation with OmniDreams on AlpaSim |
| [alpasim](https://github.com/junyang0412/alpasim) ⑂ | AlpaSim：NVIDIA 开源的车端 AV 闭环研究仿真器——微服务 + gRPC 组件化，渲染器可插（默认 NuRec 神经重建，可换 OmniDreams / Cosmos3 Sim-Auto 视频模型），带传感器噪声与状态化视频渲染 | AlpaSim — modular, lightweight, data-driven closed-loop AV simulator |
| [alpagym](https://github.com/junyang0412/alpagym) ⑂ | AlpaGym：端到端驾驶策略的强化学习框架——AlpaSim 当环境、Cosmos-RL 当分布式 rollout 与训练器，策略按自己开出的结果学 | AlpaGym — RL framework for end-to-end AD policies |
| [alpamayo](https://github.com/junyang0412/alpamayo) ⑂ | Alpamayo 1 Nano：10B 推理型 VLA 驾驶模型，轨迹与因果推理（Chain-of-Causation）成对输出 | Alpamayo 1 Nano — 10B reasoning VLA model with Chain-of-Causation |
| [alpamayo1.5](https://github.com/junyang0412/alpamayo1.5) ⑂ | Alpamayo 1.5 Nano：RL 增强推理，加导航引导与视觉问答 | Alpamayo 1.5 Nano — RL-enhanced reasoning, navigation guidance, VQA |
| [alpamayo2](https://github.com/junyang0412/alpamayo2) ⑂ | Alpamayo 2 Super：开放 34B 多任务 AV 基础模型 | Alpamayo 2 Super — open 34B multi-task foundation model |
| [alpamayo2-edge](https://github.com/junyang0412/alpamayo2-edge) ⑂ | Alpamayo 2 Edge：2B 车端推理 VLA，自适应推理产出轨迹与因果解释，面向微调与高效部署 | Alpamayo 2 Edge — 2B in-vehicle reasoning VLA model |
| [alpamayo-recipes](https://github.com/junyang0412/alpamayo-recipes) ⑂ | Alpamayo 开发枢纽：微调、RL 后训练、量化、部署的现成 recipe | Developer hub for Alpamayo recipes (fine-tune / RFT / quantization / deployment) |
| [alpamayo-coc-autolabeler](https://github.com/junyang0412/alpamayo-coc-autolabeler) ⑂ | CoC 自动标注流水线：从原始驾驶片段生成因果推理标签与 meta-action | CoC Autolabeler — autolabeling pipeline for CoC reasoning |
| [cosmos-data-factory](https://github.com/junyang0412/cosmos-data-factory) ⑂ | 面向 Physical AI 的合成数据生成工作流 | Synthetic data generation workflows for Physical AI |
| [cosmos-evaluator](https://github.com/junyang0412/cosmos-evaluator) ⑂ | 对生成视频做自动评测与打分的系统 | Automated evaluation and grading for synthetic video |
| [WorldEngine](https://github.com/junyang0412/WorldEngine) ⑂ | OpenDriveLab 的 Physical AI 后训练框架：用 3DGS 将真实日志里的长尾场景重建为可交互实时仿真，行为世界模型 BWM 扩增场景，SimEngine / AlgEngine 支撑闭环 RL 后训练（arXiv 2606.19836） | WorldEngine — post-training framework for AD with 3DGS closed-loop simulation |
| [gaussian-splatting](https://github.com/junyang0412/gaussian-splatting) ⑂ | 3DGS 原始参考实现：实时辐射场渲染 | Original reference implementation of 3D Gaussian Splatting |
| [gsplat](https://github.com/junyang0412/gsplat) ⑂ | CUDA 加速的高斯泼溅光栅化库（工程界最常用的 3DGS 内核） | CUDA accelerated rasterization of gaussian splatting |
| [3dgrut](https://github.com/junyang0412/3dgrut) ⑂ | 3DGRT / 3DGRUT：高斯粒子的光线追踪与混合光栅化 | Ray tracing and hybrid rasterization of Gaussian particles |
| [nurec](https://github.com/junyang0412/nurec) ⑂ | 英伟达 Omniverse NuRec：神经重建 API，把实车日志重建为可渲染场景 | Omniverse NuRec neural reconstruction APIs |
| [instant-nurec](https://github.com/junyang0412/instant-nurec) ⑂ | InstantNuRec：从驾驶日志前馈式重建 3D 高斯 | Feed-forward 3D Gaussian reconstruction from driving logs |
| [worldsplat](https://github.com/junyang0412/worldsplat) ⑂ | WorldSplat：以高斯为中心的前馈式 4D 场景生成 | Gaussian-centric feed-forward 4D scene generation |
| [drivinggaussian](https://github.com/junyang0412/DrivingGaussian) ⑂ | DrivingGaussian：面向周边动态自动驾驶场景的复合高斯泼溅 | Composite Gaussian Splatting for dynamic AD scenes |
| [splatad](https://github.com/junyang0412/splatad) ⑂ | SplatAD：用 3DGS 做实时 LiDAR 与相机渲染 | Real-time LiDAR and camera rendering with 3D Gaussian Splatting |
| [street_gaussians](https://github.com/junyang0412/street_gaussians) ⑂ | 街道高斯：动态城市街景建模 | Street Gaussians for modeling dynamic urban scenes |
| [nerfstudio](https://github.com/junyang0412/nerfstudio) ⑂ | NeRF 的工程化工作室（训练、导出、可视化一站式） | A collaboration friendly studio for NeRF |
| [procedure-world-sim](https://github.com/junyang0412/procedure-world-sim) | 程序化生成世界 / 场景的仿真 | Procedural world simulation |
| [SynTiSC](https://github.com/junyang0412/SynTiSC) | 交通场景合成与生成实验 | Synthetic traffic scenario experiments |
| [FM-for-Scenario-Generation-Analysis](https://github.com/junyang0412/FM-for-Scenario-Generation-Analysis) | 用基础模型做驾驶场景生成与分析的论文清单 | Foundation models for driving-scenario generation (paper list) |

> 上游参考——**AlpaSim / Alpamayo 生成式闭环**：AlpaSim 是外壳（微服务 + gRPC，渲染器可插：默认 [NuRec](https://docs.nvidia.com/nurec/) 神经重建，可切 OmniDreams / Cosmos3 Sim-Auto 视频模型）；Alpamayo 1 → 1.5 → 2 / 2-Edge 是被驱动的 VLA 策略（10B 推理 → RL 增强推理 + 导航 / 问答 → 34B 多任务 → 2B 车端）；AlpaGym 用 AlpaSim 当环境、Cosmos-RL 当训练器把 RL 闭环接起来；[alpamayo-recipes](https://github.com/NVlabs/alpamayo-recipes) 是这几代的微调 / RFT / 量化 / 部署 recipe 集，[alpamayo-coc-autolabeler](https://github.com/NVlabs/alpamayo-coc-autolabeler) 产 CoC 标注喂训练。AlpaSim 除 Alpamayo 系外还支持 VaVAM、LTFv6 等外部策略；与 2.4 的 [autowarefoundation/alpamayo-autoware](https://github.com/autowarefoundation/alpamayo-autoware) 是同一策略在 ROS 2 / Autoware 侧的落地。

> 上游参考——**WorldEngine**：[OpenDriveLab/WorldEngine](https://github.com/OpenDriveLab/WorldEngine)，Apache 2.0，论文 arXiv 2606.19836，数据集发布在 [Hugging Face](https://huggingface.co/datasets/OpenDriveLab/WorldEngine) 与 ModelScope。它把「长尾发现（预训代理自动挖失败场景）→ 3DGS 重建（MTGS）→ BWM 行为世界模型扩增 → 闭环 RL 后训练」串成流水线，官方称在 8 万小时实车日志训练的量产 ADAS 平台上把仿真碰撞率降低 45.5%，并做到 200 km 实车零接管。

#### 2.3 传感器仿真模型 / Sensor simulation models

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [aurasim](https://github.com/junyang0412/aurasim) ⑂ | AuRaSim：基于光线追踪的车载雷达仿真器（动态场景） | Ray-tracing based automotive radar simulator |
| [gemstar](https://github.com/junyang0412/gemstar) ⑂ | GEMSTAR：面向汽车与轨道的几何驱动传感器仿真工具链 | GEometry based sensor simulation toolchain |
| [blensor](https://github.com/junyang0412/blensor) ⑂ | Blender 传感器仿真（激光雷达 / 相机 / 深度） | Blender sensor simulation |
| [MuJoCo-LiDAR](https://github.com/junyang0412/MuJoCo-LiDAR) ⑂ | MuJoCo 高性能 LiDAR 仿真，支持 CPU / Warp / Taichi / Jax 后端 | High-performance LiDAR simulation for MuJoCo |
| [openSensor](https://github.com/junyang0412/openSensor) ⑂ | 面向仿真的高性能相机 / LiDAR / 雷达传感器接口 | High performant sensor interface for simulation on camera, lidar and radar |
| [LidarLimbs](https://github.com/junyang0412/LidarLimbs) ⑂ | PerCollECT 的 LiDAR 传感器退化 / 性能建模 | PerCollECT for LiDAR sensors |
| [CameraCopse](https://github.com/junyang0412/CameraCopse) ⑂ | PerCollECT 的相机传感器退化 / 性能建模 | PerCollECT for camera sensors |
| [capsense](https://github.com/junyang0412/capsense) ⑂ | CapSense：实时电容式接近传感器仿真 | Real-time capacitive proximity sensor simulation |
| [AVSensorCoverage](https://github.com/junyang0412/AVSensorCoverage) ⑂ | 自动驾驶传感器覆盖、冗余与盲区分析 | Coverage, redundancy and blind spots of autonomous vehicles |
| [HDR-ISP](https://github.com/junyang0412/HDR-ISP) ⑂ | HDR CMOS 图像传感器的 ISP 管线 | An ISP pipeline for HDR CMOS image sensor |
| [Physics_Based_Weather_Models](https://github.com/junyang0412/Physics_Based_Weather_Models) | 物理驱动的天气模型（雨雾雪对传感器的影响） | Physics-based weather models for sensor simulation |
| [Physics_Based_Weather_Models2](https://github.com/junyang0412/Physics_Based_Weather_Models2) | 上述天气模型工作的续作 | Successor of the weather-model work |

> 外部参考——**虚拟雷达 ECU / 数字孪生传感器**：[TwinRadar（GitLab · GSA/UTFPR）](https://gitlab.com/GSA-UTFPR/twinradar) — 虚拟雷达 ECU（vECU）：FMCW 物理模型 + DBSCAN 聚类 + EKF 多目标跟踪 + DBC 的 CAN 接口 + FCW / AEB / ACC 闭环控制器，跑在 CARLA 与 NVIDIA DRIVE SIM 上做 MIL / SIL 回放。同项目软件发布归档见 [Zenodo 10.5281/zenodo.23578729](https://zenodo.org/records/23578729)。
>
> 外部参考——**光线追踪雷达仿真**：上表 `aurasim` 的原仓 [Wangzhaoze/aurasim](https://github.com/Wangzhaoze/aurasim)（基于光线追踪的汽车雷达仿真器）。

#### 2.4 传统和生成式仿真结合 / Hybrid simulation (traditional + generative)

> 这一类把「物理引擎 / CARLA 跑逻辑」与「世界模型 / 3DGS 出画面」拼在一起：用确定性仿真器保证闭环可控与可复现，用生成式重建补上照片级视觉与长尾场景。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [auto_e2e](https://github.com/junyang0412/auto_e2e) ⑂ | Autoware 的端到端 AI 驾驶模型（E2E）：把感知到控制收进一个网络，仿真端需要同时供得上画面与闭环反馈 | Autoware's open-source end-to-end AI driving model |
| [HUGSIM](https://github.com/junyang0412/HUGSIM) ⑂ | HUGSIM：实时、照片级真实且闭环的驾驶仿真器（3DGS 重建场景 + 车辆动力学闭环） | HUGSIM — real-time, photo-realistic and closed-loop driving simulator |
| [3dgs_io](https://github.com/junyang0412/3dgs_io) ⑂ | 3DGS 数据的读写库：glTF（KHR_gaussian_splatting）、3D Tiles、SPZ、PLY，并定义 splatsim 的场景 / 轨迹 schema | Python library for reading and writing 3D Gaussian Splatting data |
| [edgar_digital_twin](https://github.com/junyang0412/edgar_digital_twin) ⑂ | TUM EDGAR 研究车的数字孪生：车辆参数与行为模型，可在 2D / 3D 仿真环境里复现实车 | Digital twin of the TUM EDGAR research vehicle |
| [CARLA2Real](https://github.com/junyang0412/CARLA2Real) ⑂ | 实时提升 CARLA 的照片真实感：在确定性仿真栈上叠加增强渲染，是「传统 + 生成式」的典型拼法 | Enhances the photorealism of the CARLA simulator in real time |
| [TeraSim](https://github.com/junyang0412/TeraSim) ⑂ | TeraSim：用生成式仿真挖掘未知不安全事件（Mcity / 密歇根大学交通实验室） | Discover unknown unsafe events via generative simulation |
| [TeraSim-Deploy](https://github.com/junyang0412/TeraSim-Deploy) ⑂ | TeraSim 的部署包：把生成式场景生成与 SUMO 交通流、闭环评测接起来跑 | Deployment bundle for TeraSim |
| [TeraSim-Mcity-2.0](https://github.com/junyang0412/TeraSim-Mcity-2.0) ⑂ | TeraSim 开源学术版 2.0：带联合仿真（co-simulation）的场景生成能力 | TeraSim open-source academic version with co-simulation |

> 上游与外部参考——**AUTO_E2E / 生成式场景**：[autowarefoundation/auto_e2e#140](https://github.com/autowarefoundation/auto_e2e/issues/140)（E2E 模型与仿真器对接的讨论，这一档最直接的动机）；[qingpowuwu/emd](https://github.com/qingpowuwu/emd)（ICCV 2025，显式运动建模的街景高斯泼溅）；[valeoai/HUGSIM_garage](https://github.com/valeoai/HUGSIM_garage)（HUGSIM 的 garage 场景版）；[tier4/splatsim](https://github.com/tier4/splatsim)（3DGS 仿真器，带 DDS 与 CARLA 集成）；[autowarefoundation/alpamayo-autoware](https://github.com/autowarefoundation/alpamayo-autoware)（Alpamayo 端到端模型的 ROS 2 节点）。
>
> 外部参考——**TeraSim**：[TeraSim 落地页](https://michigan-traffic-lab.github.io/TeraSim-Landing-Page/)、[SAFER Drive](https://www.saferdrive.ai/)、[TeraSim 下载页](https://unlab.tech/nano_downloads/terasim/)、原仓 [michigan-traffic-lab/TeraSim](https://github.com/michigan-traffic-lab/TeraSim)。
>
> 外部参考——**SimForge**：[SimForge](https://simforge.io/)、[SimForge Helios](https://simforge.ai/helios)（合成数据与场景生成产品线）。

#### 2.5 车辆动力学仿真 / Vehicle dynamics simulation (Chrono / differentiable / reduced-order)

> 这一档以车辆动力学为主：Project Chrono 的 Chrono::Vehicle 把轮胎、悬架、转向、动力总成与路面建成多体模型（可接 HIL、可跑实时）；可微仿真把物理写进梯度图；降阶与代理模型（ROM / SINDy / MSNN / PINN）用数据把高维物理压成可实时求解的低维模型。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [SINDy4Engineers](https://github.com/junyang0412/SINDy4Engineers) ⑂ | 面向工程师的 SINDy（稀疏非线性动力学辨识）交互教程：从数据里识别 ODE / PDE 项，得到可解释的降阶模型 | Interactive SINDy (sparse identification of nonlinear dynamics) tutorial for engineers |
| [nnodely](https://github.com/junyang0412/nnodely) ⑂ | 模型结构化神经网络（MSNN）：把物理结构（状态、输入、非线性项）直接编码进网络拓扑，用于物理系统建模与控制 | Model-structured neural network framework for modeling and control of physical systems |
| [nnodely-applications](https://github.com/junyang0412/nnodely-applications) ⑂ | nnodely / MSNN 的应用集：把模型结构化网络落到具体物理系统案例上 | Applications of model-structured neural networks using nnodely |
| [chrono](https://github.com/junyang0412/chrono) ⑂ | Project Chrono：开源多物理场 / 多体动力学 C++ 引擎，含 Chrono::Vehicle 车辆模块（轮胎、悬架、转向、动力总成、路面） | High-performance C++ library for multiphysics and multibody dynamics simulation |
| [chrono-collision](https://github.com/junyang0412/chrono-collision) ⑂ | Chrono 的碰撞检测配套（碰撞算法与性能分支） | Collision detection companion for Project Chrono |
| [chrono-projects](https://github.com/junyang0412/chrono-projects) ⑂ | Chrono 示例与项目集 | Example projects built on Project Chrono |
| [chrono-unity](https://github.com/junyang0412/chrono-unity) ⑂ | Chrono–Unity 集成：把多体动力学带进 Unity 场景 | Chrono-Unity integration |
| [chrono-unreal](https://github.com/junyang0412/chrono-unreal) ⑂ | Chrono–Unreal 集成：在 UE 里驱动 Chrono 动力学 | Chrono - Unreal engine integration |
| [gym-chrono](https://github.com/junyang0412/gym-chrono) ⑂ | 基于 PyChrono 的 OpenAI Gym 环境，用于强化学习训练 | Custom OpenAI Gym environments based on PyChrono |
| [gym-chronoV2](https://github.com/junyang0412/gym-chronoV2) ⑂ | gym-chrono 的第二代环境集（PyChrono） | Second-generation gym environments on PyChrono |
| [HILchrono](https://github.com/junyang0412/HILchrono) ⑂ | 人机在环（human-in-the-loop）实验代码，基于 Chrono | Code for human-in-the-loop experiments built off Chrono |
| [chrono-HIL](https://github.com/junyang0412/chrono-HIL) ⑂ | 基于 Chrono 的大规模高性能交通与驾驶仿真（原在 1.2 HIL 平台，按车辆动力学口径移入本档） | A Chrono-based, large-scale, high-performance traffic and driving simulation |
| [chrono-ros-bridge](https://github.com/junyang0412/chrono-ros-bridge) ⑂ | Chrono 与 ROS 的桥接（原在机器人索引 1.2 中间件与 ROS 生态） | ROS bridge for Project Chrono |
| [chrono-rag](https://github.com/junyang0412/chrono-rag) ⑂ | 面向 Project Chrono / PyChrono 的本地代码检索与带引用问答（RAG），查源码与用法 | Local code search and cited answers for Project Chrono and PyChrono |
| [Open-Car-Dynamics](https://github.com/junyang0412/Open-Car-Dynamics) ⑂ | TUMFTM 的车辆动力学多体仿真 C++ 库（Open Car Dynamics）：「按需细致、但尽量简单」的模块化建模，提供 Python / ROS 2 绑定、实验性 MATLAB 绑定，并用 Indy Autonomous Challenge 的 AV21 赛车实测数据做过验证 | C++ Implementation of a Multibody Vehicle Dynamics Simulation (TUMFTM) |
| [3d-road-geometry-coupling](https://github.com/junyang0412/3d-road-geometry-coupling) ⑂ | 三维路面几何耦合工具：把道路的三维几何（坡度、横坡、不平度）耦合进车辆动力学模型（TUMFTM） | Tool for modelling vehicle dynamics on three-dimensional roads |
| [GPTireUKF](https://github.com/junyang0412/GPTireUKF) ⑂ | 面向卡尔曼滤波的多向高斯过程轮胎模型：用 GP 学轮胎力特性并嵌进 UKF（TUMFTM） | Multidirectional Gaussian-Process Tire Models for Kalman Filtering |
| [Tire_Parameter_and_Uncertainty_Estimation](https://github.com/junyang0412/Tire_Parameter_and_Uncertainty_Estimation) ⑂ | 用贝叶斯优化从实车数据估计轮胎参数并给出不确定性（TUMFTM） | Tire Parameter and Uncertainty Estimation for Real-World Data with Bayesian Optimization |

> 外部参考——**Project Chrono 生态**：[Project Chrono 官网](https://projectchrono.org/)、[Chrono::Vehicle 模块文档](https://api.projectchrono.org/vehicle_index.html)（轮胎 / 悬架 / 转向 / 动力总成 / 路面与驾驶循环，可做 HIL 与实时车辆动力学）、[PyChrono 文档](https://api.projectchrono.org/pychrono_introduction.html)。
>
> 外部参考——**Open Car Dynamics（TUMFTM）**：上游原仓 [TUMFTM/Open-Car-Dynamics](https://github.com/TUMFTM/Open-Car-Dynamics)（Apache 2.0，C++20 / CMake / Docker；ROS 2 Humble & Jazzy、Ubuntu 22.04 & 24.04；论文 IV 2024 `10.1109/IV55156.2024.10588858`，软件归档 `10.5281/zenodo.21893356`）。
>
> 外部参考——**TUMFTM 车辆动力学与轮胎工具链**：[Open-Car-Dynamics](https://github.com/TUMFTM/Open-Car-Dynamics)、[3d-road-geometry-coupling](https://github.com/TUMFTM/3d-road-geometry-coupling)、[3DVehicleDynamicsStateEstimation](https://github.com/TUMFTM/3DVehicleDynamicsStateEstimation)（三维车辆动力学状态估计，本账号暂无 fork）、[GPTireUKF](https://github.com/TUMFTM/GPTireUKF)、[Tire_Parameter_and_Uncertainty_Estimation](https://github.com/TUMFTM/Tire_Parameter_and_Uncertainty_Estimation)。这一组的配套关系：Open-Car-Dynamics 出多体车辆模型，3d-road-geometry-coupling 给三维路面几何，GPTireUKF / Tire_Parameter 给轮胎力与参数不确定性，3DVehicleDynamicsStateEstimation 做状态估计。
>
> 外部参考——**MVSim（MRPT）**：[MRPT/mvsim](https://github.com/MRPT/mvsim)（本账号暂无 fork），BSD-3-Clause，2.5D 动力学多车 / 多机器人仿真器，C++ / Python API，可独立运行或走 ROS 1 / ROS 2。车型含差速与滑移转向、Ackermann、帶机械差速器（开式 / Torsen，2WD / 4WD）的 Ackermann 传动系；控制器有原始力矩、twist PID、理想 twist 与轨迹跟踪（路径完全可复现）；摩擦模型有 Coulomb、Ward-Iagnemma（越野）、椭圆（滑移角 + 滑移率），并有隨位置变化的摩擦区；传感器含 2D LiDAR（含 RPLidar A2）与可选 GPU 3D 光线追踪。自带交互式 GUI，也可 headless 跑 CI 与 Docker，文档在 [mvsimulator.readthedocs.io](https://mvsimulator.readthedocs.io)。

> 外部参考——**降阶模型 ROM / 代理模型 / PINN**：[DeepXDE](https://github.com/lululxvi/deepxde)（PINN、fPINN、DeepONet 等物理知情神经网络的库，`lululxvi`）。
>
> 外部参考——**可微仿真**：[JAX](https://github.com/jax-ml/jax)（可微、可 JIT、可自动并行的数值底座，Waymax / jax-md / jax-cfd 都建在它上面）；NVIDIA Warp 收录在[机器人索引 · 2. 机器人动力学仿真](index/robotics.md)。
>
> 外部参考——**GPU 并行物理引擎（Newton / MuJoCo Warp / Genesis）**：Genesis、NVIDIA Newton、MuJoCo Warp 按「机器人物理引擎」口径收录在[机器人索引 · 3.1 传统物理仿真平台](index/robotics.md)，此处只作交叉引用 —— [Genesis](https://github.com/junyang0412/Genesis)、[newton](https://github.com/junyang0412/newton)、[mujoco_warp](https://github.com/junyang0412/mujoco_warp)。
>
> 外部参考——**基于 AI 的模型降阶**：[SINDy4Engineers](https://github.com/paullililili/SINDy4Engineers)（上表 fork 的原仓）。
>
> 外部参考——**代理模型（surrogate）**：[Physics Factory demo](https://physicsfactory.beyondmath.com/login#demo)（BeyondMath）、[NVIDIA PhysicsNeMo](https://github.com/NVIDIA/physicsnemo)（原 Modulus）、[Luminary AI](https://luminary.ai/)（面向工程 PDE 的基础模型）、[Neural Concept](https://www.neuralconcept.com/platform)（CAE 代理模型平台）。
>
> 外部参考——**PINN / 模型结构化神经网络（MSNN）**：[Neu4Mes（MSNN 方法主页）](https://neu4mes.github.io/)；`nnodely` / `nnodely-applications` 上游见 [tonegas/nnodely](https://github.com/tonegas/nnodely)。

#### 2.6 其他场景、交通与地图工具 / Other scenario, traffic & map tools

> 交通流仿真、场景库 / 基准、OpenDRIVE / OpenSCENARIO 地图与场景编辑等工具由索引自动列出，见 [汽车索引](index/automotive.md) 的 2.6 小节。

### 3. 测试验证与数据记录 / Validation & data recording

> 按验证环节分三档：3.1 测试验证框架（用例、覆盖率、评测与证据生成）、3.2 功能安全与预期功能安全（FuSa / SOTIF 的安全评估与故障注入）、3.3 数据采集（MDF / XCP / 追踪设备与数据集接入）。完整清单见 [汽车索引 · 测试验证与数据记录](index/automotive.md)。

#### 3.1 测试验证框架 / Test & validation frameworks

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [opensbt-core](https://github.com/junyang0412/opensbt-core) | OpenSBT：模块化的搜索式测试框架，对自动驾驶系统做基于搜索的测试（可对接 CARLA / Prescan） | OpenSBT — modular framework for search-based testing of AD systems |
| [simfusion](https://github.com/junyang0412/simfusion) ⑂ | SimFusion：低保真度（LoFi）与高保真度（HiFi）仿真协同的 ADS 测试框架，用预测器编排测试放在哪一级保真度上执行（fortiss / TUM AST 组，ICSE'27 复现包） | Multi-fidelity simulation-based testing of automated driving systems |
| [autonomy_evaluation](https://github.com/junyang0412/autonomy_evaluation) ⑂ | Autonomy.Evaluation：按场景算出 3D 检测、轨迹偏差、临界度（TTC / THW / PET）、规则符合度、进度与舒适度等指标，产出基准证据 | Metrics-based evidence generation for benchmarking AD deployments |
| [coverage-emse-24](https://github.com/junyang0412/coverage-emse-24) ⑂ | EMSE 2024 论文《Can Search-Based Testing with Pareto Optimization Effectively Cover Failure-Revealing Test Inputs?》的复现包与评测结果 | Replication package of the EMSE'24 study on search-based testing coverage |
| [oss-fuzz](https://github.com/junyang0412/oss-fuzz) ⑂ | OSS-Fuzz：开源软件的持续模糊测试基础设施（把 fuzzing 做成 CI 里的常态） | Continuous fuzzing for open source software |
| [efmi-testcases](https://github.com/junyang0412/efmi-testcases) ⑂ | eFMI 官方测试用例集：用于演示与评估 eFMI 工具链的一致性 | Official eFMI test cases for evaluating eFMI tooling |
| [TestCases](https://github.com/junyang0412/TestCases) ⑂ | SU2（CFD 求解器）的回归测试用例集 | Test cases for SU2 |
| [FC-Planner](https://github.com/junyang0412/FC-Planner) ⑂ | FC-Planner：面向空中覆盖的高效全局规划器（ICRA 2024 UAV 最佳论文提名）——注意是「覆盖路径规划」，与测试覆盖率同名不同义，暂列此处待归位 | Efficient global planner for aerial coverage |
| [EA_Battery_SPMparameterization](https://github.com/junyang0412/EA_Battery_SPMparameterization) ⑂ | 降阶电化学锂电池模型：为快充控制预测不可测的电池内部状态（建模 / 参数化向，暂列此处） | Reduced-order electrochemical Li-ion battery model for fast-charging control |
| [CREAD](https://github.com/junyang0412/CREAD) ⑂ | CREAD：协同红队的 ADS 测试研究原型——在 HighwayEnv 里用多智能体（感知模糊器 + 变形验证器 + QD 式黑板编排）对比不同测试架构，做可归因的消融 | CREAD — collaborative red teaming for ADS testing in HighwayEnv (multi-agent, metamorphic validation, ablation) |

> 上游参考：[ruizhengu/CREAD](https://github.com/ruizhengu/CREAD) — 研究原型，当前重点是多智能体协同测试器（黑板共享 + QD 式调度）与简单非协同基线的消融对比。

> 上游参考：[ast-fortiss-tum/simfusion](https://github.com/ast-fortiss-tum/simfusion) — fortiss 与 TUM 自动化软件测试组（AST）的 SimFusion 复现包，论文见 ICSE'27。

> 厂商方案：[Determion GmbH — Solutions](https://determion.com/solutions) — nexosim 背后的德国公司（「Open Source. Safety-Critical. AI-Enabled.」）解决方案页：以开源实时仿真内核支撑安全关键系统的验证与虚拟测试（开源内核 nexosim 本体收录在 4.10 SDV 虚拟验证平台）。
> 厂商数据板块：[thinking-cars — Data](https://www.thinking-cars.de/index.html#data) — Thinking Cars 官网的数据板块：把指标驱动的 AD 基准评测与异构驾驶数据集（Waymo / nuScenes / MAN TruckScenes 等）做成可交付的产品形态，对应 3.1 的 autonomy_evaluation 与 3.3 的 autonomy_datasets。

#### 3.2 功能安全与预期功能安全 / Functional safety & SOTIF

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [halos-safe](https://github.com/junyang0412/halos-safe) ⑂ | NVIDIA Halos SAFE：加速自动驾驶安全验证的安全评估框架，把 FuSa / SOTIF 的要求落成可审计的证据生产流程 | NVIDIA Halos SAFE — safety evaluation framework accelerating AV validation |
| [halos-outside-in-safety](https://github.com/junyang0412/halos-outside-in-safety) ⑂ | NVIDIA Halos Outside-In Safety：用路侧 / 外部传感器扩展车端感知的安全蓝图，典型 SOTIF 思路（补足单车感知的盲区） | Halos Outside-In Safety Blueprint — extends perception with infrastructure sensors |
| [PyTorchALFI](https://github.com/junyang0412/PyTorchALFI) ⑂ | PyTorch 应用级故障注入（ALFI）：在算子 / 模型层注入故障，验证 AI 组件的鲁棒性与安全边界 | Application-level fault injection for PyTorch |
| [adas-sotif-validation-copilot](https://github.com/junyang0412/adas-sotif-validation-copilot) ⑂ | 闭环 AI copilot：自动做 SOTIF 失效分诊、给 OpenSCENARIO 场景打 schema 补丁，并驱动容器化的 esmini C++ 仿真跑回归 | Closed-loop AI copilot for automated SOTIF failure triage, OpenSCENARIO schema patching, and Dockerized esmini simulation |
| [adas-validation-agent](https://github.com/junyang0412/adas-validation-agent) ⑂ | 对学习型 SAE L2 ACC 做 SOTIF 式仿真验证：测试前先冻结验收准则、按曝光加权估计风险，用 LLM agent 找失效并与随机搜索 / 网格搜索对标 | SOTIF-style validation of a learned L2 ACC with LLM-agent failure discovery benchmarked against random and grid search |
| [LLM-SOTIF](https://github.com/junyang0412/LLM-SOTIF) ⑂ | 论文《A Comparative Evaluation of Large Vision-Language Models for 2D Object Detection under SOTIF Conditions》官方实现：比较 LVLM 在 SOTIF 条件下的 2D 检测能力 | Official implementation of the LVLM 2D detection comparison under SOTIF conditions |
| [SeeUnsafe](https://github.com/junyang0412/SeeUnsafe) ⑂ | 融合语言与视觉做交通事故识别、推理与视觉定位——把真实事故场景转成 SOTIF 触发条件的语料来源 | Language + vision for traffic accident identification, reasoning, and visual grounding |
| [automotive-claude-code-agents](https://github.com/junyang0412/automotive-claude-code-agents) ⑂ | 面向汽车软件工程的 Claude Code 子代理集合：ISO 26262、AUTOSAR、MISRA、网络安全与实时嵌入式约束（中文版见上游 `_CN` 仓） | Claude Code agents for automotive software engineering (ISO 26262 / AUTOSAR / MISRA / cybersecurity) |
| [deepeval](https://github.com/junyang0412/deepeval) ⑂ | LLM 评测框架：把「模型输出是否符合预期」写成可回归的评测用例，用于安全证据与失效分诊结论的自动核对 | The LLM evaluation framework |
| [evidently](https://github.com/junyang0412/evidently) ⑂ | 开源 ML / LLM 可观测性框架：评估、测试并监控模型输出与数据漂移 | Open-source ML and LLM observability — evaluate, test, and monitor |

> 上游与外部参考：`adas-sotif-validation-copilot` 原仓 [vibhavpan/adas-sotif-validation-copilot](https://github.com/vibhavpan/adas-sotif-validation-copilot)（SOTIF 失效分诊 copilot）；`adas-validation-agent` 原仓 [janlucakaestle/adas-validation-agent](https://github.com/janlucakaestle/adas-validation-agent)；`automotive-claude-code-agents` 中文版上游 [BrianSong123/automotive-claude-code-agents_CN](https://github.com/BrianSong123/automotive-claude-code-agents_CN)；[AutoZYX-Labs](https://github.com/AutoZYX-Labs)（ADS 安全 / FuSa / SOTIF 组织，17 个仓）；[Evidently AI](https://github.com/evidentlyai)（ML/LLM 可观测性工具组织）；[DeepEval 官网](https://deepeval.com/)（LLM 评测指标与文档）。

#### 3.3 数据采集 / Data acquisition & recording

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [asammdf](https://github.com/junyang0412/asammdf) ⑂ | ASAM MDF / MF4 测量数据文件的快速读写与编辑（Python） | Fast Python reader and editor for ASAM MDF / MF4 files |
| [mdflib](https://github.com/junyang0412/mdflib) ⑂ | ASAM MDF 数据格式的 C++ 实现 | Implementation of the ASAM MDF data file |
| [OpenXCP](https://github.com/junyang0412/OpenXCP) ⑂ | 开源 XCP 测量与标定系统，面向汽车 ECU | Open-source XCP measurement and calibration system for automotive ECUs |
| [pytrace](https://github.com/junyang0412/pytrace) ⑂ | SEGGER J-Link / J-Trace 的 Python SDK：ETM 指令追踪、代码覆盖率、RTT / SWO 与目标控制 | Python SDK for J-Link / J-Trace — ETM trace, code coverage, RTT/SWO |
| [dssad-host](https://github.com/junyang0412/dssad-host) | GB 44497-2024 的 L3+ 自动驾驶数据记录系统（DSSAD）上位机 | Host tool for DSSAD per GB 44497-2024 |
| [Fast-DDS-statistics-backend](https://github.com/junyang0412/Fast-DDS-statistics-backend) ⑂ | eProsima Fast DDS 统计后端：采集并处理 DDS 通信的统计测量 | Fast DDS Statistics Backend — collection and procession of statistics |
| [autonomy_datasets](https://github.com/junyang0412/autonomy_datasets) ⑂ | Autonomy.Datasets：把 Waymo、nuScenes、MAN TruckScenes、NVIDIA Alpamayo、Zenseact 等异构数据集统一成 ROS 2 接口（预切 Rosbag） | Unified ROS 2 interface for heterogeneous driving datasets |
| [halos-data-science](https://github.com/junyang0412/halos-data-science) ⑂ | NVIDIA Halos Data Science：把仿真与验证数据结合起来的统计分析工具，用于压缩不确定度 | Halos Data Science — statistical tools combining simulation and validation data |
| [FrequencyResponseAutomation](https://github.com/junyang0412/FrequencyResponseAutomation) ⑂ | 用 TAM API 自动化扫频（频率响应）测量的最小示例 | Minimal example automating frequency-response measurement via TAM API |
| [MimicNow](https://github.com/junyang0412/MimicNow) ⑂ | MimicNow：借世界模型课程在数分钟内完成大规模、全覆盖的动作捕捉 | Full-coverage large-scale motion tracking via world-model curricula |
| [databeam](https://github.com/junyang0412/databeam) ⑂ | DataBeam：面向复杂测量场景的 DAQ 框架（多源测量任务的采集编排） | A DAQ framework to enable complex measurement scenarios |
| [kura](https://github.com/junyang0412/kura) ⑂ | Kura：以 VSS 为中心的车载信号处理、数据管理与 C/S 通信平台（Rust，gRPC 服务 + 可插拔数据库后端） | VSS-centred vehicle signal processing, data management and client/server platform (Rust, gRPC) |
| [jblambda](https://github.com/junyang0412/jblambda) ⑂ | 边缘部署的 ROS 2 lambda：按事件智能触发自动驾驶数据记录的轻量构件 | Edge-deployed ROS 2 lambdas for event-based data recording |
| [omega-prime](https://github.com/junyang0412/omega-prime) ⑂ | Omega-Prime：真值交通数据的数据模型、数据格式与 Python 库（MCAP 容器） | Data model, data format and Python library for ground-truth traffic data |
| [ASAM-CMP-Modules](https://github.com/junyang0412/ASAM-CMP-Modules) ⑂ | ASAM CMP 的 Capture Module 与 Data Sink 参考实现（openDAQ 功能块形式） | ASAM CMP Capture Module and Data Sink openDAQ function blocks |
| [event_detector_db_recording](https://github.com/junyang0412/event_detector_db_recording) ⑂ | ROS 2 event detector 框架的 action 插件：把缓冲区数据写入数据库 | Action plugin writing buffered data from the event detector into a database |
| [event_detector_recording_trigger](https://github.com/junyang0412/event_detector_recording_trigger) ⑂ | ROS 2 event detector 的 action 插件：命中事件时触发一个或多个节点的 rosbag 录制 | Action plugin triggering rosbag recording on one or more nodes |
| [event_detector_examples](https://github.com/junyang0412/event_detector_examples) ⑂ | ROS 2 event detector 框架的使用示例 | Examples for using the ROS 2 event detector framework |

> 上游参考：thinking-cars 的 [autonomy_evaluation](https://github.com/thinking-cars/autonomy_evaluation)（指标驱动的 AD 基准评测，3.1）与 [autonomy_datasets](https://github.com/thinking-cars/autonomy_datasets)（异构数据集统一 ROS 2 接口，3.3）；该组织另有 4 个仓（autoware_multi_object_tracker、autoware_lidar_centerpoint、focalformer3d_detector、alpamayo2_foundation_model）尚未 fork。

> 外部参考——**ASAM CMP**：[ASAM CMP 标准页](https://www.asam.net/standards/detail/cmp/)（Capture Module Protocol，采集模块与接收端的统一协议，AUTOSAR / SOME-IP 时代的测量采集底座）。
>
> 外部参考——**数据格式**：[omega-prime-trajdata](https://github.com/ika-rwth-aachen/omega-prime-trajdata)（基于 betterproto2 的 trajdata fork + 转 Omega-Prime 的转换器）、[omega-prime-ros](https://github.com/ika-rwth-aachen/omega-prime-ros)（Docker 化的 ROS 2 Bag → Omega-Prime MCAP 转换）、原仓 [ika-rwth-aachen/omega-prime](https://github.com/ika-rwth-aachen/omega-prime)。
>
> 外部参考——**ROS 下事件记录软件**：[ika-rwth-aachen/event_detector](https://github.com/ika-rwth-aachen/event_detector)（ROS 2 事件检测框架本体，本账号 fork 在「感知与融合」组）。
>
> 外部参考——**采集与日志平台**：[Kvaser Edge Platform](https://www.kvaser.cn/kvaser-edge-platform/)（车载数据记录与远程诊断的边缘平台）、[Sonatus FastLane](https://www.sonatus.com/products/fastlane-platform/)（车端数据采集与云端分发平台）、[virtual-vehicle/databeam](https://github.com/virtual-vehicle/databeam) 原仓。

### 4. SDV 平台软件 / SDV platform software

> 本节按《SDV平台软件综述》章节设二级子类，完整清单见 [汽车索引 · SDV 平台软件](index/automotive.md)。人工策展 4.1–4.11；4.12–4.15（云端 AI 编排、SDV 项目与参考栈、商用车平台、自动测试软件）与 4.16 其他 SDV 资源随索引列出（4.10、4.11、4.13–4.15 小节另附外部参考链接）。XaC（一切皆是代码）已从这里迁到第 8 组 8.1；原 4.11「基于 AI 的 Dark Factory」整组已并入 8.3 AI Native SDLC。

#### 4.1 中间件 · 应用层接口 / Application-layer APIs

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [mifsa](https://github.com/junyang0412/mifsa) | 面向 SOA 的车载中间件框架 | Middleware framework for SOA-based automotive |
| [openvehicle-api](https://github.com/junyang0412/openvehicle-api) ⑂ | Eclipse Open Vehicle API：C++ 框架，把车辆功能写成可组合的「服务 / 应用」，经 CAN socket 或 SIL Kit 收发车内信号 | Eclipse Open Vehicle API — C++ framework for composable vehicle functions and services, talking to in-vehicle signals over CAN sockets or SIL Kit |

#### 4.2 操作系统 OS / Operating systems & RTOS

> 车规与嵌入式操作系统集中在这里：seL4 微内核及其用户态生态、QNX、AUTOSAR / OSEK 实时内核，以及 FreeRTOS / Zephyr / ThreadX / NuttX / RT-Thread 等 RTOS 家族。索引里共 45 个，下面只列策展过的一部分。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [seL4](https://github.com/junyang0412/seL4) ⑂ | seL4 微内核：形式化验证的分离内核，既能当 OS 也能当 hypervisor 的底座 | The seL4 microkernel |
| [microkit](https://github.com/junyang0412/microkit) ⑂ | seL4 上的轻量 OS 框架 | A simple operating system framework for the seL4 microkernel |
| [lionsos](https://github.com/junyang0412/lionsos) ⑂ | 基于 seL4 的安全操作系统 | A secure, fast and adaptable OS based on the seL4 microkernel |
| [sddf](https://github.com/junyang0412/sddf) ⑂ | seL4 设备驱动框架 | Interfaces, libraries and tools for writing device drivers for seL4 |
| [seL4-nix-utils](https://github.com/junyang0412/seL4-nix-utils) ⑂ | seL4 生态的 Nix 构建工具 | Nix tooling for the seL4 microkernel & ecosystem |
| [rust-sel4](https://github.com/junyang0412/rust-sel4) ⑂ | seL4 用户态的 Rust 支持 | Rust support for seL4 userspace |
| [linuxqvmguestshmdriver](https://github.com/junyang0412/linuxqvmguestshmdriver) ⑂ | QNX 侧的共享内存内核驱动（QNX host 与 Linux guest 互通） | Linux kernel driver to access QNX shared memory |
| [cyberQNX](https://github.com/junyang0412/cyberQNX) ⑂ | QNX 相关实验仓库 | QNX-related experiments |
| [trampoline](https://github.com/junyang0412/trampoline) ⑂ | AUTOSAR OS 的 POSIX 仿真环境：在 Linux 上跑 AUTOSAR OS，覆盖 OSEK/VDX 语义 | TRAMPOLINE — simulation environment for AUTOSAR operating systems |
| [erika3](https://github.com/junyang0412/erika3) ⑂ | ERIKA Enterprise：OSEK/VDX 与 AUTOSAR 兼容的实时内核 | ERIKA Enterprise — OSEK/VDX & AUTOSAR-compliant RTOS |
| [phoenix-rtos-kernel](https://github.com/junyang0412/phoenix-rtos-kernel) ⑂ | Phoenix-RTOS 微内核 | Phoenix-RTOS microkernel repository |
| [FreeRTOS](https://github.com/junyang0412/FreeRTOS) ⑂ | FreeRTOS 实时内核 | FreeRTOS kernel |
| [zephyr](https://github.com/junyang0412/zephyr) ⑂ | Zephyr RTOS | Zephyr RTOS |
| [threadx](https://github.com/junyang0412/threadx) ⑂ | Eclipse ThreadX（原 Azure RTOS） | Eclipse ThreadX |
| [nuttx](https://github.com/junyang0412/nuttx) ⑂ | Apache NuttX：面向 MCU 的 POSIX 风格 RTOS | Apache NuttX |
| [rt-thread](https://github.com/junyang0412/rt-thread) ⑂ | RT-Thread 实时操作系统 | RT-Thread |
| [genode](https://github.com/junyang0412/genode) ⑂ | Genode OS 框架：组件化 OS 与分离内核抽象 | Genode OS framework |
| [RIOT](https://github.com/junyang0412/RIOT) ⑂ | RIOT：面向 IoT 的开源 OS | RIOT — the friendly IoT operating system |
| [uC-OS3](https://github.com/junyang0412/uC-OS3) ⑂ | Micrium µC/OS-III | Micrium µC/OS-III |
| [contiki](https://github.com/junyang0412/contiki) ⑂ | Contiki：IoT 操作系统 | Contiki OS |

#### 4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）/ Communication middleware

> 本子类里 Eclipse uProtocol 系列单独成串（索引中共 14 个）：规范 / 核心 API / SDK 在底层，语言库（Rust、C++）、TCK、Zenoh 与 SOME/IP 传输、Linux uPlatform、模拟器在上层，Blueprint 示例收尾。TSN 与 SOME/IP / DDS 的互通实验也在这一节。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [someip-video-streaming-app](https://github.com/junyang0412/someip-video-streaming-app) | 基于 SOME/IP 的摄像头视频流示例 | Stream webcam video between two SOME/IP apps |
| [IDL2DDS](https://github.com/junyang0412/IDL2DDS) | IDL 到 DDS 的接口转换 | IDL to DDS tooling |
| [TSN-INSIM](https://github.com/junyang0412/TSN-INSIM) ⑂ | INSIM：面向 TSN 车载网络的模块化仿真平台（车载以太网拓扑、门控调度、流量注入） | INSIM — modular simulation platform for TSN-based in-vehicle networks |
| [OpenAvnu](https://github.com/junyang0412/OpenAvnu) ⑂ | Avnu 维护的 AVB/TSN 协议栈参考实现（gPTP、FQTSS、SRP、MSRP） | OpenAvnu — Avnu-sponsored AVB/TSN stack reference implementation (gPTP, FQTSS, SRP, MSRP) |
| [dds-tsn](https://github.com/junyang0412/dds-tsn) ⑂ | NXP 的 DDS + TSN 集成示例：把 DDS 发布订阅流量跑在 TSN 时间敏感网络上，演示优先级、流量整形与门控调度的组合 | Example project of DDS-TSN integration |
| [uprotocol-spec](https://github.com/junyang0412/uprotocol-spec) ⑂ | uProtocol 规范：uTransport / uAttributes / 命名与路由约定 | uProtocol Specifications |
| [uprotocol-core-api](https://github.com/junyang0412/uprotocol-core-api) ⑂ | uProtocol 核心 API 定义（protobuf） | uProtocol core API (protobuf definitions) |
| [uprotocol-sdk-cpp](https://github.com/junyang0412/uprotocol-sdk-cpp) ⑂ | uProtocol 的 C++ SDK | uProtocol C++ SDK |
| [up-rust](https://github.com/junyang0412/up-rust) ⑂ | uProtocol 的 Rust 语言库：uPClient / uTransport 抽象与类型系统 | uProtocol Language Specific Library for Rust |
| [up-cpp-client](https://github.com/junyang0412/up-cpp-client) ⑂ | uProtocol 的 C++ 客户端（CAN Translator 场景） | uProtocol C++ client for CAN Translator |
| [up-tck](https://github.com/junyang0412/up-tck) ⑂ | uProtocol 测试兼容性套件：校验各语言实现行为一致 | uProtocol Test Compatibility Kit |
| [up-client-zenoh-cpp](https://github.com/junyang0412/up-client-zenoh-cpp) ⑂ | 连到 Zenoh 版 uTransport 的 C++ 客户端 | C++ client library to connect to the zenoh implementation of uProtocol |
| [up-transport-vsomeip-rust](https://github.com/junyang0412/up-transport-vsomeip-rust) ⑂ | 基于 vsomeip（SOME/IP）的 Rust uPClient | Rust uPClient for vsomeip (SOME/IP) |
| [up-client-vsomeip-cpp](https://github.com/junyang0412/up-client-vsomeip-cpp) ⑂ | 基于 vsomeip 的 C++ uPClient | C++ uPClient for vsomeip (SOME/IP) |
| [uprotocol-platform-linux-zenoh](https://github.com/junyang0412/uprotocol-platform-linux-zenoh) ⑂ | 基于 Zenoh uTransport 的 Linux uPlatform | Linux uPlatform based off the Zenoh uTransport |
| [up-simulator](https://github.com/junyang0412/up-simulator) ⑂ | uProtocol 模拟器：模拟 zenoh / android / cloud 等其他实现，便于端到端联调 | Simulator implementation of uProtocol to simulate other implementations |
| [up-zenoh-example-cpp](https://github.com/junyang0412/up-zenoh-example-cpp) ⑂ | 用 up-client-zenoh-cpp 的 C++ 示例应用与服务 | C++ example application and service that utilizes up-client-zenoh-cpp |
| [up-vsomeip-helloworld](https://github.com/junyang0412/up-vsomeip-helloworld) ⑂ | COVESA uServices 的 HelloWorld 机械臂示例 | COVESA/uServices HelloWorld example |
| [service-to-signal](https://github.com/junyang0412/service-to-signal) ⑂ | Eclipse uProtocol 的 service-to-signal 蓝图示例 | service-to-signal blueprint showcasing Eclipse uProtocol |
| [FLYNC](https://github.com/junyang0412/FLYNC) ⑂ | Technica Engineering 的 FLYNC（FLexible YAML-based Network Configuration）：用 YAML 描述整车网络配置，配套 schema 与 SDK，做分层校验、配置即代码与 CI 集成 | FLYNC — FLexible Yaml-based Network Configuration: repository-native, configuration-as-code model and SDK for vehicle networks |

#### 4.4 中间件 · S-CORE 软件栈 / Eclipse S-CORE stack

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

#### 4.5 中间件 · 数据抽象层（KUKSA / VSS）/ Data abstraction layer

> 索引里共 21 个：KUKSA 全套（val / databroker / providers / services）、VSS 规范与工具链、IFEX，以及 W3C VISS 系列（automotive-viss2 / vehicle-information-service / vissr-integration）。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [kuksa.val](https://github.com/junyang0412/kuksa.val) ⑂ | KUKSA.val：基于 VSS 的车辆信号数据代理 | KUKSA.val — VSS-based vehicle signal data broker |
| [kuksa-databroker](https://github.com/junyang0412/kuksa-databroker) ⑂ | KUKSA databroker 服务 | KUKSA databroker service |
| [kuksa-can-provider](https://github.com/junyang0412/kuksa-can-provider) ⑂ | CAN 信号到 KUKSA/VSS 的映射 | Maps CAN signals into KUKSA/VSS |
| [vehicle_signal_specification](https://github.com/junyang0412/vehicle_signal_specification) ⑂ | VSS 规范本体：COVESA 定义的车端数据模型（信号树、类型、单位） | VSS spec — COVESA's standardized vehicle data model (signal tree, types, units) |
| [vss-tools](https://github.com/junyang0412/vss-tools) ⑂ | VSS 工具链：vspec 编译、overlay 处理与格式导出（YAML / binary / JSON / CSV） | VSS tooling — vspec compiler, overlay handling and export to YAML/Binary/JSON/CSV |
| [ifex](https://github.com/junyang0412/ifex) ⑂ | COVESA IFEX：接口描述格式互转框架（IFEX core model） | COVESA IFEX — Interface Exchange Framework for converting interface/API descriptions |
| [Unreal-car-simulation-demo](https://github.com/junyang0412/Unreal-car-simulation-demo) ⑂ | Unreal 引擎内用 VSS 数据驱动的整车仿真 Demo | Car simulation inside Unreal Engine driven by VSS data |
| [automotive-viss2](https://github.com/junyang0412/automotive-viss2) ⑂ | W3C automotive-viss2：VISS 2.0 的 VISSR 参考实现，把车端信号以 WebSocket/HTTP 服务形式暴露 | W3C automotive-viss2 — VISSR reference implementation of VISS 2.0 |
| [vehicle-information-service](https://github.com/junyang0412/vehicle-information-service) ⑂ | W3C Vehicle Information Service 标准（VISS）的一个实现 | Implementation of the W3C Vehicle Information Service standard |
| [vissr-integration](https://github.com/junyang0412/vissr-integration) ⑂ | VISSR 与数据层实时同步的概念验证示例（证明 VISS 可对接 VSS/KUKSA 一类数据源） | PoC demonstrating real-time synchronization between VISSR and the vehicle data layer |

#### 4.6 中间件 · 车端运行时与编排 / Runtime & orchestration

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [TIMPANI](https://github.com/junyang0412/TIMPANI) | 时间触发的工作负载调度器 | Time-triggered workload scheduler |
| [edms-examples](https://github.com/junyang0412/edms-examples) | ETAS 确定性中间件（EDMS）入门示例 | Tutorials for the ETAS Deterministic Middleware Solution |
| [leda](https://github.com/junyang0412/leda) ⑂ | Eclipse Leda：基于 Yocto 的 SDV.EDGE 发行版 | Eclipse Leda — Yocto-based SDV.EDGE image |
| [leda-example-applications](https://github.com/junyang0412/leda-example-applications) ⑂ | Leda / Velocitas / Kuksa 的车载应用示例 | Vehicle app examples for Leda, Velocitas and Kuksa |
| [eclipse-sdv-e2e-demo-blueprint](https://github.com/junyang0412/eclipse-sdv-e2e-demo-blueprint) ⑂ | Eclipse SDV 端到端演示蓝图 | Eclipse SDV end-to-end demo blueprint |
| [ssam](https://github.com/junyang0412/ssam) ⑂ | SSAM：面向 OCI 容器的快速启动与持续运行时完整性校验（现代摩比斯 Hyundai Mobis 开源） | Solution for fast execution of container-native apps and continuous runtime integrity verification |

> 外部参考（本账号暂无对应仓库）：[Eclipse BlueChi](https://github.com/eclipse-bluechi/bluechi) — 基于 systemd 的多节点服务控制器，面向节点数固定、需要满足功能安全等高监管要求的场景。BlueChi 相关仓库 fork 过来后会自动落入本组。

> 上游参考：[mobis-oss/ssam](https://github.com/mobis-oss/ssam) — 现代摩比斯（Hyundai Mobis）开源，容器原生应用快速启动 + 运行时完整性校验；本页 ssam 即其 fork。

#### 4.7 MBSE 与建模 / MBSE & modeling

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [ascet](https://github.com/junyang0412/ascet) | ASCET-DEVELOPER 社区资料 | ASCET-DEVELOPER community |
| [ascet-workflows-demo](https://github.com/junyang0412/ascet-workflows-demo) | ASCET 在 CI/CD 流水线中的用法 | Using ASCET-DEVELOPER in a CI/CD pipeline |
| [tum_hal4sdv_model_mapper](https://github.com/junyang0412/tum_hal4sdv_model_mapper) ⑂ | TUM 的 HAL4SDV 模型映射器：用 LLM 在 Ecore/XMI 与 SysML v2 之间做模型转换，配 PyEcore / SysML v2 实例与元模型校验器 | LLM-driven model mapping and validation between Ecore/XMI and SysML v2 |
| [SoftwareDefinedVehicleModelingLanguage](https://github.com/junyang0412/SoftwareDefinedVehicleModelingLanguage) ⑂ | SDVML：面向 SDV 的时序建模 DSL（EPL-2.0），把功能链与 HAL 的时序约束写成可分析的规范 | SDVML — a simple DSL for SDV understandable timing analysis |
| [mrtccsl](https://github.com/junyang0412/mrtccsl) ⑂ | MRTCCSL 工具链（OCaml）：CCSL 及其随机 / 模块化 / 实时扩展的解析、仿真出 trace、符号分析与行为调试 | MRTCCSL toolset (OCaml) — CCSL with stochastic, modular and real-time extensions: parsing, simulation, symbolic analysis |
| [sdv_experiments](https://github.com/junyang0412/sdv_experiments) ⑂ | HAL / SDV 时序实验：CADP 概率查询算 deadline miss 风险、从 trace 抽反应时间，用例为 AEB | Timing experiments for HAL / SDV: CADP probabilistic queries, reaction-time extraction from traces (AEBS use case) |
| [capella](https://github.com/junyang0412/capella) ⑂ | Eclipse Capella：基于 Arcadia 方法的开源 MBSE 建模工具（模型、图与属性全在平台内） | Eclipse Capella — open-source MBSE modeling workbench based on Arcadia |
| [py-capellambse](https://github.com/junyang0412/py-capellambse) ⑂ | Capella 模型的 Python 无界面（headless）读写库：不开客户端也能遍历 / 校验 / 导出模型 | Python-Capellambse — headless access to Capella models |
| [capella-collab-manager](https://github.com/junyang0412/capella-collab-manager) ⑂ | Capella 项目多人协作平台：模型库 + 按需会话容器 + 权限管理 | Capella Collaboration Manager — web app for collaborating on Capella projects |
| [capella-dockerimages](https://github.com/junyang0412/capella-dockerimages) ⑂ | Capella 及配套工具的 Docker 镜像集合，一键搭出可复现的建模 / CI 环境 | Docker images for MBSE tooling around Capella |
| [capella-model-explorer](https://github.com/junyang0412/capella-model-explorer) ⑂ | 把 Capella 模型渲染成「文档式」文本与图形视图的 Web 应用，给非 MBSE 干系人看模型 | Web app exposing Capella models through auto-generated textual and graphical views |
| [capella-context-diagrams-demonstrator](https://github.com/junyang0412/capella-context-diagrams-demonstrator) ⑂ | Capella 上下文图（Context Diagram）生成的演示器，Docker 一键起服务 | Demonstrator for Capella context diagrams |
| [capella-polarion](https://github.com/junyang0412/capella-polarion) ⑂ | capella2polarion：Capella 模型与 Polarion 需求工作项的双向同步 | capella2polarion — bi-directional integration of Capella and Polarion |
| [mbse-handbook](https://github.com/junyang0412/mbse-handbook) ⑂ | DBS 的 MBSE 手册：用 Eclipse Capella 做建模的方法与工程实践 | DBS MBSE Handbook — modeling with Eclipse Capella |

#### 4.8 车规 Hypervisor 与虚拟化 / Automotive hypervisors & virtualization

> 能独立作为量产平台的 hypervisor / 分离内核 / 微内核归这里，纯仿真组件（QEMU、SystemC、ISS、模拟器）留在第 1 组。seL4 微内核及其用户态生态（microkit / lionsos / sddf）已移到 4.2 操作系统 OS。L4Re 一族整套放在本节：Fiasco.OC 微内核 + l4re-core 用户态运行时 + uvmm / tvmm 两个 VMM + libvcpu、tinit，索引里共 25 个。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [gunyah-hypervisor](https://github.com/junyang0412/gunyah-hypervisor) ⑂ | 高通 Gunyah：面向强安全与模块化的 Type-1 虚拟机监控器 | Gunyah is a Type-1 hypervisor designed for strong security, performance and modularity. |
| [gunyah-c-runtime](https://github.com/junyang0412/gunyah-c-runtime) ⑂ | Gunyah 裸机 VM 的精简 C 运行时 | A small C runtime for bare-metal VMs on the Gunyah Hypervisor. |
| [gunyah-resource-manager](https://github.com/junyang0412/gunyah-resource-manager) ⑂ | Gunyah 的 Root VM 资源管理器 | A Root VM supporting virtualization with the Gunyah Hypervisor. |
| [acrn-hypervisor](https://github.com/junyang0412/acrn-hypervisor) ⑂ | Intel 主导的 ACRN 虚拟机监控器 | Project ACRN hypervisor |
| [NOVA](https://github.com/junyang0412/NOVA) ⑂ | NOVA 微虚拟机监控器（x86 微内核式） | NOVA Microhypervisor |
| [xen](https://github.com/junyang0412/xen) ⑂ | Xen 虚拟机监控器 | Xen Hypervisor |
| [hexagon-hypervisor](https://github.com/junyang0412/hexagon-hypervisor) ⑂ | 高通 Hexagon 处理器上的轻量 OS / Hypervisor（h2） | Hexagon Hypervisor (AKA h2) is a light weight OS / Hypervisor for the Qualcomm Hexagon processor family |
| [lib-coqoshv-smevent](https://github.com/junyang0412/lib-coqoshv-smevent) ⑂ | COQOS Hypervisor 状态管理事件库 | COQOS Hypervisor State Manager Event Library |
| [jailhouse](https://github.com/junyang0412/jailhouse) ⑂ | 基于 Linux 的静态分区虚拟机监控器 | Linux-based partitioning hypervisor |
| [bao-hypervisor](https://github.com/junyang0412/bao-hypervisor) ⑂ | Bao 轻量静态分区虚拟机监控器 | Bao, a Lightweight Static Partitioning Hypervisor |
| [hvisor](https://github.com/junyang0412/hvisor) ⑂ | 面向边缘设备的极简 Type-1 Rust 虚拟机监控器 | Minimal type-1 Rust hypervisor for edge devices |
| [safeg-auto](https://github.com/junyang0412/safeg-auto) ⑂ | 面向汽车控制系统的虚拟机监控器 | Hypervisor for Automotive Control Systems |
| [rtshyper](https://github.com/junyang0412/rtshyper) ⑂ | 基于 Rust 的混合关键系统嵌入式虚拟机监控器 | An embedded hypervisor for mixed-critical system based on Rust |
| [l4_virtio-net-switch](https://github.com/junyang0412/l4_virtio-net-switch) ⑂ | 多 VIRTIO 网卡的虚拟网络交换机 | Virtual network switch for multiple VIRTIO network devices |
| [remote-virtio-gpu](https://github.com/junyang0412/remote-virtio-gpu) ⑂ | UnifiedHMI 的 virtio-gpu 客户端 / 服务端渲染 | Client-server rendering engine from the UnifiedHMI project |
| [qemu-gzvm](https://github.com/junyang0412/qemu-gzvm) ⑂ | MediaTek GenieZone 虚拟化的 QEMU 支持 | MediaTek GenieZone Hypervisor for QEMU |
| [a653rs](https://github.com/junyang0412/a653rs) ⑂ | ARINC 653 分区抽象库（与 hypervisor 无关的分区编程） | Arinc653 abstraction library for hypervisor independent partition programming |
| [vdds](https://github.com/junyang0412/vdds) ⑂ | 基于 virtio 环形缓冲区与共享内存的 DDS | VDDS — Virtio ring buffer & shared-memory based DDS |
| [M3](https://github.com/junyang0412/M3) ⑂ | TU Dresden 的 M3 微内核（异构众核上的微内核系统） | Microkernel-based system for heterogeneous manycores |
| [fiasco](https://github.com/junyang0412/fiasco) ⑂ | Fiasco.OC 微内核（L4Re 运行时系统的基础） | The development version of the Fiasco.OC microkernel |
| [l4re-core](https://github.com/junyang0412/l4re-core) ⑂ | L4Re 操作系统核心组件：L4 Runtime Environment 的 C++ 用户态运行时（sigma0 / moe / ned 等） | The core components of the L4Re operating system |
| [libvcpu](https://github.com/junyang0412/libvcpu) ⑂ | 在 L4Re 上操作 vCPU 的便捷库，写 VMM 的公共底座 | Convenience library for working with vCPUs on L4Re |
| [uvmm](https://github.com/junyang0412/uvmm) ⑂ | L4Re 的通用虚拟机监控器（基于 ARM 虚拟化扩展跑 Linux 等 guest） | Virtual machine monitor for L4Re |
| [tvmm](https://github.com/junyang0412/tvmm) ⑂ | 面向 MPU（无 MMU）平台的 L4Re 虚拟机监控器 | Virtual machine monitor for L4Re when running on MPU-based systems |
| [tinit](https://github.com/junyang0412/tinit) ⑂ | L4Re 的资源受限平台启动组件（按配置拉起 task / vCPU） | L4Re component that brings up the system on resource-constrained platforms |

#### 4.9 标定与诊断 / Calibration & diagnostics

> 按《SDV平台软件综述》归位：SOVD / ODX / UDS / XCP 等诊断与标定工具链集中在这里（索引里共 22 个，下面只列策展过的一部分）。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [opensovd](https://github.com/junyang0412/opensovd) ⑂ | Eclipse OpenSOVD 主仓库：SOVD（ISO 17978）服务端与参考实现 | Eclipse OpenSOVD main repository |
| [OpenSOVD-flash-client](https://github.com/junyang0412/OpenSOVD-flash-client) ⑂ | 开源 SOVD 诊断与刷写客户端 | A modern, open-source SOVD (ISO 17978) diagnostic and flashing client for the Eclipse OpenSOVD ecosystem |
| [OpenSOVD-native-server](https://github.com/junyang0412/OpenSOVD-native-server) ⑂ | OpenSOVD 原生服务端实现（Rust） | Native OpenSOVD server implementation |
| [fault-lib](https://github.com/junyang0412/fault-lib) ⑂ | OpenSOVD 故障库：DTC 与故障处理逻辑 | OpenSOVD Fault Library |
| [CANexus-Studio](https://github.com/junyang0412/CANexus-Studio) ⑂ | 跨平台 CAN 工程工具：CANopen 网络浏览器 + 报文分析 | Cross-platform CAN engineering app with a CANopen network explorer |
| [xcp-studio](https://github.com/junyang0412/xcp-studio) ⑂ | Windows 优先的 ECU 测量与标定工作站（Rust XCP/CAN 后端 + React UI） | Windows-first ECU measurement & calibration workstation (Rust XCP backend, React UI) |
| [odex.viewer](https://github.com/junyang0412/odex.viewer) ⑂ | 奔驰开源的 Web 版 ODX（ISO 22901）诊断数据浏览器：后端 REST API + 前端可视化，单机只需 Python 3.10+ | Mercedes-Benz odex.viewer — web-based viewer for ODX (ISO 22901) diagnostic data |

#### 4.10 SDV 虚拟验证平台 / SDV virtual validation platforms

> 虚拟 ECU、数字孪生与 MIL/SIL 下的系统级验证：X-Verse 三件套（平台 / 蓝图 / 工作室）、Taktflow 的 QNX 产线与测试栈、V-DriveTwin 的 ADAS SIL 平台、sdv_lab，以及 nexosim、VEW 两个通用仿真基座。索引里共 11 个，下面全部列出；外部平台与厂商（本账号没有对应仓库）另附参考链接。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [hephaestus](https://github.com/junyang0412/hephaestus) ⑂ | Eclipse SDV Hephaestus 项目官网（Hugo + GitHub Pages，SDV 工具链） | Eclipse SDV Hephaestus website — Hugo-based site for the Hephaestus SDV tooling project |
| [Masonry](https://github.com/junyang0412/Masonry) ⑂ | 砌体结构多体仿真（Chrono::Engine 中间件）；本质是通用多体仿真示例，暂随本组列出 | Multibody simulation of masonry structures using Chono::Engine middleware |
| [nexosim](https://github.com/junyang0412/nexosim) ⑂ | 高性能异步离散事件仿真框架（Determion，Rust） | High-performance asynchronous computation framework for system simulation |
| [sdv_lab](https://github.com/junyang0412/sdv_lab) ⑂ | 可模块化组装、贴近真实的赛博物理 SDV 开发环境 | Simulate a realistic, modular, and cyber-physical Software-Defined Vehicle (SDV) development environment |
| [taktflow-eclipsesdv-testing](https://github.com/junyang0412/taktflow-eclipsesdv-testing) ⑂ | Taktflow 基于 QNX 的 Pi 平台 + Eclipse SDV 工具链测试框架 | Eclipse SDV testing framework for Taktflow Systems — QNX-based Pi platform testing |
| [taktflow-embedded-production](https://github.com/junyang0412/taktflow-embedded-production) ⑂ | ARXML 架构、代码生成工具链与量产配置 | Taktflow Embedded Production — ARXML architecture, codegen tooling, production configs |
| [V-DriveTwin](https://github.com/junyang0412/V-DriveTwin-Virtual-ECU-Digital-Twin-ADAS-Software-in-the-Loop-Platform) ⑂ | 虚拟 ECU + 虚拟 CAN + 数字孪生的 ADAS SIL 平台 | Virtual ECUs, virtual CAN communication and digital twin ADAS software-in-the-loop platform |
| [virtual-engineering-workbench](https://github.com/junyang0412/virtual-engineering-workbench) ⑂ | awslabs VEW：在 AWS 上部署与管理自助式虚拟工程工作台 | Platform for deploying and managing self-service virtual engineering workbenches on AWS |
| [xverse-blueprints](https://github.com/junyang0412/xverse-blueprints) ⑂ | X-Verse 蓝图：用描述文件定义赛博物理系统与实验 | X-Verse blueprints for describing cyber-physical systems and experiments |
| [xverse-platform](https://github.com/junyang0412/xverse-platform) ⑂ | X-Verse 平台本体：从系统描述到实验证据 | X-Verse platform — from system description to experiment evidence |
| [xverse-studio](https://github.com/junyang0412/xverse-studio) ⑂ | 操作 X-Verse 的图形化工具 | User friendly tool to operate X-Verse |

外部平台与厂商 / External platforms & vendors：

- [The-Xverse（GitHub 组织）](https://github.com/The-Xverse) — 「A Virtual, Software-Defined Platform for Everything」：X-Verse 项目主组织
- [X-Verse Platform 站点](https://the-xverse.github.io/xverse-platform/) — 描述赛博物理系统、连接其实现、沉淀实验证据
- [HELICS](https://github.com/GMLC-TDC/HELICS) — Hierarchical Engine for Large-scale Infrastructure Co-Simulation：大规模基础设施联合仿真引擎
- [Virtual Engineering Workbench（awslabs）](https://github.com/awslabs/virtual-engineering-workbench) — 上游原仓库，VEW 自助式虚拟工程工作台
- [Determion GmbH](https://github.com/determion/) — nexosim 背后的德国公司：「Open Source. Safety-Critical. AI-Enabled.」
- [vioLis（Bertrandt）](https://violis.io/en) — Software-Defined Testing 平台：可扩展、自动化，不受硬件台架数量限制
- [DEVlink DEP](https://devlink.se/products/dep/) — 瑞典 DEVlink 的模型 + ECU 软件 MIL / SIL 联合运行工具
- [DEVlink ChargeLink](https://devlink.se/products/chargelink/) — 以充电桩或整车角色测试 EV 充电通信
- [Motodemy](https://motodemy.com/) — AUTOSAR、ECU 开发、UDS 诊断与 SDV 架构的在线课程平台
- [Eclipse SDV Hephaestus（GitHub 组织）](https://github.com/eclipse-hephaestus) — Hephaestus 项目的代码组织：官网、Automotive API Framework、rules_bdeg、OpenSOVD Core 等 4 个仓（另含 .github / .eclipsefdn 基建）
- [hephaestus（上游官网仓）](https://github.com/eclipse-hephaestus/hephaestus) — 本页第一个仓库的上游：Hugo + Solstice 主题的官网源
- [autoapiframework](https://github.com/eclipse-hephaestus/autoapiframework) — Eclipse Automotive API Framework：SOA 接口基座，由 Chips JU / Shift2SDV（GA 101194245）资助
- [rules_bdeg](https://github.com/eclipse-hephaestus/rules_bdeg) — Bazel Dependency Export Generator：把 Bazel 的 C++ 依赖导出成 CMake 包
- [opensovd-core](https://github.com/eclipse-hephaestus/opensovd-core) — Eclipse OpenSOVD Core 诊断底座（SOVD 服务端核心；本人 opensovd 三仓在 4.9，此处因同属本组织而列出）

#### 4.11 Rust 生态与车规 Rust / Rust ecosystem & automotive Rust

> 索引里共 12 个，下面全列；外部工作组、组织与资料按主题附后。这条线的主干是「安全关键编码规范 → no_std 驱动与协议栈 → 异步运行时 → 图形 / 工具 UI」。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [ace](https://github.com/junyang0412/ace) ⑂ | 车载通信引擎（Automotive Communication Engine） | Automotive Communication Engine |
| [adlt](https://github.com/junyang0412/adlt) ⑂ | 读写 DLT 诊断日志 / 追踪文件的 Rust 库与工具 | Library and tools to handle automotive DLT (diagnostic log- and trace-) files in Rust |
| [ariel-os](https://github.com/junyang0412/ariel-os) ⑂ | Ariel OS：Rust 写的安全、内存安全的低功耗 IoT 库操作系统 | Ariel OS — library OS for secure, memory-safe, low-power IoT, written in Rust |
| [bevy](https://github.com/junyang0412/bevy) ⑂ | Bevy：数据驱动的 Rust 引擎，ECS 架构 | A refreshingly simple data-driven game engine built in Rust |
| [bw-r-drivers-tc37x](https://github.com/junyang0412/bw-r-drivers-tc37x) ⑂ | Bluewind 的 AURIX TC37x 外设驱动（车规 MCU 上跑 Rust） | Rust TC37x drivers by Bluewind |
| [egui](https://github.com/junyang0412/egui) ⑂ | egui：即时模式 GUI，web 与原生同构 | egui — easy-to-use immediate mode GUI in Rust that runs on both web and native |
| [embassy](https://github.com/junyang0412/embassy) ⑂ | Embassy：基于 Rust async 的嵌入式框架 | Modern embedded framework, using Rust and async |
| [rune](https://github.com/junyang0412/rune) ⑂ | Rune：Native UI 框架（脚本驱动的原生 UI） | Rune — Native UI framework |
| [rust-bindgen](https://github.com/junyang0412/rust-bindgen) ⑂ | 自动生成 C / C++ 的 Rust FFI 绑定 | Automatically generates Rust FFI bindings to C (and some C++) libraries |
| [tokio](https://github.com/junyang0412/tokio) ⑂ | Rust 异步运行时（I/O、网络、调度） | A runtime for writing reliable asynchronous applications with Rust |
| [uds_stack](https://github.com/junyang0412/uds_stack) ⑂ | 纯 Rust 的 UDS 诊断栈（ISO 14229 / ISO 13400），no_std、免分配 | A Rust implementation of the UDS diagnostic stack (ISO 14229 / ISO 13400), no_std at the core |
| [veecle-os](https://github.com/junyang0412/veecle-os) ⑂ | Veecle OS：面向系统开发的 Rust 运行时 | Veecle Operating System for system development |

主题索引 / Themed links：

**Rust 安全 / Safety-critical Rust**

- [Safety Critical Rust Consortium](https://github.com/Safety-Critical-Rust-Consortium) — 安全关键 Rust 联盟（3 个仓：coding-guidelines、consortium、rfcs），车规 Rust 的编码规范来源
- [rust-sig](https://github.com/rust-sig) — Eclipse SDV 工作组下的 Rust SIG：协调车规 Rust 的用法、共识与经验共享
- [s2e-systems](https://github.com/s2e-systems) — 荷兰 S2E Software Systems（11 个仓）：dust-dds、dds-rtps、dds-xtypes 等 Rust 实现的 DDS 栈，以及 ROS 2 的 rmw 绑定
- [S2E 官网](https://www.s2e-systems.com/) — 抓取时返回空响应，仅作入口保留

**Rust UI**

- [anomalyco/rune](https://github.com/anomalyco/rune) — 本页 rune 的上游

**Rust 与 C 混合编程**

- [rust-lang/rust-bindgen](https://github.com/rust-lang/rust-bindgen) — 本页 rust-bindgen 的上游；车规常见的「C 驱动 / AUTOSAR 代码 + Rust 业务层」桥接方式

**异步与应用开发框架**

- [tokio-rs](https://github.com/tokio-rs) — Tokio 组织（48 个仓）：tokio、mio、tracing、tonic 等异步基座
- [Embassy](https://embassy.dev/) — 嵌入式 async 框架官网（embassy-executor / time / net 等）
- [veecle/veecle-os](https://github.com/veecle/veecle-os) — 本页 veecle-os 的上游
- [ariel-os（组织）](https://github.com/ariel-os) — Ariel OS 组织（30 个仓），Rust 库操作系统与板级支持

**Bevy ECS 与图形 / 空间可视化**

- [bevy-book（中文）](https://zhanghandong.github.io/bevy-book/) — Bevy 引擎中文书，讲 ECS 与渲染组织方式
- [bevyengine/bevy](https://github.com/bevyengine/bevy) — 本页 bevy 的上游
- [revy（Rerun 的 Bevy 集成示例）](https://rerun.io/examples/integrations/revy) — 把 Bevy 的 ECS 世界直接接到 Rerun 可视化
- [SpatialEngine（Foresight Spatial Labs）](https://www.fslabs.ca/spatialengine) — 面向大属性数据集的响应式空间应用（原生 / web / 服务端）
- [Nominal](https://nominal.io/) — 硬件测试的实时遥测平台（站点有 Cloudflare 防护，正文未直接核实）
- [公众号文章（Rust 图形 / ECS 方向）](https://mp.weixin.qq.com/s/2Gpx-aR5pGNRvo8jqIa8Tg) — 链接由你提供，正文需在微信内打开
- [emilk/egui](https://github.com/emilk/egui) — 本页 egui 的上游；Rust 里最常用的即时模式 GUI

**Robius：Rust 多平台应用开发**

- [Project Robius](https://github.com/project-robius) — 「Multi-platform Application Development in Rust」社区（公开仓 51 个，核心 robius / matrix-rust-sdk / Makepad 打包与移动端工具链）

#### 4.13 SDV 项目与参考栈 / SDV projects & reference stacks

> 本组 10 个仓库在索引里列出；下面另附 Eclipse SDV Hackathon 各届的 GitHub 组织作为参考（这些仓库都不在本账号下，不进索引）。

- [Eclipse-SDV-Hackathon-Chapter-Two](https://github.com/Eclipse-SDV-Hackathon-Chapter-Two) — 第二届（25 个仓库）：官方赛题 + 参赛作品，如 challenge-maestro、challenge-play-by-wire、maestro
- [Eclipse-SDV-Hackathon-Chapter-Three](https://github.com/Eclipse-SDV-Hackathon-Chapter-Three) — 第三届（32 个仓库）：赛题、SolutionPlan 模板与各队作品
- [Eclipse-SDV-Hackathon-Chapter-Four](https://github.com/Eclipse-SDV-Hackathon-Chapter-Four) — 第四届（26 个仓库）：含 OpenSOVD-CDA、commercial-sdv-stack、opendut 等赛题与作品
- [Eclipse-SDV-Hackathon-Accenture](https://github.com/Eclipse-SDV-Hackathon-Accenture) — Accenture 主办的场次（21 个仓库）：HackTheCar 系列、FleetFlow、fleet-management 等

#### 4.14 商用车 SDV 平台 / Commercial-vehicle SDV platforms

> 本组 1 个仓库在索引里列出；下列为整车厂与项目侧的外部参考。

卡车厂的 OS 与平台底座：

- [TRATON ONE OS](https://traton.com/en/newsroom/press-releases/the-traton-group-and-applied-intuition-announce-traton-one-os.html) — 2026-03-31 慕尼黑 / 桑尼维尔发布，TRATON 四品牌（Scania、MAN、International、Volkswagen Truck & Bus）新车的 SDV 平台，与 Applied Intuition 联合开发
- [Coretura](https://www.coretura.com/) — Volvo 与 Daimler Truck 合资的商用车软件公司，一套可跨卡车、工程机械、客车的基座（硬件 + 中间件 + 开发套件 + API 框架）
- [Eclipse VAMUS](https://projects.eclipse.org/proposals/eclipse-vamus) — Cummins 发起、Eclipse 基金会孵化的 Vehicle Adaptive Motion Unification System：为跨域车辆运动协同定义可复用应用框架与标准接口，同时保留各子系统独立保护与供应商私有控制算法

研究与示范项目：

- [eathlete-matsim](https://github.com/junyang0412/eathlete-matsim) ⑂ — eATHLETE 项目的 MATSim 2025.0 改造版：用 MATSim 仿真德国电动 / 自动驾驶卡车货运，内置两种运营模式（枢纽换挂 SAE L4、点到点 SAE L0–L5），Java 21 + Maven / Docker 可跑通示例
- [helyOS Framework](https://github.com/helyOSFramework) — Fraunhofer IVI 的微服务与任务编排器（helyos_core、agent SDK、JS SDK、Slim 仿真器、logistics-center-demo 等 6 个仓库）
- [Fraunhofer IVI](https://github.com/FraunhoferIVI) — 弗劳恩霍夫交通与基础设施研究所的 GitHub 组织（20 个仓库）
- [ZEFES](https://zefes.eu/project/) — EU 42 个月示范项目（2023-01 起，预算 €3901 万、EU 资助 €2319 万）：长途重载 BEV / FCEV 的跨边境真实运营示范

#### 4.15 自动测试软件 / Test automation software

> 本组在索引中暂无仓库（本账号没有归入自动测试软件类的库，openDuT 系仍在 1.2 HIL 平台）；下列仅为外部工具与参考。

外部工具与参考 / External tools：

- [testRigor](https://testrigor.com/) — 用自然语言写用例的无代码 AI 测试平台
- [Zephyr（SmartBear）](https://www.testmanagement.com/zephyr/) — Jira 生态里的测试管理（Zephyr Squad / Scale）
- [TestRail](https://www.testrail.com/platform/) — 测试用例、执行与报告管理
- [Testmo](https://www.testmo.com/) — 测试管理一体化（用例、执行、里程碑）
- [Testmu AI（原 LambdaTest）](https://www.testmuai.com/) — AI 驱动的跨浏览器 / 真机测试云
- [ast-fortiss-tum](https://github.com/ast-fortiss-tum) — fortiss / TUM 自动化软件测试组的 GitHub 组织（车载测试研究代码）
- [AiTestManagement](https://github.com/AiTestManagement) — 测试管理方向的 GitHub 账号（3 个仓库）
- [Wirasm/jelly](https://github.com/Wirasm/jelly) — 实际定位是「让 agent 给人类演示 live app、等人类决策」，不是测试自动化，暂列此处备查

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

### 8. 软件生命周期管理（SDLC）/ Software lifecycle management

> 本节按三条子线组织：**XaC（一切皆是代码）** 把配置、文档、模型都当作可版本化、可 CI 的代码资产；**需求跟踪管理** 负责需求与测试之间的可追溯链路；**AI Native SDLC** 把 AI 编码代理接进生命周期——规格先行、代理编排、规范文件与 MCP 工具链。完整清单见 [汽车索引 · 软件生命周期管理](index/automotive.md)。

#### 8.1 XaC · 一切都是代码 / Everything-as-code

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [confugami](https://github.com/junyang0412/confugami) ⑂ | Vector 的 Confµgami：树状配置格式（ARXML 一类）的配置与定义编辑工具链，让 ECU 配置像代码一样可审阅、可 diff | Confµgami — configuration and definition editing tooling for tree-structured configuration formats |
| [meta-configurator](https://github.com/junyang0412/meta-configurator) ⑂ | MetaConfigurator：JSON Schema 编辑器与表单生成器，可由 schema 反向生成代码与文档 | MetaConfigurator — JSON Schema editor and form generator that can also generate code and documentation from schemas |
| [sphinx-needs](https://github.com/junyang0412/sphinx-needs) ⑂ | Sphinx-Needs：把需求直接写进 Sphinx 文档，做链接、状态与追溯，让文档本身成为需求源 | Sphinx-Needs — adds needs/requirements to Sphinx |

#### 8.2 需求跟踪管理 / Requirements & traceability

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [trlc](https://github.com/junyang0412/trlc) ⑂ | BMW 的 TRLC：Treat Requirements Like Code，需求与测试用 DSL 写，可 AST 级检查、可 diff、可跑 CI | TRLC — Treat Requirements Like Code |
| [lobster](https://github.com/junyang0412/lobster) ⑂ | BMW 的 Lobster：轻量级可追溯性证据报告生成器，把需求 ↔ 代码 ↔ 测试的链路汇成一份可审报告 | Lobster — Lightweight Open BMW Software Traceability Evidence Report |
| [capella-rm-bridge](https://github.com/junyang0412/capella-rm-bridge) ⑂ | Capella 与外部需求管理工具（DOORS、Polarion 等）之间的桥接 | Bridge between Capella and external Requirements Management tools |
| [SSPTraceability](https://github.com/junyang0412/SSPTraceability) ⑂ | ASAM SSP 可追溯性分层标准的原型实现 | Prototyping of an SSP Traceability Layered Standard |
| [SSPTraceabilityExamples](https://github.com/junyang0412/SSPTraceabilityExamples) ⑂ | 上述 SSP 可追溯性规范的示例工程 | Examples for the SSP Traceability Specification |
| [mobstr-dataset](https://github.com/junyang0412/mobstr-dataset) ⑂ | MobSTr 数据集：面向安全关键系统的模型化安全保证与可追溯性工件 | The MobSTr dataset — model-based safety assurance and traceability artifacts for safety-critical systems |

#### 8.3 AI Native SDLC / AI-native software lifecycle

接下来不写代码、先写规格：代理在规格、任务清单与仓库约定（规范文件、MCP 工具）约束下改动代码，评审变成「规格是否对齐」而不是「代码是否好看」。索引当前收录 11 个（含原 4.11「基于 AI 的 Dark Factory」整组并入）。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [spec-kit](https://github.com/junyang0412/spec-kit) ⑂ | GitHub 官方的 Spec-Driven Development 工具包：先落规格（spec → plan → tasks），再让 AI 代理按规格实现，把「先对齐再编码」固化成可执行流程 | Toolkit to help you get started with Spec-Driven Development |
| [OpenSpec](https://github.com/junyang0412/OpenSpec) ⑂ | 面向 AI 编码助手的规格驱动开发（SDD）工作流：变更提案与规格差异先落档，代理据此改代码 | Spec-driven development (SDD) for AI coding assistants |
| [adlc-discovery-tool](https://github.com/junyang0412/adlc-discovery-tool) ⑂ | DataArt 的 AI SDLC 落地脚手架：一次 bootstrap 生成客户化的 AI-SDLC 发现与交付工作流，免去每次从零搭 | Client-agnostic starter kit for AI SDLC discovery engagements |
| [agentic-hil](https://github.com/junyang0412/agentic-hil) ⑂ | 让编码代理直接在被测硬件上开发固件：真实板卡作为验收门禁，把 HIL 变成代理链路的最后一环 | Let your coding agent develop firmware on the real board, with the hardware as the gate |
| [simulink-agentic-toolkit](https://github.com/junyang0412/simulink-agentic-toolkit) ⑂ | Simulink 的 Agentic Toolkit：给 AI 代理配齐操作 Simulink 模型所需的工具与领域知识 | The Simulink Agentic Toolkit gives AI agents the tools and expertise to work with Simulink |
| [agents.md](https://github.com/junyang0412/agents.md) ⑂ | AGENTS.md：给编码代理看的开放格式说明文件（构建、测试、约定），代理换人也能照做 | AGENTS.md — a simple, open format for guiding coding agents |
| [attractor](https://github.com/junyang0412/attractor) ⑂ | StrongDM 思路的 AI 驱动软件工厂：把规格、流水线与校验点写成可执行图（DOT），代理按图产出代码，人只看结果与校验点 | A Software Factory for AI-driven development, based on StrongDM's approach |
| [attractor-software-factory](https://github.com/junyang0412/attractor-software-factory) ⑂ | strongdm/attractor 的克隆，外加 5 条新 DOT 流水线蓝图与成套文档，用来讲清「软件工厂」怎么搭、怎么验收 | Clone of strongdm/attractor with 5 new DOT pipelines and extensive documentation |
| [forge-c](https://github.com/junyang0412/forge-c) ⑂ | jnsagai/forge-c 的上游 fork（Python，仓库本身没写描述），Dark Factory 整组并入 8.3 时随之迁来 | Fork of jnsagai/forge-c (no description upstream) |
| [nexum-e2e-sandbox](https://github.com/junyang0412/nexum-e2e-sandbox) ⑂ | nexum-next/nexum-e2e-sandbox 的 fork：Hub + Client 端到端验收沙箱，`node scripts/verify.mjs` 跑完全部 e2e 用例，为代理编排链路的交付做验收兜底 | Nexum Hub + Client end-to-end acceptance sandbox |

> 索引里另有「8.4 其他生命周期工具」作为兜底子类（当前 0 个），用于承接 ASPICE、进程与发布管理等暂未细分的内容。

### 9. AI 安全与测评 / AI safety & evaluation

> 把 AI 安全（对抗、越狱、护栏、红队）与 AI 测评（模型评测、合成数据质量与保真度）合并成一组。索引当前收录 10 个——下面是点名的 6 个（`deepeval` 已按 LLM 失效分诊的用法迁到 3.2），其余由关键词自动扩展（archestra、mcp-context-forge、loop-engineering 等），完整清单见 [汽车索引 · AI 安全与测评](index/automotive.md)。

| 仓库 / Repo | 说明（中） | Description (EN) |
| --- | --- | --- |
| [CyberLLM](https://github.com/junyang0412/CyberLLM) ⑂ | 面向汽车网络安全的 LLM 多智能体框架，做异常检测与受控响应 | CyberLLM — LLM agents for automotive cybersecurity |
| [SDV](https://github.com/junyang0412/SDV) ⑂ | Synthetic Data Vault：表格与时序合成数据的生成器母项目（`sdv-dev` 组织的代表仓库） | SDV — Synthetic Data Vault, generators for tabular and time-series synthetic data |
| [SDMetrics](https://github.com/junyang0412/SDMetrics) ⑂ | 合成数据集的质量与有效性度量（MIT Data to AI Lab 出品，对应 `dai.lids.mit.edu` 那条测评工具线） | Metrics to evaluate quality and efficacy of synthetic datasets |
| [langwatch](https://github.com/junyang0412/langwatch) ⑂ | LLM 评测与 AI agent 测试平台 | Platform for LLM evaluations and AI agent testing |
| [agent-testing-framework](https://github.com/junyang0412/agent-testing-framework) ⑂ | 奔驰（Mercedes-Benz）的 LLM agent 预集成测试框架：用 mock 的车辆 API（VAPI）调用评估 agent 的精确率 / 召回率 / F1 / 时延 / 超时率与多余调用，是 AI agent 上车前的准入评测 | Pre-integration testing framework for evaluating LLM-based agents before they interact with real vehicle functions through Vehicle APIs (VAPIs) |
| [T3MP3ST](https://github.com/junyang0412/T3MP3ST) ⑂ | 自主红队平台：多智能体攻击性安全元框架 | Autonomous red-teaming platform; multi-agent offensive-security meta-harness |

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

- 本页是人工策展的原创项目清单，共 50 个（含 2 个私有仓库），另外附了 51 个重点 fork（SIL/HIL、测试验证、SDV、S-CORE 与 E-E 方向）。
- 其余公开仓库（绝大多数是 fork）在 [`index/`](index/) 下按主题自动归类：汽车 9 组（第 1 组「仿真与 SIL/HIL 平台」按《基于VECU的SIL开发综述》《HIL Farm》分「SIL 平台」「HIL 平台」，另加「其他仿真与场景工具」；第 4 组「SDV平台软件」按《SDV平台软件综述》再分 16 个二级子类（4.1–4.16，含 4.2 操作系统 OS / RTOS、4.7 MBSE、4.8 车规 Hypervisor、4.9 标定与诊断与兜底的 4.16）；第 8 组「软件生命周期管理（SDLC）」分「8.1 XaC · 一切都是代码」「8.2 需求跟踪管理」「8.3 AI Native SDLC」，另配兜底的「8.4 其他生命周期工具」；第 9 组「AI 安全与测评」收 AI 安全 / 对抗 / 红队与模型评测、合成数据测评类仓库）、机器人 7 组（按《机器人应用综述》章节，其中「算法」「场景仿真」「数据闭环」再分二级子类）、其余 10 组（车载生态与 V2X、仿真渲染与 3D、AI/LLM、嵌入式与虚拟化、通信网络、云原生、基础库、数学算法、前端工具、教程资料）；关键词没命中的归入「其他 / 未分类」。fork 以 ⑂ 标记。
- This page is a hand-curated list of 50 original projects plus 51 key forks. All other public repos (mostly forks) are auto-classified under [`index/`](index/) by `scripts/build_index.py`.
- 上表的统计数字由 `scripts/update_readme_stats.py` 在每次工作流运行时写回，不需要手改。
- 改分类不需要改文档，只需调整脚本里的关键词表，下一次工作流运行会自动重建。
- To reclassify, edit the keyword tables in the script; the next workflow run rebuilds the index and the stats above.

_Last updated: 2026-12-30_
