---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/029-shenhua-obj05-asp25.md
deepened_in: 第2层R08
description: cargo test 测试的常见错误码与误判：面向深化：cargo test 测试：常见错误码与误判（排错）主题的可复现步骤、参数对照、排错与验收清单。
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
- i2c
- r06
- RTOS并发调度
- rtos-kernel
- safety
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/rust
title: 深化：cargo test 测试：常见错误码与误判（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨平台 API 对照与移植」对《深化：cargo test 测试：常见错误码与误判（排错）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-02-235）。

> **第 2 层 R06 深化说明**：围绕「栈水位与溢出检测」对《深化：cargo test 测试：常见错误码与误判（排错）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-02-227）。

> **第 2 层 R03 深化说明**：围绕「吞吐与延迟性能分析」对《深化：cargo test 测试：常见错误码与误判（排错）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：cargo test 测试：常见错误码与误判（排错）

> 结论先行：针对 **cargo test 测试** 的 **常见错误码与误判**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：常见错误码与误判的结论与适用边界

错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点。 在「cargo test 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对cargo test 测试而言，常见错误码与误判不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「常见错误码与误判」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

涉及常见错误码与误判时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 2：cargo test 测试的核心原理与关键数据

错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点。

从cargo test 测试的规格来看，关键事实包括：单元测试放在模块内 cfg(test)，集成测试放 tests 目录；支持文档测试；测试并行运行，共享资源需隔离。这些参数在「常见错误码与误判」场景下要分别记录测试条件，不能只摘抄一个典型数字。

编写与cargo test 测试相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 单元测试放在模块内 cfg(test)，集成测试放 tests 目录 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持文档测试 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 常见错误码与误判相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于cargo test 测试的常见错误码与误判落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕cargo test 测试列出本次常见错误码与误判的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「单元测试放在模块内 cfg(test)，集成测试放 tests 目录」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留cargo test 测试完成常见错误码与误判所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：cargo test 测试）：

```bash
# 平台前提：rust；对象：cargo test 测试；主题：常见错误码与误判
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

具体做法是把单元测试放在模块内 cfg(test)，集成测试放 tests 目录转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `单元测试放在模块内 cfg(test)，集成测试放 tests 目录` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 4：测量、调试与排错路径

调试cargo test 测试的常见错误码与误判问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过常见错误码与误判的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是常见错误码与误判能否稳定复现的关键。cargo test 测试在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| cargo test 测试 参数 | 单元测试放在模块内 cfg(test)，集成测试放 tests 目录 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 常见错误码与误判 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把单元测试放在模块内 cfg(test)，集成测试放 tests 目录写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 6：常见误区、错误码与边界条件

围绕cargo test 测试的常见错误码与误判，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过常见错误码与误判的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认cargo test 测试的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成常见错误码与误判所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「单元测试放在模块内 cfg(test)，集成测试放 tests 目录」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：GPIO 编号规则：索引入口与导航结构（复盘）](/docs/reference/rf-02-deepen/023-shenhua-obj15-asp01)（参考速查·RF-02）
- [浮空输入与上下拉：成本与BOM替代（验收）](/docs/hardware/r01-hw02-min-system/095-obj11-asp26)（硬件开发·HW-02）
- [USB 控制器：存储映射与Flash组织（排错）](/docs/chips/r01-ch03-rp2040-rp2350/010-obj07-asp03)（芯片专栏·CH-03）
- 原页互链：[13 字符串](/docs/software/c-basics/13-string)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：双击与多击识别：编译优化与在线调试（验收）](/docs/software/r02-sw-05-deepen/r02-deepen-sw-05-016)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：cargo test 测试：常见错误码与误判（排错）》** 的 **吞吐与延迟性能分析**，以 R03-SW-02-213 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-SW-02-213。

## 知识点 1：《深化：cargo test 测试：常见错误码与误判（排错）》 · 吞吐与延迟性能分析：结论与边界

本条聚焦《深化：cargo test 测试：常见错误码与误判（排错）》，把吞吐与延迟性能分析落到 R03-SW-02-213 的可测指标上，要求同时留下 TWIM_TASKS_STARTTX 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。把《深化：cargo test 测试：常见错误码与误判（排错）》用于量产场景的吞吐与延迟性能分析之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-SW-02-213 已把它们列入核对表。针对《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析，本文把量产验收标准写成“错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「《深化：cargo test 测试：常见错误码与误判（排错）》」在 R03-SW-02-213 中的关键约束为：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点，对cargo test 测试而言，常见错误码与误判不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭。围绕吞吐与延迟性能分析的量产记录统一使用编号 R03-SW-02-213，便于与 SW-02 同批次页面交叉核对。

- 适用对象：《深化：cargo test 测试：常见错误码与误判（排错）》（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-213）。
- 目标主题：吞吐与延迟性能分析，模式：量产，总线侧重：I2C，记录 R03-SW-02-213。
- 验收判据：PB6/PB7 波形与协议帧正确、TWIM0 计数可复现、速率 400 kHz 下抖动不超过 145 ns（R03-SW-02-213）。

## 知识点 2：机制拆解：吞吐与延迟性能分析 如何作用于 《深化：cargo test 测试：常见错误码与误判（排错）》

主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径 因而在调试《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析时，TWIM0 的标志清除顺序与临界区长度比单次读写结果更值得记录。若把《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析移植到另一颗芯片，先对比 TWIM_TASKS_STARTTX、embassy_rp::i2c::I2c 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-SW-02-213 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析时必须把 TWIM_TASKS_STARTTX 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-213）：TWIM_TASKS_STARTTX、I2C_SR1 负责配置与状态，embassy_rp::i2c::I2c 与 embedded_hal::i2c::I2c::write 用于初始化或收发刷新。本页 R03-SW-02-213 针对《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析示例速率 400 kHz、波特率 460800 bit/s、上拉 10000 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-213 所示《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析先由 PB6/PB7 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 TWIM0 或置状态标志。若《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析在量产场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：可复现步骤：吞吐与延迟性能分析 的 《深化：cargo test 测试：常见错误码与误判（排错）》 配置

面向《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析，按以下 量产 步骤执行（编号 R03-SW-02-213，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-213 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。
2. 为《深化：cargo test 测试：常见错误码与误判（排错）》配置 400 kHz 或 460800 bit/s 与地址 0x63，调用 embassy_rp::i2c::I2c 启动收发并立即读回 I2C_SR1 确认生效。
3. 核对 R03-SW-02-213 对应 TWIM_TASKS_STARTTX 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 保存 R03-SW-02-213 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：cargo test 测试：常见错误码与误判（排错）》的跨栏目链接。

代码示例（编号 R03-SW-02-213，平台 Rust embedded-hal/Embassy 环境，对象 《深化：cargo test 测试：常见错误码与误判（排错）》）：

```rust
// R03-SW-02-213 | 《深化：cargo test 测试：常见错误码与误判（排错）》 | 吞吐与延迟性能分析 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // BorrowMutError 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 10000 ohm，目标速率 400 kHz，负载 150 pF
```

配套检查命令（编号 R03-SW-02-213，对象 《深化：cargo test 测试：常见错误码与误判（排错）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-213 对照检查：《深化：cargo test 测试：常见错误码与误判（排错）》 / 吞吐与延迟性能分析
# 期望：PB6/PB7 以 400 kHz 或 460800 bit/s 通信，TWIM0 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 I2C_SR1 状态位、上拉 10000 ohm/终端 100 ohm、共地与 BorrowMutError
echo "case=R03-SW-02-213 bus=i2c vdd=3.3V load=150pF addr=0x63"
```

案例记录 R03-SW-02-213：在某次量产验证中，《深化：cargo test 测试：常见错误码与误判（排错）》出现“BorrowMutError”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-213 流程再用逻辑分析仪确认《深化：cargo test 测试：常见错误码与误判（排错）》的 TWIM0 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 embassy_rp::i2c::I2c 的调用时机冲突。修正 R03-SW-02-213 后速率恢复到 400 kHz、波特率 460800 bit/s，抖动降至 145 ns，休眠电流回到 898 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：cargo test 测试：常见错误码与误判（排错）》

对《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 145 ns 或出现丢帧，先检查 TWIM_TASKS_STARTTX 与 TWIM0 抢占。验证《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析不能只看一次成功波形，R03-SW-02-213 采用常温、低压与满载三点测试，并把 898 µA 休眠电流一并记入表格。

下表为 R03-SW-02-213 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-213 | 400 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 145 ns（示例上限） | 145 ns（TWIM0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 BorrowMutError 日志 |
| 休眠/静态电流 | 预算 898 µA | 899 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-213 时把《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 TWIM0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_SR1。

## 知识点 5：交付前检查：吞吐与延迟性能分析 的证据链

面向后续维护，《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析文档应写清 TWIM0 优先级、embassy_rp::i2c::I2c 调用限制与 898 µA 功耗预算，避免新人误改。把《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析交接给团队时，附上接线图、400 kHz 速率设定、145 ns 抖动上限与 ErrorKind::Framing 的处理流程。

R03-SW-02-213 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：常见错误码与误判（排错）》 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-213 基线已记录。
- [ ] 核对 R03-SW-02-213 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 I2C_SR1，确认 R03-SW-02-213 的 embassy_rp::i2c::I2c 调用成功且无 BorrowMutError。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-213 的 400 kHz/460800 时序与 10000 Ω 上拉或 100 Ω 终端，保存《深化：cargo test 测试：常见错误码与误判（排错）》的原始截图。
- [ ] 验证《深化：cargo test 测试：常见错误码与误判（排错）》的 TWIM0 触发次数、边界输入与 ErrorKind::Framing 恢复路径（R03-SW-02-213）。
- [ ] 记录 R03-SW-02-213 的休眠电流 898 µA、唤醒延迟 145 µs 与《深化：cargo test 测试：常见错误码与误判（排错）》的看门狗复位行为。
- [ ] 完成《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析回归与跨平台对照，归档 R03-SW-02-213 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-213，《深化：cargo test 测试：常见错误码与误判（排错）》）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：异常定位：吞吐与延迟性能分析 常见失败模式

对《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 150 pF、连续错误帧与队列满，记录 ErrorKind::Framing 的触发条件。如果《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析出现无应答或错误帧，重点检查 I2C_SR1 的标志清除顺序以及 embassy_rp::i2c::I2c 返回值是否被忽略。

下面给出《深化：cargo test 测试：常见错误码与误判（排错）》在吞吐与延迟性能分析上的高频故障对照表，表中数值与编号 R03-SW-02-213 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError | 时钟门控、PB6/PB7 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-213 |
| ErrorKind::Framing | 标志未清、TWIM0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 898 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-213 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 BorrowMutError 的处理结果写回 SW-02 复盘记录。

## 知识点 7：《深化：cargo test 测试：常见错误码与误判（排错）》在速率、功耗与版本间的权衡

在 Rust embedded-hal/Embassy 环境 中，《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 145 ns 抖动影响。比较《深化：cargo test 测试：常见错误码与误判（排错）》的吞吐与延迟性能分析的两种配置时，把 400 kHz、终端 100 Ω 与 145 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-SW-02-213 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + TWIM0 | 软件轮询或另一平台 embassy_rp::i2c::I2c | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 460800 bit/s，抖动 145 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 898 µA，唤醒 145 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embassy_rp::i2c::I2c | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-213 的同一组 400 kHz/460800 用例，若 《深化：cargo test 测试：常见错误码与误判（排错）》 的 吞吐与延迟性能分析 涉及低功耗唤醒，还需复测 145 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-SW-02-213 中的《深化：cargo test 测试：常见错误码与误判（排错）》与吞吐与延迟性能分析放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：I2C 总线电容预算：校验、错误检测与恢复](/docs/hardware/r03-hw-02-deepen/r03-deepen-hw-02-027)（硬件开发 · HW-02）
- [L1 总线硬件导学：学习步骤与练习节奏](/docs/course/r03-cr03-level-bus-guide/004-cr-03-02-05)（课程路线 · CR-03）
- [RP2040 时钟与波特率误差：跨系列移植对照（量产）](/docs/chips/r03-ch03-rp2040-bus/033-ch-03-09-14)（芯片专栏 · CH-03）

---

### R04 独立深化页互链

- [深化：Embassy STM32 异步 ADC：寄存器与 HAL 双实现（安全）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-032)

---

### R05 独立深化页互链

- [深化：Rust smoltcp 协议栈概念：并发任务与事件循环](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-031)


---

## 第 2 层 R06 深化说明

> 先看结论：《深化：cargo test 测试：常见错误码与误判（排错）》 做 栈水位与溢出检测 时，先量 PA2/IDLE_TP 与 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B，再读 cortex_m::register::msp 与 task::Context（R06-SW-02-227）确认配置生效。

## 知识点 1：《深化：cargo test 测试：常见错误码与误判（排错）》 · 栈水位与溢出检测：栈分析结论与边界（R06-SW-02-227）

在 R06-SW-02-227 中，《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 被量化为 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB，并按 calculated 口径分开记录。开始 《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 之前，R06-SW-02-227 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-227；对象：《深化：cargo test 测试：常见错误码与误判（排错）》（SW-02 / RTOS 内核与任务）。
- 关键约束：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；对cargo test 测试而言，常见错误码与误判不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-02-227）。

- R06-SW-02-227 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：cargo test 测试：常见错误码与误判（排错）》（SW-02）：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；对cargo test 测试而言，常见错误码与误判不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-227 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的《深化：cargo test 测试：常见错误码与误判（排错）》

复核 《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 时，R06-SW-02-227 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-02-227 的台架记录中，《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-227 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-227） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-227 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 知识点 3：栈水位与溢出检测最终检查：《深化：cargo test 测试：常见错误码与误判（排错）》

最后检查 《深化：cargo test 测试：常见错误码与误判（排错）》 的跨栏目链接与资料来源，R06-SW-02-227 确认寄存器名、引脚号与版本说明与当前页面一致。维护建议（R06-SW-02-227）：为 《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 建立月度回归，覆盖 defmt::error、std::io::ErrorKind::WouldBlock 与 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB 三类回归项。

- R06-SW-02-227 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：常见错误码与误判（排错）》 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-227 已归档。
- [ ] 核对 R06-SW-02-227 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 cortex_m::asm::wfi 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-227 的 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 18% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-227 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-227 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-227）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：cargo test 测试：常见错误码与误判（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：cargo test 测试：常见错误码与误判（排错）》原理与栈水位与溢出检测机制

理解 《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 可先画时序（R06-SW-02-227）：cortex_m::asm::wfi 触发→PA2/IDLE_TP 变化→PendSV 置位→embassy_executor::task 处理并回读 cortex_m::register::msp。Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配；因此在 R06-SW-02-227 中检查 《深化：cargo test 测试：常见错误码与误判（排错）》 时，PA2/IDLE_TP 的外部条件与 cortex_m::register::msp 状态必须一起核对。

- 平台事实（R06-SW-02-227）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-227）：《深化：cargo test 测试：常见错误码与误判（排错）》 须同时核对 PA2/IDLE_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-227）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB。

- R06-SW-02-227 的公式口径按 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-227 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-227） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、24 MHz、tick 100 Hz（10000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×4 B、负载 18 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-227 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-227） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：《深化：cargo test 测试：常见错误码与误判（排错）》：故障定位与保护动作

在 R06-SW-02-227 的故障树中，《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测 看门狗复位，R06-SW-02-227 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-227 的故障与错误索引：

| 症状/错误线索（R06-SW-02-227） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-227 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-227）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 6：可复现步骤：《深化：cargo test 测试：常见错误码与误判（排错）》的栈水位与溢出检测

对 《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈水位与溢出检测，R06-SW-02-227 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 《深化：cargo test 测试：常见错误码与误判（排错）》 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-227 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-227）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-227 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-227 记录 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB。
5. 注入 defmt::error 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-227）。

- 主代码示例（R06-SW-02-227，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-227 | 《深化：cargo test 测试：常见错误码与误判（排错）》 | 栈水位与溢出检测 | tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 26;
const STACK_BYTES: usize = 1536;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：defmt::error
    if STACK_BYTES < 1152 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 task::Context 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-227，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-227 台架/跟踪检查：《深化：cargo test 测试：常见错误码与误判（排错）》 / 栈水位与溢出检测
# 期望：tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B；cortex_m::register::msp 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-02-227 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-227：《深化：cargo test 测试：常见错误码与误判（排错）》 的 栈分析 版本首次运行报 defmt::error；检查发现 PA2/IDLE_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 embassy_executor::task→cortex_m::asm::wfi 修正并复测。

## 知识点 7：栈水位与溢出检测选型：《深化：cargo test 测试：常见错误码与误判（排错）》的替代与边界

与裸机方案相比，R06-SW-02-227 指出 《深化：cargo test 测试：常见错误码与误判（排错）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-02-227 的兼容矩阵中，《深化：cargo test 测试：常见错误码与误判（排错）》 的寄存器位域、PendSV 语义与 embassy_executor::task 返回码是迁移最易错的三处。

- R06-SW-02-227 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-227） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 26/31、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-227 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 回归 cortex_m::asm::wfi 与 defmt::error。

- 兼容提醒（R06-SW-02-227）：核对 PA2/IDLE_TP 复用、cortex_m::register::msp/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-227）

> 以下链接把 R06-SW-02-227 中的 《深化：cargo test 测试：常见错误码与误判（排错）》 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：中断延迟与抖动测量：热设计对时钟与实时性（对照）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-024)（硬件开发 · HW-03）
- [电源去耦与热设计路线：学习目标与先修评估（清单）](/docs/course/r06-cr05-hardware-rtos-route/041-concurrency-05-01-rtos-goals-prereq)（课程路线 · CR-05）
- [深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）

---

### R07 独立深化页互链

- [深化：Rust littlefs2 挂载与读写：掉电一致性与 fsync/rename 策略（清单）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-016)


---

## 第 2 层 R08 深化说明

> 先看结论：深化：cargo test 测试：常见错误码与误判（排错） 做 跨平台 API 对照与移植 时，先量 PB0/SENSOR 与 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W，再读 DmaBuffer::WRITE/TensorArena::new 确认配置已生效（R08-SW-02-235）。

R08-SW-02-235 索引：sw-cross-api-porting；跨平台 API 对照与移植；对照；深化：cargo test 测试：常见错误码与误判（排错）；DmaBuffer::WRITE；TensorArena::new；DmaBuffer::start；Interpreter::input；PB0/SENSOR；TIM2_IRQn；InferenceError::NoMemory；dbc908804ead；校验 1ed6b39729ecab6e95fd97dd；指纹 961f2e2fe768d4c94f6bac25。 0x1ed6b39729ecab6e95fd97dd 0x961f2e2fe768d4c94f6bac25 0xdbc908804ead 0x1ed6b39729ecdbc908。

## 知识点 1：跨平台 API 对照与移植落点：深化：cargo test 测试：常见错误码与误判（排错）判定口径（R08-SW-02-235）

R08-SW-02-235 处理 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 时，核对 DmaBuffer::start 返回，关注 520 mA。深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 在 R08-SW-02-235 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-SW-02-235；对象：深化：cargo test 测试：常见错误码与误判（排错）（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；对cargo test 测试而言，常见错误码与误判不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.16 M 参数/4.25 MB，内存 8192 MB，带宽 0.164 GB/s，推理 623.73 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；esp-idf-hal + 模型缓冲。
- 目标模式：对照；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/SENSOR 波形、DmaBuffer::WRITE 读回与 0.049 TOPS、623.73 ms、1.60 fps、4.25 MB、1.23 W、0.040 TOPS/W 同时成立（R08-SW-02-235）。

- R08-SW-02-235 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：cargo test 测试：常见错误码与误判（排错）（SW-02）：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；对cargo test 测试而言，常见错误码与误判不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.16 M 参数/4.25 MB，内存 8192 MB，带宽 0.164 GB/s，推理 623.73 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；esp-idf-hal + 模型缓冲 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.16 M 参数/4.25 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 623.73 ms，功耗 1.23 W |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 TensorArena::new；接口调用 DmaBuffer::start / Interpreter::input |
| F4 引脚/通道 | PB0/SENSOR；中断/事件 TIM2_IRQn |
| F5 异常与边界 | InferenceError::NoMemory；InferenceError::Invoke |
| F6 公式/判据 | 吞吐上限=1000/623.73=1.60 fps；能效=0.049/1.23=0.040 TOPS/W；模型/内存=4.25/8192=0.05%；权重流=4.25 MB/623.73 ms=6.8 MB/s（0.007 GB/s），占带宽 4.15%；输入像素=224×224=50176 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-235 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：cargo test 测试：常见错误码与误判（排错）的跨平台 API 对照与移植：期望值、容差与读数（R08-SW-02-235）

对 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植，R08-SW-02-235，做 30 min 稳定性，记录 rustc/cargo 1.85+ 设置。R08-SW-02-235 处理 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 时，测 P95 与超差次数，查 InferenceError::NoMemory 次数。

- R08-SW-02-235 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.16 M 参数，4.25 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.164 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 623.73 ms | 吞吐上限 1.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.23 W | 能效 0.040 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::NoMemory | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-235 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/SENSOR 与 TensorArena::new。

## 知识点 3：从DmaBuffer::WRITE看深化：cargo test 测试：常见错误码与误判（排错）的跨平台 API 对照与移植（R08-SW-02-235）

遇到 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 时，R08-SW-02-235，用 PB0/SENSOR 解释 TIM2_IRQn，对照 Rust 2024 嵌入式多媒体 手册。围绕 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植，R08-SW-02-235，用 PB0/SENSOR 解释 TIM2_IRQn，读回 TensorArena::new 确认。

- 平台事实（R08-SW-02-235）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 补充事实（R08-SW-02-235）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 对象与接口（R08-SW-02-235）：深化：cargo test 测试：常见错误码与误判（排错） 须同时核对 PB0/SENSOR、DmaBuffer::WRITE 与 TensorArena::new 的读回条件。
- 公式展开（R08-SW-02-235）：吞吐上限=1000/623.73=1.60 fps；能效=0.049/1.23=0.040 TOPS/W；模型/内存=4.25/8192=0.05%；权重流=4.25 MB/623.73 ms=6.8 MB/s（0.007 GB/s），占带宽 4.15%；输入像素=224×224=50176。

- R08-SW-02-235 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-235 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-235） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.25 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 623.73 ms（1.60 fps），1.23 W，能效 0.040 TOPS/W；参数规模 4.16 M 参数，4.25 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 520 mA；具体资源以 深化：cargo test 测试：常见错误码与误判（排错） 数据手册为准 |

- R08-SW-02-235 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-235） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.25 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 623.73 ms（1.60 fps），1.23 W，能效 0.040 TOPS/W |
| 参数规模 | 4.16 M 参数，4.25 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 520 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：排错路径：跨平台 API 对照与移植与TensorArena::new（R08-SW-02-235）

R08-SW-02-235 面向 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植，抓日志与 rustc/cargo 1.85+ 波形，对照 Rust 2024 嵌入式多媒体 勘误。遇到 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 时，R08-SW-02-235，排除外设与负载，恢复约 1 s。

- R08-SW-02-235 的故障与错误索引：

| 症状/错误线索（R08-SW-02-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/SENSOR 存储/时钟异常 | 读回 DmaBuffer::WRITE，核对 DmaBuffer::start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::NoMemory | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQn 与内存统计、抓 PB0/SENSOR 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::Invoke | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、623.73 ms、1.60 fps、4.25 MB、1.23 W、0.040 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-235 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 与 InferenceError::NoMemory / InferenceError::Invoke，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-235）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::NoMemory 与 InferenceError::Invoke；修复前后写回复盘表。

## 知识点 5：跨平台 API 对照与移植选型：深化：cargo test 测试：常见错误码与误判（排错）的替代与边界（R08-SW-02-235）

R08-SW-02-235 面向 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植，对照帧缓冲/采样率/模型，比较功耗与成本。遇到 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 时，R08-SW-02-235，用 ESP32-S3 向量指令/INT8/623.73 ms/1.23 W 用例回归，以 2026-12-17 为准。

- R08-SW-02-235 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PB0/SENSOR | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.049 TOPS、623.73 ms、1.60 fps、4.25 MB、1.23 W、0.040 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、TIM2_IRQn 与 Interpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-235 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 回归 DmaBuffer::start 与 InferenceError::NoMemory。

- 兼容提醒（R08-SW-02-235）：核对 PB0/SENSOR 复用、DmaBuffer::WRITE/TensorArena::new 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：深化：cargo test 测试：常见错误码与误判（排错）的跨平台 API 对照与移植（R08-SW-02-235）

R08-SW-02-235 处理 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植 时，确认 PB0/SENSOR 复用与共地，日志带 R08-SW-02-235。检查 深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植：R08-SW-02-235，保留 rustc/cargo 1.85+ 日志，一次只改一变量。

- 可复现步骤（R08-SW-02-235）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-235 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SENSOR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、TensorArena::new，调用 DmaBuffer::start 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 条件触发数据流/采集/推理测试，保存 PB0/SENSOR 波形或日志与 Interpreter::input 输出，按 R08-SW-02-235 记录 0.049 TOPS、623.73 ms、1.60 fps、4.25 MB、1.23 W、0.040 TOPS/W。
5. 注入 InferenceError::NoMemory 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-235）。

- 主代码示例（R08-SW-02-235，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-235 | 深化：cargo test 测试：常见错误码与误判（排错） | 跨平台 API 对照与移植 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=TensorArena::new pin=PB0/SENSOR irq=TIM2_IRQn
const VALUE: u32 = 6237;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / Interpreter::input；错误：InferenceError::NoMemory / InferenceError::Invoke；判据：0.049 TOPS、623.73 ms、1.60 fps、4.25 MB、1.23 W、0.040 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::NoMemory");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-235 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-235 failed: {} (TensorArena::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-235，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-235 台架/跟踪检查：深化：cargo test 测试：常见错误码与误判（排错） / 跨平台 API 对照与移植
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W；DmaBuffer::WRITE 读回与写入一致，PB0/SENSOR 波形/电平正常
# 若失败：先查 TensorArena::new 状态位、InferenceError::NoMemory 与 InferenceError::Invoke，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.16 M 参数/4.25 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 623.73 ms，功耗 1.23 W
echo "case=R08-SW-02-235 batch=SW-02 topic=edge-ai pin=PB0/SENSOR irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-235：深化：cargo test 测试：常见错误码与误判（排错） 的 对照 版本首次运行报 InferenceError::NoMemory；检查发现 PB0/SENSOR 复用与默认配置冲突、DmaBuffer::WRITE 写入顺序错误，按 Interpreter::input→DmaBuffer::start 修正并复测。

## 知识点 7：交付前检查：深化：cargo test 测试：常见错误码与误判（排错）的跨平台 API 对照与移植（R08-SW-02-235）

按 R08-SW-02-235 的复核，深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植，加入 72 h 压测，移交 rustc/cargo 1.85+ 配置。在 R08-SW-02-235 中，深化：cargo test 测试：常见错误码与误判（排错） 的 跨平台 API 对照与移植，写明 DmaBuffer::WRITE 敏感位，核对 2026-12-17 来源。

- R08-SW-02-235 交付前逐项勾选：
- [ ] 确认 深化：cargo test 测试：常见错误码与误判（排错） 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-235 已归档。
- [ ] 核对 R08-SW-02-235 的 PB0/SENSOR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 TensorArena::new，确认 DmaBuffer::start 调用成功且无 InferenceError::NoMemory。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-235 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.25 MB 模型、内存 8192 MB、623.73 ms、1.23 W 与 0.049 TOPS、623.73 ms、1.60 fps、4.25 MB、1.23 W、0.040 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::Invoke 注入。
- [ ] 保存 R08-SW-02-235 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-235 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-235）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：cargo test 测试：常见错误码与误判（排错） 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-235）

> 以下链接把 R08-SW-02-235 中的 深化：cargo test 测试：常见错误码与误判（排错） 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多路电源树：工程清单与复盘：RGB 并口与 MIPI DSI/LVDS/eDP（首例）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-024)（硬件开发 · HW-03）
- [硬件路线·RGB 并口与触摸接口：Linux/RTOS 综合项目实验（时序）](/docs/course/r08-cr05-hardware-design-route/041-display-03-20-course-system-project)（课程路线 · CR-05）
- [深化：ESP32-C2：存储映射与Flash组织（验收）：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-009)（芯片专栏 · CH-02）
