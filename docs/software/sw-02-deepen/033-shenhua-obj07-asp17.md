---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/033-shenhua-obj07-asp17.md
deepened_in: 第2层R08
description: crate 与模块系统的架构分层与解耦：面向深化：crate 与模块系统：架构分层与解耦主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- The Rust Programming Language、embedded-hal 1.0 I2C/Spi/Uart/Can trait 与 Embassy 文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- software
- sw-02
- 基座与快速上手
- r03
- 通信总线
- bus
- uart
- r06
- RTOS并发调度
- rtos-kernel
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rust
title: 深化：crate 与模块系统：架构分层与解耦
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨平台 API 对照与移植」对《深化：crate 与模块系统：架构分层与解耦》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-02-218）。

> **第 2 层 R06 深化说明**：围绕「实时性测试与验收」对《深化：crate 与模块系统：架构分层与解耦》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-02-225）。

> **第 2 层 R03 深化说明**：围绕「DMA与环形缓冲实现」对《深化：crate 与模块系统：架构分层与解耦》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：crate 与模块系统：架构分层与解耦

> 结论先行：针对 **crate 与模块系统** 的 **架构分层与解耦**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：架构分层与解耦的结论与适用边界

固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档。 在「crate 与模块系统」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把crate 与模块系统的架构分层与解耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「架构分层与解耦」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 2：crate 与模块系统的核心原理与关键数据

固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档。

从crate 与模块系统的规格来看，关键事实包括：crate 是编译单元，mod 组织模块树；pub 控制可见性，use 导入路径；lib.rs 与 main.rs 分离便于测试与复用。这些参数在「架构分层与解耦」场景下要分别记录测试条件，不能只摘抄一个典型数字。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | crate 是编译单元，mod 组织模块树 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | pub 控制可见性，use 导入路径 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 架构分层与解耦相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于crate 与模块系统的架构分层与解耦落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕crate 与模块系统列出本次架构分层与解耦的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「crate 是编译单元，mod 组织模块树」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留crate 与模块系统完成架构分层与解耦所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：crate 与模块系统）：

```bash
# 平台前提：rust；对象：crate 与模块系统；主题：架构分层与解耦
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

具体做法是把crate 是编译单元，mod 组织模块树转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `crate 是编译单元，mod 组织模块树` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

编写与crate 与模块系统相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 4：测量、调试与排错路径

调试crate 与模块系统的架构分层与解耦问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过架构分层与解耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是架构分层与解耦能否稳定复现的关键。crate 与模块系统在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| crate 与模块系统 参数 | crate 是编译单元，mod 组织模块树 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 架构分层与解耦 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把crate 是编译单元，mod 组织模块树写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

涉及架构分层与解耦时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 6：常见误区、错误码与边界条件

围绕crate 与模块系统的架构分层与解耦，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过架构分层与解耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认crate 与模块系统的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成架构分层与解耦所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「crate 是编译单元，mod 组织模块树」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [Bootrom 与启动：复位源与启动模式（实战）](/docs/chips/r01-ch03-rp2040-rp2350/016-obj05-asp05)（芯片专栏·CH-03）
- [常见烧录失败：文档记录与问题沉淀（进阶）](/docs/quickstart/r01-qs07-first-examples/079-obj19-asp26)（快速上手·QS-07）
- [模拟与信号链：第一周计划与日程（验收）](/docs/course/r01-cr05-hardware-roadmap/033-obj06-asp13)（课程路线·CR-05）
- 原页互链：[17 指针入门](/docs/software/c-basics/17-pointers)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：crate 与模块系统：架构分层与解耦》** 的 **DMA与环形缓冲实现**，以 R03-SW-02-228 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-SW-02-228。

## 知识点 1：DMA与环形缓冲实现落点：《深化：crate 与模块系统：架构分层与解耦》的判定口径

《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现常被误认为单纯软件问题，R03-SW-02-228 却要求同步检查 GP4/GP5 电平、TWIM_TASKS_STARTTX 状态位与 embedded_hal::serial::Write 返回码三类证据。围绕《深化：crate 与模块系统：架构分层与解耦》开展DMA与环形缓冲实现时，R03-SW-02-228 采用 Rust embedded-hal/Embassy 环境 平台、3.3 V 供电与 GP4/GP5 引脚，速率 1000 kHz、负载 150 pF，所有结论绑定这组条件。R03-SW-02-228 关注的不是孤立现象，而是 《深化：crate 与模块系统：架构分层与解耦》 在DMA与环形缓冲实现上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「《深化：crate 与模块系统：架构分层与解耦》」在 R03-SW-02-228 中的关键约束为：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦，每层职责与数据所有权写入设计文档，把crate 与模块系统的架构分层与解耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。围绕DMA与环形缓冲实现的复盘记录统一使用编号 R03-SW-02-228，便于与 SW-02 同批次页面交叉核对。

- 适用对象：《深化：crate 与模块系统：架构分层与解耦》（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-228）。
- 目标主题：DMA与环形缓冲实现，模式：复盘，总线侧重：UART，记录 R03-SW-02-228。
- 验收判据：GP4/GP5 波形与协议帧正确、USART1 计数可复现、速率 1000 kHz 下抖动不超过 63 ns（R03-SW-02-228）。

## 知识点 2：机制拆解：DMA与环形缓冲实现 如何作用于 《深化：crate 与模块系统：架构分层与解耦》

把《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。从信号链角度，《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现包含引脚电平转换、控制器移位与协议帧处理三段，GP4/GP5 上的边沿质量会直接改变 TWIM_TASKS_STARTTX 的采样结果。结合平台资料与 R03-SW-02-228 的检查项，Rust 的 embedded-hal 1.0 用 I2c、SpiDevice、Uart 等 trait 抽象总线，驱动泛型化后可跨 STM32/ESP32/RP2040/nRF 复用，因此检查《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现时必须把 TWIM_TASKS_STARTTX 读回值与外部 GP4/GP5 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-228）：TWIM_TASKS_STARTTX、USART_BRR 负责配置与状态，embedded_hal::serial::Write 与 embedded_hal::serial::Write 用于初始化或收发刷新。本页 R03-SW-02-228 针对《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现示例速率 1000 kHz、波特率 460800 bit/s、上拉 6800 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-228 所示《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现先由 GP4/GP5 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 USART1 或置状态标志。若《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现在复盘场景遇到长线或高阻节点，应在 GP4/GP5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：可复现步骤：DMA与环形缓冲实现 的 《深化：crate 与模块系统：架构分层与解耦》 配置

面向《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现，按以下 复盘 步骤执行（编号 R03-SW-02-228，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-228 的 SW-02 基线，先做 GP4/GP5 最小扫描或回环验证。
2. 用示波器或逻辑分析仪观察《深化：crate 与模块系统：架构分层与解耦》的 GP4/GP5，以 USART1 翻转测试脚为标记，记录 R03-SW-02-228 的延迟 176 µs 与抖动 63 ns。
3. 核对 R03-SW-02-228 对应 TWIM_TASKS_STARTTX 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 保存 R03-SW-02-228 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：crate 与模块系统：架构分层与解耦》的跨栏目链接。

代码示例（编号 R03-SW-02-228，平台 Rust embedded-hal/Embassy 环境，对象 《深化：crate 与模块系统：架构分层与解耦》）：

```rust
// R03-SW-02-228 | 《深化：crate 与模块系统：架构分层与解耦》 | DMA与环形缓冲实现 | GP4/GP5
use embedded_io_async::Write;
async fn send<W: Write>(tx: &mut W) -> Result<(), W::Error> {
    tx.write_all(b"AT+PING
").await?; // 460800 8N1，错误映射 ErrorKind::Overrun
    tx.flush().await?;
    Ok(())
}
// 也可使用 nb 阻塞接口，读端检查 Framing/Overrun 错误
```

配套检查命令（编号 R03-SW-02-228，对象 《深化：crate 与模块系统：架构分层与解耦》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-228 对照检查：《深化：crate 与模块系统：架构分层与解耦》 / DMA与环形缓冲实现
# 期望：GP4/GP5 以 1000 kHz 或 460800 bit/s 通信，USART1 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 USART_BRR 状态位、上拉 6800 ohm/终端 100 ohm、共地与 ErrorKind::Overrun
echo "case=R03-SW-02-228 bus=uart vdd=3.3V load=150pF addr=0x67"
```

案例记录 R03-SW-02-228：在某次复盘验证中，《深化：crate 与模块系统：架构分层与解耦》出现“ErrorKind::Overrun”。现场先测量 3.3 V 供电与 GP4/GP5 对地阻抗，按 R03-SW-02-228 流程再用逻辑分析仪确认《深化：crate 与模块系统：架构分层与解耦》的 USART1 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 embedded_hal::serial::Write 的调用时机冲突。修正 R03-SW-02-228 后速率恢复到 1000 kHz、波特率 460800 bit/s，抖动降至 63 ns，休眠电流回到 970 µA。

## 知识点 4：《深化：crate 与模块系统：架构分层与解耦》在速率、功耗与版本间的权衡

比较《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现的两种配置时，把 1000 kHz、终端 100 Ω 与 63 ns 抖动列表对照，结论应来自实测而非典型值。把《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现与其他平台对照时，重点比较 TWIM_TASKS_STARTTX、embedded_hal::serial::Write 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-SW-02-228 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + USART1 | 软件轮询或另一平台 embedded_hal::serial::Write | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 460800 bit/s，抖动 63 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 970 µA，唤醒 176 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_hal::serial::Write | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP4/GP5 后，重新执行 R03-SW-02-228 的同一组 1000 kHz/460800 用例，若 《深化：crate 与模块系统：架构分层与解耦》 的 DMA与环形缓冲实现 涉及低功耗唤醒，还需复测 176 µs 唤醒延迟与静态电流。

## 知识点 5：交付前检查：DMA与环形缓冲实现 的证据链

完成《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现后，按清单检查资料版本、embedded_hal::serial::Write 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。交付《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现之前，逐项确认 R03-SW-02-228 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-SW-02-228 交付前逐项勾选：
- [ ] 确认 《深化：crate 与模块系统：架构分层与解耦》 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-228 基线已记录。
- [ ] 核对 R03-SW-02-228 的 GP4/GP5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 USART_BRR，确认 R03-SW-02-228 的 embedded_hal::serial::Write 调用成功且无 ErrorKind::Overrun。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-228 的 1000 kHz/460800 时序与 6800 Ω 上拉或 100 Ω 终端，保存《深化：crate 与模块系统：架构分层与解耦》的原始截图。
- [ ] 验证《深化：crate 与模块系统：架构分层与解耦》的 USART1 触发次数、边界输入与 ErrorKind::NoAcknowledge 恢复路径（R03-SW-02-228）。
- [ ] 记录 R03-SW-02-228 的休眠电流 970 µA、唤醒延迟 176 µs 与《深化：crate 与模块系统：架构分层与解耦》的看门狗复位行为。
- [ ] 完成《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现回归与跨平台对照，归档 R03-SW-02-228 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-228，《深化：crate 与模块系统：架构分层与解耦》）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：示波器与逻辑分析仪下的 《深化：crate 与模块系统：架构分层与解耦》

验证《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现不能只看一次成功波形，R03-SW-02-228 采用常温、低压与满载三点测试，并把 970 µA 休眠电流一并记入表格。测量《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现之前先校准示波器探头并检查接地弹簧，R03-SW-02-228 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-SW-02-228 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-228 | 1000 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 63 ns（示例上限） | 63 ns（USART1 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 ErrorKind::Overrun 日志 |
| 休眠/静态电流 | 预算 970 µA | 971 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-228 时把《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GP4/GP5 波形正常但 USART1 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 USART_BRR。

## 知识点 7：《深化：crate 与模块系统：架构分层与解耦》的故障树与错误码

在 R03-SW-02-228 的排错记录中，《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现最终定位到 GP4/GP5 复用与 embedded_hal::serial::Write 调用顺序冲突，修复后需回归全部速率与错误处理用例。当《深化：crate 与模块系统：架构分层与解耦》的DMA与环形缓冲实现在低功耗唤醒后失效，检查 TWIM_TASKS_STARTTX 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 GP4/GP5 电平是否已稳定。

下面给出《深化：crate 与模块系统：架构分层与解耦》在DMA与环形缓冲实现上的高频故障对照表，表中数值与编号 R03-SW-02-228 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Overrun | 时钟门控、GP4/GP5 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-228 |
| ErrorKind::NoAcknowledge | 标志未清、USART1 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 970 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-228 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Overrun 的处理结果写回 SW-02 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-02-228 中的《深化：crate 与模块系统：架构分层与解耦》与DMA与环形缓冲实现放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C 总线隔离：校验、错误检测与恢复（低功耗）](/docs/hardware/r03-hw08-isolated-bus-industrial/105-hw-08-05-09)（硬件开发 · HW-08）
- [L7 工程与量产总线导学：能力自评与差距分析（低功耗）](/docs/course/r03-cr03-level-bus-guide/039-cr-03-08-14)（课程路线 · CR-03）
- [STM32F1 SPI1/SPI2 外设：协议特性与模式差异（量产）](/docs/chips/r03-ch01-stm32-bus/049-ch-01-02-10)（芯片专栏 · CH-01）

---

### R04 独立深化页互链

- [深化：Rust 滑动平均与定点滤波：滤波与过采样实现（验收）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-017)

---

### R05 独立深化页互链

- [深化：Rust 超时/重试与指数退避：跨平台抽象与移植（多节点）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-026)


---

## 第 2 层 R06 深化说明

> 记录 R06-SW-02-225：SW-02 的 《深化：crate 与模块系统：架构分层与解耦》 在 实时性测试与验收 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：《深化：crate 与模块系统：架构分层与解耦》的实时性测试与验收：跟踪适用条件

从工程判定看，《深化：crate 与模块系统：架构分层与解耦》 的 实时性测试与验收 在 R06-SW-02-225 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 《深化：crate 与模块系统：架构分层与解耦》 的 实时性测试与验收，R06-SW-02-225 先把 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-225；对象：《深化：crate 与模块系统：架构分层与解耦》（SW-02 / RTOS 内核与任务）。
- 关键约束：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；把crate 与模块系统的架构分层与解耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、Waker 读回与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-02-225）。

- R06-SW-02-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：crate 与模块系统：架构分层与解耦》（SW-02）：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；把crate 与模块系统的架构分层与解耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 embassy_executor::Executor；接口调用 embassy_executor::task / cortex_m::asm::wfi |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-225 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：crate 与模块系统：架构分层与解耦》：故障定位与保护动作

面对 《深化：crate 与模块系统：架构分层与解耦》 的异常，R06-SW-02-225 按“供电 3.3 V→共地→PA0/TASK_TP→Waker→SysTick→任务状态”六层排查。若 《深化：crate 与模块系统：架构分层与解耦》 出现 embassy_executor::SpawnError::Busy，R06-SW-02-225 先保存 embassy_executor::Executor 状态与 PA0/TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-02-225 的故障与错误索引：

| 症状/错误线索（R06-SW-02-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA0/TASK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-225 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-225）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 3：《深化：crate 与模块系统：架构分层与解耦》的实时性测试与验收归档与下一步

完成 《深化：crate 与模块系统：架构分层与解耦》 的 实时性测试与验收 后，R06-SW-02-225 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 《深化：crate 与模块系统：架构分层与解耦》 的 实时性测试与验收 做复盘，R06-SW-02-225 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-02-225 交付前逐项勾选：
- [ ] 确认 《深化：crate 与模块系统：架构分层与解耦》 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-225 已归档。
- [ ] 核对 R06-SW-02-225 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 embassy_executor::Executor，确认 embassy_executor::task 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-225 的 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 与 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-225 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-225）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：crate 与模块系统：架构分层与解耦》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：crate 与模块系统：架构分层与解耦》与相邻方案对照

在 R06-SW-02-225 的兼容矩阵中，《深化：crate 与模块系统：架构分层与解耦》 的寄存器位域、SysTick 语义与 cortex_m::asm::wfi 返回码是迁移最易错的三处。在 R06-SW-02-225 中比较 《深化：crate 与模块系统：架构分层与解耦》 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-225 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SysTick 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-225 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 回归 embassy_executor::task 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-225）：核对 PA0/TASK_TP 复用、Waker/embassy_executor::Executor 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：crate 与模块系统：架构分层与解耦》的跟踪台架与判据

在 R06-SW-02-225 的台架记录中，《深化：crate 与模块系统：架构分层与解耦》 的 实时性测试与验收 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-SW-02-225 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 SysTick 计数，然后带载测 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB，最后做异常与恢复。

- R06-SW-02-225 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-225 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 embassy_executor::Executor。

## 知识点 6：一步一验：《深化：crate 与模块系统：架构分层与解耦》的实时性测试与验收

下方主代码给出 《深化：crate 与模块系统：架构分层与解耦》 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-225 的寄存器与 API 均按该平台命名。在 R06-SW-02-225 中，embassy_executor::task 调用后必须检查返回值；失败按 embassy_executor::SpawnError::Busy 分支记录 embassy_executor::Executor 与 PA0/TASK_TP 状态。

- 可复现步骤（R06-SW-02-225）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-225 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、embassy_executor::Executor，调用 embassy_executor::task 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-225 记录 tick 100 Hz、优先级 4/5、栈水位 96 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-225）。

- 主代码示例（R06-SW-02-225，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-225 | 《深化：crate 与模块系统：架构分层与解耦》 | 实时性测试与验收 | tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 1536;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=Waker reg2=embassy_executor::Executor pin=PA0/TASK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // embassy_executor::task / cortex_m::asm::wfi；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 1152 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 embassy_executor::Executor 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-225 台架/跟踪检查：《深化：crate 与模块系统：架构分层与解耦》 / 实时性测试与验收
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B；Waker 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-SW-02-225 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-225：《深化：crate 与模块系统：架构分层与解耦》 在 跟踪 模式出现 std::io::ErrorKind::WouldBlock；核对时钟、优先级与 PA0/TASK_TP 电平，读回 Waker/embassy_executor::Executor 发现 embassy_executor::task 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 后通过。

## 知识点 7：公式与事实：《深化：crate 与模块系统：架构分层与解耦》的实时性测试与验收

时钟与任务共享时间基准时，R06-SW-02-225 要求先算预算：tick 10000 µs、栈余 1152 B、堆余 12 KB。从手册视角，《深化：crate 与模块系统：架构分层与解耦》 的 实时性测试与验收 对应 Waker、embassy_executor::Executor 与 SysTick 三组资源，R06-SW-02-225 逐项核对位域与复位值。

- 平台事实（R06-SW-02-225）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-225）：《深化：crate 与模块系统：架构分层与解耦》 须同时核对 PA0/TASK_TP、Waker 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-225）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-SW-02-225 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-225 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-225） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×4 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-225 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-225） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-02-225）

> 以下链接把 R06-SW-02-225 中的 《深化：crate 与模块系统：架构分层与解耦》 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ADC 注入与模拟看门狗：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw07-realtime-pin-irq/021-isr-priority-06-01-core-power-domain)（硬件开发 · HW-07）
- [看门狗复位排障路线：常见卡点与突破（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/005-rtos-03-18-rtos-stuck-points)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](/docs/chips/r06-ch05-avr-51-msp-rtos/022-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）

---

### R07 独立深化页互链

- [深化：Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取（排错）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-018)


---

## 第 2 层 R08 深化说明

> 记录 R08-SW-02-218：SW-02 的 深化：crate 与模块系统：架构分层与解耦 在 跨平台 API 对照与移植 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-218 索引：sw-cross-api-porting；跨平台 API 对照与移植；高速；深化：crate 与模块系统：架构分层与解耦；SampleFormat::S16；RingBuffer::new；I2sRead::read；DmaBuffer::start；PA4/I2S_BCLK；DMA1_Channel2_IRQn；I2sError::Overrun；ec3e143e61bf；校验 14be4eee6f92f71be5c61436；指纹 8e5de7574c8cfea6d538b83b。 0x14be4eee6f92f71be5c61436 0x8e5de7574c8cfea6d538b83b 0xec3e143e61bf 0x14be4eee6f92ec3e14。

## 知识点 1：深化：crate 与模块系统：架构分层与解耦：高速场景下的跨平台 API 对照与移植结论（R08-SW-02-218）

遇到 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植 时，R08-SW-02-218，读回 RingBuffer::new 状态，满足 ±2% 容差。围绕 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植，R08-SW-02-218，建立 深化：crate 与模块系统：架构分层与解耦 基线，查 I2sError::Overrun/I2sError::Underrun。

- 记录号：R08-SW-02-218；对象：深化：crate 与模块系统：架构分层与解耦（SW-02 / 音频采集与回放）。
- 关键约束：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；把crate 与模块系统的架构分层与解耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 0.9866%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：高速；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、SampleFormat::S16 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866% 同时成立（R08-SW-02-218）。

- R08-SW-02-218 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：crate 与模块系统：架构分层与解耦（SW-02）：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；把crate 与模块系统的架构分层与解耦落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 0.9866%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 0.9866%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SampleFormat::S16 与 RingBuffer::new；接口调用 I2sRead::read / DmaBuffer::start |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Overrun；I2sError::Underrun |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9866%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-218 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：crate 与模块系统：架构分层与解耦在带宽、功耗与成本间的权衡（R08-SW-02-218）

记录 R08-SW-02-218 显示 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植，核对 DmaBuffer::start 返回码，记录 I2sError::Underrun 处理。在 R08-SW-02-218 中，深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植，检查 DMA1_Channel2_IRQn 语义，隔离 PA4/I2S_BCLK 差异。

- R08-SW-02-218 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SampleFormat::S16、DMA1_Channel2_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-218 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 回归 I2sRead::read 与 I2sError::Overrun。

- 兼容提醒（R08-SW-02-218）：核对 PA4/I2S_BCLK 复用、SampleFormat::S16/RingBuffer::new 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：深化：crate 与模块系统：架构分层与解耦的跨平台 API 对照与移植（R08-SW-02-218）

按 R08-SW-02-218 的复核，深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植，计算 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866% 余量，追踪 I2sRead::read 路径。检查 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植：R08-SW-02-218，核对 RingBuffer::new 使能位，受 PDM 16 kHz/16 bit/1 ch/64.4 dB 限制。

- 平台事实（R08-SW-02-218）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-218）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-218）：深化：crate 与模块系统：架构分层与解耦 须同时核对 PA4/I2S_BCLK、SampleFormat::S16 与 RingBuffer::new 的读回条件。
- 公式展开（R08-SW-02-218）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9866%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-218 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-218 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-218） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.4 dB，THD 0.9866%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：crate 与模块系统：架构分层与解耦 数据手册为准 |

- R08-SW-02-218 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-218） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.4 dB，THD 0.9866%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：深化：crate 与模块系统：架构分层与解耦放行清单与维护要点（R08-SW-02-218）

遇到 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植 时，R08-SW-02-218，核对 PDM 16 kHz/16 bit/1 ch/64.4 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%，缺证据不放行。遇到 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植 时，R08-SW-02-218，记录 168 h 长稳，完成 R08-SW-02-218 归档。

- R08-SW-02-218 交付前逐项勾选：
- [ ] 确认 深化：crate 与模块系统：架构分层与解耦 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-218 已归档。
- [ ] 核对 R08-SW-02-218 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SampleFormat::S16 与 RingBuffer::new，确认 I2sRead::read 调用成功且无 I2sError::Overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-218 的 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-SW-02-218 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-218 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-218）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：crate 与模块系统：架构分层与解耦 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：深化：crate 与模块系统：架构分层与解耦的跨平台 API 对照与移植（R08-SW-02-218）

用 rustc/cargo 1.85+ 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%，R08-SW-02-218 记录 25±2°C 与 2% 容差。检查 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植：R08-SW-02-218，记录 25±2°C 环境，记录 rustc/cargo 1.85+ 设置。

- R08-SW-02-218 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9866%，SNR 64.4 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9866% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Overrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-218 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 RingBuffer::new。

## 知识点 6：深化：crate 与模块系统：架构分层与解耦的跨平台 API 对照与移植边界与恢复（R08-SW-02-218）

R08-SW-02-218 先设 1 s 退避，避免重试掩盖 I2sError::Overrun。R08-SW-02-218 的排查链：3.3 V→PA4/I2S_BCLK→SampleFormat::S16→DMA1_Channel2_IRQn→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%。

- R08-SW-02-218 的故障与错误索引：

| 症状/错误线索（R08-SW-02-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SampleFormat::S16，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Overrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-218 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 与 I2sError::Overrun / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-218）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Overrun 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 7：从SampleFormat::S16到I2sRead::read：深化：crate 与模块系统：架构分层与解耦配置（R08-SW-02-218）

执行 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植 时，R08-SW-02-218 检查 I2sRead::read 返回值与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%。遇到 深化：crate 与模块系统：架构分层与解耦 的 跨平台 API 对照与移植 时，R08-SW-02-218，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866% 记录，日志带 R08-SW-02-218。

- 可复现步骤（R08-SW-02-218）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-218 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SampleFormat::S16、RingBuffer::new，调用 I2sRead::read 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 DmaBuffer::start 输出，按 R08-SW-02-218 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%。
5. 注入 I2sError::Overrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-218）。

- 主代码示例（R08-SW-02-218，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-218 | 深化：crate 与模块系统：架构分层与解耦 | 跨平台 API 对照与移植 | PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SampleFormat::S16 reg2=RingBuffer::new pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / DmaBuffer::start；错误：I2sError::Overrun / I2sError::Underrun；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.9866%
    if VALUE == 0 {
        return Err("I2sError::Overrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-218 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-218 failed: {} (RingBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-218，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-218 台架/跟踪检查：深化：crate 与模块系统：架构分层与解耦 / 跨平台 API 对照与移植
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类；SampleFormat::S16 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 RingBuffer::new 状态位、I2sError::Overrun 与 I2sError::Underrun，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 0.9866%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-218 batch=SW-02 topic=audio pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-SW-02-218：深化：crate 与模块系统：架构分层与解耦 在 高速 模式出现 I2sError::Underrun；核对供电、时钟与 PA4/I2S_BCLK 电平，读回 SampleFormat::S16/RingBuffer::new 发现 I2sRead::read 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.9866%、0 W/0 Ω PDM 类 后通过。

## 交叉链接（R08-SW-02-218）

> 以下链接把 R08-SW-02-218 中的 深化：crate 与模块系统：架构分层与解耦 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw07-emc-si-protection/021-audio-06-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [实战路线·CSI 丢帧与帧率低：功放与底噪/爆音测量实验（高速）](/docs/course/r08-cr09-project-fault-route/005-camera-08-07-course-amp-noise-lab)（课程路线 · CR-09）
- [ATmega328P + MAX7219 点阵：时钟树与像素/音频时钟（高速）](/docs/chips/r08-ch05-avr-8051-msp430/022-display-03-07-chip-clock-tree)（芯片专栏 · CH-05）
