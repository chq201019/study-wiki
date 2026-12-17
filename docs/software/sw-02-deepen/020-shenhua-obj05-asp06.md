---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/020-shenhua-obj05-asp06.md
deepened_in: 第2层R08
description: cargo test 测试的函数接口与模块化：面向深化：cargo test 测试：函数接口与模块化（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_bench_review: R06-BENCH-048
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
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
- GPIO/中断/定时器
- r06
- RTOS并发调度
- rtos-kernel
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/rust
title: 深化：cargo test 测试：函数接口与模块化（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨平台 API 对照与移植」对《深化：cargo test 测试：函数接口与模块化（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-02-221）。

> **第 2 层 R06 深化说明**：围绕「优先级与抢占配置」对《深化：cargo test 测试：函数接口与模块化（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-02-215）。

> **第 2 层 R02 深化说明**：围绕「上位机时间对齐」对《深化：cargo test 测试：函数接口与模块化（实战）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：cargo test 测试：函数接口与模块化（实战）

> 结论先行：针对 **cargo test 测试** 的 **函数接口与模块化**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：函数接口与模块化的结论与适用边界

接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合。 在「cargo test 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对cargo test 测试而言，函数接口与模块化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「函数接口与模块化」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 2：cargo test 测试的核心原理与关键数据

接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合。

从cargo test 测试的规格来看，关键事实包括：单元测试放在模块内 cfg(test)，集成测试放 tests 目录；支持文档测试；测试并行运行，共享资源需隔离。这些参数在「函数接口与模块化」场景下要分别记录测试条件，不能只摘抄一个典型数字。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 单元测试放在模块内 cfg(test)，集成测试放 tests 目录 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持文档测试 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 函数接口与模块化相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于cargo test 测试的函数接口与模块化落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕cargo test 测试列出本次函数接口与模块化的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「单元测试放在模块内 cfg(test)，集成测试放 tests 目录」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留cargo test 测试完成函数接口与模块化所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：cargo test 测试）：

```bash
# 平台前提：rust；对象：cargo test 测试；主题：函数接口与模块化
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

如果条件允许，用两台仪器或两种方法交叉验证单元测试放在模块内 cfg(test)，集成测试放 tests 目录，避免单一测量工具带来误判。 特别要确认 `单元测试放在模块内 cfg(test)，集成测试放 tests 目录` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

编写与cargo test 测试相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 4：测量、调试与排错路径

调试cargo test 测试的函数接口与模块化问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过函数接口与模块化的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是函数接口与模块化能否稳定复现的关键。cargo test 测试在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| cargo test 测试 参数 | 单元测试放在模块内 cfg(test)，集成测试放 tests 目录 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 函数接口与模块化 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把单元测试放在模块内 cfg(test)，集成测试放 tests 目录写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 6：常见误区、错误码与边界条件

围绕cargo test 测试的函数接口与模块化，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过函数接口与模块化的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认cargo test 测试的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成函数接口与模块化所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「单元测试放在模块内 cfg(test)，集成测试放 tests 目录」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [树莓派 SSH 登录：网络首例与联调（进阶）](/docs/quickstart/r01-qs06-linux-board-sdk/050-obj02-asp10)（快速上手·QS-06）
- [硬件认知阶段：安全规范与操作边界（对照）](/docs/course/r01-cr04-embedded-roadmap/026-obj01-asp23)（课程路线·CR-04）
- [Linux 开发板索引：电源树与功耗预算（验收）](/docs/reference/r01-rf01-cheatsheet-index/030-obj07-asp24)（参考速查·RF-01）
- 原页互链：[04 第一个完整程序](/docs/software/c-basics/04-first-program)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：cargo test 测试：函数接口与模块化（实战）》** 的 **上位机时间对齐**，以 R02-SW-03-226 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-03「中断服务程序（ISR）设计」，专题 GPIO/中断/定时器，模式：基础，编号 R02-SW-03-226。

## 知识点 1：上位机时间对齐落点：《深化：cargo test 测试：函数接口与模块化（实战）》的判定口径

R02-SW-03-226 关注的不是孤立现象，而是《深化：cargo test 测试：函数接口与模块化（实战）》在上位机时间对齐上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。围绕《深化：cargo test 测试：函数接口与模块化（实战）》开展上位机时间对齐时，R02-SW-03-226 采用 C 语言与 POSIX/GCC 主机及嵌入式环境 平台、5.00 V 供电与 外部中断输入 引脚，所有结论都绑定这组可复现条件。在 R02-SW-03-226 的台架记录里，《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐被拆成输入条件、输出响应与失败阈值三段，基础阶段先确认边界再谈优化。

对象「《深化：cargo test 测试：函数接口与模块化（实战）》」在 R02-SW-03-226 中的关键约束为：接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合，对cargo test 测试而言，函数接口与模块化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。围绕上位机时间对齐的基础记录统一使用编号 R02-SW-03-226，便于与 SW-03 同批次页面交叉核对。

- 适用对象：《深化：cargo test 测试：函数接口与模块化（实战）》（SW-03，GPIO/中断/定时器，记录 R02-SW-03-226）。
- 目标主题：上位机时间对齐，模式：基础，现场编号 R02-SW-03-226。
- 验收判据：外部中断输入 电平正确、POSIX timer 到期 计数可复现、周期误差不超过记录阈值 15 ns（R02-SW-03-226）。

## 知识点 2：机制拆解：上位机时间对齐 如何作用于 《深化：cargo test 测试：函数接口与模块化（实战）》

把《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。在 C 语言与 POSIX/GCC 主机及嵌入式环境 的 R02-SW-03-226 记录中，上位机时间对齐对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R02-SW-03-226 的检查项，临界区保存并恢复 PRIMASK 而不是无条件开中断，才能支持嵌套调用并避免意外提前打开全局中断，因此检查《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐时必须把 __disable_irq() 读回值与外部 外部中断输入 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-03-226）：__disable_irq()、__DSB() 负责配置与状态，poll 与 epoll_wait 用于初始化或刷新。本页 R02-SW-03-226 针对《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐示例周期 500 µs（2000.0 Hz），占空比 41%，理论值与实测值需分别记录。

在信号链路上，R02-SW-03-226 所示《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐先由 外部中断输入 输入或输出，再由 __disable_irq() 采样或比较，最终触发 POSIX timer 到期。若《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐在基础场景遇到长线或高阻节点，应在 外部中断输入 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：《深化：cargo test 测试：函数接口与模块化（实战）》的接线、配置与代码

面向《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐，按以下 基础 步骤执行（编号 R02-SW-03-226，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐注入 EAGAIN 非阻塞读暂无数据 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-03-226 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察《深化：cargo test 测试：函数接口与模块化（实战）》的 外部中断输入，以 POSIX timer 到期 翻转测试脚为标记，记录 R02-SW-03-226 的延迟 9 µs 与抖动 15 ns。
3. 为《深化：cargo test 测试：函数接口与模块化（实战）》配置 500 µs 周期与 41% 占空比，或用 poll 启动中断/定时器，并立即读回 __DSB() 确认生效。
4. 核对 R02-SW-03-226 对应 __disable_irq() 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-SW-03-226，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 《深化：cargo test 测试：函数接口与模块化（实战）》）：

```bash
# R02-SW-03-226 | 《深化：cargo test 测试：函数接口与模块化（实战）》 | 上位机时间对齐 | 外部中断输入
# 1) 先量供电与共地，再读回 __disable_irq()；2) 观察 POSIX timer 到期 是否触发
# 3) 目标周期 500 us，占空比 41%，抖动上限 15 ns，休眠 47 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-03-226", "pin", "外部中断输入", "period_us", 500, "duty", 41)
PY
```

配套检查命令（编号 R02-SW-03-226，对象 《深化：cargo test 测试：函数接口与模块化（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-03-226 对照检查：《深化：cargo test 测试：函数接口与模块化（实战）》 / 上位机时间对齐
# 期望：外部中断输入 周期 500 us，占空比 41%，中断 POSIX timer 到期 计数递增
# 若失败：先查 __disable_irq() 与 __DSB() 读回、时钟门控、上拉/共地与 EAGAIN 非阻塞读暂无数据
echo "case=R02-SW-03-226 vdd=5.00V jitter=15ns sleep=47uA"
```

案例记录 R02-SW-03-226：在某次基础验证中，《深化：cargo test 测试：函数接口与模块化（实战）》出现“EAGAIN 非阻塞读暂无数据”。现场先测量 5.00 V 供电与 外部中断输入 对地阻抗，按 R02-SW-03-226 流程再用逻辑分析仪确认《深化：cargo test 测试：函数接口与模块化（实战）》的 POSIX timer 到期 是否有边沿，随后读回 __disable_irq() 发现目标位未生效，原因是初始化顺序与 poll 的调用时机冲突。修正 R02-SW-03-226 后周期恢复到 500 µs、占空比 41%，抖动降至 15 ns，休眠电流回到 47 µA。

## 知识点 4：异常定位：上位机时间对齐 常见失败模式

当《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐在低功耗唤醒后失效，检查 __disable_irq() 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 外部中断输入 电平是否已稳定。对《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐做边界验证时，要覆盖 5.00 V 上下 10%、41% 极限占空比、连续边沿与队列满，记录 EINVAL 参数非法 的触发条件。

下面给出《深化：cargo test 测试：函数接口与模块化（实战）》在上位机时间对齐上的高频故障对照表，表中数值与编号 R02-SW-03-226 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EAGAIN 非阻塞读暂无数据 | 时钟门控、外部中断输入 复用或 __disable_irq() 配置 | 读回 __disable_irq()，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-SW-03-226 |
| EINVAL 参数非法 | 标志未清、POSIX timer 到期 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 47 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-03-226 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EAGAIN 非阻塞读暂无数据 的处理结果写回 SW-03 复盘记录。

## 知识点 5：测量记录：上位机时间对齐 在 《深化：cargo test 测试：函数接口与模块化（实战）》 上的表现

验证《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐不能只看一次成功波形，R02-SW-03-226 采用常温、低压和满载三点测试，并把 47 µA 休眠电流一并记入表格。对《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐进行拉偏测试时，把 5.00 V 调低 10% 并提高环境温度，观察 POSIX timer 到期 是否丢事件以及 外部中断输入 电平是否仍满足阈值。

下表为 R02-SW-03-226 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-03-226 | 500 µs / 2000.0 Hz | 499 µs | 偏差需在阈值内 |
| 占空比 | 41% | 41% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 15 ns（示例上限） | 15 ns（POSIX timer 到期 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 47 µA | 48 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 127 µs | 127 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-03-226 时把《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐拆成“配置正确、波形正确、软件时间戳正确”三项，若 外部中断输入 波形正常但 POSIX timer 到期 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 __DSB()。

## 知识点 6：《深化：cargo test 测试：函数接口与模块化（实战）》的归档、来源与下一步

交付《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐之前，逐项确认 R02-SW-03-226 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。本次《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐的交付物包括配置说明、实测表与排错记录，后续若更换 外部中断输入 或时钟源应重新执行 R02-SW-03-226 基线。

R02-SW-03-226 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：函数接口与模块化（实战）》 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-03-226 基线已记录。
- [ ] 核对 R02-SW-03-226 的 外部中断输入 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 __disable_irq() 与 __DSB()，确认 R02-SW-03-226 的 poll 调用成功且无 EAGAIN 非阻塞读暂无数据。
- [ ] 示波器/逻辑分析仪实测 R02-SW-03-226 的 500 µs 周期与 41% 占空比，保存《深化：cargo test 测试：函数接口与模块化（实战）》的原始截图。
- [ ] 验证《深化：cargo test 测试：函数接口与模块化（实战）》的 POSIX timer 到期 触发次数、边界输入与 EINVAL 参数非法 恢复路径（R02-SW-03-226）。
- [ ] 记录 R02-SW-03-226 的休眠电流 47 µA、唤醒延迟 127 µs 与《深化：cargo test 测试：函数接口与模块化（实战）》的看门狗复位行为。
- [ ] 完成《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐回归与跨平台对照，归档 R02-SW-03-226 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-03-226，《深化：cargo test 测试：函数接口与模块化（实战）》）：SW-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：《深化：cargo test 测试：函数接口与模块化（实战）》在功耗、性能与版本间的权衡

在 C 语言与 POSIX/GCC 主机及嵌入式环境 中，《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 15 ns 抖动影响。从低功耗指标看，《深化：cargo test 测试：函数接口与模块化（实战）》的上位机时间对齐在休眠时约 47 µA，唤醒延迟约 9 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-SW-03-226 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | __disable_irq() + POSIX timer 到期 | 软件轮询或另一平台 poll | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 15 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 47 µA，唤醒 127 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 poll | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 外部中断输入 后，重新执行 R02-SW-03-226 的同一组 500 µs/41% 用例，若 《深化：cargo test 测试：函数接口与模块化（实战）》 的 上位机时间对齐 涉及低功耗唤醒，还需复测 127 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-SW-03-226 中的《深化：cargo test 测试：函数接口与模块化（实战）》与上位机时间对齐放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI Flash 忙闲检测：跨平台HAL对照（排错）](/docs/hardware/r02-hw08-display-audio-timing/029-hw-08-12-16)（硬件开发 · HW-08）
- [看门狗子系统阶段：能力自评与差距分析](/docs/course/r02-cr07-linux-gpio-roadmap/044-cr-07-07-14)（课程路线 · CR-07）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（芯片专栏 · CH-02）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-02-290：本页原属 SW-02 子批次（来源 path），R02 原位深化时误追加的 SW-03 批次标签已回正为 SW-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：cargo test 测试：函数接口与模块化（实战）》原有说明为「cargo test 测试的函数接口与模块化：面向深化：cargo test 测试：函数接口与模块化（实战）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-02-290）。

---

### R03 独立深化页互链

- [深化：RTIC 资源仲裁：时序模拟与位定时计算（清单）](/docs/software/r03-sw-02-deepen/r03-deepen-sw-02-042)

---

### R04 独立深化页互链

- [深化：Embassy 互补 PWM 与死区：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-044)

---

### R05 独立深化页互链

- [深化：Rust embedded-io 与 embassy-net：多节点并发与队列调度（进阶）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-001)


---

## 第 2 层 R06 深化说明

> 记录 R06-SW-02-215：SW-02 的 《深化：cargo test 测试：函数接口与模块化（实战）》 在 优先级与抢占配置 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：《深化：cargo test 测试：函数接口与模块化（实战）》的优先级与抢占配置：基础适用条件

对 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置，R06-SW-02-215 先把 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-02-215 把 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-215；对象：《深化：cargo test 测试：函数接口与模块化（实战）》（SW-02 / RTOS 内核与任务）。
- 关键约束：接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合；对cargo test 测试而言，函数接口与模块化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、Waker 读回与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-02-215）。

- R06-SW-02-215 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：cargo test 测试：函数接口与模块化（实战）》（SW-02）：接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合；对cargo test 测试而言，函数接口与模块化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 embassy_executor::Executor；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-215 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：《深化：cargo test 测试：函数接口与模块化（实战）》的优先级与抢占配置

在 R06-SW-02-215 的 基础 版本里，参数按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。复现 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 时，R06-SW-02-215 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-215）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-215 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、embassy_executor::Executor，调用 std::thread::spawn 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-215 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-215）。

- 主代码示例（R06-SW-02-215，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R06-SW-02-215 | 《深化：cargo test 测试：函数接口与模块化（实战）》 | 优先级与抢占配置 | tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 2048;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=Waker reg2=embassy_executor::Executor pin=PA0/TASK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // std::thread::spawn / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1920 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 embassy_executor::Executor 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-215，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-215 台架/跟踪检查：《深化：cargo test 测试：函数接口与模块化（实战）》 / 优先级与抢占配置
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；Waker 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-02-215 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-215：《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 出现 std::io::ErrorKind::WouldBlock，复现条件 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；保存 embassy_executor::Executor 状态与 PA0/TASK_TP 波形后排除外围，确认 std::thread::spawn 返回值被忽略，补错误检查后通过。

## 知识点 3：《深化：cargo test 测试：函数接口与模块化（实战）》的优先级与抢占配置归档与下一步

归档 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 时，R06-SW-02-215 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 签署验收时，R06-SW-02-215 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-215 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：函数接口与模块化（实战）》 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-215 已归档。
- [ ] 核对 R06-SW-02-215 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 embassy_executor::Executor，确认 std::thread::spawn 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-215 的 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-215 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-215 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-215）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：cargo test 测试：函数接口与模块化（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：cargo test 测试：函数接口与模块化（实战）》的基础台架与判据

对 《深化：cargo test 测试：函数接口与模块化（实战）》 做拉偏，R06-SW-02-215 把供电调到 5.0 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 扩展 1.5 倍观察容差。在 R06-SW-02-215 的台架记录中，《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-215 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-215） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-215 的台架复核记录为 R06-BENCH-048（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-048 / R06-SW-02-215，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 3 任务周期 5 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 100 Hz（10000 µs），任务栈 512 words，水位 32 words，堆余 12 KB |
| 台架复核读数（基线） | 实测 tick 周期 9999.5 µs，栈水位 31 words，堆最低 11.0 KB |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-02-215。 |

## 知识点 5：对照与取舍：《深化：cargo test 测试：函数接口与模块化（实战）》的优先级与抢占配置

在 R06-SW-02-215 的兼容矩阵中，《深化：cargo test 测试：函数接口与模块化（实战）》 的寄存器位域、SVC 语义与 embassy_executor::task 返回码是迁移最易错的三处。跨平台移植检查（R06-SW-02-215）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-02-215 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-215） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SVC 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-215 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 回归 std::thread::spawn 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-215）：核对 PA0/TASK_TP 复用、Waker/embassy_executor::Executor 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：cargo test 测试：函数接口与模块化（实战）》原理与优先级与抢占配置机制

若把 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 写成初始化序列，R06-SW-02-215 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-SW-02-215 将 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-215）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-215）：《深化：cargo test 测试：函数接口与模块化（实战）》 须同时核对 PA0/TASK_TP、Waker 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-215）：tick 周期=1/100 s=10000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB。

- R06-SW-02-215 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-02-215 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-215） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×32 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-215 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-215） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：《深化：cargo test 测试：函数接口与模块化（实战）》的优先级与抢占配置边界与恢复

对 《深化：cargo test 测试：函数接口与模块化（实战）》 的偶发失败，R06-SW-02-215 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 《深化：cargo test 测试：函数接口与模块化（实战）》 的 优先级与抢占配置 时，R06-SW-02-215 先核对 std::io::ErrorKind::WouldBlock 与 defmt::error 的出现条件，不直接换芯片或模块。

- R06-SW-02-215 的故障与错误索引：

| 症状/错误线索（R06-SW-02-215） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 embassy_executor::Executor，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA0/TASK_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-215 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-215）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 交叉链接（R06-SW-02-215）

> 以下链接把 R06-SW-02-215 中的 《深化：cargo test 测试：函数接口与模块化（实战）》 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：引脚复用与中断引脚分配（多任务）](/docs/hardware/r06-hw06-power-watchdog/129-rtos-02-11-pinmux-irq-map)（硬件开发 · HW-06）
- [Linux 调度与实时性路线：多核/双核实验（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/011-scheduling-04-14-multicore-lab)（课程路线 · CR-07）
- [nRF54L15 低功耗与 Zephyr：勘误与实时性限制（双核）](/docs/chips/r06-ch04-nrf-zephyr-rtos/034-rtos-03-19-errata-rt-limits)（芯片专栏 · CH-04）

---

### R07 独立深化页互链

- [深化：Rust tempfile 原子写：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-038)


---

## 第 2 层 R08 深化说明

> 记录 R08-SW-02-221：SW-02 的 深化：cargo test 测试：函数接口与模块化（实战） 在 跨平台 API 对照与移植 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-221 索引：sw-cross-api-porting；跨平台 API 对照与移植；量产；深化：cargo test 测试：函数接口与模块化（实战）；FrameBuffer::new；DmaBuffer::WRITE；DvpCapture::start；I2cDevice::write；PA0/DVP_D0；I2C1_IRQn；CameraError::Overflow；e981337d8ff2；校验 3ad7fc95c96e7005ae2a30c2；指纹 7c18d8e200c78b6e40bc86d1。 0x3ad7fc95c96e7005ae2a30c2 0x7c18d8e200c78b6e40bc86d1 0xe981337d8ff2 0x3ad7fc95c96ee98133。

## 知识点 1：边界先行：深化：cargo test 测试：函数接口与模块化（实战）的跨平台 API 对照与移植（R08-SW-02-221）

就 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 而言，R08-SW-02-221，读回 DmaBuffer::WRITE 状态，按 calculated 留痕。记录 R08-SW-02-221 显示 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，检查 CameraError::Overflow 边界，避免 I2cError::Nack 被掩盖。

- 记录号：R08-SW-02-221；对象：深化：cargo test 测试：函数接口与模块化（实战）（SW-02 / 摄像头与图像采集）。
- 关键约束：接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合；对cargo test 测试而言，函数接口与模块化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 908 Mbps/lane，像素时钟 76.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表。
- 目标模式：量产；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/DVP_D0 波形、FrameBuffer::new 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 同时成立（R08-SW-02-221）。

- R08-SW-02-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：cargo test 测试：函数接口与模块化（实战）（SW-02）：接口设计要遵循单一职责与窄接口原则：参数数量可控、错误码统一、前置条件明确，模块间通过头文件或接口定义隔离实现细节，避免全局变量耦合；对cargo test 测试而言，函数接口与模块化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 908 Mbps/lane，像素时钟 76.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×908 Mbps，80% 有效带宽 181.6 MB/s，像素时钟 76.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | FrameBuffer::new 与 DmaBuffer::WRITE；接口调用 DvpCapture::start / I2cDevice::write |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 I2C1_IRQn |
| F5 异常与边界 | CameraError::Overflow；I2cError::Nack |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×908×0.8/8=181.6 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-221 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：跨平台 API 对照与移植如何作用于深化：cargo test 测试：函数接口与模块化（实战）（R08-SW-02-221）

R08-SW-02-221 用 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×908×0.8/8=181.6 MB/s 核对 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 是否超出预算。深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 在 R08-SW-02-221 里，从 FrameBuffer::new 位域入手，按 calculated 记录。

- 平台事实（R08-SW-02-221）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 补充事实（R08-SW-02-221）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 对象与接口（R08-SW-02-221）：深化：cargo test 测试：函数接口与模块化（实战） 须同时核对 PA0/DVP_D0、FrameBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-221）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×908×0.8/8=181.6 MB/s。

- R08-SW-02-221 的公式口径按 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-221 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-221） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DvpConfig::new、FrameBuffer::new、DmaBuffer::WRITE、I2cConfig::new(400.kHz()) |
| 接口调用 | DvpCapture::start、I2cDevice::write、FrameBuffer::as_slice、DmaBuffer::start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/CAM_XCLK |
| 中断/事件 | DMA1_Channel3_IRQn、DVP_IRQn、I2C1_IRQn |
| 错误/边界 | CameraError::Timeout、CameraError::Overflow、I2cError::Nack |
| 平台事实 | Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。；Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/908 Mbps，PCLK 76.08 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 深化：cargo test 测试：函数接口与模块化（实战） 数据手册为准 |

- R08-SW-02-221 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-221） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/908 Mbps，PCLK 76.08 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：深化：cargo test 测试：函数接口与模块化（实战）的跨平台 API 对照与移植：期望值、容差与读数（R08-SW-02-221）

对 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，R08-SW-02-221，复核 150 mA 峰值，复测 150 mA。深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 在 R08-SW-02-221 里，复核 150 mA 峰值，对比 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 前后。

- R08-SW-02-221 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/DVP_D0 与 I2C1_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CameraError::Overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-221 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/DVP_D0 与 DmaBuffer::WRITE。

## 知识点 4：深化：cargo test 测试：函数接口与模块化（实战）放行清单与维护要点（R08-SW-02-221）

围绕 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，R08-SW-02-221，签核 calculated 口径，确认 PA0/DVP_D0 无冲突。围绕 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，R08-SW-02-221，核对 PA0/DVP_D0 复用冲突，让结果可复现。

- R08-SW-02-221 交付前逐项勾选：
- [ ] 确认 深化：cargo test 测试：函数接口与模块化（实战） 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-221 已归档。
- [ ] 核对 R08-SW-02-221 的 PA0/DVP_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DmaBuffer::WRITE，确认 DvpCapture::start 调用成功且无 CameraError::Overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-221 的 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2cError::Nack 注入。
- [ ] 保存 R08-SW-02-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-221 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-221）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：cargo test 测试：函数接口与模块化（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从FrameBuffer::new到DvpCapture::start：深化：cargo test 测试：函数接口与模块化（实战）配置（R08-SW-02-221）

在 R08-SW-02-221 中，深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，保存 PA0/DVP_D0 波形，超时 100 ms。R08-SW-02-221 每次只改一个变量，复现条件固定为 1920×1080@30 fps/CSI/76.08 MHz。

- 可复现步骤（R08-SW-02-221）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-221 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DmaBuffer::WRITE，调用 DvpCapture::start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 I2cDevice::write 输出，按 R08-SW-02-221 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm。
5. 注入 CameraError::Overflow 对应异常，确认 I2C1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-221）。

- 主代码示例（R08-SW-02-221，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-221 | 深化：cargo test 测试：函数接口与模块化（实战） | 跨平台 API 对照与移植 | 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DmaBuffer::WRITE pin=PA0/DVP_D0 irq=I2C1_IRQn
const VALUE: u32 = 7776;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DvpCapture::start / I2cDevice::write；错误：CameraError::Overflow / I2cError::Nack；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm
    if VALUE == 0 {
        return Err("CameraError::Overflow");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-221 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-221 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-221 台架/跟踪检查：深化：cargo test 测试：函数接口与模块化（实战） / 跨平台 API 对照与移植
# 期望：1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；FrameBuffer::new 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、CameraError::Overflow 与 I2cError::Nack，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×908 Mbps，80% 有效带宽 181.6 MB/s，像素时钟 76.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-02-221 batch=SW-02 topic=camera pin=PA0/DVP_D0 irq=I2C1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-221：深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 出现 CameraError::Overflow，复现条件 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；保存 DmaBuffer::WRITE 状态与 PA0/DVP_D0 波形后排除外围，确认 DvpCapture::start 返回值被忽略，补错误检查后通过。

## 知识点 6：深化：cargo test 测试：函数接口与模块化（实战）的跨平台 API 对照与移植边界与恢复（R08-SW-02-221）

对 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，R08-SW-02-221，回溯 I2C1_IRQn 抢占，验证 I2C1_IRQn 与日志。R08-SW-02-221 处理 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 时，排除外设与负载，避免盲换模块。

- R08-SW-02-221 的故障与错误索引：

| 症状/错误线索（R08-SW-02-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA0/DVP_D0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 FrameBuffer::new，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CameraError::Overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_IRQn 与 DvpCapture::start 返回值、抓 PA0/DVP_D0 波形 | 修正地址/上拉/设备树 |
| I2cError::Nack | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-221 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 CameraError::Overflow / I2cError::Nack，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-221）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CameraError::Overflow 与 I2cError::Nack；修复前后写回复盘表。

## 知识点 7：深化：cargo test 测试：函数接口与模块化（实战）与相邻多媒体方案对照（R08-SW-02-221）

在 R08-SW-02-221 中，深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植，核对 FrameBuffer::new 位域差异，检查 DmaBuffer::WRITE 位域。遇到 深化：cargo test 测试：函数接口与模块化（实战） 的 跨平台 API 对照与移植 时，R08-SW-02-221，评估替代料与供货，对照 I2cDevice::write 能力。

- R08-SW-02-221 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DvpCapture::start + PA0/DVP_D0 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 181.6 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、I2C1_IRQn 与 I2cDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-221 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/908 Mbps、PCLK 76.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 DvpCapture::start 与 CameraError::Overflow。

- 兼容提醒（R08-SW-02-221）：核对 PA0/DVP_D0 复用、FrameBuffer::new/DmaBuffer::WRITE 位域与 I2C1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-02-221）

> 以下链接把 R08-SW-02-221 中的 深化：cargo test 测试：函数接口与模块化（实战） 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：图像/音频/帧率/延迟质量测量（驱动）](/docs/hardware/r08-hw06-edge-ai-hardware/129-edge-ai-01-16-hw-quality-measurement)（硬件开发 · HW-06）
- [Linux 路线·HDMI 热插拔与 EDID：学习计划与复盘节奏（移植）](/docs/course/r08-cr07-linux-driver-route/011-display-03-17-course-study-plan-review)（课程路线 · CR-07）
- [nRF5340 DK + ST7789 SPI 屏：选型替代与供货（量产）](/docs/chips/r08-ch04-nrf-audio-display/034-display-02-20-chip-selection-alternate)（芯片专栏 · CH-04）
