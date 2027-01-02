# 汽车相关仓库索引 / Automotive index

> 由 `scripts/build_index.py` 自动生成（按仓库名 / 描述 / topics 关键词归类），请勿手工编辑。
> 收录 1324 个公开仓库，其中 fork 以 ⑂ 标记。上次更新：2027-01-02

[← 返回主页 / Back to profile](../README.md)

## 仿真与 SIL/HIL 平台（376）

| 子类（按《基于VECU的SIL开发综述》《HIL Farm》章节） | 数量 |
| --- | --- |
| 1.1 SIL 平台 | 104 |
| 1.2 HIL 平台 | 26 |
| 1.3 其他仿真与场景工具 | 246 |

### 1.1 SIL 平台（104）

| 子类 | 数量 |
| --- | --- |
| 1.1.1 SIL 闭环框架 | 36 |
| 1.1.2 座舱虚拟化 | 19 |
| 1.1.3 虚拟 ECU | 40 |
| 1.1.4 其他 SIL 工具 | 9 |

#### 1.1.1 SIL 闭环框架（36）

| 仓库 / Repo | 说明 |
| --- | --- |
| [dongxin-sil-platform](https://github.com/junyang0412/dongxin-sil-platform) | — |
| [openxilenv](https://github.com/junyang0412/openxilenv) | Eclipse OpenXilEnv repository |
| [sil-backend](https://github.com/junyang0412/sil-backend) | SIL cloud simulation backend (FastAPI + PostgreSQL + MinIO) |
| [veos-cosim-client](https://github.com/junyang0412/veos-cosim-client) | Implementation of a shared library used to create co-simulation clients for dSPACE VEOS |
| [cosim-cli](https://github.com/junyang0412/cosim-cli) ⑂ | Command-line interface for libcosim |
| [cosim-demo-app](https://github.com/junyang0412/cosim-demo-app) ⑂ | Application demonstrating libcosim features |
| [cosim-gen](https://github.com/junyang0412/cosim-gen) ⑂ | Turns a device tree and RTL into a configurable QEMU/RTL co-simulation, where you choose which components run as RTL. |
| [dse.agents](https://github.com/junyang0412/dse.agents) ⑂ | Agentic tools and MCP servers of the Dynamic Simulation Environment (DSE) Core Platform. |
| [dse.clib](https://github.com/junyang0412/dse.clib) ⑂ | C Library of the Dynamic Simulation Environment Core Platform. |
| [dse.doc](https://github.com/junyang0412/dse.doc) ⑂ | Documentation of the Dynamic Simulation Environment Core Platform. |
| [dse.fmi](https://github.com/junyang0412/dse.fmi) ⑂ | FMI Libraries of the Dynamic Simulation Environment Core Platform. |
| [dse.modelc](https://github.com/junyang0412/dse.modelc) ⑂ | Model C Library of the Dynamic Simulation Environment Core Platform. |
| [dse.ncodec](https://github.com/junyang0412/dse.ncodec) ⑂ | Network Codec Library of the Dynamic Simulation Environment (DSE) Core Platform. |
| [dse.network](https://github.com/junyang0412/dse.network) ⑂ | Network Model of the Dynamic Simulation Environment Core Platform. |
| [dse.schemas](https://github.com/junyang0412/dse.schemas) ⑂ | Schemas of the Dynamic Simulation Environment Core Platform. |
| [dse.sdp](https://github.com/junyang0412/dse.sdp) ⑂ | Simulation Development Platform of the Dynamic Simulation Environment Core Platform. |
| [dse.standards](https://github.com/junyang0412/dse.standards) ⑂ | Standards Extensions supporting the Dynamic Simulation Environment Core Platform. |
| [external_vector-sil_sil-kit-adapters-vcan](https://github.com/junyang0412/external_vector-sil_sil-kit-adapters-vcan) ⑂ | — |
| [hsil-lib](https://github.com/junyang0412/hsil-lib) ⑂ | Lightweight C library for Co-Simulation in SIL and HIL environments implementing the HSIL Co-Simulation specification |
| [omniverse-sil-bridge](https://github.com/junyang0412/omniverse-sil-bridge) ⑂ | Omniverse gRPC bridge samples that show how to expose OV libraries via OVSimDataAPI for multi-process/multi-node workfl… |
| [openxilenv-2](https://github.com/junyang0412/openxilenv-2) ⑂ | openxilenv |
| [rslcpp](https://github.com/junyang0412/rslcpp) ⑂ | Deterministic Simulation using ROS 2 |
| [sil-kit](https://github.com/junyang0412/sil-kit) ⑂ | Vector SIL Kit – Open-Source Library for Connecting Software-in-the-Loop Environments |
| [sil-kit-adapters-common](https://github.com/junyang0412/sil-kit-adapters-common) ⑂ | — |
| [sil-kit-adapters-generic-linux-io](https://github.com/junyang0412/sil-kit-adapters-generic-linux-io) ⑂ | A collection of software to connect generic Linux IO devices to the Vector SIL Kit |
| [sil-kit-adapters-qemu](https://github.com/junyang0412/sil-kit-adapters-qemu) ⑂ | A collection of software to connect QEMU images to the Vector SIL Kit |
| [sil-kit-adapters-tap](https://github.com/junyang0412/sil-kit-adapters-tap) ⑂ | A collection of software to connect TAP devices under Linux to the Vector SIL Kit |
| [sil-kit-adapters-vcan](https://github.com/junyang0412/sil-kit-adapters-vcan) ⑂ | A collection of software to connect virtual CAN devices under Linux to the Vector SIL Kit |
| [sil-kit-fmu-importer](https://github.com/junyang0412/sil-kit-fmu-importer) ⑂ | C#-based FMU Importer for SIL Kit |
| [sil-wheel](https://github.com/junyang0412/sil-wheel) ⑂ | SIL-Wheel is a one-stop shop for the data-related tooling for working on large-scale video model training. |
| [SilKit_py](https://github.com/junyang0412/SilKit_py) ⑂ | Python bindings for Vector SIL Kit, providing high-level access to participants, lifecycle, time sync, and pub/sub data… |
| [SilKit_py_scenario_runner](https://github.com/junyang0412/SilKit_py_scenario_runner) ⑂ | A lightweight, ECU-independent Python framework for SIL Kit scenario execution, scheduling, signal simulation, and auto… |
| [vcml-silkit](https://github.com/junyang0412/vcml-silkit) ⑂ | An integration of VCML and Vector SIL Kit |
| [VDA-SiL-Standard](https://github.com/junyang0412/VDA-SiL-Standard) ⑂ | — |
| [veos-cosim-client2](https://github.com/junyang0412/veos-cosim-client2) ⑂ | Repository containing the client for the Co Simulation client for dSPACE VEOS simulator |
| [VPSim](https://github.com/junyang0412/VPSim) ⑂ | VPSim is a digital architecture design environment used to speed up design space exploration (DSE) through simulation a… |

#### 1.1.2 座舱虚拟化（19）

| 仓库 / Repo | 说明 |
| --- | --- |
| [aosp-app-framework-standardizatiion](https://github.com/junyang0412/aosp-app-framework-standardizatiion) ⑂ | AOSP App Framework Standardization |
| [aosp_device_covesa_emulator](https://github.com/junyang0412/aosp_device_covesa_emulator) ⑂ | — |
| [aosp_vhal_server_mock](https://github.com/junyang0412/aosp_vhal_server_mock) ⑂ | — |
| [apksim](https://github.com/junyang0412/apksim) ⑂ | Run Android APKs on an Apple Silicon Mac, and UI tests in Docker CI, as one process: no emulator, no VM, no KVM. |
| [artemis](https://github.com/junyang0412/artemis) ⑂ | ARTEMIS turns natural-language instructions into reliable Android automation. It automates end-to-end workflows, captur… |
| [covesa-aosp-sdk](https://github.com/junyang0412/covesa-aosp-sdk) ⑂ | — |
| [cuttlefish-wearables](https://github.com/junyang0412/cuttlefish-wearables) ⑂ | Patches and tools for running Android's Cuttlefish natively on macOS and Apple silicon. |
| [docker-android](https://github.com/junyang0412/docker-android) ⑂ | Android in docker solution with noVNC supported and video recording |
| [kvaser-remotivebus-plugin](https://github.com/junyang0412/kvaser-remotivebus-plugin) ⑂ | Remotivebus plugin for Kvaser hydra devices |
| [megler-w10m](https://github.com/junyang0412/megler-w10m) ⑂ | Megler: Android apps on Windows 10 Mobile / Desktop / Xbox - native ARM code, Google Play, Chromium WebView and drawing… |
| [remotive-broker-android-client-protos](https://github.com/junyang0412/remotive-broker-android-client-protos) ⑂ | — |
| [remotivelabs-android-emulator](https://github.com/junyang0412/remotivelabs-android-emulator) ⑂ | Android AAOS Emulator integration, VHAL GNSS and SENSORS |
| [remotivelabs-android-vhal](https://github.com/junyang0412/remotivelabs-android-vhal) ⑂ | Android AAOS VHAL integration |
| [remotivelabs-apis](https://github.com/junyang0412/remotivelabs-apis) ⑂ | All available RemotiveLabs APIs. |
| [remotivelabs-protopie](https://github.com/junyang0412/remotivelabs-protopie) ⑂ | RemotiveBroker integration using Protopie connect |
| [remotivelabs-remotive-car](https://github.com/junyang0412/remotivelabs-remotive-car) ⑂ | RemotiveCar: a larger RemotiveTopology example with 14 ECUs, Android, an instrument cluster, a 3D car and Jupyter. |
| [remotivelabs-samples](https://github.com/junyang0412/remotivelabs-samples) ⑂ | Open source, samples and other good stuff |
| [remotivelabs-topology-examples](https://github.com/junyang0412/remotivelabs-topology-examples) ⑂ | — |
| [sil-kit-android-bridge](https://github.com/junyang0412/sil-kit-android-bridge) ⑂ | Connect SIL KIT networks to the Android Cuttlefish APIs |

#### 1.1.3 虚拟 ECU（40）

| 仓库 / Repo | 说明 |
| --- | --- |
| [autra](https://github.com/junyang0412/autra) ⑂ | Open-source Classic AUTOSAR R24-11 configuration tool & visual configurator, C99 BSW/MCAL stack (38 modules + RTE), ARX… |
| [avp64](https://github.com/junyang0412/avp64) ⑂ | An ARMv8 virtual platform based on QEMU and VCML |
| [cci](https://github.com/junyang0412/cci) ⑂ | SystemC Configuration, Control and Inspection (CCI) |
| [DBT-RISE-RISCV](https://github.com/junyang0412/DBT-RISE-RISCV) ⑂ | An instruction set simulator based on DBT-RISE implementing the RISC-V ISA |
| [GUI-VP_Kit](https://github.com/junyang0412/GUI-VP_Kit) ⑂ | Quick-to-create and easy-to-use platform for experimentation with Linux on the open-source SystemC RISC-V based virtual… |
| [GVM-qemu](https://github.com/junyang0412/GVM-qemu) ⑂ | — |
| [gvsoc](https://github.com/junyang0412/gvsoc) ⑂ | — |
| [Level4-vECU](https://github.com/junyang0412/Level4-vECU) ⑂ | Virtual ECU with Renode |
| [ocx](https://github.com/junyang0412/ocx) ⑂ | The OpenCpuX API |
| [ocx-qemu-arm](https://github.com/junyang0412/ocx-qemu-arm) ⑂ | OpenCpuX wrapper for a Unicorn/QEMU ARM core ISS |
| [or1kmvp](https://github.com/junyang0412/or1kmvp) ⑂ | An OpenRISC 1000 multi-core virtual platform based on SystemC/TLM |
| [pyvp](https://github.com/junyang0412/pyvp) ⑂ | A Python framework to interact with VCML-based Virtual Platforms |
| [qbox](https://github.com/junyang0412/qbox) ⑂ | Qbox |
| [qbox2](https://github.com/junyang0412/qbox2) ⑂ | NVDLA modifications for GreenSocs qbox (https://git.greensocs.com/qemu/qbox) |
| [qemu](https://github.com/junyang0412/qemu) ⑂ | qemu versatilepb and virt AUTOSAR demo |
| [qemu-qmp-machines](https://github.com/junyang0412/qemu-qmp-machines) ⑂ | Testing QAPI/QMP build of QEMU machine. |
| [qemu-tricore-patches](https://github.com/junyang0412/qemu-tricore-patches) ⑂ | This is a fork of the official QEMU repository with Infineon TriCore specific improvements |
| [qemu-wearables](https://github.com/junyang0412/qemu-wearables) ⑂ | A QEMU fork hosting patches to support emulation of Meta Wearables devices. |
| [qemu1](https://github.com/junyang0412/qemu1) ⑂ | Official QEMU mirror. Please see https://www.qemu.org/contribute/ for how to submit changes to QEMU. Pull Requests are… |
| [qemu_edu_driver](https://github.com/junyang0412/qemu_edu_driver) ⑂ | — |
| [renode](https://github.com/junyang0412/renode) ⑂ | Renode - Antmicro's open source simulation and virtual development framework for complex embedded systems |
| [renode-infrastructure](https://github.com/junyang0412/renode-infrastructure) ⑂ | — |
| [riscv-isa-sim](https://github.com/junyang0412/riscv-isa-sim) ⑂ | Spike, a RISC-V ISA Simulator |
| [sdv-ota-platform](https://github.com/junyang0412/sdv-ota-platform) ⑂ | Cloud-Based Automotive OTA Framework with Virtual ECU Simulation on Linux |
| [sil-ecu-virtualization](https://github.com/junyang0412/sil-ecu-virtualization) ⑂ | — |
| [simics](https://github.com/junyang0412/simics) ⑂ | — |
| [SymSysC](https://github.com/junyang0412/SymSysC) ⑂ | Symbolic Execution of SystemC TLM Peripherals |
| [systemc](https://github.com/junyang0412/systemc) ⑂ | SystemC Reference Implementation |
| [systemc-2.3](https://github.com/junyang0412/systemc-2.3) ⑂ | New release of the systemc libraries |
| [systemc-common-practices](https://github.com/junyang0412/systemc-common-practices) ⑂ | SystemC Common Practices (SCP) |
| [TLMBoy](https://github.com/junyang0412/TLMBoy) ⑂ | A Game Boy emulator written in C++/SystemC TLM-2.0 |
| [unicorn](https://github.com/junyang0412/unicorn) ⑂ | Unicorn CPU emulator framework (ARM, AArch64, M68K, Mips, Sparc, PowerPC, RiscV, S390x, TriCore, X86) |
| [uvmc](https://github.com/junyang0412/uvmc) ⑂ | Connecting SystemC with SystemVerilog |
| [vcml](https://github.com/junyang0412/vcml) ⑂ | A modeling library with virtual components for SystemC and TLM simulators |
| [vcml-cci](https://github.com/junyang0412/vcml-cci) ⑂ | SystemC-CCI Integration for VCML |
| [vcml-cci-example](https://github.com/junyang0412/vcml-cci-example) ⑂ | A small example on how to use SystemC CCI with VCML |
| [vcml-nvdla](https://github.com/junyang0412/vcml-nvdla) ⑂ | VCML integration of Nvidia's NVDLA SystemC model |
| [vecu-core](https://github.com/junyang0412/vecu-core) ⑂ | — |
| [viper](https://github.com/junyang0412/viper) ⑂ | An Eclipse 4 RCP based GUI to interact with SystemC simulators |
| [vsp](https://github.com/junyang0412/vsp) ⑂ | VCML Session C++ API |

#### 1.1.4 其他 SIL 工具（9）

| 仓库 / Repo | 说明 |
| --- | --- |
| [barebox](https://github.com/junyang0412/barebox) ⑂ | The barebox bootloader - Official Github Mirror |
| [Bochs](https://github.com/junyang0412/Bochs) ⑂ | Bochs - Cross Platform x86 Emulator Project |
| [c1t2x-emulator](https://github.com/junyang0412/c1t2x-emulator) ⑂ | Repository for code related to the CARMA 1tenth's V2X (C1T2X) radio, which emulates the operation of a full-scale V2X r… |
| [cpp-vcd-tracer](https://github.com/junyang0412/cpp-vcd-tracer) ⑂ | VCD  (Value Change Dump) Tracing for C++ |
| [m5threads](https://github.com/junyang0412/m5threads) ⑂ | Light weight threading library for gem5 syscall emulator (git mirror) |
| [OBD-II-Emulator](https://github.com/junyang0412/OBD-II-Emulator) ⑂ | Linux ODB-II Emulator to interact with OBD2 Scanners via CAN |
| [ota-client](https://github.com/junyang0412/ota-client) ⑂ | OTA client |
| [rauc](https://github.com/junyang0412/rauc) ⑂ | Safe and secure software updates for embedded Linux |
| [vendor_openvela_boards_sil](https://github.com/junyang0412/vendor_openvela_boards_sil) ⑂ | — |

### 1.2 HIL 平台（26）

| 仓库 / Repo | 说明 |
| --- | --- |
| [adas-replay-hil-image-shim](https://github.com/junyang0412/adas-replay-hil-image-shim) ⑂ | Public repo to distribute ADAS Replay HIL image sender shim binaries |
| [autosd-rpi4-jumpstarter](https://github.com/junyang0412/autosd-rpi4-jumpstarter) ⑂ | Automates flashing and testing AutoSD on Raspberry Pi 4 using Jumpstarter |
| [daqiri](https://github.com/junyang0412/daqiri) ⑂ | DAQIRI connects high bandwidth streaming sensor data to the NVIDIA software ecosystem and is part of NVIDIA's Holoscan… |
| [dutctl](https://github.com/junyang0412/dutctl) ⑂ | DUT Control is an abstraction layer for remote hardware access |
| [EA_Battery_MDF](https://github.com/junyang0412/EA_Battery_MDF) ⑂ | This repository provides a model deployment framework (MDF) for real-time lithium-ion battery model utilization in CAN-… |
| [easyrdma](https://github.com/junyang0412/easyrdma) ⑂ | An easy-to-use, cross-platform, MIT-licensed RDMA library from NI |
| [EcuBus-Pro](https://github.com/junyang0412/EcuBus-Pro) ⑂ | A powerful automotive ECU development tool. UDS, CAN-TP, DOIP, LIN , Script(TS) like CAPL, HIL Test |
| [instro](https://github.com/junyang0412/instro) ⑂ | An open-source library for hardware test instrumentation |
| [jumpstarter](https://github.com/junyang0412/jumpstarter) ⑂ | — |
| [jumpstarter-example-cluster](https://github.com/junyang0412/jumpstarter-example-cluster) ⑂ | An example Jumpstarter device lab on Kubernetes: virtual Android (Cuttlefish) and Linux (QEMU) devices, real devices be… |
| [jumpstarter-lab-config](https://github.com/junyang0412/jumpstarter-lab-config) ⑂ | — |
| [jumpstarter2](https://github.com/junyang0412/jumpstarter2) ⑂ | Jumpstarter project |
| [kria_depth_demo](https://github.com/junyang0412/kria_depth_demo) ⑂ | HIL test for KRIA kr260 board. |
| [labgrid](https://github.com/junyang0412/labgrid) ⑂ | Embedded systems control library for development, testing and installation |
| [labgrid-lxatac](https://github.com/junyang0412/labgrid-lxatac) ⑂ | Labgrid test suite for the LXA TAC |
| [metaroce](https://github.com/junyang0412/metaroce) ⑂ | Home of the MetaRoCE protocol specification and software implementation. |
| [nominal-simulink](https://github.com/junyang0412/nominal-simulink) ⑂ | Hosts a c-based simulink implementation for streaming results to nominal. |
| [open-rdma](https://github.com/junyang0412/open-rdma) ⑂ | Get Started From Here. The main repo for the whole open-rdma project. Including introduction, hands-on guide, new event… |
| [opendss-typhoon-hil-interface](https://github.com/junyang0412/opendss-typhoon-hil-interface) ⑂ | OpenDSS to Typhoon interface library |
| [opendut](https://github.com/junyang0412/opendut) ⑂ | Test Electronic Control Units around the world in a transparent network. |
| [openDuT-playground](https://github.com/junyang0412/openDuT-playground) ⑂ | — |
| [openhtf](https://github.com/junyang0412/openhtf) ⑂ | The open-source hardware testing framework. |
| [rtbessential2d](https://github.com/junyang0412/rtbessential2d) ⑂ | Radar Test Bench - Essential 2D Control Library |
| [sunrise.integration_testbench](https://github.com/junyang0412/sunrise.integration_testbench) ⑂ | Testbench for integration of new systems in SUNRISE |
| [Virtual-HIL-Framework](https://github.com/junyang0412/Virtual-HIL-Framework) ⑂ | A Virtual Hardware-in-the-Loop (HIL) testing framework demonstrating automotive ECU testing with Robot Framework, UV, a… |
| [xyce-typhoon-hil-interface](https://github.com/junyang0412/xyce-typhoon-hil-interface) ⑂ | — |

### 1.3 其他仿真与场景工具（246）

| 仓库 / Repo | 说明 |
| --- | --- |
| [carla-RGL](https://github.com/junyang0412/carla-RGL) | — |
| [carla_autoware_bridge](https://github.com/junyang0412/carla_autoware_bridge) | This repository contains the integration of autoware.ai with Carla simulator. The detailed documentation can be found u… |
| [esmini](https://github.com/junyang0412/esmini) | openx(drive scenario ...  )实现的封装 |
| [FMIKit-Simulink_fork_CarMaker](https://github.com/junyang0412/FMIKit-Simulink_fork_CarMaker) | — |
| [MSight](https://github.com/junyang0412/MSight) | The official repository that brings all pieces of MSight together. |
| [openroadsim](https://github.com/junyang0412/openroadsim) | A modular, open-source simulation framework for automotive infotainment and signal-level testing. |
| [procedure-world-sim](https://github.com/junyang0412/procedure-world-sim) | — |
| [SodaSimProto](https://github.com/junyang0412/SodaSimProto) | — |
| [3DSumo](https://github.com/junyang0412/3DSumo) ⑂ | This repository contains the 3D traffic visualization tool that was developed using SUMO and Unity |
| [aa274_autoware_ws](https://github.com/junyang0412/aa274_autoware_ws) ⑂ | Hands-On example code for Sensor Fusion and Autonomous Driving Stack based on Autoware |
| [ADAS_Carmaker](https://github.com/junyang0412/ADAS_Carmaker) ⑂ | A code repository designed to show the best GitHub has to offer. |
| [adore2](https://github.com/junyang0412/adore2) ⑂ | Eclipse ADORe is a ROS 2 modular toolkit for decision making, planning, control and simulation of automated vehicles su… |
| [adore_if_carla](https://github.com/junyang0412/adore_if_carla) ⑂ | Eclipse ADORe interface package, which establishes connection between ADORe and carla-simulator/ros-bridge |
| [adore_v2x_sim](https://github.com/junyang0412/adore_v2x_sim) ⑂ | A package, which uses messages defined in v2x_if_ros_msg and a simplistic radio model to support driving simulations wi… |
| [aimrt_mujoco_sim](https://github.com/junyang0412/aimrt_mujoco_sim) ⑂ | — |
| [AirStack](https://github.com/junyang0412/AirStack) ⑂ | Agent-native framework for rapid sim-to-real deployment of embodied AI for field robotics. Closed-loop, one-to-one work… |
| [Apollo7.0-CarMaker](https://github.com/junyang0412/Apollo7.0-CarMaker) ⑂ | — |
| [apollo_map](https://github.com/junyang0412/apollo_map) ⑂ | map use to carla and apollo simulation |
| [ApoWsProxy](https://github.com/junyang0412/ApoWsProxy) ⑂ | 该程序通过APO协议与CarMaker仿真程序通信，订阅Quants，并充当一个WebSocket服务器，向Web客户端推送封装后的Quants数据 |
| [asam-openx-assets](https://github.com/junyang0412/asam-openx-assets) ⑂ | Collection of data and assets demonstrating the connection between ASAM OpenDRIVE, ASAM OpenSCENARIO XML, ASAM OSI, ASA… |
| [Aslan-CarMaker](https://github.com/junyang0412/Aslan-CarMaker) ⑂ | Integration of CarMaker with project ASLAN, open-source autonomous software for low-speed applications. |
| [assuremappingtools](https://github.com/junyang0412/assuremappingtools) ⑂ | Desktop based tool for viewing, editing and saving road network maps for autonomous vehicle platforms such as Autoware. |
| [AutoDriving-Planning-Control-Algorithm-Simulation-Carla](https://github.com/junyang0412/AutoDriving-Planning-Control-Algorithm-Simulation-Carla) ⑂ | AutoDriving-Planning-Control-Algorithm-Simulation-Carla |
| [Autoware-Actuation-Demo-Guide](https://github.com/junyang0412/Autoware-Actuation-Demo-Guide) ⑂ | — |
| [autoware-safety-island](https://github.com/junyang0412/autoware-safety-island) ⑂ | Autoware Safety Island Implementation based on ARM SoCs |
| [Autoware.AI-CarMaker-Bridge](https://github.com/junyang0412/Autoware.AI-CarMaker-Bridge) ⑂ | Simulating the Virtual Environment for Autoware based Automated Driving Vehicle in IPG CarMaker |
| [autoware.off-road](https://github.com/junyang0412/autoware.off-road) ⑂ | — |
| [autoware.off-road2](https://github.com/junyang0412/autoware.off-road2) ⑂ | — |
| [autoware.privately-owned-vehicles](https://github.com/junyang0412/autoware.privately-owned-vehicles) ⑂ | An open-source autonomous highway pilot system for privately owned vehicles |
| [autoware.trucks](https://github.com/junyang0412/autoware.trucks) ⑂ | Everything specific to trucking autonomy |
| [autoware.universe](https://github.com/junyang0412/autoware.universe) ⑂ | — |
| [autoware_carla_launch](https://github.com/junyang0412/autoware_carla_launch) ⑂ | ROS 2 Launch for running Autoware + Carla easily |
| [autoware_lanelet2_to_opendrive](https://github.com/junyang0412/autoware_lanelet2_to_opendrive) ⑂ | Conversion tool for Autoware lanelet2 and ASAM OpenDRIVE |
| [autoware_mini](https://github.com/junyang0412/autoware_mini) ⑂ | Autoware Mini is a minimalistic Python-based autonomy software. |
| [autoware_off-road_sim](https://github.com/junyang0412/autoware_off-road_sim) ⑂ | — |
| [Autoware_On_Embedded](https://github.com/junyang0412/Autoware_On_Embedded) ⑂ | Autoware Source in Embedded Board (TX2, Xavier) |
| [autoware_oneplanner](https://github.com/junyang0412/autoware_oneplanner) ⑂ | — |
| [autoware_perception_evaluation](https://github.com/junyang0412/autoware_perception_evaluation) ⑂ | — |
| [autoware_rviz_plugins](https://github.com/junyang0412/autoware_rviz_plugins) ⑂ | — |
| [autoware_system_designer](https://github.com/junyang0412/autoware_system_designer) ⑂ | A toolset designs Autoware systems in a modular and strucured manner. |
| [autoware_tools](https://github.com/junyang0412/autoware_tools) ⑂ | — |
| [AV4EV_Sim](https://github.com/junyang0412/AV4EV_Sim) ⑂ | — |
| [awesome-CARLA](https://github.com/junyang0412/awesome-CARLA) ⑂ | 👉 CARLA resources such as tutorial, blog, code and etc https://github.com/carla-simulator/carla |
| [awesome-fmi](https://github.com/junyang0412/awesome-fmi) ⑂ | A curated list of Functional Mock-up Interface (FMI) libraries, tools and resources. |
| [awesome-openx](https://github.com/junyang0412/awesome-openx) ⑂ | A list of free applications, libraries and datasets concerning the development of automated driving functions with focu… |
| [best-scenario](https://github.com/junyang0412/best-scenario) ⑂ | Berlin Sumo Traffic (BeST) Scenario |
| [Car-Following-Digital-Twin](https://github.com/junyang0412/Car-Following-Digital-Twin) ⑂ | Car following by sending RDB messages in simulation software VTD. |
| [CarDreamer](https://github.com/junyang0412/CarDreamer) ⑂ | World Model based Autonomous Driving Platform in CARLA :car: |
| [Carla-Autoware-Bridge](https://github.com/junyang0412/Carla-Autoware-Bridge) ⑂ | Carla 0.9.15 and Autoware Universe Humble |
| [carla-birdeye-view](https://github.com/junyang0412/carla-birdeye-view) ⑂ | Bird-eye's view for CARLA simulator |
| [carla-data-recorder](https://github.com/junyang0412/carla-data-recorder) ⑂ | The CARLA Data Recorder is a tool that enables the recording of structured datasets based on simulation runs in the sim… |
| [carla-dggt](https://github.com/junyang0412/carla-dggt) ⑂ | CARLA-DGGT: Use Feedforward 4D Reconstruction with CARLA |
| [carla-interface](https://github.com/junyang0412/carla-interface) ⑂ | Carla-Interface for BARK |
| [carla-map-editor](https://github.com/junyang0412/carla-map-editor) ⑂ | Standalone GUI application to enhance RoadRunner maps with traffic lights and traffic signs information. |
| [carla-mesh-generation](https://github.com/junyang0412/carla-mesh-generation) ⑂ | — |
| [carla-OptiX](https://github.com/junyang0412/carla-OptiX) ⑂ | — |
| [Carla-OSI-Service](https://github.com/junyang0412/Carla-OSI-Service) ⑂ | — |
| [carla-real-traffic-scenarios](https://github.com/junyang0412/carla-real-traffic-scenarios) ⑂ | — |
| [carla-simulator.nix](https://github.com/junyang0412/carla-simulator.nix) ⑂ | Nix expressions for building Carla simulator and related software |
| [carla_apollo_bridge](https://github.com/junyang0412/carla_apollo_bridge) ⑂ | — |
| [carla_apollo_bridge334](https://github.com/junyang0412/carla_apollo_bridge334) ⑂ | This project provides a bridge for communication between the autonomous driving platform Apollo and Carla simulator. Re… |
| [carla_apollo_bridge_all](https://github.com/junyang0412/carla_apollo_bridge_all) ⑂ | This project aims to provide a data and control bridge for the communication between the latest version of Apollo and C… |
| [Carla_apollo_maps](https://github.com/junyang0412/Carla_apollo_maps) ⑂ | HD Apollo maps for Carla simulator towns. Town01 - Town02 - Town03 - Town04 - Town05 |
| [carla_audi_etron](https://github.com/junyang0412/carla_audi_etron) ⑂ | This repository contains the Autoware vehicle and sensor descriptions, along with launch files, for the CARLA Audi e-tr… |
| [carla_cpp](https://github.com/junyang0412/carla_cpp) ⑂ | C++ 文档 |
| [Carla_t2](https://github.com/junyang0412/Carla_t2) ⑂ | Carla_T2 Sensor Kit and Vehicle Model for Autoware Universe |
| [carla_universe_bridge](https://github.com/junyang0412/carla_universe_bridge) ⑂ | This project aims to provide a data and control bridge for the communication between  Carla and Autoware.Universe. |
| [carlos](https://github.com/junyang0412/carlos) ⑂ | CARLA Open Simulation Architecture |
| [carma-carla-integration](https://github.com/junyang0412/carma-carla-integration) ⑂ | Integration nodes for interfacing CARMA Platform with CARLA simulation environment |
| [carma-ssc-interface-wrapper](https://github.com/junyang0412/carma-ssc-interface-wrapper) ⑂ | Autoware Speed and Steering Control node wrapper for usage with the CARMA Platform |
| [CarMaker-Environment-for-RL](https://github.com/junyang0412/CarMaker-Environment-for-RL) ⑂ | CarMaker Env and sample RL training code (TD3) |
| [cassie-mujoco-sim](https://github.com/junyang0412/cassie-mujoco-sim) ⑂ | A simulation library for Agility Robotics' Cassie robot using MuJoCo |
| [cerema_digital_model](https://github.com/junyang0412/cerema_digital_model) ⑂ | The Cerema Digital Model enables a variety of virtual vehicle testing possibilities through its use in simulation tools… |
| [closed-loop-driving-with-carla-and-ecal](https://github.com/junyang0412/closed-loop-driving-with-carla-and-ecal) ⑂ | Use sensor data from the CARLA simulator to control the car! 🚗 |
| [cm_apo_app](https://github.com/junyang0412/cm_apo_app) ⑂ | CarMaker APO communication supporting application |
| [cmerg](https://github.com/junyang0412/cmerg) ⑂ | Python parser for CarMaker ERG files |
| [coincarsim_getting_started](https://github.com/junyang0412/coincarsim_getting_started) ⑂ | Readme and script for single-line installation |
| [commonroad-autoware-interface](https://github.com/junyang0412/commonroad-autoware-interface) ⑂ | A planning interface based on CommonRoad which integrates into the Autoware.Universe software stack |
| [continuous_dynamic_sim_testing](https://github.com/junyang0412/continuous_dynamic_sim_testing) ⑂ | a sandbox for testing simulation-centric CI/CD |
| [cppfmu](https://github.com/junyang0412/cppfmu) ⑂ | Interfaces and helper functions for writing FMI-compliant model/slave code in C++ |
| [ctrl-sim](https://github.com/junyang0412/ctrl-sim) ⑂ | Official repository for "CtRL-Sim: Reactive and Controllable Driving Agents with Offline Reinforcement Learning" |
| [CyclistModel](https://github.com/junyang0412/CyclistModel) ⑂ | A module compatible with SUMO for modelling cyclists in microscopic traffic simulation |
| [dcp-standard](https://github.com/junyang0412/dcp-standard) ⑂ | Specification of the Distributed Co-Simulation Protocol (DCP) |
| [DCPLib](https://github.com/junyang0412/DCPLib) ⑂ | C++ reference implementation of the Distributed Co-Simulation Protocol (DCP) |
| [DigitalTwins_RoboSim](https://github.com/junyang0412/DigitalTwins_RoboSim) ⑂ | Digital Twin implementations with Co-simulation and RoboStar technologies |
| [DReyeVR](https://github.com/junyang0412/DReyeVR) ⑂ | VR driving 🚙 + eye tracking 👀 simulator based on CARLA for driving interaction research |
| [driving_log_replayer](https://github.com/junyang0412/driving_log_replayer) ⑂ | an  evaluation package for autoware |
| [DrivingEnvelopeProtection](https://github.com/junyang0412/DrivingEnvelopeProtection) ⑂ | Implementation of the driving envelope protection algorithm in Simulink with testing environment in IPG Carmaker. |
| [dymola-fmi-compatibility](https://github.com/junyang0412/dymola-fmi-compatibility) ⑂ | FMI compatibility information for Dymola |
| [e2e-parking-carla](https://github.com/junyang0412/e2e-parking-carla) ⑂ | — |
| [ecal-carla-bridge](https://github.com/junyang0412/ecal-carla-bridge) ⑂ | ecal-carla-bridge |
| [EcoLead](https://github.com/junyang0412/EcoLead) ⑂ | EcoLead ist ein CARLA-basiertes Open-Source-Simulationsframework, das mithilfe von SPaT-Daten und modellprädiktiver Reg… |
| [ecos](https://github.com/junyang0412/ecos) ⑂ | A simple, fast and easy to use co-simulation engine. |
| [ego-vehicle-sensor-mock](https://github.com/junyang0412/ego-vehicle-sensor-mock) ⑂ | A way to mock the sending and receiving of CARLA sensor messages on uProtocol-over-Zenoh to test EgoVehicle sensor func… |
| [engine-sim](https://github.com/junyang0412/engine-sim) ⑂ | Combustion engine simulator that generates realistic audio. |
| [engine-sim-community-edition](https://github.com/junyang0412/engine-sim-community-edition) ⑂ | Combustion engine simulation game that generates realistic audio. |
| [EnvironmentalEnvelopeProtection](https://github.com/junyang0412/EnvironmentalEnvelopeProtection) ⑂ | This repository consists of an algorithm for the environmental envelope protection and test cases implemented in IPG Ca… |
| [equibot](https://github.com/junyang0412/equibot) ⑂ | Official implementation for paper "EquiBot: SIM(3)-Equivariant Diffusion Policy for Generalizable and Data Efficient Le… |
| [esmini-1](https://github.com/junyang0412/esmini-1) ⑂ | a basic OpenSCENARIO player |
| [esmini-pybind11-dev3](https://github.com/junyang0412/esmini-pybind11-dev3) ⑂ | Example pybind11 module built with a CMake-based build system |
| [esmini-sandbox](https://github.com/junyang0412/esmini-sandbox) ⑂ | for trying out various code topics, e.g. portability |
| [esmini-visualiser](https://github.com/junyang0412/esmini-visualiser) ⑂ | A tool which uses the esmini OpenSCENARIO player to generate video visualisations of scenarios |
| [exmini](https://github.com/junyang0412/exmini) ⑂ | Cloud-native Esmini simulator (WIP) |
| [Femyou](https://github.com/junyang0412/Femyou) ⑂ | loading and running fmi-standard FMUs in dotnet core |
| [FEVio_ClosedLoopDrivingChallenge](https://github.com/junyang0412/FEVio_ClosedLoopDrivingChallenge) ⑂ | SDV Hackathon repo for FEV.io Closed loop CARLA challenge |
| [FlexMap_Fusion](https://github.com/junyang0412/FlexMap_Fusion) ⑂ | ROS 2 Autoware Tool for Map Georeferencing and OSM Fusion |
| [fmi-guides](https://github.com/junyang0412/fmi-guides) ⑂ | Repo for "FMI Best Practice Guide for Implementers"  (and maybe more guides) |
| [fmi-library](https://github.com/junyang0412/fmi-library) ⑂ | C library for importing FMUs |
| [fmi-ls-bus](https://github.com/junyang0412/fmi-ls-bus) ⑂ | — |
| [fmi-ls-bus-examples](https://github.com/junyang0412/fmi-ls-bus-examples) ⑂ | Examples for the FMI Layered Standard for network communication |
| [fmi-ls-bus-guides](https://github.com/junyang0412/fmi-ls-bus-guides) ⑂ | FMI-LS-BUS Guides |
| [fmi-ls-ref](https://github.com/junyang0412/fmi-ls-ref) ⑂ | Draft for FMI Layered Standard References |
| [fmi-ls-struct](https://github.com/junyang0412/fmi-ls-struct) ⑂ | Layered standard for FMI for structuring of variables |
| [fmi-ls-xcp](https://github.com/junyang0412/fmi-ls-xcp) ⑂ | — |
| [fmi-runner](https://github.com/junyang0412/fmi-runner) ⑂ | Enables co-simulation with FMU models via the coupling library preCICE |
| [FMI-VDM-Model](https://github.com/junyang0412/FMI-VDM-Model) ⑂ | A formal model of the FMI specification in VDM |
| [FMI30TestFMUs](https://github.com/junyang0412/FMI30TestFMUs) ⑂ | Various non-normative test FMUs for the upcoming FMI 3.0 standard |
| [FMI4cpp](https://github.com/junyang0412/FMI4cpp) ⑂ | FMI 2.0 implementation written in modern C++. |
| [fmi_adapter](https://github.com/junyang0412/fmi_adapter) ⑂ | Integrating functional mock-up units (FMUs) in ROS nodes |
| [FMICodeGenerator](https://github.com/junyang0412/FMICodeGenerator) ⑂ | A Code Generator that creates native C/C++ code to build Functional Mock-Up Units (FMU) with support for FMI version 2.… |
| [FMIFlux.jl](https://github.com/junyang0412/FMIFlux.jl) ⑂ | FMIFlux.jl is a free-to-use software library for the Julia programming language, which offers the ability to place FMUs… |
| [fmigo](https://github.com/junyang0412/fmigo) ⑂ | FMIGo! is a set of Free Software tools aimed at the Functional Mockup Interface (FMI) standard |
| [FormulaCarMaker](https://github.com/junyang0412/FormulaCarMaker) ⑂ | CarMaker model of CTU in Prague FEE students EFORCE formula. |
| [foxglove-isaac-sim](https://github.com/junyang0412/foxglove-isaac-sim) ⑂ | An Isaac Sim Extension to connect any project to Foxglove |
| [free-space-sensing](https://github.com/junyang0412/free-space-sensing) ⑂ | 基于CarMaker仿真软件，读取freespace sensor信息，并输出自车位置、障碍物的相对位置以及障碍物长度和宽度 |
| [FSDriverless](https://github.com/junyang0412/FSDriverless) ⑂ | Formula Student IPG Carmaker + ROS simulation. |
| [FTO-Sim](https://github.com/junyang0412/FTO-Sim) ⑂ | — |
| [genie_sim](https://github.com/junyang0412/genie_sim) ⑂ | The Simulation Framework from AgiBot |
| [gnss-ins-sim](https://github.com/junyang0412/gnss-ins-sim) ⑂ | Open-source GNSS + inertial navigation, sensor fusion simulator.  Motion trajectory generator, sensor models, and navig… |
| [habitat-sim](https://github.com/junyang0412/habitat-sim) ⑂ | A flexible, high-performance 3D simulator for Embodied AI research. |
| [Hexagon-VTD-Custom-Device](https://github.com/junyang0412/Hexagon-VTD-Custom-Device) ⑂ | — |
| [HMI-Autoware](https://github.com/junyang0412/HMI-Autoware) ⑂ | Human Machine Interaction enabled Autoware though windows client |
| [isaac-ros2-control-sample](https://github.com/junyang0412/isaac-ros2-control-sample) ⑂ | This repository provides various utilities (operation with ros2_control, automatic sensor generation and sensor data pu… |
| [IsaacAutomator](https://github.com/junyang0412/IsaacAutomator) ⑂ | Isaac Sim/Lab in AWS, Azure, Google Cloud, Alibaba Cloud |
| [isaaclab-extension](https://github.com/junyang0412/isaaclab-extension) ⑂ | IsaacLab with extended functions for robot learning built on NVIDIA Isaac Sim |
| [IsaacSim](https://github.com/junyang0412/IsaacSim) ⑂ | NVIDIA Isaac Sim™ is an open-source application on NVIDIA Omniverse for developing, simulating, and testing AI-driven r… |
| [IsaacSim-ros_workspaces](https://github.com/junyang0412/IsaacSim-ros_workspaces) ⑂ | Isaac Sim ROS Workspaces |
| [IsaacSimZMQ](https://github.com/junyang0412/IsaacSimZMQ) ⑂ | Isaac SIM extension for communication with external application via ZMQ |
| [lanelet2_to_sumo](https://github.com/junyang0412/lanelet2_to_sumo) ⑂ | — |
| [lead](https://github.com/junyang0412/lead) ⑂ | A research framework for autonomous driving in CARLA, features TransFuser v6. Accompanies the paper "LEAD: Minimizing L… |
| [libcosim](https://github.com/junyang0412/libcosim) ⑂ | OSP C++ co-simulation library |
| [LiDAR_fog_sim](https://github.com/junyang0412/LiDAR_fog_sim) ⑂ | LiDAR fog simulation |
| [LiDAR_snow_sim](https://github.com/junyang0412/LiDAR_snow_sim) ⑂ | LiDAR snowfall simulation |
| [Livox_laser_simulation_for_CARLA](https://github.com/junyang0412/Livox_laser_simulation_for_CARLA) ⑂ | — |
| [LuSTScenario](https://github.com/junyang0412/LuSTScenario) ⑂ | Luxembourg SUMO Traffic (LuST) Scenario |
| [maestro](https://github.com/junyang0412/maestro) ⑂ | Maestro a Co-Simulation Orchestration Engine |
| [MapToolbox](https://github.com/junyang0412/MapToolbox) ⑂ | Plugins to make Autoware vector maps in Unity |
| [MasterSim](https://github.com/junyang0412/MasterSim) ⑂ | MasterSim is an FMI Co-Simulation master and programming library. |
| [MATLAB-Carla-Interface](https://github.com/junyang0412/MATLAB-Carla-Interface) ⑂ | Interfacing Carla with MATLAB using Python and ROS |
| [mats-gym](https://github.com/junyang0412/mats-gym) ⑂ | Multi Agent Traffic Scenario Gym: A scenario-based training and evaluation framework for CARLA. |
| [mj-grasp-sim](https://github.com/junyang0412/mj-grasp-sim) ⑂ | MuJoCo Grasping Simulator |
| [mjcf2usd](https://github.com/junyang0412/mjcf2usd) ⑂ | A powerful Isaac Sim extension for converting MuJoCo XML Configuration Format (MJCF) files to Universal Scene Descripti… |
| [Modelica-Drone-3D-FMI](https://github.com/junyang0412/Modelica-Drone-3D-FMI) ⑂ | DroneLibrary: Multi-Domain Drone Modeling in Modelica with 3D visualization and FMU export configuration |
| [mujoco-simulink-blockset](https://github.com/junyang0412/mujoco-simulink-blockset) ⑂ | Blocks for accessing MuJoCo physics engine within Simulink |
| [mujoco_playground](https://github.com/junyang0412/mujoco_playground) ⑂ | An open-source library for GPU-accelerated robot learning and sim-to-real transfer. |
| [Multi-Objective-Robust-Design](https://github.com/junyang0412/Multi-Objective-Robust-Design) ⑂ | Multi-Objective Robust Design tool created to be used with DoEs in the CarMaker vehicle dynamics simulation environment |
| [MultiDrive](https://github.com/junyang0412/MultiDrive) ⑂ | MultiDrive is a co-simulation framework bridging 2D and 3D driving simulators for multi-fidelity (MF) validation of aut… |
| [munich-sumo-scenario](https://github.com/junyang0412/munich-sumo-scenario) ⑂ | Calibrated SUMO scenario of Munich’s city center (11.5 km², 309 km of roads, 164 signalized intersections) with a synth… |
| [OEDR-for-autonomous-vehicle](https://github.com/junyang0412/OEDR-for-autonomous-vehicle) ⑂ | We have used supervised machine learning and computer vision techniques to develop an Object and Event Detection and Re… |
| [OFFIS-SimLink](https://github.com/junyang0412/OFFIS-SimLink) ⑂ | Open Virtual Platform - Matlab/Simulink co-simulation |
| [OMSimulator](https://github.com/junyang0412/OMSimulator) ⑂ | The OpenModelica FMI & SSP-based co-simulation environment. |
| [op_agent](https://github.com/junyang0412/op_agent) ⑂ | OpenPlanner Agent for CARLA Simulator |
| [op_bridge](https://github.com/junyang0412/op_bridge) ⑂ | OpenPlanner ROS based bridge for CARLA Simulator and Scenario Runner |
| [openadkit](https://github.com/junyang0412/openadkit) ⑂ | Containerized Workloads for Autoware |
| [openadkit_demo.autoware](https://github.com/junyang0412/openadkit_demo.autoware) ⑂ | Autoware-Open AD Kit demo archive |
| [openadsim](https://github.com/junyang0412/openadsim) ⑂ | Simulation environment for testing OpenADStack with CARLA or SUMO |
| [OpenCDA](https://github.com/junyang0412/OpenCDA) ⑂ | A generalized framework for prototyping full-stack cooperative driving automation applications under CARLA+SUMO. |
| [OpenROAD](https://github.com/junyang0412/OpenROAD) ⑂ | OpenROAD's unified application implementing an RTL-to-GDS Flow. Documentation at https://openroad.readthedocs.io/en/lat… |
| [OpenRoadEd](https://github.com/junyang0412/OpenRoadEd) ⑂ | OpenRoadEd is a simple application designed to create both logical (OpenDRIVE standard) and geometrical (OpenSceneGraph… |
| [openx-assets](https://github.com/junyang0412/openx-assets) ⑂ | Vehicle and traffic simulation assets using ASAM OpenX standards |
| [orbit](https://github.com/junyang0412/orbit) ⑂ | Unified framework for robot learning built on NVIDIA Isaac Sim |
| [orca_sim](https://github.com/junyang0412/orca_sim) ⑂ | Simulation Environment for the ORCA hand |
| [osi-sensor-model-packaging](https://github.com/junyang0412/osi-sensor-model-packaging) ⑂ | This document specifies the ways in which sensor models are to be packaged for use in simulation environments with FMI… |
| [osm2xodr](https://github.com/junyang0412/osm2xodr) ⑂ | converter for OpenStreetMaps to OpenDrive roads - for use with Carla or other things |
| [OSSDC-SIM](https://github.com/junyang0412/OSSDC-SIM) ⑂ | OSSDC SIM - Self Driving Car Simulator based of LGSVL |
| [overture-fmu](https://github.com/junyang0412/overture-fmu) ⑂ | Extension to Overture which enable Overture with VDM-RT to be used with the FMI interface |
| [PanoSim-Autoware](https://github.com/junyang0412/PanoSim-Autoware) ⑂ | — |
| [PCLA](https://github.com/junyang0412/PCLA) ⑂ | PCLA: A framework for testing autonomous agents in the CARLA simulator |
| [PegasusSimulator](https://github.com/junyang0412/PegasusSimulator) ⑂ | A framework built on top of NVIDIA Isaac Sim for simulating drones with PX4 support and much more |
| [proxy-fmu](https://github.com/junyang0412/proxy-fmu) ⑂ | A tool-independent solution for running FMUs compatible with FMI for Co-simulation version 1.x & 2.x in distributed fas… |
| [pylot](https://github.com/junyang0412/pylot) ⑂ | Modular autonomous driving platform running on the CARLA simulator and real-world vehicles. |
| [python-esmini](https://github.com/junyang0412/python-esmini) ⑂ | Python wrapper for Environment Simulator Minimalistic (esmini) |
| [PythonFMU](https://github.com/junyang0412/PythonFMU) ⑂ | A lightweight framework that enables the packaging of Python3.x code as co-simulation FMUs |
| [raven2_sim](https://github.com/junyang0412/raven2_sim) ⑂ | A RAVEN II Simulator (works with no robotic hardware) |
| [RealisticBicycleDynamicsModel](https://github.com/junyang0412/RealisticBicycleDynamicsModel) ⑂ | The Realistic Bicycle Dynamics Model for the "Simulation of Urban MObility" (SUMO) simulator is based on real-world bic… |
| [reinforcement-learning-sumo](https://github.com/junyang0412/reinforcement-learning-sumo) ⑂ | Reinforcement Learning + traffic microsimulation (via SUMO). Uses Ray RLLIB and forces SUMO into the OpenAI Gym Framewo… |
| [rise-carla-runner](https://github.com/junyang0412/rise-carla-runner) ⑂ | Carla runner for parametrized scenario generation from recorded real-world scenes |
| [RoboFlywheel-Sim](https://github.com/junyang0412/RoboFlywheel-Sim) ⑂ | — |
| [roboracer_sim](https://github.com/junyang0412/roboracer_sim) ⑂ | — |
| [ros-bridge](https://github.com/junyang0412/ros-bridge) ⑂ | ROS bridge for CARLA Simulator |
| [ros-carla-msgs](https://github.com/junyang0412/ros-carla-msgs) ⑂ | Official ROS messages for CARLA |
| [sa-traffic-sim](https://github.com/junyang0412/sa-traffic-sim) ⑂ | Code to accompany A Global Sensitivity Analysis of Traffic Microsimulation Input Parameters on Performance Metrics |
| [safe-sim](https://github.com/junyang0412/safe-sim) ⑂ | — |
| [sbi-sim](https://github.com/junyang0412/sbi-sim) ⑂ | — |
| [scenario_simulator_v2](https://github.com/junyang0412/scenario_simulator_v2) ⑂ | A scenario-based simulation framework for Autoware. |
| [SIM-VICUS](https://github.com/junyang0412/SIM-VICUS) ⑂ | Building and District Energy Simulation and more... |
| [Sim2RealDistributionAlignedDataset](https://github.com/junyang0412/Sim2RealDistributionAlignedDataset) ⑂ | Sim-to-Real Distribution-Aligned Dataset (S2R-DAD) for Domain Shift and Domain Adaptation Analysis |
| [sim_BTMS](https://github.com/junyang0412/sim_BTMS) ⑂ | — |
| [sim_vehicle_dynamics](https://github.com/junyang0412/sim_vehicle_dynamics) ⑂ | TUM Roborace Team Software Stack - Vehicle Simulation |
| [simscale-robotics](https://github.com/junyang0412/simscale-robotics) ⑂ | Simulation infrastructure for large-scale data generation, policy evaluation, and sim-to-real robot learning. |
| [SimulinkCoSimulationExample](https://github.com/junyang0412/SimulinkCoSimulationExample) ⑂ | Examples of Co-Simulation with Simulink |
| [sl-1-3-object-based-generic-perception-object-model](https://github.com/junyang0412/sl-1-3-object-based-generic-perception-object-model) ⑂ | SETLevel: OSI / FMI compliant radar or lidar sensor system model, depending on parametrization. |
| [sl-1-5-reflection-based-fmcw-lidar-detection-model](https://github.com/junyang0412/sl-1-5-reflection-based-fmcw-lidar-detection-model) ⑂ | OSI / FMI compliant FMCW lidar sensor signal processing model |
| [sl-5-5-osi-trace-file-player](https://github.com/junyang0412/sl-5-5-osi-trace-file-player) ⑂ | OSMP FMU to read and output binary OSI trace files in a co-simulation |
| [snman](https://github.com/junyang0412/snman) ⑂ | SNMan is an under-development Python toolkit that lets you analyze street networks and model radical urban mobility tra… |
| [snn-dvs-carla](https://github.com/junyang0412/snn-dvs-carla) ⑂ | SNNs for CARLA Event Camera Data |
| [soda-sim](https://github.com/junyang0412/soda-sim) ⑂ | Open-source vehicle and robotics simulator for research. |
| [soda-sim-autoware](https://github.com/junyang0412/soda-sim-autoware) ⑂ | — |
| [soda-sim-city-sample-vehicles](https://github.com/junyang0412/soda-sim-city-sample-vehicles) ⑂ | — |
| [soda-sim-proto-v1](https://github.com/junyang0412/soda-sim-proto-v1) ⑂ | — |
| [soda-sim-remote-ctrl](https://github.com/junyang0412/soda-sim-remote-ctrl) ⑂ | — |
| [soda-sim-ros2](https://github.com/junyang0412/soda-sim-ros2) ⑂ | — |
| [soda-sim-uproject](https://github.com/junyang0412/soda-sim-uproject) ⑂ | — |
| [standardized-co-simulation-demo](https://github.com/junyang0412/standardized-co-simulation-demo) ⑂ | Comprehensive demo of an automotive co-simulation including a physical lidar model with standardized interfaces |
| [sumo](https://github.com/junyang0412/sumo) ⑂ | Eclipse SUMO is an open source, highly portable, microscopic and continuous traffic simulation package designed to hand… |
| [sumo-berlin](https://github.com/junyang0412/sumo-berlin) ⑂ | A SUMO scenario of Berlin |
| [sumo-cf-calibration](https://github.com/junyang0412/sumo-cf-calibration) ⑂ | Code to accompany "Calibrating Car-Following Models using SUMO-in-the-loop and Vehicle Trajectories from Roadside Radar" |
| [sumo-ocit](https://github.com/junyang0412/sumo-ocit) ⑂ | Tools for using OCIT data with Eclipse SUMO |
| [sumo-pipelines](https://github.com/junyang0412/sumo-pipelines) ⑂ | Building Blocks for SUMO Traffic Simulation Pipelines. Execute in Parallel or Sequentially |
| [sumo-railway-test-controller](https://github.com/junyang0412/sumo-railway-test-controller) ⑂ | — |
| [sumo-rl](https://github.com/junyang0412/sumo-rl) ⑂ | Reinforcement Learning environments for Traffic Signal Control with SUMO. Compatible with Gymnasium, PettingZoo, and po… |
| [sumo-scenarios](https://github.com/junyang0412/sumo-scenarios) ⑂ | Publicly available traffic networks and corresponding demands for usage with Eclipse SUMO |
| [SUMO-Unity3D-connection](https://github.com/junyang0412/SUMO-Unity3D-connection) ⑂ | This example demonstrates real-time communication between the microscopic traffic simulator SUMO and the 3D game engine… |
| [sumo-web3d](https://github.com/junyang0412/sumo-web3d) ⑂ | Web-based 3D visualization of SUMO microsimulations using TraCI and three.js. |
| [sumo_if_ros](https://github.com/junyang0412/sumo_if_ros) ⑂ | An interface package, which provides sumo integration in ROS, based on adore_if_ros_msg and v2x_if_ros_msg |
| [sumo_ingolstadt](https://github.com/junyang0412/sumo_ingolstadt) ⑂ | Traffic simulation of Ingolstadt in SUMO |
| [SUMOLibraries](https://github.com/junyang0412/SUMOLibraries) ⑂ | Repository with windows libraries used in SUMO project |
| [SumoNetVis](https://github.com/junyang0412/SumoNetVis) ⑂ | A library for visualizing a Sumo network and trajectories |
| [sumopy](https://github.com/junyang0412/sumopy) ⑂ | SUMOPy is a python suit for the SUMO microsimulator |
| [SumoSound](https://github.com/junyang0412/SumoSound) ⑂ | A library for adding 3D sound to a Sumo traffic simulation using TraCI and PyOpenAL. |
| [TAD_Sim](https://github.com/junyang0412/TAD_Sim) ⑂ | 腾讯自动驾驶仿真系统 TAD Sim (Tencent Autonomous Driving Simulation) 单机版是腾讯自动驾驶以建立更加安全和高效的自动驾驶测试工具为目标, 为自动驾驶系统研发和验证而量身定做的跨平台分布式系统. |
| [tadsim_visual](https://github.com/junyang0412/tadsim_visual) ⑂ | Tencent TAD Sim visual examples. |
| [tail2drive](https://github.com/junyang0412/tail2drive) ⑂ | Tail2Drive: a collaborative benchmark for long-tail driving in CARLA |
| [Tashan-Isaac-Sim](https://github.com/junyang0412/Tashan-Isaac-Sim) ⑂ | — |
| [Traffic-Flow-GUI](https://github.com/junyang0412/Traffic-Flow-GUI) ⑂ | 基于CarMaker仿真软件，读取现有testrun，根据实际需求在路网内生成随机交通流 |
| [TrafficBotsV1.5](https://github.com/junyang0412/TrafficBotsV1.5) ⑂ | TrafficBots V1.5: TrafficBots + HPTR. 3rd place solution for Waymo Open Sim Agent Challenge 2024. |
| [tsc](https://github.com/junyang0412/tsc) ⑂ | coupling TAPAS and SUMO |
| [TUM-Autoware-RTC-Handler](https://github.com/junyang0412/TUM-Autoware-RTC-Handler) ⑂ | A module for RTC requests from the behavior path planner in Autoware Universe developed and used at TUM. |
| [unitree_sim_isaaclab](https://github.com/junyang0412/unitree_sim_isaaclab) ⑂ | The Unitree simulation environment built based on Isaac Lab |
| [urban-sim](https://github.com/junyang0412/urban-sim) ⑂ | [CVPR 2025 Highlight] Towards Autonomous Micromobility through Scalable Urban Simulation |
| [URP_example](https://github.com/junyang0412/URP_example) ⑂ | 2024년 동계방학 URP CarMaker_ROS2 |
| [V2X-Sim](https://github.com/junyang0412/V2X-Sim) ⑂ | [RA-L2022] V2X-Sim Dataset and Benchmark |
| [VDB-Project](https://github.com/junyang0412/VDB-Project) ⑂ | Basic ABS Implementation using LQR Control on Matlab, Simulink and IPG Carmaker. |
| [Vehicle-Dynamic-Simulator](https://github.com/junyang0412/Vehicle-Dynamic-Simulator) ⑂ | A vehicle dynamic simulator based on Matlab Simulink and CarSim/TruckSim. |
| [vtd_interface](https://github.com/junyang0412/vtd_interface) ⑂ | — |
| [zenoh_carla_bridge](https://github.com/junyang0412/zenoh_carla_bridge) ⑂ | Bridge Autoware and Carla with Zenoh |

## 场景生成与传感器仿真（315）

| 子类（按仿真范式（传统 / 生成式 / 传感器模型 / 混合 / 动力学）） | 数量 |
| --- | --- |
| 2.1 传统仿真引擎（UE / Unreal） | 12 |
| 2.2 生成式仿真（世界模型 / 3DGS） | 65 |
| 2.3 传感器仿真模型 | 14 |
| 2.4 传统和生成式仿真结合 | 8 |
| 2.5 车辆动力学仿真 | 20 |
| 2.6 其他场景、交通与地图工具 | 196 |

### 2.1 传统仿真引擎（UE / Unreal）（12）

| 仓库 / Repo | 说明 |
| --- | --- |
| [AirSim](https://github.com/junyang0412/AirSim) ⑂ | Open source simulator for autonomous vehicles built on Unreal Engine / Unity, from Microsoft AI & Research |
| [carla](https://github.com/junyang0412/carla) ⑂ | Open-source simulator for autonomous driving research. |
| [Cosys-AirSim](https://github.com/junyang0412/Cosys-AirSim) ⑂ | AirSim is a simulator for drones, cars and more, built on Unreal Engine. We expand it with new implementations and sens… |
| [deepdrive-sim](https://github.com/junyang0412/deepdrive-sim) ⑂ | Deepdrive Unreal project and Python bindings |
| [dynamic-obstacle-parking-env](https://github.com/junyang0412/dynamic-obstacle-parking-env) ⑂ | — |
| [eg4u](https://github.com/junyang0412/eg4u) ⑂ | EG4U - Environment Generator for Unreal: Plugin for UnrealEngine 4.26 to create virtual environments from OpenDRIVE and… |
| [es4u](https://github.com/junyang0412/es4u) ⑂ | ES4U (Environment Simulator for Unreal) is a plugin for Unreal Engine 5 that helps create and simulate detailed environ… |
| [matrix](https://github.com/junyang0412/matrix) ⑂ | Matrix is an advanced simulation platform that integrates MuJoCo, Unreal Engine 5, and CARLA to provide high-fidelity,… |
| [OpenDRIVE-1](https://github.com/junyang0412/OpenDRIVE-1) ⑂ | Unreal Engine OpenDRIVE plugin |
| [scenario_runner](https://github.com/junyang0412/scenario_runner) ⑂ | Traffic scenario definition and execution engine |
| [Sumo2Unreal](https://github.com/junyang0412/Sumo2Unreal) ⑂ | Convert Sumo .net.xml road network files into road geometry inside Unreal |
| [ue_esmini_feature](https://github.com/junyang0412/ue_esmini_feature) ⑂ | GEMSTAR: Unreal Engine esmini Feature by DLR |

### 2.2 生成式仿真（世界模型 / 3DGS）（65）

| 仓库 / Repo | 说明 |
| --- | --- |
| [3dGaussiansPlugin-Demo](https://github.com/junyang0412/3dGaussiansPlugin-Demo) ⑂ | UE5 Demo project for 3D Gaussians Plugin |
| [3dgrut](https://github.com/junyang0412/3dgrut) ⑂ | Ray tracing and hybrid rasterization of Gaussian particles |
| [3DGStream](https://github.com/junyang0412/3DGStream) ⑂ | Official repository for the CVPR 2024 paper "3DGStream: On-the-fly Training of 3D Gaussians for Efficient Streaming of… |
| [4d-gaussian-splatting](https://github.com/junyang0412/4d-gaussian-splatting) ⑂ | [ICLR 2024] Real-time Photorealistic Dynamic Scene Representation and Rendering with 4D Gaussian Splatting |
| [4DGaussians](https://github.com/junyang0412/4DGaussians) ⑂ | 4D Gaussian Splatting for Real-Time Dynamic Scene Rendering |
| [alpagym](https://github.com/junyang0412/alpagym) ⑂ | AlpaGym is a reinforcement-learning framework for end-to-end autonomous-driving policies. |
| [alpamayo](https://github.com/junyang0412/alpamayo) ⑂ | — |
| [alpamayo-coc-autolabeler](https://github.com/junyang0412/alpamayo-coc-autolabeler) ⑂ | NVIDIA CoC Autolabeler is an open autolabeling pipeline for autonomous vehicles that generates Chain-of-Causation reaso… |
| [alpamayo-recipes](https://github.com/junyang0412/alpamayo-recipes) ⑂ | Developer Hub for NVIDIA Alpamayo, containing ready-to-use recipes for fine-tuning, reinforcement-learning post-trainin… |
| [alpamayo1.5](https://github.com/junyang0412/alpamayo1.5) ⑂ | — |
| [alpamayo2](https://github.com/junyang0412/alpamayo2) ⑂ | NVIDIA Alpamayo 2 Super is an open 34B multi-task foundation model designed to supercharge autonomous vehicle developme… |
| [alpamayo2-edge](https://github.com/junyang0412/alpamayo2-edge) ⑂ | NVIDIA Alpamayo 2 Edge is a 2B-parameter in-vehicle reasoning vision-language-action model using adaptive reasoning to… |
| [alpasim](https://github.com/junyang0412/alpasim) ⑂ | — |
| [Block-NeRF](https://github.com/junyang0412/Block-NeRF) ⑂ | This project is the non-official PyTorch implementation of Block-NeRF. |
| [CityGaussian](https://github.com/junyang0412/CityGaussian) ⑂ | [ECCV`24&ICLR`25] CityGaussian Series for High-quality Large-Scale Scene Reconstruction with Gaussians |
| [cosmos-av-sample-toolkits](https://github.com/junyang0412/cosmos-av-sample-toolkits) ⑂ | Cosmos-Transfer1-7B-Sample-AV Toolkits |
| [cosmos-cookbook](https://github.com/junyang0412/cosmos-cookbook) ⑂ | Post-training scripts and samples for NVIDIA Cosmos ecosystem |
| [cosmos-data-factory](https://github.com/junyang0412/cosmos-data-factory) ⑂ | Synthetic Data Generation Workflows for Physical AI |
| [Cosmos-Dreams-AlpaSim](https://github.com/junyang0412/Cosmos-Dreams-AlpaSim) ⑂ | Closed-loop autonomous-driving simulation with NVIDIA OmniDreams on AlpaSim: real-data rollouts with Alpamayo R1/1.5 dr… |
| [Cosmos-Drive-Dreams](https://github.com/junyang0412/Cosmos-Drive-Dreams) ⑂ | Cosmos-Drive-Dreams: Scalable Synthetic Driving Data Generation with World Foundation Models |
| [cosmos-evaluator](https://github.com/junyang0412/cosmos-evaluator) ⑂ | Cosmos Evaluator is an automated evaluation & grading system for synthetic video output generated by Cosmos models |
| [cosmos-framework](https://github.com/junyang0412/cosmos-framework) ⑂ | Our inference and training framework to run on the Cosmos Models |
| [cosmos-transfer1](https://github.com/junyang0412/cosmos-transfer1) ⑂ | Cosmos-Transfer1 is a world-to-world transfer model designed to bridge the perceptual divide between simulated and real… |
| [Cosmos2](https://github.com/junyang0412/Cosmos2) ⑂ | Cosmos is a world model development platform that consists of world foundation models, tokenizers and video processing… |
| [criticality-analysis](https://github.com/junyang0412/criticality-analysis) ⑂ | Synthetic Data for the Paper "Criticality Analysis for the Verification & Validation of Automated Vehicles" |
| [DriveEnvNeRF](https://github.com/junyang0412/DriveEnvNeRF) ⑂ | DriveEnv-NeRF: Exploration of A NeRF-Based Autonomous Driving Environment for Real-World Performance Validation |
| [DrivingGaussian](https://github.com/junyang0412/DrivingGaussian) ⑂ | [CVPR 2024] DrivingGaussian: Composite Gaussian Splatting for Surrounding Dynamic Autonomous Driving Scenes |
| [ds-splat](https://github.com/junyang0412/ds-splat) ⑂ | — |
| [EmerNeRF](https://github.com/junyang0412/EmerNeRF) ⑂ | PyTorch Implementation of EmerNeRF: Emergent Spatial-Temporal Scene Decomposition via Self-Supervision |
| [Enhancing-LiDAR-based-3D-Object-Detection](https://github.com/junyang0412/Enhancing-LiDAR-based-3D-Object-Detection) ⑂ | This repository contains a Master's Thesis on enhancing LiDAR-based 3D Object Detection in autonomous vehicles using sy… |
| [FoggySynscapes](https://github.com/junyang0412/FoggySynscapes) ⑂ | Semantic Understanding of Foggy Scenes with Purely Synthetic Data |
| [gaussian-splatting](https://github.com/junyang0412/gaussian-splatting) ⑂ | Original reference implementation of "3D Gaussian Splatting for Real-Time Radiance Field Rendering" |
| [gaussian-splatting-lightning](https://github.com/junyang0412/gaussian-splatting-lightning) ⑂ | A 3D Gaussian Splatting framework with various derived algorithms and an interactive web viewer |
| [GaussianDWM](https://github.com/junyang0412/GaussianDWM) ⑂ | [CVPR 2026] GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation |
| [GaussianObject](https://github.com/junyang0412/GaussianObject) ⑂ | Code for "GaussianObject: Just Taking Four Images to Get A High-Quality 3D Object with Gaussian Splatting" |
| [GaussianRPG](https://github.com/junyang0412/GaussianRPG) ⑂ | 3D Gaussian Rendering PlayGround: an open-source autonomous driving closed-loop simulator demo using 3D Gaussian Splatt… |
| [GenVal](https://github.com/junyang0412/GenVal) ⑂ | Reliability in Semantic Segmentation: Can We Use Synthetic Data? (ECCV 2024) |
| [gsplat](https://github.com/junyang0412/gsplat) ⑂ | CUDA accelerated rasterization of gaussian splatting |
| [idsplat](https://github.com/junyang0412/idsplat) ⑂ | Official code release for "IDSplat: Instance-Decomposed 3D Gaussian Splatting for Driving Scenes" |
| [instant-ngp](https://github.com/junyang0412/instant-ngp) ⑂ | Instant neural graphics primitives: lightning fast NeRF and more |
| [instant-nurec](https://github.com/junyang0412/instant-nurec) ⑂ | InstantNuRec: Feed-Forward 3D Gaussian Reconstruction from Driving Logs |
| [lidar-nerf](https://github.com/junyang0412/lidar-nerf) ⑂ | LiDAR-NeRF: Novel LiDAR View Synthesis via Neural Radiance Fields |
| [LightwheelOcc](https://github.com/junyang0412/LightwheelOcc) ⑂ | LightwheelOcc: A 3D Occupancy Synthetic Dataset in Autonomous Driving |
| [metropolis-sdg-smart-cities](https://github.com/junyang0412/metropolis-sdg-smart-cities) ⑂ | Metropolis Smart-City Synthetic Data Generation Recipe allows you to generate synthetic data and then augment them. The… |
| [mip-splatting](https://github.com/junyang0412/mip-splatting) ⑂ | Mip-Splatting: Alias-free 3D Gaussian Splatting |
| [NeRF-LiDAR](https://github.com/junyang0412/NeRF-LiDAR) ⑂ | [AAAI 2024] NeRF-LiDAR: Generating Realistic LiDAR Point Clouds with Neural Radiance Fields |
| [nerf_and_beyond_docs](https://github.com/junyang0412/nerf_and_beyond_docs) ⑂ | — |
| [nerfstudio](https://github.com/junyang0412/nerfstudio) ⑂ | A collaboration friendly studio for NeRFs |
| [Neural-Sim-NeRF](https://github.com/junyang0412/Neural-Sim-NeRF) ⑂ | [ECCV 2022] Neural-Sim: Learning to Generate Training Data with NeRF |
| [NuRec](https://github.com/junyang0412/NuRec) ⑂ | NVIDIA Omniverse NuRec provides neural reconstruction APIs and libraries to reconstruct and render interactive simulati… |
| [PlannerForge](https://github.com/junyang0412/PlannerForge) ⑂ | [EMNLP 2026]PlannerForge: LLM Agents for Scenario-Based Testing of Motion Planners in Autonomous Driving |
| [RCNeRF](https://github.com/junyang0412/RCNeRF) ⑂ | Rendering Real-World Unbounded Scenes with Cars by Learning Positional Bias (TVC 2023) |
| [S3Gaussian](https://github.com/junyang0412/S3Gaussian) ⑂ | Official Implementation of Self-Supervised Street Gaussians for Autonomous Driving |
| [SceneRF](https://github.com/junyang0412/SceneRF) ⑂ | [ICCV 2023] Official implementation of "SceneRF: Self-Supervised Monocular 3D Scene Reconstruction with Radiance Fields" |
| [SDV-1](https://github.com/junyang0412/SDV-1) ⑂ | Synthetic data generation for tabular data |
| [splatad](https://github.com/junyang0412/splatad) ⑂ | SplatAD: Real-Time Lidar and Camera Rendering with 3D Gaussian Splatting for Autonomous Driving |
| [street-gaussians-ns](https://github.com/junyang0412/street-gaussians-ns) ⑂ | Unofficial implementation of "Street Gaussians for Modeling Dynamic Urban Scenes" |
| [street_gaussians](https://github.com/junyang0412/street_gaussians) ⑂ | Code for "Street Gaussians for Modeling Dynamic Urban Scenes" |
| [tactics2d](https://github.com/junyang0412/tactics2d) ⑂ | Tactics2D: A Reinforcement Learning Environment Library with Generative Scenarios for Driving Decision-making |
| [TrafficBots](https://github.com/junyang0412/TrafficBots) ⑂ | TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction. ICRA 2023. |
| [UE4-NeRF](https://github.com/junyang0412/UE4-NeRF) ⑂ | The code for the UE4-NeRF. |
| [UnboundedNeRFPytorch](https://github.com/junyang0412/UnboundedNeRFPytorch) ⑂ | State-of-the-art, simple, fast unbounded / large-scale NeRFs. |
| [WorldEngine](https://github.com/junyang0412/WorldEngine) ⑂ | WorldEngine: Towards the Era of Post-Training for Autonomous Driving |
| [worldsplat](https://github.com/junyang0412/worldsplat) ⑂ | WorldSplat: Gaussian-Centric Feed-Forward 4D Scene Generation for Autonomous Driving |
| [XV3DGS-UEPlugin](https://github.com/junyang0412/XV3DGS-UEPlugin) ⑂ | A Unreal Engine 5 (UE5) based plugin aiming to provide real-time visulization, management, editing, and scalable hybrid… |

### 2.3 传感器仿真模型（14）

| 仓库 / Repo | 说明 |
| --- | --- |
| [Physics_Based_Weather_Models](https://github.com/junyang0412/Physics_Based_Weather_Models) | — |
| [Physics_Based_Weather_Models2](https://github.com/junyang0412/Physics_Based_Weather_Models2) | — |
| [1T4R-24G-Multi-lane-Multi-vechile-FMCW-Traffic-Radar-Simulator](https://github.com/junyang0412/1T4R-24G-Multi-lane-Multi-vechile-FMCW-Traffic-Radar-Simulator) ⑂ | 1T4R 24G Multi-lane Multi-vechile FMCW Traffic Radar Simulator |
| [AdasCmosSensorPaper](https://github.com/junyang0412/AdasCmosSensorPaper) ⑂ | 公众号‘ADAS之眼‘车载Cmos Image Sensor相关论文Paper仓库 |
| [aurasim](https://github.com/junyang0412/aurasim) ⑂ | AuRaSim: A Ray-Tracing-Based Automotive Radar Simulator for Dynamic Scenarios |
| [blensor](https://github.com/junyang0412/blensor) ⑂ | Blender Sensor Simulation |
| [capsense](https://github.com/junyang0412/capsense) ⑂ | CapSense - Real-Time Capacitive Proximity Sensor Simulation |
| [gemstar](https://github.com/junyang0412/gemstar) ⑂ | GEoMetry based Sensor simulation Toolchain for Automotive and Rail research |
| [HDR-ISP](https://github.com/junyang0412/HDR-ISP) ⑂ | A ISP Pipeline For  HDR CMOS Image Sensor |
| [MuJoCo-LiDAR](https://github.com/junyang0412/MuJoCo-LiDAR) ⑂ | High-performance LiDAR simulation for MuJoCo with CPU/Warp/Taichi/Jax backends, supporting multiple sensor types and RO… |
| [OpenSensor](https://github.com/junyang0412/OpenSensor) ⑂ | High performant sensor interface for simulation on camera, lidar and radar |
| [sl-1-0-sensor-model-repository-template](https://github.com/junyang0412/sl-1-0-sensor-model-repository-template) ⑂ | Template repository: Clone and build your ASAM OSI sensor model. |
| [SMSIWTDemo](https://github.com/junyang0412/SMSIWTDemo) ⑂ | Sensor Model SIWT Demo: Access Control Management using Tezos NFTs |
| [Vecosim](https://github.com/junyang0412/Vecosim) ⑂ | Vehicle Co-Simulation Tool with Orchestration, Sensor Models and Visualization |

### 2.4 传统和生成式仿真结合（8）

| 仓库 / Repo | 说明 |
| --- | --- |
| [3dgs_io](https://github.com/junyang0412/3dgs_io) ⑂ | — |
| [auto_e2e](https://github.com/junyang0412/auto_e2e) ⑂ | An open-source End-to-End AI model for self driving |
| [CARLA2Real](https://github.com/junyang0412/CARLA2Real) ⑂ | CARLA2Real is a tool that enhances the photorealism of the CARLA simulator in real-time, leveraging the Enhancing Photo… |
| [edgar_digital_twin](https://github.com/junyang0412/edgar_digital_twin) ⑂ | — |
| [HUGSIM](https://github.com/junyang0412/HUGSIM) ⑂ | Official implementation of the paper "HUGSIM: A Real-Time, Photo-Realistic and Closed-Loop Simulator for Autonomous Dri… |
| [TeraSim](https://github.com/junyang0412/TeraSim) ⑂ | Discover Unknown Unsafe Events via Generative Simulation |
| [TeraSim-Deploy](https://github.com/junyang0412/TeraSim-Deploy) ⑂ | — |
| [TeraSim-Mcity-2.0](https://github.com/junyang0412/TeraSim-Mcity-2.0) ⑂ | TeraSim open-source academic version with co-simulation |

### 2.5 车辆动力学仿真（20）

| 仓库 / Repo | 说明 |
| --- | --- |
| [3d-road-geometry-coupling](https://github.com/junyang0412/3d-road-geometry-coupling) ⑂ | Tool zur Modellierung von Fahrdynamik auf dreidimensionalen Strassen mit zweidimensionalen Fahrdynamikmodell |
| [chrono](https://github.com/junyang0412/chrono) ⑂ | High-performance C++ library for multiphysics and multibody dynamics simulations |
| [chrono-collision](https://github.com/junyang0412/chrono-collision) ⑂ | — |
| [chrono-HIL](https://github.com/junyang0412/chrono-HIL) ⑂ | A Chrono-Based, Large-Scale, and High-Performance traffic and driving simulation middleware. |
| [chrono-projects](https://github.com/junyang0412/chrono-projects) ⑂ | — |
| [chrono-rag](https://github.com/junyang0412/chrono-rag) ⑂ | Local code search and cited answers for Project Chrono and PyChrono, grounded in Chrono's own code, demos and docs. CLI… |
| [chrono-ros-bridge](https://github.com/junyang0412/chrono-ros-bridge) ⑂ | — |
| [chrono-unity](https://github.com/junyang0412/chrono-unity) ⑂ | Chrono-Unity integration |
| [chrono-unreal](https://github.com/junyang0412/chrono-unreal) ⑂ | Chrono - Unreal engine integration |
| [GPTireUKF](https://github.com/junyang0412/GPTireUKF) ⑂ | Multidirectional Gaussian-Process Tire Models for Kalman Filtering in Vehicle Dynamics State Estimation |
| [gym-chrono](https://github.com/junyang0412/gym-chrono) ⑂ | Custom OpenAI Gym environments based on PyChrono |
| [gym-chronoV2](https://github.com/junyang0412/gym-chronoV2) ⑂ | — |
| [HILchrono](https://github.com/junyang0412/HILchrono) ⑂ | Code associated with human-in-the-loop experiments built off Chrono |
| [motrix-forge](https://github.com/junyang0412/motrix-forge) ⑂ | An efficient articulated physics world editing tool to create, edit, and configure — precisely describing the kinematic… |
| [nnodely](https://github.com/junyang0412/nnodely) ⑂ | Model-structured neural network framework for modeling and control of physical systems. nnodely is part of a big projec… |
| [nnodely-applications](https://github.com/junyang0412/nnodely-applications) ⑂ | Applications of Model-Structured Neural Networks using nnodely |
| [Open-Car-Dynamics](https://github.com/junyang0412/Open-Car-Dynamics) ⑂ | C++ Implementation of a Multibody Vehicle Dynamics Simulation |
| [Real-Driving-Data-Driven-Vehicle-Dynamics-and-Powertrain-Analysis-based-on-ECU-Signals](https://github.com/junyang0412/Real-Driving-Data-Driven-Vehicle-Dynamics-and-Powertrain-Analysis-based-on-ECU-Signals) ⑂ | This presentsn an automated data analysis tool for the analysis of vehicle dynamics and electric powertrain efficiency.… |
| [SINDy4Engineers](https://github.com/junyang0412/SINDy4Engineers) ⑂ | An interactive SINDy (Sparse Identification of Nonlinear Dynamics) tutorial designed around engineering applications. |
| [Tire_Parameter_and_Uncertainty_Estimation](https://github.com/junyang0412/Tire_Parameter_and_Uncertainty_Estimation) ⑂ | Tire Parameter and Uncertainty Estimation for Real-World Data with Bayesian Optimization |

### 2.6 其他场景、交通与地图工具（196）

| 仓库 / Repo | 说明 |
| --- | --- |
| [FM-for-Scenario-Generation-Analysis](https://github.com/junyang0412/FM-for-Scenario-Generation-Analysis) | This repository collects research papers of large Foundation Models for Scenario Generation and Analysis in Autonomous… |
| [rai](https://github.com/junyang0412/rai) | rai enables seamless conversations between users and assistants in the ROS2 ecosystem. With its flexible scenario-build… |
| [3d-tiles-validator](https://github.com/junyang0412/3d-tiles-validator) ⑂ | Validator for 3D Tiles :vertical_traffic_light: |
| [aas-pnp](https://github.com/junyang0412/aas-pnp) ⑂ | Asset Administration Shell based Sensor Plug-and-Play for Software Defined Vehicles |
| [abstreet](https://github.com/junyang0412/abstreet) ⑂ | Transportation planning and traffic simulation software for creating cities friendlier to walking, biking, and public t… |
| [adore_simulation_scenarios](https://github.com/junyang0412/adore_simulation_scenarios) ⑂ | — |
| [agent-model-integration](https://github.com/junyang0412/agent-model-integration) ⑂ | Integration of an Agent Model into an Open Simulation Architecture for Scenario-Based Testing of Automated Vehicles |
| [ai4ce_sensor_ROS2_interfaces](https://github.com/junyang0412/ai4ce_sensor_ROS2_interfaces) ⑂ | This repo contains all the ROS2 packages developed at AI4CE lab for interfacing with various specialized sensors |
| [AICity-2024-Track2-CVPRW](https://github.com/junyang0412/AICity-2024-Track2-CVPRW) ⑂ | This is open source code for AI City Challenge Track 2 Traffic Safety Description and Analysis. |
| [aip_launcher](https://github.com/junyang0412/aip_launcher) ⑂ | Launch files for TIER IV's sensor kit |
| [alks-scenarios](https://github.com/junyang0412/alks-scenarios) ⑂ | Recreate test scenarios from UN/ECE R.157 E/ECE/TRANS/505/Rev.3/Add.156/Amend.4 Annex 3 pp. 45-56 using simple-scenario |
| [auto](https://github.com/junyang0412/auto) ⑂ | The Automotive Urban Traffic Ontology |
| [AutoScenario](https://github.com/junyang0412/AutoScenario) ⑂ | A Multimodal Large Language Model–Driven Framework for Generating Corner Cases in Autonomous Vehicle Testing Using Real… |
| [AVSensorCoverage](https://github.com/junyang0412/AVSensorCoverage) ⑂ | Coverage, redundancy and blind spots of autonomous vehicles |
| [Awesome-Traffic-Simulation](https://github.com/junyang0412/Awesome-Traffic-Simulation) ⑂ | Autonomous driving traffic agent/scene simulation/generation |
| [benchmark-database](https://github.com/junyang0412/benchmark-database) ⑂ | Reproducible Scenario-Database for Autonomous Driving |
| [bevfusion](https://github.com/junyang0412/bevfusion) ⑂ | [ICRA'23] BEVFusion: Multi-Task Multi-Sensor Fusion with Unified Bird's-Eye View Representation |
| [blender-driving-scenario-creator](https://github.com/junyang0412/blender-driving-scenario-creator) ⑂ | Blender add-on for creating OpenDRIVE and OpenSCENARIO based automotive driving scenarios including 3D models |
| [CameraCopse](https://github.com/junyang0412/CameraCopse) ⑂ | PerCollECT for Camera Sensors: https://percollect.github.io/CameraCopse/ |
| [cartographer](https://github.com/junyang0412/cartographer) ⑂ | Cartographer is a system that provides real-time simultaneous localization and mapping (SLAM) in 2D and 3D across multi… |
| [catk](https://github.com/junyang0412/catk) ⑂ | Closed-Loop Supervised Fine-Tuning of Tokenized Traffic Models. CVPR Oral 2025. |
| [cell-transmission-model](https://github.com/junyang0412/cell-transmission-model) ⑂ | A python implementation of the cell transmission model (CTM) for macroscopic traffic flow simulation. |
| [Chat2Scenario](https://github.com/junyang0412/Chat2Scenario) ⑂ | [IEEE IV 2024] Official implementation of paper "Chat2Scenario: Scenario Extraction From Dataset Through Utilization of… |
| [Chat2scenic](https://github.com/junyang0412/Chat2scenic) ⑂ | [IROS'26] Chat2Scenic: An Iterative RAG-Based Framework for Scenario Generation in Autonomous Driving |
| [ChatScene](https://github.com/junyang0412/ChatScene) ⑂ | ChatScene: Knowledge-Enabled Safety-Critical Scenario Generation for Autonomous Vehicles |
| [CiThruS2](https://github.com/junyang0412/CiThruS2) ⑂ | A virtual city environment for traffic simulation, drone simulation, computer vision, etc. |
| [CityFlow](https://github.com/junyang0412/CityFlow) ⑂ | A Multi-Agent Reinforcement Learning Environment for Large Scale City Traffic Scenario |
| [CityFlowER](https://github.com/junyang0412/CityFlowER) ⑂ | An Efficient and Realistic Traffic Simulator with Embedded Machine Learning Models |
| [commonroad-scenario-designer](https://github.com/junyang0412/commonroad-scenario-designer) ⑂ | Toolbox for Map Conversion and Scenario Creation for Autonomous Vehicles. |
| [convert](https://github.com/junyang0412/convert) ⑂ | 场景解析算法: ADSML&OpenDRIVE --> XML |
| [crash2scenario](https://github.com/junyang0412/crash2scenario) ⑂ | Codebase for NeuS 2026 paper, "Scenario Generation for Testing of Autonomous Driving Systems Using Real-World Failure R… |
| [cruise_scenario_concept](https://github.com/junyang0412/cruise_scenario_concept) ⑂ | Scenario concept for driving scenarios |
| [cshargextcap](https://github.com/junyang0412/cshargextcap) ⑂ | [Edgeshark] Wireshark extcap plugin for container traffic capture live streaming. |
| [DeepScenario](https://github.com/junyang0412/DeepScenario) ⑂ | DeepScenario: An Open Driving Scenario Dataset for Autonomous Driving System Testing |
| [ditto-clients](https://github.com/junyang0412/ditto-clients) ⑂ | Eclipse Ditto™: Digital Twin framework - Client SDKs for Java and JavaScript |
| [dora-benchmark](https://github.com/junyang0412/dora-benchmark) ⑂ | Benchmarking tool to evaluate dora-rs speed of communication witihin different scenarios  ⚡🚀💨🏃 |
| [drawtonomy](https://github.com/junyang0412/drawtonomy) ⑂ | Whiteboard for Driving Scenarios🚗 |
| [DReaM-Driver-Reaction-Model](https://github.com/junyang0412/DReaM-Driver-Reaction-Model) ⑂ | Find out more about DReaM at: https://driver-model.de: The Driver Reaction Model (DReaM) focuses on simulating "realist… |
| [DriveSceneGen](https://github.com/junyang0412/DriveSceneGen) ⑂ | DriveSceneGen: Generating Diverse and Realistic Driving Scenarios from Scratch |
| [dsc-toolkit](https://github.com/junyang0412/dsc-toolkit) ⑂ | A Python toolkit for working with DeepScenario data |
| [DTaaS](https://github.com/junyang0412/DTaaS) ⑂ | :factory: :left_right_arrow: :busts_in_silhouette: Digital Twin as a Service |
| [edgeshark](https://github.com/junyang0412/edgeshark) ⑂ | Discover and capture container network traffic from your comfy desktop Wireshark, using a containerized service and a W… |
| [ensemble](https://github.com/junyang0412/ensemble) ⑂ | An API for implementing heterogeneous truck platooning in traffic simulators |
| [EP-Diffuser](https://github.com/junyang0412/EP-Diffuser) ⑂ | A novel diffusion-based approach for traffic scene prediction and generation on the Argoverse 2 dataset. |
| [example_benchmark_2](https://github.com/junyang0412/example_benchmark_2) ⑂ | Additional benchmark repo showing how to benchmark multi-agent mcts variants with the configurable scenario generation |
| [flow](https://github.com/junyang0412/flow) ⑂ | Computational framework for reinforcement learning in traffic control |
| [FM-AD-Survey](https://github.com/junyang0412/FM-AD-Survey) ⑂ | This repository collects research papers of large Foundation Models for Scenario Generation and Analysis in Autonomous… |
| [From-Words-to-Collisions](https://github.com/junyang0412/From-Words-to-Collisions) ⑂ | [ITSC'25] LLM-Guided Evaluation and Adversarial Generation of Safety-Critical Driving Scenarios |
| [fusioncore](https://github.com/junyang0412/fusioncore) ⑂ | ROS 2 sensor fusion SDK: UKF, 3D native, proper GNSS, zero manual tuning. Apache 2.0. |
| [gdal-opendrive-how-to](https://github.com/junyang0412/gdal-opendrive-how-to) ⑂ | — |
| [geoscenarioserver](https://github.com/junyang0412/geoscenarioserver) ⑂ | — |
| [GNN4Traffic](https://github.com/junyang0412/GNN4Traffic) ⑂ | This is the repository for the collection of Graph Neural Network for Traffic Forecasting. |
| [HdmapEngine](https://github.com/junyang0412/HdmapEngine) ⑂ | apollo Opendrive 高精地图解析引擎 |
| [ile-de-france](https://github.com/junyang0412/ile-de-france) ⑂ | An open synthetic population of Île-de-France for agent-based transport simulation |
| [image_transport_plugins](https://github.com/junyang0412/image_transport_plugins) ⑂ | A set of plugins for publishing and subscribing to sensor_msgs/Image topics in representations other than raw pixel dat… |
| [imap](https://github.com/junyang0412/imap) ⑂ | High-resolution map (OpenDrive\Apollo) visualization and conversion tools |
| [informed_rl](https://github.com/junyang0412/informed_rl) ⑂ | Informed Reinforcement Learning for Situation-Aware Traffic Rule Exceptions |
| [intelligent_traffic](https://github.com/junyang0412/intelligent_traffic) ⑂ | — |
| [ITE](https://github.com/junyang0412/ITE) ⑂ | Integrated Vehicular Traffic Simulation Environment (ITE) |
| [K-Radar](https://github.com/junyang0412/K-Radar) ⑂ | 4D Radar Object Detection for Autonomous Driving in Various Weather Conditions |
| [K-Risk](https://github.com/junyang0412/K-Risk) ⑂ | A knowledge-augmented dataset of high-risk driving scenarios with LLM annotations for autonomous driving. |
| [LCSim](https://github.com/junyang0412/LCSim) ⑂ | LCSim: A Large-Scale Controllable Traffic Simulator |
| [lctgen](https://github.com/junyang0412/lctgen) ⑂ | [CoRL 2023] The official code for paper "Language Conditioned Traffic Generation" |
| [libOpenDRIVE](https://github.com/junyang0412/libOpenDRIVE) ⑂ | Small, lightweight C++ library for handling OpenDRIVE files |
| [LidarLimbs](https://github.com/junyang0412/LidarLimbs) ⑂ | PerCollECT for Lidar Sensors: https://percollect.github.io/LidarLimbs/ |
| [LimSim](https://github.com/junyang0412/LimSim) ⑂ | LimSim: A Long-term Interactive Multi-scenario Simulator (ITSC 2023) |
| [LLM4ADSTest](https://github.com/junyang0412/LLM4ADSTest) ⑂ | LLM application on scenario-based testing of automated driving systems |
| [LLMTSCS](https://github.com/junyang0412/LLMTSCS) ⑂ | Official code for article "LLMLight: Large Language Models as Traffic Signal Control Agents". |
| [LRF](https://github.com/junyang0412/LRF) ⑂ | Learning from Risk: LLM-Guided Generation of Safety-Critical Scenarios with Prior Knowledge |
| [MAPLM](https://github.com/junyang0412/MAPLM) ⑂ | [CVPR 2024] MAPLM: A Large-Scale Vision-Language Dataset for Map and Traffic Scene Understanding |
| [matsim-berlin](https://github.com/junyang0412/matsim-berlin) ⑂ | The MATSim Open Berlin Scenario |
| [mav_sensors](https://github.com/junyang0412/mav_sensors) ⑂ | — |
| [Mcity-data-recording-toolkit](https://github.com/junyang0412/Mcity-data-recording-toolkit) ⑂ | A collection of scripts for data recording. Particular to the sensor setup at Mcity, but can be modified for general us… |
| [mcity-digital-twin](https://github.com/junyang0412/mcity-digital-twin) ⑂ | Digital twin of the University of Michigan’s Mcity Test Facility to support research and development of transportation… |
| [metadrive](https://github.com/junyang0412/metadrive) ⑂ | MetaDrive: Composing Diverse Scenarios for Generalizable Reinforcement Learning |
| [metadrive-scenario](https://github.com/junyang0412/metadrive-scenario) ⑂ | This repo contains scenarios from different source for training and testing autonomous vehicles. |
| [MetaScenario](https://github.com/junyang0412/MetaScenario) ⑂ | MetaScenario: A Framework for Driving Scenario Data Description, Storage and Indexing |
| [MOBATSim](https://github.com/junyang0412/MOBATSim) ⑂ | MOBATSim (Model-based Autonomous Traffic Simulation Framework) |
| [mosaic](https://github.com/junyang0412/mosaic) ⑂ | Eclipse MOSAIC is a Multi-Domain and Multi-Scale Simulation Framework for Automated and Connected Mobility Scenarios. |
| [movsim](https://github.com/junyang0412/movsim) ⑂ | MovSim: multi-model open-source vehicular-traffic simulator |
| [multi_sensor_calibration](https://github.com/junyang0412/multi_sensor_calibration) ⑂ | — |
| [MultiCorrupt](https://github.com/junyang0412/MultiCorrupt) ⑂ | MultiCorrupt: A benchmark for robust multi-modal 3D object detection, evaluating LiDAR-Camera fusion models in autonomo… |
| [NaveGo](https://github.com/junyang0412/NaveGo) ⑂ | NaveGo: an open-source MATLAB/GNU Octave toolbox for processing integrated navigation systems and performing inertial s… |
| [nebula](https://github.com/junyang0412/nebula) ⑂ | A universal LiDAR and radar driver for ROS 2, supporting Hesai, Velodyne, Robosense and Continental sensors. |
| [NGIIHDMAPtoOpenDRIVE](https://github.com/junyang0412/NGIIHDMAPtoOpenDRIVE) ⑂ | NGII HDMap(ShapeFile) Yeouido convert to OpenDRIVE |
| [odd-usecase-scenario](https://github.com/junyang0412/odd-usecase-scenario) ⑂ | Repository for maintaining natural-language description of ODD use cases and their respective scenarios. |
| [odr2lanelet2](https://github.com/junyang0412/odr2lanelet2) ⑂ | OpenDRIVE to Lanelet2 converter |
| [odrSpiral](https://github.com/junyang0412/odrSpiral) ⑂ | Exemplary implementation of Euler spirals as used for clothoids in OpenDRIVE |
| [off_highway_sensor_drivers](https://github.com/junyang0412/off_highway_sensor_drivers) ⑂ | This project provides ROS drivers for Bosch Off-Highway sensor systems. (Radar Off-Highway Premium, Radar OHW, General… |
| [open-simulation-interface](https://github.com/junyang0412/open-simulation-interface) ⑂ | A generic interface for the environmental perception of automated driving functions in virtual scenarios. |
| [Open-SymuVia](https://github.com/junyang0412/Open-SymuVia) ⑂ | A microscopic traffic simulator |
| [OpenDRIVE](https://github.com/junyang0412/OpenDRIVE) ⑂ | A parser and interface to query OpenDRIVE (1.4 / 1.6). |
| [opendrive-dataset-validation](https://github.com/junyang0412/opendrive-dataset-validation) ⑂ | — |
| [opendrive-digital-twin-generator](https://github.com/junyang0412/opendrive-digital-twin-generator) ⑂ | Official implementation of "Digital Twin Automatic Reconstruction Based on LiDAR Measurements and OpenStreetMap in High… |
| [opendrive-testfeld-a9](https://github.com/junyang0412/opendrive-testfeld-a9) ⑂ | — |
| [opendrive-traffic-simulation](https://github.com/junyang0412/opendrive-traffic-simulation) ⑂ | — |
| [OpenDRIVE2Unity3D](https://github.com/junyang0412/OpenDRIVE2Unity3D) ⑂ | — |
| [opendriveconverter](https://github.com/junyang0412/opendriveconverter) ⑂ | — |
| [OpenDriveVLA](https://github.com/junyang0412/OpenDriveVLA) ⑂ | [AAAI 2026] OpenDriveVLA: Towards End-to-end Autonomous Driving with Large Vision Language Action Model |
| [openFT-sensor](https://github.com/junyang0412/openFT-sensor) ⑂ | — |
| [OpenHDMap](https://github.com/junyang0412/OpenHDMap) ⑂ | An open HD map production process for autonomous car simulation |
| [openlabel-scenario-extraction](https://github.com/junyang0412/openlabel-scenario-extraction) ⑂ | Pipeline to extract driving scenarios from OpenLABEL files converted from OmegaPRIME using graph databases. |
| [openscenario.api.test](https://github.com/junyang0412/openscenario.api.test) ⑂ | — |
| [OpenScenarioEditor](https://github.com/junyang0412/OpenScenarioEditor) ⑂ | ASAM Open Scenario Editor |
| [opentrafficsim](https://github.com/junyang0412/opentrafficsim) ⑂ | Open Source Multi-Level Traffic Simulator |
| [OpenValidator](https://github.com/junyang0412/OpenValidator) ⑂ | This repository contains, in addition to the ASAM QualityChecker CheckerBundles, simulation specific checks for the ASA… |
| [OSC-ALKS-scenarios](https://github.com/junyang0412/OSC-ALKS-scenarios) ⑂ | ALKS scenario interpretation in OpenSCENARIO |
| [OSC-NCAP-scenarios](https://github.com/junyang0412/OSC-NCAP-scenarios) ⑂ | Scenarios for testing active safety systems according to Euro NCAP Test Protocols modelled with OpenSCENARIO XML |
| [osi-check-fmu](https://github.com/junyang0412/osi-check-fmu) ⑂ | This FMU checks if fields are missing in a received SensorData |
| [osi-model-reference-fmu](https://github.com/junyang0412/osi-model-reference-fmu) ⑂ | Replace model_reference fields in OSI SensorView messages |
| [OSMTrafficSim](https://github.com/junyang0412/OSMTrafficSim) ⑂ | TrafficSim using Unity ECS 2023.1 |
| [planner-rules-mcts](https://github.com/junyang0412/planner-rules-mcts) ⑂ | Behavior planner fusing runtime verification on traffic rules with single- and multi-agent Monte Carlo Tree Search |
| [ProSim](https://github.com/junyang0412/ProSim) ⑂ | [CoRL 2024] The official code for paper "Promptable Closed-loop Traffic Simulation" |
| [py-osc2](https://github.com/junyang0412/py-osc2) ⑂ | PMSF py-osc2 package for working with ASAM OpenSCENARIO 2.x files |
| [pyauto](https://github.com/junyang0412/pyauto) ⑂ | Python module for accessing the Automotive Urban Traffic Ontology based on owlready2 |
| [pymmw](https://github.com/junyang0412/pymmw) ⑂ | Pythonic mmWave Toolbox for TI's IWR Radar Sensors |
| [pyxodr](https://github.com/junyang0412/pyxodr) ⑂ | Read OpenDRIVE files. |
| [qc-opendrive](https://github.com/junyang0412/qc-opendrive) ⑂ | — |
| [qc-openscenarioxml](https://github.com/junyang0412/qc-openscenarioxml) ⑂ | — |
| [RadarRami](https://github.com/junyang0412/RadarRami) ⑂ | PerCollECT for Radar Sensors: https://percollect.github.io/RadarRami/ |
| [RadSimReal](https://github.com/junyang0412/RadSimReal) ⑂ | RadSimReal: Bridging the Gap Between Synthetic and Real Data in Radar Object Detection With Simulation (CVPR 2024) |
| [rai2](https://github.com/junyang0412/rai2) ⑂ | RAI is a multi-vendor agent framework for robotics, utilizing Langchain and ROS 2 tools to perform complex actions, def… |
| [Reflection-Based-Radar-Object-Model](https://github.com/junyang0412/Reflection-Based-Radar-Object-Model) ⑂ | All issues, discussions etc. on mirror: https://gitlab.com/tuda-fzd/perception-sensor-modeling/reflection-based-radar-o… |
| [RESCO](https://github.com/junyang0412/RESCO) ⑂ | Reinforcement Learning Benchmarks for Traffic Signal Control (RESCO) |
| [rmf_simulation](https://github.com/junyang0412/rmf_simulation) ⑂ | Support plugins for simulating RMF scenarios |
| [rmf_traffic_editor](https://github.com/junyang0412/rmf_traffic_editor) ⑂ | GUI, CLI, and ROS 2 messages for robot traffic flows in buildings |
| [ROAM](https://github.com/junyang0412/ROAM) ⑂ | RoboTaxi Operations Anomaly Management — Open-source incident database, scenario taxonomy & reference architecture for… |
| [RROS](https://github.com/junyang0412/RROS) ⑂ | RROS is a dual-kernel OS for satellites or other scenarios that need both real-time and general-purpose abilities.  RRO… |
| [rtron](https://github.com/junyang0412/rtron) ⑂ | r:trån is a road space model transformer library for OpenDRIVE, CityGML and beyond |
| [ryxsim](https://github.com/junyang0412/ryxsim) ⑂ | — |
| [SafeBench](https://github.com/junyang0412/SafeBench) ⑂ | A Benchmark for Evaluating Autonomous Vehicles in Safety-critical Scenarios |
| [scenario](https://github.com/junyang0412/scenario) ⑂ | Agentic testing for agentic codebases |
| [scenario-asset-example](https://github.com/junyang0412/scenario-asset-example) ⑂ | A sample Scenario asset for the ENVITED-X Data Space. |
| [scenario-dreamer](https://github.com/junyang0412/scenario-dreamer) ⑂ | [CVPR 2025] Official Repository for Scenario Dreamer: Vectorized Latent Diffusion for Generating Driving Simulation Env… |
| [scenario-generator](https://github.com/junyang0412/scenario-generator) ⑂ | Web-app based scenario generation tool |
| [scenario-orchestration](https://github.com/junyang0412/scenario-orchestration) ⑂ | Orchestrates whole vehicle scenarios across multiple nodes with Pullpiri, Timpani and Kuksa, driven by VSS signals. A h… |
| [Scenario-Weaver](https://github.com/junyang0412/Scenario-Weaver) ⑂ | Generate openscenarios using Z3 SMT solver. |
| [scenario_execution](https://github.com/junyang0412/scenario_execution) ⑂ | Scenario Execution for Robotics |
| [scenario_gym](https://github.com/junyang0412/scenario_gym) ⑂ | Scenario Gym: a scenario-centric lightweight simulator |
| [scenario_simulator_v2_scenarios](https://github.com/junyang0412/scenario_simulator_v2_scenarios) ⑂ | Scenarios for regression testing of scenario_simulator_v2 |
| [ScenarioArchitect](https://github.com/junyang0412/ScenarioArchitect) ⑂ | — |
| [ScenarioControl](https://github.com/junyang0412/ScenarioControl) ⑂ | [ECCV 2026] Official Repository for ScenarioControl: Vision-Language Controllable Vectorized Latent Scenario Generation |
| [ScenarioDomainModel](https://github.com/junyang0412/ScenarioDomainModel) ⑂ | — |
| [scenariogeneration](https://github.com/junyang0412/scenariogeneration) ⑂ | Python library to generate linked OpenDRIVE and OpenSCENARIO files |
| [ScenarioGenerationWorkshop](https://github.com/junyang0412/ScenarioGenerationWorkshop) ⑂ | Website repo for the Scenario Generation Workshop |
| [ScenarioGenerator](https://github.com/junyang0412/ScenarioGenerator) ⑂ | ScenarioGenerator - Search-based Software Testing of Baidu Apollo in SVL |
| [ScenarioMax](https://github.com/junyang0412/ScenarioMax) ⑂ | Extension of ScenarioNet to support Waymax/V-Max and GPUDrive format |
| [scenarionet](https://github.com/junyang0412/scenarionet) ⑂ | ScenarioNet: Scalable Traffic Scenario Management System for Autonomous Driving |
| [ScenarioRiskQuantification](https://github.com/junyang0412/ScenarioRiskQuantification) ⑂ | — |
| [Scenic](https://github.com/junyang0412/Scenic) ⑂ | A compiler and scene generator for the Scenic scenario description language. |
| [semantic-automotive-scenario-mining](https://github.com/junyang0412/semantic-automotive-scenario-mining) ⑂ | [IEEE IV 2026] Dataset and tools of the paper "Automotive Scenario Mining Using Semantic Graph Databases" |
| [sensor-data-analyzer](https://github.com/junyang0412/sensor-data-analyzer) ⑂ | — |
| [sensor_calib_tas](https://github.com/junyang0412/sensor_calib_tas) ⑂ | An Extrinsic Sensor Calibration Framework for Precise Probabilistic Joint Calibration of Camera, LiDAR, and Radar using… |
| [SensorsCalibration](https://github.com/junyang0412/SensorsCalibration) ⑂ | OpenCalib: A Multi-sensor Calibration Toolbox for Autonomous Driving |
| [sensorview](https://github.com/junyang0412/sensorview) ⑂ | Sensor data visualization tool. |
| [SimDriver](https://github.com/junyang0412/SimDriver) ⑂ | A responsive driver model for traffic simulations to create exact and closed-loop microscopic traffic scenarios. |
| [simple-scenario](https://github.com/junyang0412/simple-scenario) ⑂ | Quickly generate prototype test scenarios for automated driving |
| [simple-simulation](https://github.com/junyang0412/simple-simulation) ⑂ | Execute simulation runs defined by simple-scenario to develop scenario-based testing methods |
| [simulation-bridge](https://github.com/junyang0412/simulation-bridge) ⑂ | Communication bridge for simulators, digital twins and physical twins |
| [Simultra](https://github.com/junyang0412/Simultra) ⑂ | Multiagent hybrid simulator of road traffic in Qt/C++ and OpenStreetMap. |
| [SinD](https://github.com/junyang0412/SinD) ⑂ | SinD: a drone-based trajectory dataset for heterogeneous traffic at signalized intersections in China |
| [sl-2-0-traffic-participant-model-repository-template](https://github.com/junyang0412/sl-2-0-traffic-participant-model-repository-template) ⑂ | Template repository: Clone and build your ASAM OSI traffic participant model. |
| [sl-5-6-osi-trace-file-writer](https://github.com/junyang0412/sl-5-6-osi-trace-file-writer) ⑂ | OSMP FMU to write received SensorData into a binary OSI trace file |
| [sledge-scenario-dreamer-3dtemporal](https://github.com/junyang0412/sledge-scenario-dreamer-3dtemporal) ⑂ | — |
| [Spiking-Traffic-Sign-Recognition](https://github.com/junyang0412/Spiking-Traffic-Sign-Recognition) ⑂ | — |
| [STRIVE](https://github.com/junyang0412/STRIVE) ⑂ | Code for CVPR 2022 paper "Generating Useful Accident-Prone Driving Scenarios via a Learned Traffic Prior" |
| [SXIVE-SCT](https://github.com/junyang0412/SXIVE-SCT) ⑂ | SXIVE Sensor Configuration Tool |
| [SymuRes](https://github.com/junyang0412/SymuRes) ⑂ | A Multi-Reservoir MFD-Based Traffic Simulation Platform |
| [TASI](https://github.com/junyang0412/TASI) ⑂ | Python Library for Traffic Analysis and Situation Interpretation |
| [ti_mmwave_rospkg](https://github.com/junyang0412/ti_mmwave_rospkg) ⑂ | TI mmWave radar ROS driver (with sensor fusion and hybrid) |
| [torchdrivesim](https://github.com/junyang0412/torchdrivesim) ⑂ | TorchDriveSim - a differentiable traffic simulator in PyTorch |
| [TRACE](https://github.com/junyang0412/TRACE) ⑂ | A complete GUI workflow for extracting, visualizing, interpreting, and exporting traffic interaction rules from lane ma… |
| [traffic-behavior-simulation](https://github.com/junyang0412/traffic-behavior-simulation) ⑂ | — |
| [Traffic-Benchmark](https://github.com/junyang0412/Traffic-Benchmark) ⑂ | — |
| [traffic-rule-monitoring](https://github.com/junyang0412/traffic-rule-monitoring) ⑂ | — |
| [traffic-simulation-de](https://github.com/junyang0412/traffic-simulation-de) ⑂ | Source code for javascript simulation of website |
| [traffic-state-estimation](https://github.com/junyang0412/traffic-state-estimation) ⑂ | — |
| [Traffic_Camera_Tracking](https://github.com/junyang0412/Traffic_Camera_Tracking) ⑂ | This project aims to recognize and track escooters through the traffic intersection and find their trajectories, time o… |
| [traffic_monitoring](https://github.com/junyang0412/traffic_monitoring) ⑂ | Development of Intelligent Multimodal Traffic Monitoring using Radar Sensor at Intersections |
| [trafficgen](https://github.com/junyang0412/trafficgen) ⑂ | [ICRA 2023] The official code for paper "TrafficGen: Learning to Generate Diverse and Realistic Traffic Scenarios" |
| [TrafficMonitoring](https://github.com/junyang0412/TrafficMonitoring) ⑂ | Trajectory Extraction of road users via Traffic Camera |
| [trafficSimulator](https://github.com/junyang0412/trafficSimulator) ⑂ | A microscopic traffic simulation in Python |
| [TTSG](https://github.com/junyang0412/TTSG) ⑂ | Traffic Scene Generation from Natural Language Description for Autonomous Vehicles with Large Language Models |
| [tum-traffic-dataset-dev-kit](https://github.com/junyang0412/tum-traffic-dataset-dev-kit) ⑂ | TUM Traffic Dataset Development Kit |
| [Unity_OpenDrive_SimEnv](https://github.com/junyang0412/Unity_OpenDrive_SimEnv) ⑂ | — |
| [UNR157_Guided_WGAN_Scenario_Generation](https://github.com/junyang0412/UNR157_Guided_WGAN_Scenario_Generation) ⑂ | — |
| [V2I-Traffic-Light-Demonstrator](https://github.com/junyang0412/V2I-Traffic-Light-Demonstrator) ⑂ | V2I Traffic Light Demonstrator (vehicle-to-infrastructure) |
| [Vehicle-CV-ADAS](https://github.com/junyang0412/Vehicle-CV-ADAS) ⑂ | The project can achieve FCWS, LDWS, and LKAS functions solely using only visual sensors. using YOLOv5 / YOLOv5-lite / Y… |
| [video-content-description-VCD](https://github.com/junyang0412/video-content-description-VCD) ⑂ | Video Content Description (VCD) is a schema, API and set of tools to produce semantically rich labels from multi-sensor… |
| [Vision-Fusion-Early-Fusion](https://github.com/junyang0412/Vision-Fusion-Early-Fusion) ⑂ | In this project, the camera and LiDAR data are fused by early sensor fusion technique |
| [wavemap](https://github.com/junyang0412/wavemap) ⑂ | Fast, efficient and accurate multi-resolution, multi-sensor 3D occupancy mapping |
| [x](https://github.com/junyang0412/x) ⑂ | Generic C++ library for vision-based navigation, with multi-sensor fusion capabilities for thermal, range, solar and GP… |
| [xodr](https://github.com/junyang0412/xodr) ⑂ | Easily accessible C++ object structure of OpenDRIVE |
| [xodr-sourcecode](https://github.com/junyang0412/xodr-sourcecode) ⑂ | Extension for converting OpenDRIVE simulation data format to vector representation for GDAL |
| [xodr2nxgpd](https://github.com/junyang0412/xodr2nxgpd) ⑂ | A converter from OpenDRIVE to NetworkX and GeoPandas |
| [xweather-agent-skills](https://github.com/junyang0412/xweather-agent-skills) ⑂ | Agent skills for the Xweather developer platform when working with Xweather services. |

## 测试验证与数据记录（38）

| 子类（按验证环节（测试框架 / 功能安全 / 数据采集）） | 数量 |
| --- | --- |
| 3.1 测试验证框架 | 10 |
| 3.2 功能安全与预期功能安全 | 10 |
| 3.3 数据采集 | 18 |

### 3.1 测试验证框架（10）

| 仓库 / Repo | 说明 |
| --- | --- |
| [opensbt-core](https://github.com/junyang0412/opensbt-core) | OpenSBT is a Modular Framework for Search-based Testing of Automated Driving Systems. This repo is mirroring https://gi… |
| [autonomy_evaluation](https://github.com/junyang0412/autonomy_evaluation) ⑂ | Autonomy.Evaluation generates the metrics-based evidence for benchmarking automated driving deployments. |
| [coverage-emse-24](https://github.com/junyang0412/coverage-emse-24) ⑂ | This repository holds the implementation and evaluation results of the study in the paper: "Can Search-Based Testing wi… |
| [CREAD](https://github.com/junyang0412/CREAD) ⑂ | — |
| [EA_Battery_SPMparameterization](https://github.com/junyang0412/EA_Battery_SPMparameterization) ⑂ | Electrochemical lithium-ion battery model of reduced-order to predict unmeasurable cell states for fast charging contro… |
| [efmi-testcases](https://github.com/junyang0412/efmi-testcases) ⑂ | Official eFMI test cases for demonstrating and evaluating eFMI tooling. |
| [FC-Planner](https://github.com/junyang0412/FC-Planner) ⑂ | An Efficient Gloabl Planner for Aerial Coverage (ICRA 2024 Best UAV Paper Award Finalist) |
| [oss-fuzz](https://github.com/junyang0412/oss-fuzz) ⑂ | OSS-Fuzz - continuous fuzzing for open source software. |
| [simfusion](https://github.com/junyang0412/simfusion) ⑂ | Replication package of the paper "SimFusion: Multi-Fidelity Simulation-based Testing of Automated Driving Systems" (ICS… |
| [TestCases](https://github.com/junyang0412/TestCases) ⑂ | Test cases for SU2 |

### 3.2 功能安全与预期功能安全（10）

| 仓库 / Repo | 说明 |
| --- | --- |
| [adas-sotif-validation-copilot](https://github.com/junyang0412/adas-sotif-validation-copilot) ⑂ | Closed-loop AI copilot for automated SOTIF failure triage, OpenSCENARIO schema patching, and Dockerized esmini C++ simu… |
| [adas-validation-agent](https://github.com/junyang0412/adas-validation-agent) ⑂ | SOTIF-style validation of a learned SAE Level 2 ACC in simulation: acceptance criteria fixed before testing, exposure-w… |
| [automotive-claude-code-agents](https://github.com/junyang0412/automotive-claude-code-agents) ⑂ | Automotive software engineering is one of the most complex and regulated domains in the world. Engineers juggle **ISO 2… |
| [deepeval](https://github.com/junyang0412/deepeval) ⑂ | The LLM Evaluation Framework |
| [evidently](https://github.com/junyang0412/evidently) ⑂ | Evidently is ​​an open-source ML and LLM observability framework. Evaluate, test, and monitor any AI-powered system or… |
| [halos-outside-in-safety](https://github.com/junyang0412/halos-outside-in-safety) ⑂ | NVIDIA Halos Outside-In Safety Blueprint extends robot perception beyond on-board sensors by using external infrastruct… |
| [halos-safe](https://github.com/junyang0412/halos-safe) ⑂ | NVIDIA Halos SAFE is a safety evaluation framework that accelerates autonomous vehicle validation with simulation-based… |
| [LLM-SOTIF](https://github.com/junyang0412/LLM-SOTIF) ⑂ | Official implementation of "A Comparative Evaluation of Large Vision-Language Models for 2D Object Detection under SOTI… |
| [PyTorchALFI](https://github.com/junyang0412/PyTorchALFI) ⑂ | Application Level Fault Injection for Pytorch |
| [SeeUnsafe](https://github.com/junyang0412/SeeUnsafe) ⑂ | Integrate language and vision for traffic accident identification, reasoning, and visual grounding |

### 3.3 数据采集（18）

| 仓库 / Repo | 说明 |
| --- | --- |
| [dssad-host](https://github.com/junyang0412/dssad-host) | DSSAD 数据提取及分析软件 - 基于 GB 44497-2024 标准的 L3+ 自动驾驶数据记录系统上位机 |
| [ASAM-CMP-Modules](https://github.com/junyang0412/ASAM-CMP-Modules) ⑂ | ASAM CMP Capture Module and Data Sink openDAQ function blocks |
| [asammdf](https://github.com/junyang0412/asammdf) ⑂ | Fast Python reader and editor for ASAM MDF / MF4 (Measurement Data Format) files |
| [autonomy_datasets](https://github.com/junyang0412/autonomy_datasets) ⑂ | Unified ROS 2 Interface for automated driving datasets |
| [databeam](https://github.com/junyang0412/databeam) ⑂ | A DAQ framework to enable complex measurement scenarios. |
| [event_detector_db_recording](https://github.com/junyang0412/event_detector_db_recording) ⑂ | Action plugin for the ROS 2 event detector framework that allows to write data from buffer to a database |
| [event_detector_examples](https://github.com/junyang0412/event_detector_examples) ⑂ | Examples for using the ROS 2 event detector framework |
| [event_detector_recording_trigger](https://github.com/junyang0412/event_detector_recording_trigger) ⑂ | Action plugin for the ROS 2 event detector framework that allows to trigger the recording of a ROS 2 bag on one or more… |
| [Fast-DDS-statistics-backend](https://github.com/junyang0412/Fast-DDS-statistics-backend) ⑂ | eProsima Fast DDS Statistics Backend is a C++ library that provides collection and procession the statistics measuremen… |
| [FrequencyResponseAutomation](https://github.com/junyang0412/FrequencyResponseAutomation) ⑂ | Minimal example on how to use the TAM API to automate the frequency response measurement |
| [halos-data-science](https://github.com/junyang0412/halos-data-science) ⑂ | NVIDIA Halos Data Science provides statistical tools that combine simulation and validation data to reduce uncertainty… |
| [jblambda](https://github.com/junyang0412/jblambda) ⑂ | Edge‑deployed ROS 2 lambdas for smart, event‑based data recording in autonomous driving |
| [kura](https://github.com/junyang0412/kura) ⑂ | — |
| [mdflib](https://github.com/junyang0412/mdflib) ⑂ | Implementation of the ASAM MDF data file. |
| [MimicNow](https://github.com/junyang0412/MimicNow) ⑂ | MimicNow: Full-Coverage, Large-Scale Motion Tracking in Minutes via World-Model Curricula |
| [omega-prime](https://github.com/junyang0412/omega-prime) ⑂ | Omega-Prime: Data Model, Data Format and Python Library for Handling Ground Truth Traffic Data |
| [OpenXCP](https://github.com/junyang0412/OpenXCP) ⑂ | An open source XCP based measurement and calibration system for automotive ECUs |
| [pytrace](https://github.com/junyang0412/pytrace) ⑂ | Python SDK for SEGGER J-Link and J-Trace: ETM instruction trace, code coverage, RTT, SWO and target control |

## SDV平台软件（332）

| 子类（按《SDV平台软件综述》章节） | 数量 |
| --- | --- |
| 4.1 中间件 · 应用层接口 | 5 |
| 4.2 操作系统 OS / Operating systems & RTOS | 45 |
| 4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2） | 119 |
| 4.4 中间件 · S-CORE 软件栈 | 8 |
| 4.5 中间件 · 数据抽象层（KUKSA / VSS） | 22 |
| 4.6 中间件 · 车端运行时与编排 | 23 |
| 4.7 MBSE 与建模 | 14 |
| 4.8 车规 Hypervisor 与虚拟化 | 25 |
| 4.9 标定与诊断 | 22 |
| 4.10 SDV 虚拟验证平台 | 11 |
| 4.11 Rust 生态与车规 Rust | 12 |
| 4.12 云端平台与 AI 编排 | 4 |
| 4.13 SDV 项目与参考栈 | 10 |
| 4.14 商用车 SDV 平台 | 1 |
| 4.15 自动测试软件 | 0 |
| 4.16 其他 SDV 资源 | 11 |

### 4.1 中间件 · 应用层接口（5）

| 仓库 / Repo | 说明 |
| --- | --- |
| [mifsa](https://github.com/junyang0412/mifsa) | A middleware framework for SOA-based automotive |
| [androidVehicleConnectApp](https://github.com/junyang0412/androidVehicleConnectApp) ⑂ | ECSP Android VehicleConnect App |
| [androidVehicleConnectSDK](https://github.com/junyang0412/androidVehicleConnectSDK) ⑂ | ECSP Android VehicleConnect SDK |
| [application-framework](https://github.com/junyang0412/application-framework) ⑂ | — |
| [openvehicle-api](https://github.com/junyang0412/openvehicle-api) ⑂ | Project API |

### 4.2 操作系统 OS / Operating systems & RTOS（45）

| 仓库 / Repo | 说明 |
| --- | --- |
| [aos-miosix](https://github.com/junyang0412/aos-miosix) ⑂ | AOS course: embedded and real-time OS examples with Miosix |
| [aos_core_zephyr](https://github.com/junyang0412/aos_core_zephyr) ⑂ | Aos core application for Zephyr RTOS |
| [challenge-threadx-and-beyond](https://github.com/junyang0412/challenge-threadx-and-beyond) ⑂ | Eclipse ThreadX is the first and only open source Real-Time Operating System (RTOS) certified for safety-critical appli… |
| [contiki](https://github.com/junyang0412/contiki) ⑂ | The official git repository for Contiki, the open source OS for the Internet of Things |
| [cyberQNX](https://github.com/junyang0412/cyberQNX) ⑂ | — |
| [eclipse-autosd](https://github.com/junyang0412/eclipse-autosd) ⑂ | — |
| [edge-impulse-sdk-zephyr](https://github.com/junyang0412/edge-impulse-sdk-zephyr) ⑂ | Edge Impulse SDK Zephyr module |
| [Embedded-AI](https://github.com/junyang0412/Embedded-AI) ⑂ | A hands-on learning project demonstrating Embedded AI (TinyML) deployment on STM32F4 microcontrollers. Combines FreeRTO… |
| [erika3](https://github.com/junyang0412/erika3) ⑂ | ERIKA Enterprise v3 RTOS |
| [fprime-zephyr](https://github.com/junyang0412/fprime-zephyr) ⑂ | Zephyr RTOS package |
| [FreeACT](https://github.com/junyang0412/FreeACT) ⑂ | FreeACT is a minimal Active Object (Actor) framework for FreeRTOS |
| [FreeRTOS](https://github.com/junyang0412/FreeRTOS) ⑂ | 'Classic' FreeRTOS distribution.  Started as Git clone of FreeRTOS SourceForge SVN repo.  Submodules the kernel. |
| [FreeRTOS-Kernel](https://github.com/junyang0412/FreeRTOS-Kernel) ⑂ | FreeRTOS kernel files only, submoduled into https://github.com/FreeRTOS/FreeRTOS and various other repos. |
| [FreeRTOS-Kernel-Book](https://github.com/junyang0412/FreeRTOS-Kernel-Book) ⑂ | — |
| [FreeRTOS-Plus-TCP](https://github.com/junyang0412/FreeRTOS-Plus-TCP) ⑂ | FreeRTOS-Plus-TCP library repository. +TCP files only. Submoduled into https://github.com/FreeRTOS/FreeRTOS and various… |
| [genode](https://github.com/junyang0412/genode) ⑂ | Genode OS Framework |
| [Lab-Project-FreeRTOS-POSIX](https://github.com/junyang0412/Lab-Project-FreeRTOS-POSIX) ⑂ | This repository contains FreeRTOS+POSIX source code, which could be consumed as a submodule. |
| [levelx](https://github.com/junyang0412/levelx) ⑂ | Eclipse ThreadX - LevelX Provides Flash Wear Leveling for FileX and Stand Alone purposes. |
| [linuxqvmguestshmdriver](https://github.com/junyang0412/linuxqvmguestshmdriver) ⑂ | Linux kernel driver to access QNX Hypervisor shared memory |
| [lionsos](https://github.com/junyang0412/lionsos) ⑂ | A secure, fast, and adaptable OS based on the seL4 microkernel |
| [microkit](https://github.com/junyang0412/microkit) ⑂ | Microkit - A simple operating system framework for the seL4 microkernel |
| [netxduo](https://github.com/junyang0412/netxduo) ⑂ | Eclipse ThreadX - NetXDuo is an advanced, industrial-grade TCP/IP network stack designed specifically for deeply embedd… |
| [nuttx](https://github.com/junyang0412/nuttx) ⑂ | Apache NuttX is a mature, real-time embedded operating system (RTOS) |
| [nuttx_openamp_open-amp](https://github.com/junyang0412/nuttx_openamp_open-amp) ⑂ | — |
| [openthread-Google](https://github.com/junyang0412/openthread-Google) ⑂ | openthread module for Zephyr, not a mirror of the official openthread repository |
| [packages](https://github.com/junyang0412/packages) ⑂ | packages index repository for rt-thread |
| [phoenix-rtos-kernel](https://github.com/junyang0412/phoenix-rtos-kernel) ⑂ | Phoenix-RTOS microkernel repository |
| [plo](https://github.com/junyang0412/plo) ⑂ | Phoenix-RTOS loader |
| [qpcpp-zephyr-app](https://github.com/junyang0412/qpcpp-zephyr-app) ⑂ | Example project and starting point for creating QP/C++-Zephyr applications. |
| [RIOT](https://github.com/junyang0412/RIOT) ⑂ | RIOT -  The friendly OS for IoT |
| [rt-thread](https://github.com/junyang0412/rt-thread) ⑂ | RT-Thread is an open source IoT Real-Time Operating System (RTOS). |
| [rtos-docs](https://github.com/junyang0412/rtos-docs) ⑂ | — |
| [rust-sel4](https://github.com/junyang0412/rust-sel4) ⑂ | Rust support for seL4 userspace |
| [sddf](https://github.com/junyang0412/sddf) ⑂ | A collection of interfaces, libraries and tools for writing device drivers for seL4 that allow accessing devices secure… |
| [seL4](https://github.com/junyang0412/seL4) ⑂ | The seL4 microkernel |
| [seL4-nix-utils](https://github.com/junyang0412/seL4-nix-utils) ⑂ | Nix tooling for the seL4 microkernel & ecosystem |
| [Super-Simple-Tasker](https://github.com/junyang0412/Super-Simple-Tasker) ⑂ | Event-driven, preemptive, priority-based, hardware RTOS for ARM Cortex-M. |
| [threadx](https://github.com/junyang0412/threadx) ⑂ | Azure RTOS ThreadX is an advanced real-time operating system (RTOS) designed specifically for deeply embedded applicati… |
| [threadx-experiments](https://github.com/junyang0412/threadx-experiments) ⑂ | Demo code for Rust on ThreadX |
| [threadx-rust](https://github.com/junyang0412/threadx-rust) ⑂ | — |
| [trampoline](https://github.com/junyang0412/trampoline) ⑂ | Trampoline is a static RTOS for small embedded systems. Its API is aligned with OSEK/VDX OS and AUTOSAR OS 4.2 standard… |
| [uC-OS3](https://github.com/junyang0412/uC-OS3) ⑂ | µC/OS-III is a preemptive, highly portable, and scalable real-time kernel. Designed for ease of use on a huge number of… |
| [zephyr](https://github.com/junyang0412/zephyr) ⑂ | Primary Git Repository for the Zephyr Project. Zephyr is a new generation, scalable, optimized, secure RTOS for multipl… |
| [zephyr-ci](https://github.com/junyang0412/zephyr-ci) ⑂ | Docker Image used to build the EtherCAT Master Stack Software EC-Master for Zephyr. |
| [zephyr-samples-builder](https://github.com/junyang0412/zephyr-samples-builder) ⑂ | — |

### 4.3 中间件 · 通信（SOME/IP / AUTOSAR / DDS / ROS 2）（119）

| 仓库 / Repo | 说明 |
| --- | --- |
| [IDL2DDS](https://github.com/junyang0412/IDL2DDS) | — |
| [someip-video-streaming-app](https://github.com/junyang0412/someip-video-streaming-app) | Stream videos from webcams between two someip apps |
| [Adaptive-AUTOSAR](https://github.com/junyang0412/Adaptive-AUTOSAR) ⑂ | Adaptive Runtime AUTOSAR Linux Simulator |
| [agnocast](https://github.com/junyang0412/agnocast) ⑂ | True Zero Copy Communication Middleware for Unsized ROS 2 Message Types. |
| [AUTOSAR-AP](https://github.com/junyang0412/AUTOSAR-AP) ⑂ | AUTOSAR  Adaptive Platform By Vito |
| [Autosar-Configurator](https://github.com/junyang0412/Autosar-Configurator) ⑂ | Autosar Configurator for ECU GUI based configuration, checking and code generation. |
| [autosar-data](https://github.com/junyang0412/autosar-data) ⑂ | A rust crate to work with Autosar data (arxml) files |
| [autosar-data-abstraction](https://github.com/junyang0412/autosar-data-abstraction) ⑂ | An abstraction layer to simplify working with ARXML files |
| [autosar-data-py](https://github.com/junyang0412/autosar-data-py) ⑂ | Python bindings for autosar-data |
| [Autosar_Studio](https://github.com/junyang0412/Autosar_Studio) ⑂ | — |
| [autosarfactory](https://github.com/junyang0412/autosarfactory) ⑂ | AutosarFactory is a python package which helps user to read/create/modify AUTOSAR standard arxml files. |
| [capi](https://github.com/junyang0412/capi) ⑂ | — |
| [capicxx-someip-runtime](https://github.com/junyang0412/capicxx-someip-runtime) ⑂ | Common API C++ SOMEIP runtime |
| [capicxx-someip-tools](https://github.com/junyang0412/capicxx-someip-tools) ⑂ | Common API C++ SOMEIP tooling |
| [classic-platform](https://github.com/junyang0412/classic-platform) ⑂ | Open source AUTOSAR classic platform forked from the Arctic Core |
| [Common-API-VHAL](https://github.com/junyang0412/Common-API-VHAL) ⑂ | CommonAPI/SOME-IP bridge for Android Automotive 15 VHAL on Raspberry Pi 5. Solves C++ singleton duplication across shar… |
| [cyclonedds](https://github.com/junyang0412/cyclonedds) ⑂ | Eclipse Cyclone DDS project |
| [cyclonedds-cxx](https://github.com/junyang0412/cyclonedds-cxx) ⑂ | — |
| [cyclonedds-insight](https://github.com/junyang0412/cyclonedds-insight) ⑂ | — |
| [cyclonedds-python](https://github.com/junyang0412/cyclonedds-python) ⑂ | — |
| [DDS-Record-Replay](https://github.com/junyang0412/DDS-Record-Replay) ⑂ | eProsima DDS Record & Replay is an end-user software application that efficiently saves DDS data published into a DDS e… |
| [DDS-SECURITY-Replay-Attack-POC](https://github.com/junyang0412/DDS-SECURITY-Replay-Attack-POC) ⑂ | Proof-of-Concept of a replay and Denial-of-Service (DOS) attack against DDS security, as discovered in the paper 'Data… |
| [dds-tsn](https://github.com/junyang0412/dds-tsn) ⑂ | Example project of DDS-TSN integration |
| [dust-dds](https://github.com/junyang0412/dust-dds) ⑂ | Rust implementation of the Data Distribution Service (DDS) |
| [ELIV-presentation](https://github.com/junyang0412/ELIV-presentation) ⑂ | — |
| [embeddedRTPS](https://github.com/junyang0412/embeddedRTPS) ⑂ | Portable implementation of the RTPS/DDS protocol for embedded devices. |
| [eth-scapy-someip](https://github.com/junyang0412/eth-scapy-someip) ⑂ | Automotive Ethernet SOME/IP-SD Scapy protocol |
| [Fast-DDS](https://github.com/junyang0412/Fast-DDS) ⑂ | The most complete DDS - Proven: Plenty of success cases. |
| [Fast-DDS-Gen](https://github.com/junyang0412/Fast-DDS-Gen) ⑂ | Fast-DDS IDL code generator tool. Looking for commercial support? Contact info@eprosima.com |
| [Fast-DDS-python](https://github.com/junyang0412/Fast-DDS-python) ⑂ | — |
| [fastdds-visualizer-plugin](https://github.com/junyang0412/fastdds-visualizer-plugin) ⑂ | Plot Juggler plugin for Fast DDS |
| [FibexConverter](https://github.com/junyang0412/FibexConverter) ⑂ | Convert SOME/IP config in FIBEX 4 to different configuration formats (e.g. Wireshark). |
| [FIWARE-DDS-Enabler](https://github.com/junyang0412/FIWARE-DDS-Enabler) ⑂ | — |
| [FLYNC](https://github.com/junyang0412/FLYNC) ⑂ | — |
| [FOTA-and-Remote-Diagnostics](https://github.com/junyang0412/FOTA-and-Remote-Diagnostics) ⑂ | Enhancing Autosar-Based Firmware Over-the-Air updates in Automotive Industry: Implementing Delta Updating and Security… |
| [franca_ara_tools](https://github.com/junyang0412/franca_ara_tools) ⑂ | Translation between Franca Interface Description Language and AUTOSAR XML interface description language |
| [GenAVB_TSN](https://github.com/junyang0412/GenAVB_TSN) ⑂ | NXP AVB/TSN stack |
| [gptp](https://github.com/junyang0412/gptp) ⑂ | — |
| [greenstone-dds](https://github.com/junyang0412/greenstone-dds) ⑂ | Evaluation software repos for Greenstone Soft Co., Ltd., greenstonesoft.com |
| [iceoryx](https://github.com/junyang0412/iceoryx) ⑂ | Eclipse iceoryx™ - true zero-copy inter-process-communication |
| [iceoryx-automotive-soa](https://github.com/junyang0412/iceoryx-automotive-soa) ⑂ | Example that shows how a service-oriented communication API can be implemented on top of iceoryx |
| [iceoryx-gateway-dds](https://github.com/junyang0412/iceoryx-gateway-dds) ⑂ | — |
| [iceoryx2](https://github.com/junyang0412/iceoryx2) ⑂ | Eclipse iceoryx2™ - true zero-copy inter-process-communication in pure Rust |
| [iceoryx2-csharp](https://github.com/junyang0412/iceoryx2-csharp) ⑂ | C-Sharp Language Binding for Eclipse iceoryx2™ |
| [ITI-AUTOSAR-RTE-Configuration-Parser](https://github.com/junyang0412/ITI-AUTOSAR-RTE-Configuration-Parser) ⑂ | a configuration tool for Rte and OS mapping for creation of Rte module files |
| [kuksa-dds-provider](https://github.com/junyang0412/kuksa-dds-provider) ⑂ | — |
| [kuksa-someip-provider](https://github.com/junyang0412/kuksa-someip-provider) ⑂ | — |
| [lg-someip](https://github.com/junyang0412/lg-someip) ⑂ | — |
| [linuxptp](https://github.com/junyang0412/linuxptp) ⑂ | User space PTP stack for the GNU/Linux operating system. |
| [meta-aa-integration](https://github.com/junyang0412/meta-aa-integration) ⑂ | Adaptive Autosar R19-11 in NXP Auto Linux BSP Yocto Project Layer |
| [micro-ROS-Agent](https://github.com/junyang0412/micro-ROS-Agent) ⑂ | ROS 2 package using Micro XRCE-DDS Agent. |
| [muto-multi-agent-racer](https://github.com/junyang0412/muto-multi-agent-racer) ⑂ | ROS Racers SDV Blueprint challenge to orchestrate and manage the f1tenth.org multi-agent race |
| [nanomq](https://github.com/junyang0412/nanomq) ⑂ | An ultra-lightweight and blazing-fast Messaging broker/bus for IoT edge & SDV |
| [OMNeT_TSNkit](https://github.com/junyang0412/OMNeT_TSNkit) ⑂ | Using TSNkit and OMNeT for TSN network scheduling and simulation |
| [openAUTOSAR](https://github.com/junyang0412/openAUTOSAR) ⑂ | This repository contains the contribution of an "AUTOSAR Classic Playground" from Da Vinci Engineering GmbH to the open… |
| [OpenAvnu](https://github.com/junyang0412/OpenAvnu) ⑂ | OpenAvnu - an Avnu sponsored repository for Time Sensitive Network (TSN and AVB) technology |
| [OpenDDS](https://github.com/junyang0412/OpenDDS) ⑂ | OpenDDS is an open source C++ implementation of the Object Management Group (OMG) Data Distribution Service (DDS). Open… |
| [opensomeip](https://github.com/junyang0412/opensomeip) ⑂ | An implementation for the open some/ip spec. |
| [opensomeip-gateways](https://github.com/junyang0412/opensomeip-gateways) ⑂ | Protocol gateways for OpenSOME/IP: bridges between SOME/IP and gRPC, MQTT, iceoryx2, ROS2, Zenoh, D-Bus, and DDS |
| [opensomeip-python](https://github.com/junyang0412/opensomeip-python) ⑂ | A python binding for opensomeip. |
| [plotjuggler_bridge](https://github.com/junyang0412/plotjuggler_bridge) ⑂ | The ROS2 bridge you deserve. Life is too short to use DDS. |
| [pysomeip](https://github.com/junyang0412/pysomeip) ⑂ | basic python implementation of SOME/IP |
| [QuantumLog](https://github.com/junyang0412/QuantumLog) ⑂ | A high-performance, multithreaded telemetry and logging system written in modern C++17. Designed for scalability, clari… |
| [rmw_fastrtps](https://github.com/junyang0412/rmw_fastrtps) ⑂ | Implementation of the ROS Middleware (rmw) Interface using eProsima's Fast RTPS. |
| [rmw_iceoryx](https://github.com/junyang0412/rmw_iceoryx) ⑂ | rmw implementation for iceoryx |
| [rmw_iceoryx2](https://github.com/junyang0412/rmw_iceoryx2) ⑂ | ROS 2 RMW implementation for iceoryx2 |
| [rmw_microxrcedds](https://github.com/junyang0412/rmw_microxrcedds) ⑂ | RMW implementation using Micro XRCE-DDS middleware. |
| [rmw_zenoh](https://github.com/junyang0412/rmw_zenoh) ⑂ | RMW for ROS 2 using Zenoh as the middleware |
| [ros-data-types](https://github.com/junyang0412/ros-data-types) ⑂ | This repository contains a rich set of ROS data types in OMG IDL format. These types enable you to create native DDS ap… |
| [ROS2_AUTOSARAP_Bridge_Converter](https://github.com/junyang0412/ROS2_AUTOSARAP_Bridge_Converter) ⑂ | — |
| [roscon2024_workshop](https://github.com/junyang0412/roscon2024_workshop) ⑂ | Zenoh ROSCon 2024 Workshop |
| [rticonnextdds-connector-py](https://github.com/junyang0412/rticonnextdds-connector-py) ⑂ | RTI Connector for Connext DDS is a lightweight technology that enables DDS data to be accessed with Python. |
| [rticonnextdds-examples](https://github.com/junyang0412/rticonnextdds-examples) ⑂ | This repository includes examples on how to use specific features of RTI Connext DDS. |
| [rticonnextdds-simulink-ddsblockset](https://github.com/junyang0412/rticonnextdds-simulink-ddsblockset) ⑂ | GitHub repository for the RTI Connext toolbox for Simulink DDS Blockset. |
| [service-to-signal](https://github.com/junyang0412/service-to-signal) ⑂ | The service-to-signal blueprint is an example to showcase how to use the Eclipse uProtocol (https://github.com/eclipse-… |
| [simple_someip](https://github.com/junyang0412/simple_someip) ⑂ | Crate for sending and receiving generic SOME/IP, SOME/IP-SD, and SOME/IP-TP  messages |
| [someip-mqtt-gateway](https://github.com/junyang0412/someip-mqtt-gateway) ⑂ | — |
| [someip_cyclone_dds_bridge](https://github.com/junyang0412/someip_cyclone_dds_bridge) ⑂ | Brain dump on how to implement a some ip eclipse cyclone DDS bride |
| [someip_guide](https://github.com/junyang0412/someip_guide) ⑂ | SOME/IP guide |
| [ssas-public](https://github.com/junyang0412/ssas-public) ⑂ | Simple AUTOSAR Basic Software |
| [STM32_AUTOSAR](https://github.com/junyang0412/STM32_AUTOSAR) ⑂ | STM32F407 AUTOSAR CAN Communication Stack Demo with DBC Generator and UDS Diagnostics |
| [Time-Sensitive-Network-Verification-via-TTTech-Evaluation-Board](https://github.com/junyang0412/Time-Sensitive-Network-Verification-via-TTTech-Evaluation-Board) ⑂ | A real testbed for TSN |
| [TSN-DRL-TAS](https://github.com/junyang0412/TSN-DRL-TAS) ⑂ | Deep-Reinforcement-Learning-based Scheduler for Time-Aware Shaper in In-Vehicle Networks |
| [TSN-INSIM](https://github.com/junyang0412/TSN-INSIM) ⑂ | INSIM: A Modular Simulation Platform for TSN-based In-Vehicle Networks |
| [tsnkit](https://github.com/junyang0412/tsnkit) ⑂ | A scheduling and benchmark toolkit for Time-Sensitive Networking in Python |
| [TSNsched](https://github.com/junyang0412/TSNsched) ⑂ | Automated Schedule Generation for Time-Sensitive Networks (TSN). |
| [up-client-vsomeip-cpp](https://github.com/junyang0412/up-client-vsomeip-cpp) ⑂ | C++ uPClient for vsomeip (SOME/IP) |
| [up-client-zenoh-cpp](https://github.com/junyang0412/up-client-zenoh-cpp) ⑂ | C++ client library to connect to the zenoh implementation of uProtocol |
| [up-cpp-client](https://github.com/junyang0412/up-cpp-client) ⑂ | uProtocol C++ client for CAN Translator |
| [up-rust](https://github.com/junyang0412/up-rust) ⑂ | uProtocol Language Specific Library for Rust |
| [up-simulator](https://github.com/junyang0412/up-simulator) ⑂ | Simulator implementation of uProtocol to simulate other implementations (zenoh, android, cloud, etc..) |
| [up-tck](https://github.com/junyang0412/up-tck) ⑂ | uProtocol Test Compatibility Kit |
| [up-transport-vsomeip-rust](https://github.com/junyang0412/up-transport-vsomeip-rust) ⑂ | Rust uPClient for vsomeip (SOME/IP) |
| [up-vsomeip-helloworld](https://github.com/junyang0412/up-vsomeip-helloworld) ⑂ | COVESA/uServices HelloWorld example for mechatronics hello world uService and client using vsomeip |
| [up-zenoh-example-cpp](https://github.com/junyang0412/up-zenoh-example-cpp) ⑂ | C++ Example application and service that utilizes up-client-zenoh-cpp |
| [uprotocol-core-api](https://github.com/junyang0412/uprotocol-core-api) ⑂ | — |
| [uprotocol-platform-linux-zenoh](https://github.com/junyang0412/uprotocol-platform-linux-zenoh) ⑂ | Linux uPlatform that is based off the Zenoh uTransport |
| [uprotocol-sdk-cpp](https://github.com/junyang0412/uprotocol-sdk-cpp) ⑂ | — |
| [uprotocol-spec](https://github.com/junyang0412/uprotocol-spec) ⑂ | uProtocol Specifications |
| [V-TSN](https://github.com/junyang0412/V-TSN) ⑂ | — |
| [vdds2](https://github.com/junyang0412/vdds2) ⑂ | Highly-optimized intra-process PubSub library with DDS-like interface |
| [vsomeip](https://github.com/junyang0412/vsomeip) ⑂ | An implementation of Scalable service-Oriented MiddlewarE over IP |
| [vsomeip_py](https://github.com/junyang0412/vsomeip_py) ⑂ | Python module to leverage COVESA / vsomeip stack. |
| [wifi-someip-app](https://github.com/junyang0412/wifi-someip-app) ⑂ | — |
| [zenoh](https://github.com/junyang0412/zenoh) ⑂ | zenoh unifies data in motion, data in-use, data at rest and computations. It carefully blends traditional pub/sub with… |
| [zenoh-backend-rocksdb](https://github.com/junyang0412/zenoh-backend-rocksdb) ⑂ | Backend and Storages for zenoh using RocksDB |
| [zenoh-c](https://github.com/junyang0412/zenoh-c) ⑂ | C API for Zenoh |
| [zenoh-cpp](https://github.com/junyang0412/zenoh-cpp) ⑂ | C++ API for zenoh |
| [zenoh-csharp](https://github.com/junyang0412/zenoh-csharp) ⑂ | C# API for zenoh |
| [zenoh-demos](https://github.com/junyang0412/zenoh-demos) ⑂ | Some demos using Eclipse zenoh |
| [zenoh-dissector](https://github.com/junyang0412/zenoh-dissector) ⑂ | Wireshark dissector for the Zenoh protocol |
| [zenoh-flow](https://github.com/junyang0412/zenoh-flow) ⑂ | zenoh-flow aims at providing a zenoh-based data-flow programming framework for computations that span from the cloud to… |
| [zenoh-flow-examples](https://github.com/junyang0412/zenoh-flow-examples) ⑂ | Zenoh Flow examples |
| [zenoh-flow-python](https://github.com/junyang0412/zenoh-flow-python) ⑂ | Zenoh Flow Python API |
| [zenoh-pico](https://github.com/junyang0412/zenoh-pico) ⑂ | Eclipse zenoh for pico devices |
| [zenoh-plugin-ros2dds](https://github.com/junyang0412/zenoh-plugin-ros2dds) ⑂ | A Zenoh plug-in for ROS2 with a DDS RMW. |
| [zenoh-python](https://github.com/junyang0412/zenoh-python) ⑂ | Python API for zenoh |
| [zenohex](https://github.com/junyang0412/zenohex) ⑂ | Elixir API for Zenoh |
| [zsomeip](https://github.com/junyang0412/zsomeip) ⑂ | Zserio services and publish-subscribe over SOME/IP |

### 4.4 中间件 · S-CORE 软件栈（8）

| 仓库 / Repo | 说明 |
| --- | --- |
| [s-core-poc](https://github.com/junyang0412/s-core-poc) | Integration PoC between S-CORE modules and Pullpiri/Timpani |
| [docs-as-code](https://github.com/junyang0412/docs-as-code) ⑂ | Docs-as-code tooling for Eclipse S-CORE |
| [reference_integration](https://github.com/junyang0412/reference_integration) ⑂ | Score project integration repository |
| [s-core_bot](https://github.com/junyang0412/s-core_bot) ⑂ | Chat bot for S-Core |
| [score](https://github.com/junyang0412/score) ⑂ | Score project main repository |
| [score_virtualization](https://github.com/junyang0412/score_virtualization) ⑂ | QEMU for S-CORE |
| [TCK](https://github.com/junyang0412/TCK) ⑂ | Eclipse S-CORE Verified - Technology Compatibily Kit (TCK) |
| [tooling](https://github.com/junyang0412/tooling) ⑂ | Tooling for Eclipse S-CORE |

### 4.5 中间件 · 数据抽象层（KUKSA / VSS）（22）

| 仓库 / Repo | 说明 |
| --- | --- |
| [automotive-viss2](https://github.com/junyang0412/automotive-viss2) ⑂ | — |
| [companion-application](https://github.com/junyang0412/companion-application) ⑂ | The companion application is an example to showcase how to create a vehicle application which senses and actuates signa… |
| [forza-udp-databroker-proxy](https://github.com/junyang0412/forza-udp-databroker-proxy) ⑂ | Sample for publishing Forza telemetry to kuksa.val databroker |
| [ifex](https://github.com/junyang0412/ifex) ⑂ | The Interface Exchange Framework.   Tools for processing interface/API descriptions in different formats, including the… |
| [kuksa-can-provider](https://github.com/junyang0412/kuksa-can-provider) ⑂ | — |
| [kuksa-common](https://github.com/junyang0412/kuksa-common) ⑂ | Common files and tools for different KUKSA components |
| [kuksa-databroker](https://github.com/junyang0412/kuksa-databroker) ⑂ | — |
| [kuksa-gps-provider](https://github.com/junyang0412/kuksa-gps-provider) ⑂ | — |
| [kuksa-incubation](https://github.com/junyang0412/kuksa-incubation) ⑂ | Proof-of-Concepts, Demonstrators and other contributions |
| [kuksa.val](https://github.com/junyang0412/kuksa.val) ⑂ | kuksa.val |
| [kuksa.val.feeders](https://github.com/junyang0412/kuksa.val.feeders) ⑂ | kuksa.val.feeders |
| [kuksa.val.services](https://github.com/junyang0412/kuksa.val.services) ⑂ | Repository for Vehicle Service Related implementations for Eclipse SDV |
| [sdv-ivi-cpd-app](https://github.com/junyang0412/sdv-ivi-cpd-app) ⑂ | Open-source web-based IVI application for child presence detection using VSS for standardized vehicle data access and s… |
| [Unreal-car-simulation-demo](https://github.com/junyang0412/Unreal-car-simulation-demo) ⑂ | Mirrorred repo of car simulation inside Unreal engine using VSS data. |
| [vdm](https://github.com/junyang0412/vdm) ⑂ | The Vehicle Data Model (VDM) contains the specification of vehicle-related data. It is inspired by the work done in the… |
| [vehicle-api](https://github.com/junyang0412/vehicle-api) ⑂ | — |
| [vehicle-information-service](https://github.com/junyang0412/vehicle-information-service) ⑂ | This is an implementation of the W3C Vehicle Information Service standard. |
| [vehicle_signal_specification](https://github.com/junyang0412/vehicle_signal_specification) ⑂ | Vehicle Signal Specification - standardized way to describe automotive data |
| [vissr-integration](https://github.com/junyang0412/vissr-integration) ⑂ | A proof-of-concept application demonstrating real-time synchronization between the Vehicle Information Service Specific… |
| [vll-can-provider](https://github.com/junyang0412/vll-can-provider) ⑂ | DSL-based CAN provider for Eclipse KUKSA: write CAN-to-VSS mapping rules in VLL (VSS Logic Language) on VSS overlays an… |
| [vss-gui-tool](https://github.com/junyang0412/vss-gui-tool) ⑂ | — |
| [vss-tools](https://github.com/junyang0412/vss-tools) ⑂ | Software for working with VSS (https://github.com/COVESA/vehicle_signal_specification) |

### 4.6 中间件 · 车端运行时与编排（23）

| 仓库 / Repo | 说明 |
| --- | --- |
| [edms-examples](https://github.com/junyang0412/edms-examples) | This repository contains tutorials to help you get started with the ETAS Deterministic Middleware Solution. |
| [TIMPANI](https://github.com/junyang0412/TIMPANI) | Time Triggered workload Scheduler |
| [ank-sdk-python](https://github.com/junyang0412/ank-sdk-python) ⑂ | Eclipse Ankaios Python SDK - provides a convenient Python interface for interacting with the Ankaios platform. |
| [ank-sdk-rust](https://github.com/junyang0412/ank-sdk-rust) ⑂ | Eclipse Ankaios Rust SDK - provides a convenient Rust interface for interacting with the Ankaios platform. |
| [ankaios](https://github.com/junyang0412/ankaios) ⑂ | Eclipse Ankaios provides workload and container orchestration for automotive High Performance Computing (HPC) software. |
| [ankaios-dashboard2](https://github.com/junyang0412/ankaios-dashboard2) ⑂ | Eclipse Ankaios Dashboard - provides a convenient user interface for managing and debugging applications running on the… |
| [blueprints-website](https://github.com/junyang0412/blueprints-website) ⑂ | Website for the Eclipse SDV Blueprints Project |
| [challenge-shift-to-sdv](https://github.com/junyang0412/challenge-shift-to-sdv) ⑂ | Forget the conventional-shift to SDV: Treat a vehicle as an innovative software platform enabling features via third-pa… |
| [commercial-sdv-stack](https://github.com/junyang0412/commercial-sdv-stack) ⑂ | This blueprint is to become an engagement opportunity for identifying, aligning on and collaboratively implementing Com… |
| [e2e-vehicle-signals](https://github.com/junyang0412/e2e-vehicle-signals) ⑂ | This is a blueprint for an end-to-end Software Defined Vehicle flow that connects in-vehicle edge devices to fleet back… |
| [eclipse-sdv-e2e-demo-blueprint](https://github.com/junyang0412/eclipse-sdv-e2e-demo-blueprint) ⑂ | — |
| [edms-examples2](https://github.com/junyang0412/edms-examples2) ⑂ | This repository contains tutorials to help you get started with the ETAS Deterministic Middleware Solution. |
| [fleet-management2](https://github.com/junyang0412/fleet-management2) ⑂ | Extend the Eclipse SDV Blueprint on fleet management |
| [leda](https://github.com/junyang0412/leda) ⑂ | Documentation - Eclipse Leda provides a Yocto-based build setup for SDV.EDGE components |
| [leda-contrib-self-update-agent](https://github.com/junyang0412/leda-contrib-self-update-agent) ⑂ | Eclipse Leda - Self Update Agent (SUA) |
| [leda-example-applications](https://github.com/junyang0412/leda-example-applications) ⑂ | Vehicle application examples and use cases for Eclipse Leda, Velocitas, Kuksa |
| [leda-utils](https://github.com/junyang0412/leda-utils) ⑂ | Convenience scripts for Eclipse Leda quickstart tutorials |
| [pullpiri](https://github.com/junyang0412/pullpiri) ⑂ | Eclipse Pullpiri provides efficient vehicle service orchestrator framework to realize the potential benefits of cloud n… |
| [pullpiri-dashboard](https://github.com/junyang0412/pullpiri-dashboard) ⑂ | The Pullpiri Dashboard is a UI interface for Pullpiri project. |
| [sdv-runtime](https://github.com/junyang0412/sdv-runtime) ⑂ | — |
| [ssam](https://github.com/junyang0412/ssam) ⑂ | SSAM is a solution developed to enable fast execution of container-native apps and continuous runtime integrity verific… |
| [symphony-target-example-rust](https://github.com/junyang0412/symphony-target-example-rust) ⑂ | Example implementation of Eclipse Symphony Target using Rust |
| [timpani26](https://github.com/junyang0412/timpani26) ⑂ | Eclipse timpani provides Distributed real-time scheduling system with time-triggered execution capabilities  with AI Wo… |

### 4.7 MBSE 与建模（14）

| 仓库 / Repo | 说明 |
| --- | --- |
| [ascet](https://github.com/junyang0412/ascet) | ASCET-DEVELOPER Community Discussions |
| [ascet-workflows-demo](https://github.com/junyang0412/ascet-workflows-demo) | Demonstration of how to use ASCET-DEVELOPER in a CI/CD pipeline. |
| [arche](https://github.com/junyang0412/arche) ⑂ | ArchE: Set of domain specific languages to support modeling automotive electronics and software architecture. |
| [capella](https://github.com/junyang0412/capella) ⑂ | Open Source Solution for Model-Based Systems Engineering |
| [capella-collab-manager](https://github.com/junyang0412/capella-collab-manager) ⑂ | A web app for collaboration on Capella (MBSE) projects |
| [capella-context-diagrams-demonstrator](https://github.com/junyang0412/capella-context-diagrams-demonstrator) ⑂ | — |
| [capella-dockerimages](https://github.com/junyang0412/capella-dockerimages) ⑂ | Collection of Docker images for MBSE. Most images are based on Eclipse Capella. |
| [capella-model-explorer](https://github.com/junyang0412/capella-model-explorer) ⑂ | — |
| [capella-polarion](https://github.com/junyang0412/capella-polarion) ⑂ | Capella-Polarion Bridge - bi-directional integration of the 2 things based on REST API |
| [mbse-handbook](https://github.com/junyang0412/mbse-handbook) ⑂ | Documentation for modeling with Eclipse Capella (MBSE) |
| [mrtccsl](https://github.com/junyang0412/mrtccsl) ⑂ | — |
| [py-capellambse](https://github.com/junyang0412/py-capellambse) ⑂ | A Python 3 headless implementation of the Capella modeling tool. |
| [sdv_experiments](https://github.com/junyang0412/sdv_experiments) ⑂ | — |
| [SoftwareDefinedVehicleModelingLanguage](https://github.com/junyang0412/SoftwareDefinedVehicleModelingLanguage) ⑂ | a simple DSL for SDV understandable timing Analysis |

### 4.8 车规 Hypervisor 与虚拟化（25）

| 仓库 / Repo | 说明 |
| --- | --- |
| [a653rs](https://github.com/junyang0412/a653rs) ⑂ | Arinc653 abstraction library for hypervisor independent partition programming |
| [acrn-hypervisor](https://github.com/junyang0412/acrn-hypervisor) ⑂ | Project ACRN hypervisor |
| [bao-hypervisor](https://github.com/junyang0412/bao-hypervisor) ⑂ | Bao, a Lightweight Static Partitioning Hypervisor |
| [fiasco](https://github.com/junyang0412/fiasco) ⑂ | The development version of the Fiasco.OC microkernel |
| [gunyah-c-runtime](https://github.com/junyang0412/gunyah-c-runtime) ⑂ | A small C runtime for bare-metal VMs on the Gunyah Hypervisor. |
| [gunyah-hypervisor](https://github.com/junyang0412/gunyah-hypervisor) ⑂ | Gunyah is a Type-1 hypervisor designed for strong security, performance and modularity. |
| [gunyah-resource-manager](https://github.com/junyang0412/gunyah-resource-manager) ⑂ | A Root VM supporting virtualization with the Gunyah Hypervisor. |
| [hexagon-hypervisor](https://github.com/junyang0412/hexagon-hypervisor) ⑂ | Hexagon Hypervisor (AKA h2) is a light weight OS / Hypervisor for the Qualcomm Hexagon processor family |
| [hvisor](https://github.com/junyang0412/hvisor) ⑂ | minimal type-1 Rust Hypervisor for edge devices |
| [jailhouse](https://github.com/junyang0412/jailhouse) ⑂ | Linux-based partitioning hypervisor |
| [l4_virtio-net-switch](https://github.com/junyang0412/l4_virtio-net-switch) ⑂ | Virtual network switch for multiple VIRTIO network devices. |
| [l4re-core](https://github.com/junyang0412/l4re-core) ⑂ | The core components of the L4Re operating system. |
| [lib-coqoshv-smevent](https://github.com/junyang0412/lib-coqoshv-smevent) ⑂ | COQOS Hypervisor State Manager Event Library |
| [libvcpu](https://github.com/junyang0412/libvcpu) ⑂ | Library with convenience function to work with vCPUs on L4Re |
| [M3](https://github.com/junyang0412/M3) ⑂ | Microkernel-based system for heterogeneous manycores |
| [NOVA](https://github.com/junyang0412/NOVA) ⑂ | NOVA Microhypervisor |
| [qemu-gzvm](https://github.com/junyang0412/qemu-gzvm) ⑂ | MediaTek GenieZone Hypervisor for QEMU |
| [remote-virtio-gpu](https://github.com/junyang0412/remote-virtio-gpu) ⑂ | A UnifiedHMI project to provide a client-server based rendering engine. |
| [rtshyper](https://github.com/junyang0412/rtshyper) ⑂ | An embedded hypervisor for mixed-critical system based on Rust |
| [safeg-auto](https://github.com/junyang0412/safeg-auto) ⑂ | Hypervisor for Automotive Control Systems |
| [tinit](https://github.com/junyang0412/tinit) ⑂ | L4Re component that brings up the system on resource constrained platforms |
| [tvmm](https://github.com/junyang0412/tvmm) ⑂ | Virtual machine monitor for the L4Re operating system when running on MPU based systems |
| [uvmm](https://github.com/junyang0412/uvmm) ⑂ | Virtual machine monitor for L4Re |
| [vdds](https://github.com/junyang0412/vdds) ⑂ | VDDS - The Virtio Ring Buffer & Shared Memory based DDS |
| [xen](https://github.com/junyang0412/xen) ⑂ | Xen Hypervisor |

### 4.9 标定与诊断（22）

| 仓库 / Repo | 说明 |
| --- | --- |
| [Battery-Pack-Diagnostics-for-Electric-Vehicles](https://github.com/junyang0412/Battery-Pack-Diagnostics-for-Electric-Vehicles) ⑂ | Mit diesem Tool können die aus Fahrzeuglevel pOCV Kurven, sowohl DVA, als auch ICA Kurven abgeleitet werden. |
| [CANexus-Studio](https://github.com/junyang0412/CANexus-Studio) ⑂ | The Unified CAN Development Platform |
| [classic-diagnostic-adapter](https://github.com/junyang0412/classic-diagnostic-adapter) ⑂ | 🚗 Classic Diagnostic Adapter 🏥 |
| [cpp-bindings](https://github.com/junyang0412/cpp-bindings) ⑂ | C++ libs which provide APIs as well as corresponding binding implementations to be used by applications for communicati… |
| [dlt-daemon](https://github.com/junyang0412/dlt-daemon) ⑂ | Diagnostic Log and Trace. |
| [dlt-viewer](https://github.com/junyang0412/dlt-viewer) ⑂ | Diagnostic Log and Trace viewing program |
| [DoIP-Lib](https://github.com/junyang0412/DoIP-Lib) ⑂ | Diagnostics over Internet Protocol (DoIP) Library |
| [ecu-simulator](https://github.com/junyang0412/ecu-simulator) ⑂ | Tool that simulates some vehicle diagnostic services. It can be used to test OBD-II dongles or tester tools that suppor… |
| [fault-lib](https://github.com/junyang0412/fault-lib) ⑂ | OpenSOVD Fault Library |
| [odex.viewer](https://github.com/junyang0412/odex.viewer) ⑂ | A web-based viewer for exploring ODX diagnostic data description files. |
| [odx-converter](https://github.com/junyang0412/odx-converter) ⑂ | 🚗 ODX to MDD Converter 🚀 |
| [odxtools](https://github.com/junyang0412/odxtools) ⑂ | odxtools is a collection of utilities to interact with the diagnostic functionality of automotive electronic control un… |
| [opensovd](https://github.com/junyang0412/opensovd) ⑂ | OpenSOVD main repository |
| [OpenSOVD-flash-client](https://github.com/junyang0412/OpenSOVD-flash-client) ⑂ | A modern, open-source SOVD (ISO 17978) diagnostic and flashing client for the Eclipse OpenSOVD ecosystem. |
| [OpenSOVD-native-server](https://github.com/junyang0412/OpenSOVD-native-server) ⑂ | — |
| [py_uds_lib](https://github.com/junyang0412/py_uds_lib) ⑂ | python library for unified diagnostic services test automation |
| [pyxcp](https://github.com/junyang0412/pyxcp) ⑂ | ASAM XCP in Python |
| [taktflow-opensovd](https://github.com/junyang0412/taktflow-opensovd) ⑂ | SOVD diagnostics in Rust: server, gateway and UDS adapter for vehicle ECUs, based on ISO 17978-3 |
| [xcp](https://github.com/junyang0412/xcp) ⑂ | Entry point for issues and wiki. Also contains some scripts and sources. |
| [xcp-lite](https://github.com/junyang0412/xcp-lite) ⑂ | XCP for Rust |
| [xcp-studio](https://github.com/junyang0412/xcp-studio) ⑂ | — |
| [XCPlite](https://github.com/junyang0412/XCPlite) ⑂ | Simple implementation of the ASAM XCP on Ethernet (UDP) protocol |

### 4.10 SDV 虚拟验证平台（11）

| 仓库 / Repo | 说明 |
| --- | --- |
| [hephaestus](https://github.com/junyang0412/hephaestus) ⑂ | Hephaestus project main repository |
| [Masonry](https://github.com/junyang0412/Masonry) ⑂ | Multibody simulation of masonry structures using Chono::Engine middleware |
| [nexosim](https://github.com/junyang0412/nexosim) ⑂ | High-performance asynchronous computation framework for system simulation |
| [sdv_lab](https://github.com/junyang0412/sdv_lab) ⑂ | Simulate a realistic, modular, and cyber-physical Software-Defined Vehicle (SDV) development environment where teams ca… |
| [taktflow-eclipsesdv-testing](https://github.com/junyang0412/taktflow-eclipsesdv-testing) ⑂ | Eclipse SDV testing framework for Taktflow Systems - QNX-based Pi platform testing with Eclipse SDV toolchain |
| [taktflow-embedded-production](https://github.com/junyang0412/taktflow-embedded-production) ⑂ | Taktflow Embedded Production — ARXML architecture, codegen tooling, production configs |
| [V-DriveTwin-Virtual-ECU-Digital-Twin-ADAS-Software-in-the-Loop-Platform](https://github.com/junyang0412/V-DriveTwin-Virtual-ECU-Digital-Twin-ADAS-Software-in-the-Loop-Platform) ⑂ | V-DriveTwin is a software-defined vehicle simulation platform featuring Virtual ECUs, virtual CAN communication, digita… |
| [virtual-engineering-workbench](https://github.com/junyang0412/virtual-engineering-workbench) ⑂ | Virtual Engineering Workbench (VEW) is a platform for deploying and managing self-service virtual engineering workbench… |
| [xverse-blueprints](https://github.com/junyang0412/xverse-blueprints) ⑂ | — |
| [xverse-platform](https://github.com/junyang0412/xverse-platform) ⑂ | — |
| [xverse-studio](https://github.com/junyang0412/xverse-studio) ⑂ | User friendly tool to operate X-verse |

### 4.11 Rust 生态与车规 Rust（12）

| 仓库 / Repo | 说明 |
| --- | --- |
| [ace](https://github.com/junyang0412/ace) ⑂ | Automotive Communication Engine |
| [adlt](https://github.com/junyang0412/adlt) ⑂ | Library and tools to handle automotive DLT (diagnostic log- and trace-) files in Rust. |
| [ariel-os](https://github.com/junyang0412/ariel-os) ⑂ | Ariel OS is a library operating system for secure, memory-safe, low-power Internet of Things, written in Rust |
| [bevy](https://github.com/junyang0412/bevy) ⑂ | A refreshingly simple data-driven game engine built in Rust |
| [bw-r-drivers-tc37x](https://github.com/junyang0412/bw-r-drivers-tc37x) ⑂ | — |
| [egui](https://github.com/junyang0412/egui) ⑂ | egui: an easy-to-use immediate mode GUI in Rust that runs on both web and native |
| [embassy](https://github.com/junyang0412/embassy) ⑂ | Modern embedded framework, using Rust and async. |
| [rune](https://github.com/junyang0412/rune) ⑂ | Rune: Native UI framework |
| [rust-bindgen](https://github.com/junyang0412/rust-bindgen) ⑂ | Automatically generates Rust FFI bindings to C (and some C++) libraries. |
| [tokio](https://github.com/junyang0412/tokio) ⑂ | A runtime for writing reliable asynchronous applications with Rust. Provides I/O, networking, scheduling, timers, ... |
| [uds_stack](https://github.com/junyang0412/uds_stack) ⑂ | Workspace repository for the MicroVision UDS Stack |
| [veecle-os](https://github.com/junyang0412/veecle-os) ⑂ | Veecle Operating System for system development. |

### 4.12 云端平台与 AI 编排（4）

| 仓库 / Repo | 说明 |
| --- | --- |
| [adaptive-apps](https://github.com/junyang0412/adaptive-apps) ⑂ | Apps that adaptive to different hosting environments like Azure, Azure Arc and K8s. |
| [enclave](https://github.com/junyang0412/enclave) ⑂ | Sandbox for running AI coding agents autonomously: isolated, network-restricted, host-safe |
| [ocx-fiftyshades](https://github.com/junyang0412/ocx-fiftyshades) ⑂ | OCX26 Fity |
| [symphony](https://github.com/junyang0412/symphony) ⑂ | Symphony project |

### 4.13 SDV 项目与参考栈（10）

| 仓库 / Repo | 说明 |
| --- | --- |
| [aaos-sdv-demos](https://github.com/junyang0412/aaos-sdv-demos) ⑂ | — |
| [aaos-sdv-telemetry-simulator](https://github.com/junyang0412/aaos-sdv-telemetry-simulator) ⑂ | — |
| [challenge-sdv-coding-companion](https://github.com/junyang0412/challenge-sdv-coding-companion) ⑂ | — |
| [eclipse-sdv-projects-landscape2](https://github.com/junyang0412/eclipse-sdv-projects-landscape2) ⑂ | Eclipse SDV Projects laid out using the Landscape2 project |
| [horizon-sdv](https://github.com/junyang0412/horizon-sdv) ⑂ | — |
| [nexus-sdv](https://github.com/junyang0412/nexus-sdv) ⑂ | — |
| [Proposed-BuildingBlocks](https://github.com/junyang0412/Proposed-BuildingBlocks) ⑂ | Landing page for all proposed building blocks; use WIKI in this repo to describe BB |
| [sdv-lvl](https://github.com/junyang0412/sdv-lvl) ⑂ | Main repository of the SDV Level project. |
| [SDV-oridori](https://github.com/junyang0412/SDV-oridori) ⑂ | — |
| [valiants_TracingAndDebugging](https://github.com/junyang0412/valiants_TracingAndDebugging) ⑂ | team repository for tracing and debugging SDV Hackathon Challenge |

### 4.14 商用车 SDV 平台（1）

| 仓库 / Repo | 说明 |
| --- | --- |
| [eathlete-matsim](https://github.com/junyang0412/eathlete-matsim) ⑂ | Customized MATSIM version to simulate electric and automated trucks in Germany |

### 4.15 自动测试软件（0）

_暂无_

### 4.16 其他 SDV 资源（11）

| 仓库 / Repo | 说明 |
| --- | --- |
| [awesome-canbus](https://github.com/junyang0412/awesome-canbus) ⑂ | :articulated_lorry: Awesome CAN bus tools, hardware and resources for Cyber Security Researchers, Reverse Engineers, an… |
| [axiom-recorder](https://github.com/junyang0412/axiom-recorder) ⑂ | Software to record moving images from Apertus° AXIOM cameras via USB3 or ethernet |
| [CANdb](https://github.com/junyang0412/CANdb) ⑂ | Library for parsing CAN bus database description formats |
| [cannelloni](https://github.com/junyang0412/cannelloni) ⑂ | a SocketCAN over Ethernet tunnel |
| [cantools](https://github.com/junyang0412/cantools) ⑂ | CAN bus tools. |
| [core2](https://github.com/junyang0412/core2) ⑂ | Autonomous driving middleware publish subscribe system |
| [ecal](https://github.com/junyang0412/ecal) ⑂ | eCAL - enhanced Communication Abstraction Layer. A fast publish-subscribe cross-plattform middleware using Shared Memor… |
| [rmw_ecal](https://github.com/junyang0412/rmw_ecal) ⑂ | ROS2 middleware based on eCAL |
| [rosidl_typesupport_protobuf](https://github.com/junyang0412/rosidl_typesupport_protobuf) ⑂ | Middleware agnostic ros2 static typesupport which uses Protobuf for serialization/deserialization. |
| [stoetzms-can2x](https://github.com/junyang0412/stoetzms-can2x) ⑂ | can2x is a simple utility for connecting a CAN bus bidirectional with one or multiple CAN busses over the network using… |
| [trellis](https://github.com/junyang0412/trellis) ⑂ | General purpose middleware framework for distributed applications |

## 标准与工具链（82）

| 仓库 / Repo | 说明 |
| --- | --- |
| [ASAM-ODS-Interfaces](https://github.com/junyang0412/ASAM-ODS-Interfaces) | This repository contains Protocol Buffer (.proto) files from the ASAM ODS standard. These files are provided as a conve… |
| [cm_Camera_LiDAR_Fusion](https://github.com/junyang0412/cm_Camera_LiDAR_Fusion) | 2023 SKKU 미래형자동차 산학프로젝트 with IPG Automotive |
| [infofile-utils](https://github.com/junyang0412/infofile-utils) | Reader and writer utilities for IPG Automotive infofiles |
| [matlab-kalman-filters](https://github.com/junyang0412/matlab-kalman-filters) | Kalman Filter implementations written in MATLAB with code-generation capabilities. |
| [ADMA_MDF4_Converter](https://github.com/junyang0412/ADMA_MDF4_Converter) ⑂ | This tool provides the following features:  ASCII ADMA Data (.gsda) to MDF4 (.mf4) and MDF4 (.mf4) to Matlab (.mat) con… |
| [AMrotor](https://github.com/junyang0412/AMrotor) ⑂ | AMrotor - A MATLAB Toolbox for the Simulation of Rotating Machinery |
| [ASAM-CMP-Library](https://github.com/junyang0412/ASAM-CMP-Library) ⑂ | ASAM Capture Module Protocol implementation |
| [ASAM-OpenMATERIAL-3D-Blender-Add-on](https://github.com/junyang0412/ASAM-OpenMATERIAL-3D-Blender-Add-on) ⑂ | Blender Add-on to create and export ASAM OpenMATERIAL 3D assets |
| [asam-osi-converter](https://github.com/junyang0412/asam-osi-converter) ⑂ | Lichtblick extension which visualizes data following the standard of the ASAM Open Simulation Interface (ASAM OSI) usin… |
| [BCILAB](https://github.com/junyang0412/BCILAB) ⑂ | MATLAB Toolbox for Brain-Computer Interface Research |
| [BeamNG-MATLAB-Simulink-integration](https://github.com/junyang0412/BeamNG-MATLAB-Simulink-integration) ⑂ | — |
| [BeamNG-Simulink_generic_interface](https://github.com/junyang0412/BeamNG-Simulink_generic_interface) ⑂ | — |
| [calibration-framework](https://github.com/junyang0412/calibration-framework) ⑂ | The net:cal calibration framework is a Python 3 library for measuring and mitigating miscalibration of uncertainty esti… |
| [CANdevStudio](https://github.com/junyang0412/CANdevStudio) ⑂ | Development tool for CAN bus simulation |
| [casadi](https://github.com/junyang0412/casadi) ⑂ | CasADi is a symbolic framework for numeric optimization implementing automatic differentiation in forward and reverse m… |
| [coselica](https://github.com/junyang0412/coselica) ⑂ | Standard Modelica Library in Xcos |
| [crml-compiler](https://github.com/junyang0412/crml-compiler) ⑂ | Implementation of the CRML to Modelica compiler supported by the ITEA3 EMBRACE project. |
| [cymoca](https://github.com/junyang0412/cymoca) ⑂ | A Modelica compiler written in modern C++ with Python bindings. |
| [dataset_creator_OSI](https://github.com/junyang0412/dataset_creator_OSI) ⑂ | This package aims to facilitate the creation of datasets, from ROSBAGS to ASAM OSI |
| [devops-integration-guide](https://github.com/junyang0412/devops-integration-guide) ⑂ | This guide explains how to integrate MATLAB® and Simulink® workflows into CI/CD pipelines. |
| [ecal-toolbox](https://github.com/junyang0412/ecal-toolbox) ⑂ | eCAL Toolbox for Simulink |
| [ecu-test-execution-plugin](https://github.com/junyang0412/ecu-test-execution-plugin) ⑂ | This plugin enables a platform-independent test execution. It integrates ECU-TEST and TRACE-CHECK with Jenkins and allo… |
| [ecu-test_custom-checks](https://github.com/junyang0412/ecu-test_custom-checks) ⑂ | — |
| [ecu.test-diff](https://github.com/junyang0412/ecu.test-diff) ⑂ | — |
| [ecutest-plugin](https://github.com/junyang0412/ecutest-plugin) ⑂ | This plugin integrates Jenkins with ECU-TEST and generates reports on automated test execution. |
| [eeglab](https://github.com/junyang0412/eeglab) ⑂ | EEGLAB is an open source signal processing environment for electrophysiological signals running on Matlab and developed… |
| [ekf-cal](https://github.com/junyang0412/ekf-cal) ⑂ | Extended Kalman Filter-Based Calibration and Localization |
| [ert_linux](https://github.com/junyang0412/ert_linux) ⑂ | Simulink Embedded Coder target for Linux |
| [ExternData](https://github.com/junyang0412/ExternData) ⑂ | :page_facing_up: Modelica library for data I/O of CSV, INI, JSON, MATLAB MAT, SSV, TIR, Excel XLS/XLSX and XML files |
| [FMIKit-Simulink](https://github.com/junyang0412/FMIKit-Simulink) ⑂ | Import and export Functional Mock-up Units with Simulink |
| [IDEAS](https://github.com/junyang0412/IDEAS) ⑂ | Modelica library allowing simultaneous transient simulation of thermal and electrical systems at both building and feed… |
| [inc_ecu_model](https://github.com/junyang0412/inc_ecu_model) ⑂ | Repository for an ECU model |
| [InteractiveSimulation](https://github.com/junyang0412/InteractiveSimulation) ⑂ | Modelica library for interactive simulation |
| [ipg-poc2](https://github.com/junyang0412/ipg-poc2) ⑂ | POC2 CM project |
| [iso14229](https://github.com/junyang0412/iso14229) ⑂ | ISO 14229 (UDS) server and client for embedded systems |
| [kalman_filters](https://github.com/junyang0412/kalman_filters) ⑂ | A C++ implementation of the Kalman filter and its extension, the extended Kalman filter (EKF) and the unscented Kalman… |
| [kiso-testing-python-uds](https://github.com/junyang0412/kiso-testing-python-uds) ⑂ | kiso-testing-python-uds |
| [L-BFGS-B-C](https://github.com/junyang0412/L-BFGS-B-C) ⑂ | L-BFGS-B, converted from Fortran to C, with Matlab wrapper |
| [magic-formula-tyre-library](https://github.com/junyang0412/magic-formula-tyre-library) ⑂ | MATLAB library for magic formula tyre modeling |
| [magic-formula-tyre-tool](https://github.com/junyang0412/magic-formula-tyre-tool) ⑂ | MATLAB GUI for Magic Formula Tyre Modeling |
| [massif](https://github.com/junyang0412/massif) ⑂ | Massif is a Matlab Simulink Integration Framework for Eclipse |
| [MATLAB-URCap-for-External-Control](https://github.com/junyang0412/MATLAB-URCap-for-External-Control) ⑂ | URCap file to allow External Control over ROS from MATLAB |
| [mavs-matlab](https://github.com/junyang0412/mavs-matlab) ⑂ | MATLAB interface to the MSU Autonomous Vehicle Simulator |
| [MoCITempGen](https://github.com/junyang0412/MoCITempGen) ⑂ | Modelica CI Template generation tool |
| [Modelica-Compliance](https://github.com/junyang0412/Modelica-Compliance) ⑂ | A semantics compliance suite for the Modelica language |
| [Modelica-ExternalLibrary](https://github.com/junyang0412/Modelica-ExternalLibrary) ⑂ | Use C++ and Python objects in Modelica |
| [modelica-ibpsa](https://github.com/junyang0412/modelica-ibpsa) ⑂ | Modelica library for building and district energy systems developed within IBPSA Project 1 |
| [Modelica_DeviceDrivers](https://github.com/junyang0412/Modelica_DeviceDrivers) ⑂ | Free library for interfacing hardware drivers to Modelica models. There is support for joysticks, keyboards, UDP, TCP/I… |
| [Modelica_LinearSystems2](https://github.com/junyang0412/Modelica_LinearSystems2) ⑂ | Free library providing different representations of linear, time invariant differential and difference equation systems… |
| [ModelicaStandardLibrary](https://github.com/junyang0412/ModelicaStandardLibrary) ⑂ | Free (standard conforming) library to model mechanical (1D/3D), electrical (analog, digital, machines), magnetic, therm… |
| [NeuralNetwork](https://github.com/junyang0412/NeuralNetwork) ⑂ | NeuralNetwork Modelica library |
| [niveristand-model-generation-support-for-simulink](https://github.com/junyang0412/niveristand-model-generation-support-for-simulink) ⑂ | — |
| [NonLinearSystemNeuralNetworkFMU.jl](https://github.com/junyang0412/NonLinearSystemNeuralNetworkFMU.jl) ⑂ | Automatically generate Neural Networks replacing non-linear equation systems inside OpenModelica FMUs. |
| [OpenBSW-Playground](https://github.com/junyang0412/OpenBSW-Playground) ⑂ | Initial DoIP - CDA Test |
| [OpenCRG2](https://github.com/junyang0412/OpenCRG2) ⑂ | The main repository for documentation, C and Matlab libraries for ASAM OpenCRG |
| [openlabel-checker](https://github.com/junyang0412/openlabel-checker) ⑂ | Validator and quality checker for ASAM OpenLABEL 1.0.0 annotation files |
| [OpenModelica](https://github.com/junyang0412/OpenModelica) ⑂ | OpenModelica is an open-source Modelica-based modeling and simulation environment intended for industrial and academic… |
| [osi-cpp](https://github.com/junyang0412/osi-cpp) ⑂ | ASAM Open Simulation Interface C++ Bindings |
| [osi-python](https://github.com/junyang0412/osi-python) ⑂ | ASAM OSI Python Bindings und Utilities |
| [osi-ros2-bridge](https://github.com/junyang0412/osi-ros2-bridge) ⑂ | Publish ASAM OSI ground truth and feature data as ROS2 messages |
| [PlanarMechanics](https://github.com/junyang0412/PlanarMechanics) ⑂ | A free Modelica library for planar mechanical multi-body systems |
| [PlanarMechanics_ReferenceResults](https://github.com/junyang0412/PlanarMechanics_ReferenceResults) ⑂ | Reference results of the Modelica PlanarMechanics llibrary |
| [pymoca](https://github.com/junyang0412/pymoca) ⑂ | A Modelica to computer algebra system (CAS) compiler written in python. |
| [PyPOFacets](https://github.com/junyang0412/PyPOFacets) ⑂ | Python implementation of RCS simulation and prediction software POFacets (refs: http://faculty.nps.edu/jenn  and  https… |
| [qc-openmaterial-3d](https://github.com/junyang0412/qc-openmaterial-3d) ⑂ | Inofficial ASAM OpenMATERIAL 3D Checker Bundle |
| [qc-osi-trace](https://github.com/junyang0412/qc-osi-trace) ⑂ | OSI Trace File Checker Bundle for ASAM QC Framework |
| [radarsimm](https://github.com/junyang0412/radarsimm) ⑂ | MATLAB API for RadarSimX |
| [react-ui](https://github.com/junyang0412/react-ui) ⑂ | Library of React UI components for use in web apps developed by IPG UK |
| [rednose](https://github.com/junyang0412/rednose) ⑂ | Kalman filter library |
| [reflection_study](https://github.com/junyang0412/reflection_study) ⑂ | NSGAII-DT replication study results from "Reflections on Surrogate-Assisted Search-Based Testing: A Taxonomy and Two Re… |
| [rumoca](https://github.com/junyang0412/rumoca) ⑂ | a rust-native Modelica compiler for fast, composable, scientific computing |
| [simulink-exporter](https://github.com/junyang0412/simulink-exporter) ⑂ | Automate Simulink model to C Code Conversion. |
| [SOFCPoliMi](https://github.com/junyang0412/SOFCPoliMi) ⑂ | Modelica models of Solid Oxyde Fuel Cells developed at Politecnico di Milano |
| [SpaceDyn](https://github.com/junyang0412/SpaceDyn) ⑂ | The Spacedyn is a library for the kinematic and dynamic analysis and simulation of articulated multi-body systems with… |
| [Thetis](https://github.com/junyang0412/Thetis) ⑂ | Service to examine data processing pipelines (e.g., machine learning or deep learning pipelines) for uncertainty consis… |
| [TORSCHE](https://github.com/junyang0412/TORSCHE) ⑂ | The repository for TORSCHE Scheduling Toolbox for Matlab |
| [TORSCHE2017](https://github.com/junyang0412/TORSCHE2017) ⑂ | Ported TORSCHE Scheduling toolbox for MATLAB 2015 and newer. |
| [TRANSFORM-Library](https://github.com/junyang0412/TRANSFORM-Library) ⑂ | A Modelica based library for modeling thermal hydraulic energy systems and other multi-physics systems |
| [VDCWorkbench](https://github.com/junyang0412/VDCWorkbench) ⑂ | The VDCWorkbench Modelica Library is a holistic platform for developing, testing, and validating vehicle dynamics contr… |
| [vtkToolbox](https://github.com/junyang0412/vtkToolbox) ⑂ | A MEX interface to the VTK library. It provides MATLAB functions to read and write VTK files and to apply VTK filters t… |
| [Wireshark-iLinkRT](https://github.com/junyang0412/Wireshark-iLinkRT) ⑂ | The iLinkRT_Proto.lua dissector enables Wireshark to dissect ASAM iLinkRT frames.  By this it is easy possible to inter… |
| [YALMIP](https://github.com/junyang0412/YALMIP) ⑂ | MATLAB toolbox for optimization modeling |

## 感知与融合（138）

| 仓库 / Repo | 说明 |
| --- | --- |
| [CM_Camera_Radar_Fusion](https://github.com/junyang0412/CM_Camera_Radar_Fusion) | 2022 Co-Deep |
| [event_detector](https://github.com/junyang0412/event_detector) | Modular and generic event detection software framework for ROS 2 |
| [3d-bat](https://github.com/junyang0412/3d-bat) ⑂ | 3D Bounding Box Annotation Tool (3D-BAT) Point cloud and Image Labeling |
| [3D_nonrigid_tricubic_pointcloud_registration](https://github.com/junyang0412/3D_nonrigid_tricubic_pointcloud_registration) ⑂ | Non-rigid ICP-like point cloud registration algorithm using piece-wise tricubic polynomials as transformation model. |
| [4D_radar_simulator_PointNet](https://github.com/junyang0412/4D_radar_simulator_PointNet) ⑂ | — |
| [4DRadar-Simulation](https://github.com/junyang0412/4DRadar-Simulation) ⑂ | Python implementation for 4D radar simulation |
| [act-plus-plus](https://github.com/junyang0412/act-plus-plus) ⑂ | Imitation learning algorithms with Co-training for Mobile ALOHA: ACT, Diffusion Policy, VINN |
| [Apollo-Vision-Net-Deployment](https://github.com/junyang0412/Apollo-Vision-Net-Deployment) ⑂ | Apollo BEV+OCC model deployment |
| [autocore_pcu_doc](https://github.com/junyang0412/autocore_pcu_doc) ⑂ | Repository for documents of Perception computer unit |
| [automotive-camera-module-reference](https://github.com/junyang0412/automotive-camera-module-reference) ⑂ | Documentation and  support collateral for NI's automotive camera modules |
| [av2-api](https://github.com/junyang0412/av2-api) ⑂ | Argoverse 2: Next generation datasets for self-driving perception and forecasting. |
| [awesome-radar-perception](https://github.com/junyang0412/awesome-radar-perception) ⑂ | A curated list of radar datasets, detection, tracking and fusion |
| [AXIOM-Remote](https://github.com/junyang0412/AXIOM-Remote) ⑂ | A device to control AXIOM cameras. |
| [BerfScene](https://github.com/junyang0412/BerfScene) ⑂ | [CVPR 2024] BerfScene: Bev-conditioned Equivariant Radiance Fields for Infinite 3D Scene Generation |
| [BEV-LLM](https://github.com/junyang0412/BEV-LLM) ⑂ | Leveraging Multimodal BEV Maps for Scene Captioning in Autonomous Driving |
| [BEVDiffuser](https://github.com/junyang0412/BEVDiffuser) ⑂ | BEVDiffuser: Plug-and-Play Diffusion Model for BEV Denoising with Ground-Truth Guidance |
| [BEVDriver](https://github.com/junyang0412/BEVDriver) ⑂ | Leveraging BEV Maps in LLMs for Robust Closed-Loop Driving |
| [BEVFormer](https://github.com/junyang0412/BEVFormer) ⑂ | [ECCV 2022] This is the official implementation of BEVFormer, a camera-only framework for autonomous driving perception… |
| [Birds-eye-view-Perception](https://github.com/junyang0412/Birds-eye-view-Perception) ⑂ | [IEEE T-PAMI] Awesome BEV perception research and cookbook for all level audience in autonomous diriving |
| [Boost_PCL_UnrealThirdPartyPlugin](https://github.com/junyang0412/Boost_PCL_UnrealThirdPartyPlugin) ⑂ | A template for a Unreal Engine plugin including a C++ Third Party library (the Point Cloud Library) |
| [Cam2BEV](https://github.com/junyang0412/Cam2BEV) ⑂ | TensorFlow Implementation for Computing a Semantically Segmented Bird's Eye View (BEV) Image Given the Images of Multip… |
| [CameraRadarFusionNet](https://github.com/junyang0412/CameraRadarFusionNet) ⑂ | — |
| [camfitool](https://github.com/junyang0412/camfitool) ⑂ | This tool is a simple interface that allows injection of image faults into robot cameras. Thanks to this interface, you… |
| [CamRaDepth](https://github.com/junyang0412/CamRaDepth) ⑂ | Semantic Guided Depth Estimation with Transformers Using Monocular Camera and Sparse Radar |
| [camtools](https://github.com/junyang0412/camtools) ⑂ | CamTools: Camera Tools for Computer Vision |
| [CCCoreLib](https://github.com/junyang0412/CCCoreLib) ⑂ | C++ library which provides data structures & algorithms for working with 3D point cloud data |
| [CenterFusion](https://github.com/junyang0412/CenterFusion) ⑂ | CenterFusion: Center-based Radar and Camera Fusion for 3D Object Detection |
| [cesium-point-cloud-generator](https://github.com/junyang0412/cesium-point-cloud-generator) ⑂ | A small Java-based tool for the generation of point cloud visualization datasets according to Cesium 3D Tiles. |
| [ComfyUI](https://github.com/junyang0412/ComfyUI) ⑂ | The most powerful and modular stable diffusion GUI, api and backend with a graph/nodes interface. |
| [cooperative-perception-core](https://github.com/junyang0412/cooperative-perception-core) ⑂ | — |
| [coperception](https://github.com/junyang0412/coperception) ⑂ | An SDK for multi-agent collaborative perception. |
| [dagr](https://github.com/junyang0412/dagr) ⑂ | Code for the paper "Low Latency Automotive Vision with Event Cameras", published in Nature |
| [darknet_ros](https://github.com/junyang0412/darknet_ros) ⑂ | YOLO ROS: Real-Time Object Detection for ROS |
| [dart--radarsim](https://github.com/junyang0412/dart--radarsim) ⑂ | [CVPR 2024] DART: Implicit Doppler Tomography for Radar Novel View Synthesis |
| [datafusion](https://github.com/junyang0412/datafusion) ⑂ | Apache DataFusion SQL Query Engine |
| [DeepLiDAR](https://github.com/junyang0412/DeepLiDAR) ⑂ | Deep Surface Normal Guided Depth Prediction for Outdoor Scene from Sparse LiDAR Data and Single Color Image (CVPR 2019) |
| [DiffuScene](https://github.com/junyang0412/DiffuScene) ⑂ | [CVPR 2024] DiffuScene: Denoising Diffusion Models for Generative Indoor Scene Synthesis |
| [Diffusion-Planner](https://github.com/junyang0412/Diffusion-Planner) ⑂ | [ICLR 2025 Oral] The official implementation of "Diffusion-Based Planning for Autonomous Driving with Flexible Guidance" |
| [diffusion-roads](https://github.com/junyang0412/diffusion-roads) ⑂ | Diffusion model based road network generation |
| [DiffusionDrive](https://github.com/junyang0412/DiffusionDrive) ⑂ | [CVPR 2025] Truncated Diffusion Model for Real-Time End-to-End Autonomous Driving |
| [DisCo](https://github.com/junyang0412/DisCo) ⑂ | Implementation of DisCo:Diffusion-based Cross-modal Shape Reconstruction from LASA (CVPR2024) |
| [DPFT](https://github.com/junyang0412/DPFT) ⑂ | Dual Perspective Fusion Transformer for Camera-Radar-based Object Detection |
| [driving-diffusion-test](https://github.com/junyang0412/driving-diffusion-test) ⑂ | — |
| [DrivingDiffusion](https://github.com/junyang0412/DrivingDiffusion) ⑂ | Layout-Guided multi-view driving scene video generation with latent diffusion model |
| [Dynamic-LiDAR-Resimulation](https://github.com/junyang0412/Dynamic-LiDAR-Resimulation) ⑂ | [CVPR 2024, highlight] Dynamic LiDAR Re-simulation using Compositional Neural Fields |
| [ecal-camera-samples](https://github.com/junyang0412/ecal-camera-samples) ⑂ | 👨‍🏫 eCAL Webcam publisher sample and Monitor plugin |
| [Eco_Driving_Toolbox_for_BEVs](https://github.com/junyang0412/Eco_Driving_Toolbox_for_BEVs) ⑂ | Eco-driving toolbox for battery electric vehicles using detailed loss models |
| [engineai_rl_lab](https://github.com/junyang0412/engineai_rl_lab) ⑂ | This project provides a set of reinforcement learning environments based on Isaac Lab. It currently supports EngineAI P… |
| [event_detector1](https://github.com/junyang0412/event_detector1) ⑂ | Modular and generic event detection software framework for ROS 2 |
| [Fast-BEV](https://github.com/junyang0412/Fast-BEV) ⑂ | Fast-BEV: A Fast and Strong Bird’s-Eye View Perception Baseline |
| [FlexCloud](https://github.com/junyang0412/FlexCloud) ⑂ | Georeferencing of Point Cloud Maps |
| [FMCW-Radar-Simulator](https://github.com/junyang0412/FMCW-Radar-Simulator) ⑂ | This is a RF Radar Simulator. It generates FMCW radar data for close handwave chirp level signal data. Your can try dev… |
| [FMCW_mmWave_Radar--people_count](https://github.com/junyang0412/FMCW_mmWave_Radar--people_count) ⑂ | FMCW mmWave Radar -- people counting: simulation & algorithm |
| [FusionAD](https://github.com/junyang0412/FusionAD) ⑂ | Official Code Release of "FusionAD" |
| [FusionSense](https://github.com/junyang0412/FusionSense) ⑂ | Integrates the vision, touch, and common-sense information of foundational models, customized to the agent's perceptual… |
| [Generalizable-BEV](https://github.com/junyang0412/Generalizable-BEV) ⑂ | — |
| [GibsonEnv](https://github.com/junyang0412/GibsonEnv) ⑂ | Gibson Environments: Real-World Perception for Embodied Agents |
| [glidar](https://github.com/junyang0412/glidar) ⑂ | GLIDAR: a simple OpenGL LIDAR simulator |
| [GOLD-BEV](https://github.com/junyang0412/GOLD-BEV) ⑂ | — |
| [inference_YOLO](https://github.com/junyang0412/inference_YOLO) ⑂ | High-performance Ultralytics YOLO inference in Rust with ONNX Runtime, GPU backends, CLI, and WebGPU/WASM. |
| [interference_mitigation](https://github.com/junyang0412/interference_mitigation) ⑂ | Automotive Radar Interference Mitigation Using Adaptive Noise Canceller |
| [ISP-pipeline-hdrplus](https://github.com/junyang0412/ISP-pipeline-hdrplus) ⑂ | Denoise,HDR,Isppipeline,Image-processing(图形处理),camera, Isp ,HDRplus |
| [kiss-icp](https://github.com/junyang0412/kiss-icp) ⑂ | A LiDAR odometry pipeline that just works |
| [LAV](https://github.com/junyang0412/LAV) ⑂ | (CVPR 2022) A minimalist, mapless, end-to-end self-driving stack for joint perception, prediction, planning and control. |
| [libcamera](https://github.com/junyang0412/libcamera) ⑂ | This is an unofficial mirror of https://gitlab.freedesktop.org/camera/libcamera.git/.  Issue tracking at https://gitlab… |
| [LiDAR-GTA-V](https://github.com/junyang0412/LiDAR-GTA-V) ⑂ | A plugin for Grand Theft Auto V that generates a labeled LiDAR point cloud from the game environment. |
| [Lidar_AI_Solution](https://github.com/junyang0412/Lidar_AI_Solution) ⑂ | A project demonstrating Lidar related AI solutions, including three GPU accelerated Lidar/camera DL networks (PointPill… |
| [lidarclip](https://github.com/junyang0412/lidarclip) ⑂ | Bridging lidar and text through image intermediaries |
| [LiDARSimLib-and-Placement-Evaluation](https://github.com/junyang0412/LiDARSimLib-and-Placement-Evaluation) ⑂ | A new LiDAR Simulation Library! Code of "Analyzing Infrastructure LiDAR Placement with Realistic LiDAR Simulation Libra… |
| [lidarverse](https://github.com/junyang0412/lidarverse) ⑂ | A Real-time LiDAR World Model that generates, forecasts, and resimulates within a single model. |
| [LidarView](https://github.com/junyang0412/LidarView) ⑂ | LidarView performs real-time reception, recording, visualization and processing of 3D LiDAR data. This repository is a… |
| [LifelongLERFROS](https://github.com/junyang0412/LifelongLERFROS) ⑂ | Drivers for the insta360 cameras |
| [Livox-Mapping](https://github.com/junyang0412/Livox-Mapping) ⑂ | An all-in-one and ready-to-use LiDAR-inertial odometry system for Livox LiDAR |
| [LSDM](https://github.com/junyang0412/LSDM) ⑂ | Dataset and Code for NeurIPS 2023 paper "Language-driven Scene Synthesis using Multi-conditional Diffusion Model." |
| [Marigold](https://github.com/junyang0412/Marigold) ⑂ | [CVPR 2024 - Oral, Best Paper Award Candidate] Marigold: Repurposing Diffusion-Based Image Generators for Monocular Dep… |
| [MaterialAnything](https://github.com/junyang0412/MaterialAnything) ⑂ | [CVPR 2025 Highlight] Material Anything: Generating Materials for Any 3D Object via Diffusion |
| [MimicDuo](https://github.com/junyang0412/MimicDuo) ⑂ | MimicDuo: Co-Designed Differentiable Physics and Policy Learning for General Humanoid Motion Tracking in Minutes |
| [mod_vehicle_dynamics_control](https://github.com/junyang0412/mod_vehicle_dynamics_control) ⑂ | TUM Roborace Team Software Stack - Path tracking control, velocity control, curvature control and state estimation. |
| [MOTSFusion](https://github.com/junyang0412/MOTSFusion) ⑂ | MOTSFusion: Track to Reconstruct and Reconstruct to Track |
| [NER-Net](https://github.com/junyang0412/NER-Net) ⑂ | Official repository for the CVPR 2024 paper, "Seeing Motion During Nighttime with Event Camera” |
| [neucam](https://github.com/junyang0412/neucam) ⑂ | The official implementation of CVPR 2023 paper: Inverting the Imaging Process by Learning an Implicit Camera Model |
| [neuradar](https://github.com/junyang0412/neuradar) ⑂ | NeuRadar: Neural Radiance Fields for Automotive Radar Point Clouds |
| [Nexus](https://github.com/junyang0412/Nexus) ⑂ | Nexus: Decoupled Diffusion Sparks Adaptive Scene Generation |
| [o3de-rgl-gem](https://github.com/junyang0412/o3de-rgl-gem) ⑂ | Robotec GPU Lidar for O3DE |
| [object_based_camera_object_model](https://github.com/junyang0412/object_based_camera_object_model) ⑂ | SETLevel: object based mono camera object model (DC1-4) |
| [OccNet-Course](https://github.com/junyang0412/OccNet-Course) ⑂ | 国内首个占据栅格网络全栈课程《从BEV到Occupancy Network，算法原理与工程实践》，包含端侧部署。Surrounding Semantic Occupancy Perception Course for Autonomous… |
| [omega_format](https://github.com/junyang0412/omega_format) ⑂ | A Python library for reading, writing and visualizing the OMEGA Format, targeted towards storing reference and percepti… |
| [OpenLidarToolbox](https://github.com/junyang0412/OpenLidarToolbox) ⑂ | Open LiDAR Toolbox is a QGIS Plugin for ALS Data by Stefan Eichert, Benjamin Štular and Edisa Lozić 2021 |
| [OpenRadar](https://github.com/junyang0412/OpenRadar) ⑂ | An open source library for interacting with and processing radar data, specialized for MIMO mmWave radars |
| [ORB_SLAM2](https://github.com/junyang0412/ORB_SLAM2) ⑂ | Real-Time SLAM for Monocular, Stereo and RGB-D Cameras, with Loop Detection and Relocalization Capabilities |
| [ORB_SLAM3_RGBL](https://github.com/junyang0412/ORB_SLAM3_RGBL) ⑂ | RGB-L: An Extension to Integrate LiDAR Data into ORB-SLAM3 |
| [pcl](https://github.com/junyang0412/pcl) ⑂ | Point Cloud Library (PCL) |
| [perception_interfaces](https://github.com/junyang0412/perception_interfaces) ⑂ | This repository provides a set of ROS packages (ROS and ROS 2) with common messages and tools relating to the perceptio… |
| [PLFM_RADAR](https://github.com/junyang0412/PLFM_RADAR) ⑂ | Open-source, low-cost 10.5 GHz PLFM phased array RADAR system |
| [pointcloudset](https://github.com/junyang0412/pointcloudset) ⑂ | Efficient analysis of large datasets of point clouds recorded over time |
| [PolarPoint-BEV](https://github.com/junyang0412/PolarPoint-BEV) ⑂ | This is the official pytorch implementation of PolarPoint-BEV. |
| [polyscope](https://github.com/junyang0412/polyscope) ⑂ | A C++ & Python viewer for 3D data like meshes and point clouds |
| [potree](https://github.com/junyang0412/potree) ⑂ | WebGL point cloud viewer for large datasets |
| [pptk](https://github.com/junyang0412/pptk) ⑂ | The Point Processing Toolkit (pptk) is a Python package for visualizing and processing 2-d/3-d point clouds. |
| [PredActor](https://github.com/junyang0412/PredActor) ⑂ | Predictive Action Diffusion for Steerable Onboard Humanoid Control |
| [QcNode](https://github.com/junyang0412/QcNode) ⑂ | QCNode is Qualcomm's next-generation ADAS Hardware Abstraction Layer (HAL). It provides a set of user-friendly APIs tha… |
| [R3D2](https://github.com/junyang0412/R3D2) ⑂ | Realistic 3D Asset Insertion via Diffusion for Autonomous Driving Simulation |
| [RADAR](https://github.com/junyang0412/RADAR) ⑂ | RADAR source code |
| [radar_layer](https://github.com/junyang0412/radar_layer) ⑂ | Plugin for Nav2 Costmap 2d to convert radar messages into obstacles on a costmap |
| [radar_scenes](https://github.com/junyang0412/radar_scenes) ⑂ | Helper tools for the radar scenes data set. |
| [radarays_gazebo_plugins](https://github.com/junyang0412/radarays_gazebo_plugins) ⑂ | Rotating FMCW Radar Simulation in Gazebo |
| [radarays_ros](https://github.com/junyang0412/radarays_ros) ⑂ | Rotating FMCW radar simulation based on ray tracing |
| [radarsimlib](https://github.com/junyang0412/radarsimlib) ⑂ | C wrapper for RadarSimX |
| [radarsimpy](https://github.com/junyang0412/radarsimpy) ⑂ | Radar Simulator built with Python and C++ |
| [RADDet](https://github.com/junyang0412/RADDet) ⑂ | Range-Azimuth-Doppler Based Radar Object Detection |
| [RadHAR](https://github.com/junyang0412/RadHAR) ⑂ | Human Activity Recognition from Point Clouds Generated through a Millimeter-wave Radar |
| [raw_image_pipeline](https://github.com/junyang0412/raw_image_pipeline) ⑂ | Image processing pipeline for cameras that provide RAW data |
| [RaytrAMP](https://github.com/junyang0412/RaytrAMP) ⑂ | Shooting and bouncing rays method for radar cross-section calculations, accelerated with BVH algorithm running on GPU (… |
| [RBTrajectoryData](https://github.com/junyang0412/RBTrajectoryData) ⑂ | The dataset contains the vehicle trajectory data perceived by the roadside perception system deployed at the two-lane r… |
| [ros2_shm_msgs](https://github.com/junyang0412/ros2_shm_msgs) ⑂ | ROS2 image and pointcloud2 message definitions that support zero copy transportation. |
| [rover](https://github.com/junyang0412/rover) ⑂ | Radar chirp data collection & preprocessing platform based on the TI AWR1843/DCA1000EVM |
| [selfsupervised_flow](https://github.com/junyang0412/selfsupervised_flow) ⑂ | Code for Paper "Self-Supervised LiDAR Scene Flow and Motion Segmentation" |
| [SemCity](https://github.com/junyang0412/SemCity) ⑂ | [CVPR 2024] The official implementation for "SemCity: Semantic Scene Generation with Triplane Diffusion" |
| [simulated_lidar_scanner](https://github.com/junyang0412/simulated_lidar_scanner) ⑂ | ROS/PCL/VTK tool |
| [smartmicro_ros2_radars](https://github.com/junyang0412/smartmicro_ros2_radars) ⑂ | ROS2 support for smartmicro radars. |
| [stable-diffusion-webui](https://github.com/junyang0412/stable-diffusion-webui) ⑂ | Stable Diffusion web UI |
| [street_crafter](https://github.com/junyang0412/street_crafter) ⑂ | [CVPR 2025] StreetCrafter: Street View Synthesis with Controllable Video Diffusion Models |
| [talkycars-thesis](https://github.com/junyang0412/talkycars-thesis) ⑂ | A Distributed Platform Approach to Cooperative Perception based on Celluar-V2X Communication |
| [tier4_automotive_hdr_camera](https://github.com/junyang0412/tier4_automotive_hdr_camera) ⑂ | This repository contains the device driver for the TIER IV Automotive HDR Cameras |
| [TJ4DRadSet](https://github.com/junyang0412/TJ4DRadSet) ⑂ | TJ4DRadSet: A 4D Radar Dataset for Autonomous Driving |
| [TrackEval](https://github.com/junyang0412/TrackEval) ⑂ | HOTA (and other) evaluation metrics for Multi-Object Tracking (MOT). |
| [UADA3D](https://github.com/junyang0412/UADA3D) ⑂ | UADA3D: Unsupervised Adversarial Domain Adaptation for 3D Object Detection with Sparse LiDAR and Large Domain Gaps |
| [UE4_GPUPointCloudRenderer](https://github.com/junyang0412/UE4_GPUPointCloudRenderer) ⑂ | A GPU-powered Point Cloud Renderer for Unreal. |
| [ultralytics](https://github.com/junyang0412/ultralytics) ⑂ | Ultralytics YOLO27, YOLO26, YOLO11, YOLOv8 — object detection, instance segmentation, semantic segmentation, image clas… |
| [v2x-vit](https://github.com/junyang0412/v2x-vit) ⑂ | [ECCV2022] Official Implementation of  paper "V2X-ViT: Vehicle-to-Everything Cooperative Perception with Vision Transfo… |
| [ViewCrafter](https://github.com/junyang0412/ViewCrafter) ⑂ | Official implementation of "ViewCrafter: Taming Video Diffusion Models for High-fidelity Novel View Synthesis" |
| [vio_data_simulation](https://github.com/junyang0412/vio_data_simulation) ⑂ | Generate imu data and feature in camera frame. You can use this data to test your VINS. |
| [VirtualGEVCam](https://github.com/junyang0412/VirtualGEVCam) ⑂ | Virtual GigE Vision Camera |
| [virtualradar](https://github.com/junyang0412/virtualradar) ⑂ | Open-Source Millimeter-Wave Radar Simulation Framework by Institute of Smart System Technologies, University of Klagenf… |
| [vision_pilot_model_recipes](https://github.com/junyang0412/vision_pilot_model_recipes) ⑂ | Inference, containerization and middleware recipes for Vision Pilot related AI models |
| [Wonder3D](https://github.com/junyang0412/Wonder3D) ⑂ | Single Image to 3D using Cross-Domain Diffusion |
| [zed-open-capture](https://github.com/junyang0412/zed-open-capture) ⑂ | Low level Linux camera driver for the ZED USB3 stereo cameras. API docs available here: |
| [ZF-4DRadar-Dataset](https://github.com/junyang0412/ZF-4DRadar-Dataset) ⑂ | ZF 4D Radar Dataset for Autonomous Driving |

## 出行应用原型（14）

| 仓库 / Repo | 说明 |
| --- | --- |
| [erzmobil-directus](https://github.com/junyang0412/erzmobil-directus) | — |
| [erzmobil-driver-app](https://github.com/junyang0412/erzmobil-driver-app) | — |
| [ad_fleet_mgmt](https://github.com/junyang0412/ad_fleet_mgmt) ⑂ | Dies ist ein Open-Source-Flottenmanagementsystem für autonome Mobilität zur Visualisierung von Fahrzeugdaten und zum Se… |
| [dsV2Gshark](https://github.com/junyang0412/dsV2Gshark) ⑂ | Free Wireshark plugin to analyze ISO15118 V2G communication between electric vehicles (EV) and charging stations (EVSE). |
| [evcc](https://github.com/junyang0412/evcc) ⑂ | solar charging ☀️🚘 |
| [EVerest](https://github.com/junyang0412/EVerest) ⑂ | Main Repository of EVerest - an EV charging software stack |
| [fleet-management](https://github.com/junyang0412/fleet-management) ⑂ | — |
| [FleetPy](https://github.com/junyang0412/FleetPy) ⑂ | Simulation framework to model and control the tasks of vehicle fleets (routing, user-assignment, charging, ...) |
| [matsim-drs](https://github.com/junyang0412/matsim-drs) ⑂ | Dynamic Ride-Sharing (DRS) for MATSim |
| [orca](https://github.com/junyang0412/orca) ⑂ | Orca is the ADE for working with a fleet of parallel agents. Run any coding agent with your own subscription. Available… |
| [potential_analysis_mixed_electrified_hdv_fleet_disposition_using_V2G](https://github.com/junyang0412/potential_analysis_mixed_electrified_hdv_fleet_disposition_using_V2G) ⑂ | A novel disposition algorithm using mixed-integer linear programming optimization has been developed, and based on that… |
| [raillabel](https://github.com/junyang0412/raillabel) ⑂ | A devkit for working with recorded and annotated train ride data from Deutsche Bahn. |
| [REVOL-E-TION](https://github.com/junyang0412/REVOL-E-TION) ⑂ | Site level energy system optimization model toolbox for investigations of EV fleet integration and management strategies |
| [RIDE](https://github.com/junyang0412/RIDE) ⑂ | Test data editor for Robot Framework |

## 软件生命周期管理（SDLC）（19）

| 子类（按汽车软件生命周期管理分工） | 数量 |
| --- | --- |
| 8.1 XaC · 一切都是代码 | 3 |
| 8.2 需求跟踪管理 | 6 |
| 8.3 AI Native SDLC | 10 |
| 8.4 其他生命周期工具 | 0 |

### 8.1 XaC · 一切都是代码（3）

| 仓库 / Repo | 说明 |
| --- | --- |
| [confugami](https://github.com/junyang0412/confugami) ⑂ | Confµgami - Configuration and definition editing tooling for tree structured configuration formats |
| [meta-configurator](https://github.com/junyang0412/meta-configurator) ⑂ | MetaConfigurator is a powerful and user-friendly JSON Schema Editor and Form Generator. It can also generate Code and D… |
| [sphinx-needs](https://github.com/junyang0412/sphinx-needs) ⑂ | Adds needs/requirements to sphinx |

### 8.2 需求跟踪管理（6）

| 仓库 / Repo | 说明 |
| --- | --- |
| [capella-rm-bridge](https://github.com/junyang0412/capella-rm-bridge) ⑂ | Bridge between Capella and external Requirements Management tools. |
| [lobster](https://github.com/junyang0412/lobster) ⑂ | Lightweight Open BMW Software Traceability Evidence Report |
| [mobstr-dataset](https://github.com/junyang0412/mobstr-dataset) ⑂ | The MobSTr dataset provides artifacts that demonstrate Model-based Safety Assurance and Traceability for a safety-criti… |
| [SSPTraceability](https://github.com/junyang0412/SSPTraceability) ⑂ | Prototyping of an SSP Traceability Layered Standard |
| [SSPTraceabilityExamples](https://github.com/junyang0412/SSPTraceabilityExamples) ⑂ | Examples for the SSP Traceability Specification |
| [trlc](https://github.com/junyang0412/trlc) ⑂ | Treat Requirements Like Code |

### 8.3 AI Native SDLC（10）

| 仓库 / Repo | 说明 |
| --- | --- |
| [adlc-discovery-tool](https://github.com/junyang0412/adlc-discovery-tool) ⑂ | DataArt's client-agnostic starter kit for AI SDLC discovery engagements — bootstrap once (/bootstrap-client), get a wor… |
| [agentic-hil](https://github.com/junyang0412/agentic-hil) ⑂ | Let your coding agent develop firmware on the real board, with the hardware as the gate. |
| [agents.md](https://github.com/junyang0412/agents.md) ⑂ | AGENTS.md — a simple, open format for guiding coding agents |
| [attractor](https://github.com/junyang0412/attractor) ⑂ | A Software Factory for AI-driven development, based on StrongDM's approach |
| [attractor-software-factory](https://github.com/junyang0412/attractor-software-factory) ⑂ | Attractor software factory - clone of strongdm/attractor with implementation, 5 new DOT pipelines, and extensive docume… |
| [forge-c](https://github.com/junyang0412/forge-c) ⑂ | — |
| [nexum-e2e-sandbox](https://github.com/junyang0412/nexum-e2e-sandbox) ⑂ | Nexum Hub + Client end-to-end acceptance sandbox |
| [OpenSpec](https://github.com/junyang0412/OpenSpec) ⑂ | Spec-driven development (SDD) for AI coding assistants. |
| [simulink-agentic-toolkit](https://github.com/junyang0412/simulink-agentic-toolkit) ⑂ | The Simulink Agentic Toolkit gives your AI agent both the tools and the expertise to work effectively with Simulink and… |
| [spec-kit](https://github.com/junyang0412/spec-kit) ⑂ | 💫 Toolkit to help you get started with Spec-Driven Development |

### 8.4 其他生命周期工具（0）

_暂无_

## AI 安全与测评（10）

| 仓库 / Repo | 说明 |
| --- | --- |
| [agent-testing-framework](https://github.com/junyang0412/agent-testing-framework) ⑂ | The project provides a pre-integration testing framework for evaluating LLM-based agents before they are allowed to int… |
| [archestra](https://github.com/junyang0412/archestra) ⑂ | Enterprise AI Platform with guardrails, MCP registry, gateway & orchestrator |
| [CyberLLM](https://github.com/junyang0412/CyberLLM) ⑂ | LLM Agents for Cybersecurity |
| [langwatch](https://github.com/junyang0412/langwatch) ⑂ | The platform for LLM evaluations and AI agent testing |
| [loop-engineering](https://github.com/junyang0412/loop-engineering) ⑂ | Practical patterns, starters & CLI tools for loop engineering with AI coding agents. Design systems that prompt and orc… |
| [mcp-context-forge](https://github.com/junyang0412/mcp-context-forge) ⑂ | An AI Gateway, registry, and proxy that sits in front of any MCP, A2A, or REST/gRPC APIs, exposing a unified endpoint w… |
| [Naturalistic-and-Adversarial-Driving-Environment](https://github.com/junyang0412/Naturalistic-and-Adversarial-Driving-Environment) ⑂ | This repo contains the code for paper "Intelligent driving intelligence test for autonomous vehicles with naturalistic… |
| [SDMetrics](https://github.com/junyang0412/SDMetrics) ⑂ | Metrics to evaluate quality and efficacy of synthetic datasets. |
| [SDV](https://github.com/junyang0412/SDV) ⑂ | — |
| [T3MP3ST](https://github.com/junyang0412/T3MP3ST) ⑂ | autonomous red teaming platform; multi-agent offensive-security meta-harness |
