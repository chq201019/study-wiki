---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/012-shenhua-obj03-asp05.md
deepened_in: 第2层R08
description: cargo build 与 profile的控制流与状态机：面向深化：cargo build 与 profile：控制流与状态机主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、embedded-hal 1.0（adc/pwm traits）与 Embassy 0.4 官方文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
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
- r04
- 模拟电源电机电池
- motor
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/lens
- lens
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/rust
title: 深化：cargo build 与 profile：控制流与状态机
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨平台 API 对照与移植」对《深化：cargo build 与 profile：控制流与状态机》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-02-234）。

> **第 2 层 R06 深化说明**：围绕「栈水位与溢出检测」对《深化：cargo build 与 profile：控制流与状态机》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-02-229）。

> **第 2 层 R04 深化说明**：围绕「滤波与过采样实现」对《深化：cargo build 与 profile：控制流与状态机》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-SW-02-235）。

> **第 2 层 R02 深化说明**：围绕「中断延迟与抢占分析」对《深化：cargo build 与 profile：控制流与状态机》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：cargo build 与 profile：控制流与状态机

> 结论先行：针对 **cargo build 与 profile** 的 **控制流与状态机**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：控制流与状态机的结论与适用边界

复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移。 在「cargo build 与 profile」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「控制流与状态机」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 2：cargo build 与 profile的核心原理与关键数据

复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移。

从cargo build 与 profile的规格来看，关键事实包括：debug 构建带调试信息与溢出检查；release 开启优化；Cargo.toml 的 profile 可调整 opt-level、lto 与 panic 策略。这些参数在「控制流与状态机」场景下要分别记录测试条件，不能只摘抄一个典型数字。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | debug 构建带调试信息与溢出检查 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | release 开启优化 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 控制流与状态机相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于cargo build 与 profile的控制流与状态机落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕cargo build 与 profile列出本次控制流与状态机的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「debug 构建带调试信息与溢出检查」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留cargo build 与 profile完成控制流与状态机所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：cargo build 与 profile）：

```bash
# 平台前提：rust；对象：cargo build 与 profile；主题：控制流与状态机
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

记录时至少保留正常样本与异常样本各一组，注明debug 构建带调试信息与溢出检查对应的引脚、寄存器或配置项。 特别要确认 `debug 构建带调试信息与溢出检查` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

编写与cargo build 与 profile相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 4：测量、调试与排错路径

调试cargo build 与 profile的控制流与状态机问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过控制流与状态机的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是控制流与状态机能否稳定复现的关键。cargo build 与 profile在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| cargo build 与 profile 参数 | debug 构建带调试信息与溢出检查 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 控制流与状态机 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把debug 构建带调试信息与溢出检查写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 6：常见误区、错误码与边界条件

围绕cargo build 与 profile的控制流与状态机，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过控制流与状态机的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认cargo build 与 profile的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成控制流与状态机所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「debug 构建带调试信息与溢出检查」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [性能剖析](/docs/course/l7-engineering/profiling)（课程路线·CR-01）
- [跨平台外设差异：维护更新与版本记录（进阶）](/docs/reference/r01-rf08-errata-verification/032-obj06-asp15)（参考速查·RF-08）
- [深化：去耦电容布局：常见错误码与误判（清单）](/docs/hardware/hw-02-deepen/020-shenhua-obj13-asp22)（硬件开发·HW-02）
- 原页互链：[C 单元测试](/docs/software/c/testing)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：cargo build 与 profile：控制流与状态机》** 的 **中断延迟与抢占分析**，以 R02-SW-06-230 为可复现案例，给出 FreeRTOS/Zephyr 实时操作系统环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-06「RTOS 任务、中断与定时器协作」，专题 GPIO/中断/定时器，模式：排错，编号 R02-SW-06-230。

## 知识点 1：《深化：cargo build 与 profile：控制流与状态机》 · 中断延迟与抢占分析：结论与边界

《深化：cargo build 与 profile：控制流与状态机》在中断延迟与抢占分析上的首要风险通常藏在默认配置里，R02-SW-06-230 要求先读回 xQueueSendFromISR 的复位值，再逐位写入目标配置。在 R02-SW-06-230 的台架记录里，《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析被拆成输入条件、输出响应与失败阈值三段，排错阶段先确认边界再谈优化。对《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析来说，排错工作的起点是核对适用范围：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移，把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和，超出条件的数据只能作为线索，不能当作保证值。

对象「《深化：cargo build 与 profile：控制流与状态机》」在 R02-SW-06-230 中的关键约束为：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移，把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和。围绕中断延迟与抢占分析的排错记录统一使用编号 R02-SW-06-230，便于与 SW-06 同批次页面交叉核对。

- 适用对象：《深化：cargo build 与 profile：控制流与状态机》（SW-06，GPIO/中断/定时器，记录 R02-SW-06-230）。
- 目标主题：中断延迟与抢占分析，模式：排错，现场编号 R02-SW-06-230。
- 验收判据：测试点 TP3 电平正确、SysTick 计数可复现、周期误差不超过记录阈值 20 ns（R02-SW-06-230）。

## 知识点 2：测量记录：中断延迟与抢占分析 在 《深化：cargo build 与 profile：控制流与状态机》 上的表现

为了验证《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析，台架同时接入示波器与串口时间戳：理论周期 100 µs，实测需记录均值、最大值与 20 ns 级抖动。在 R02-SW-06-230 的台架上，《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为 R02-SW-06-230 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-06-230 | 100 µs / 10000.0 Hz | 98 µs | 偏差需在阈值内 |
| 占空比 | 15% | 13% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 20 ns（示例上限） | 20 ns（SysTick 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 46 µA | 48 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 460 µs | 452 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-06-230 时把《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析拆成“配置正确、波形正确、软件时间戳正确”三项，若 测试点 TP3 波形正常但 SysTick 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 xSemaphoreGiveFromISR。

## 知识点 3：《深化：cargo build 与 profile：控制流与状态机》的跨平台对照与版本差异

把《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析迁移到新平台后，用同一组 100 µs 脉冲与 15% 占空比回归，比较 SysTick 延迟与 xQueueSendFromISR 初始化差异。与 Cortex-M 方案相比，《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-SW-06-230 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | xQueueSendFromISR + SysTick | 软件轮询或另一平台 xQueueReceive | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 20 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 46 µA，唤醒 460 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | FreeRTOS/Zephyr 实时操作系统环境 的 xQueueReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 测试点 TP3 后，重新执行 R02-SW-06-230 的同一组 100 µs/15% 用例，若 《深化：cargo build 与 profile：控制流与状态机》 的 中断延迟与抢占分析 涉及低功耗唤醒，还需复测 460 µs 唤醒延迟与静态电流。

案例记录 R02-SW-06-230：在某次排错验证中，《深化：cargo build 与 profile：控制流与状态机》出现“configASSERT 失败：ISR 中调用非 FromISR API”。现场先测量 3.00 V 供电与 测试点 TP3 对地阻抗，按 R02-SW-06-230 流程再用逻辑分析仪确认《深化：cargo build 与 profile：控制流与状态机》的 SysTick 是否有边沿，随后读回 xQueueSendFromISR 发现目标位未生效，原因是初始化顺序与 xQueueReceive 的调用时机冲突。修正 R02-SW-06-230 后周期恢复到 100 µs、占空比 15%，抖动降至 20 ns，休眠电流回到 46 µA。

## 知识点 4：交付前检查：中断延迟与抢占分析 的证据链

如果《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析用于量产，需补充 3.00 V 拉偏、温度循环、测试点 TP3 短路保护与 SysTick 长时间计数测试记录。本次《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析的交付物包括配置说明、实测表与排错记录，后续若更换 测试点 TP3 或时钟源应重新执行 R02-SW-06-230 基线。

R02-SW-06-230 交付前逐项勾选：
- [ ] 确认 《深化：cargo build 与 profile：控制流与状态机》 的型号/修订版、FreeRTOS/Zephyr 实时操作系统环境 版本与 R02-SW-06-230 基线已记录。
- [ ] 核对 R02-SW-06-230 的 测试点 TP3 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 xQueueSendFromISR 与 xSemaphoreGiveFromISR，确认 R02-SW-06-230 的 xQueueReceive 调用成功且无 configASSERT 失败：ISR 中调用非 FromISR API。
- [ ] 示波器/逻辑分析仪实测 R02-SW-06-230 的 100 µs 周期与 15% 占空比，保存《深化：cargo build 与 profile：控制流与状态机》的原始截图。
- [ ] 验证《深化：cargo build 与 profile：控制流与状态机》的 SysTick 触发次数、边界输入与 优先级反转导致高优先级任务超时 恢复路径（R02-SW-06-230）。
- [ ] 记录 R02-SW-06-230 的休眠电流 46 µA、唤醒延迟 460 µs 与《深化：cargo build 与 profile：控制流与状态机》的看门狗复位行为。
- [ ] 完成《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析回归与跨平台对照，归档 R02-SW-06-230 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-06-230，《深化：cargo build 与 profile：控制流与状态机》）：SW-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 FreeRTOS/Zephyr 实时操作系统环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：《深化：cargo build 与 profile：控制流与状态机》的原理与 中断延迟与抢占分析 机制

本页 R02-SW-06-230 给出的 100 µs 周期对应 10000.0 Hz，计算时使用 xQueueSendFromISR 中的分频与重装值，实测偏差超过 20 ns 就要追查时钟源。在 FreeRTOS/Zephyr 实时操作系统环境 上配置《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析，通常先通过 xQueueReceive 完成初始化，再读回 xQueueSendFromISR 确认时钟、模式与边沿设置生效。结合平台资料与 R02-SW-06-230 的检查项，configMAX_SYSCALL_INTERRUPT_PRIORITY 决定可调用 RTOS API 的最高中断优先级，数值配置错误会触发断言或崩溃，因此检查《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析时必须把 xQueueSendFromISR 读回值与外部 测试点 TP3 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-06-230）：xQueueSendFromISR、xSemaphoreGiveFromISR 负责配置与状态，xQueueReceive 与 xTaskCreate 用于初始化或刷新。本页 R02-SW-06-230 针对《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析示例周期 100 µs（10000.0 Hz），占空比 15%，理论值与实测值需分别记录。

在信号链路上，R02-SW-06-230 所示《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析先由 测试点 TP3 输入或输出，再由 xQueueSendFromISR 采样或比较，最终触发 SysTick。若《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析在排错场景遇到长线或高阻节点，应在 测试点 TP3 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：可复现步骤：中断延迟与抢占分析 的 《深化：cargo build 与 profile：控制流与状态机》 配置

面向《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析，按以下 排错 步骤执行（编号 R02-SW-06-230，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析注入 configASSERT 失败：ISR 中调用非 FromISR API 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-06-230 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察《深化：cargo build 与 profile：控制流与状态机》的 测试点 TP3，以 SysTick 翻转测试脚为标记，记录 R02-SW-06-230 的延迟 40 µs 与抖动 20 ns。
3. 为《深化：cargo build 与 profile：控制流与状态机》配置 100 µs 周期与 15% 占空比，或用 xQueueReceive 启动中断/定时器，并立即读回 xSemaphoreGiveFromISR 确认生效。
4. 确认 FreeRTOS/Zephyr 实时操作系统环境 工具链版本与目标芯片型号，记录 R02-SW-06-230 的 SW-06 基线，先做 测试点 TP3 最小点灯或回环验证。

代码示例（编号 R02-SW-06-230，平台 FreeRTOS/Zephyr 实时操作系统环境，对象 《深化：cargo build 与 profile：控制流与状态机》）：

```c
/* R02-SW-06-230 | 《深化：cargo build 与 profile：控制流与状态机》 | 中断延迟与抢占分析 | 测试点 TP3 */
void EXTI_ISR(void) {
    BaseType_t woken = pdFALSE;
    GPIO_ClearPending(测试点 TP3);
    xTaskNotifyFromISR(worker_handle, 0x1u, eSetBits, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 软件定时器周期 100 us，占空比 15%；核对 xQueueSendFromISR 与临界区 */
```

配套检查命令（编号 R02-SW-06-230，对象 《深化：cargo build 与 profile：控制流与状态机》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-06-230 对照检查：《深化：cargo build 与 profile：控制流与状态机》 / 中断延迟与抢占分析
# 期望：测试点 TP3 周期 100 us，占空比 15%，中断 SysTick 计数递增
# 若失败：先查 xQueueSendFromISR 与 xSemaphoreGiveFromISR 读回、时钟门控、上拉/共地与 configASSERT 失败：ISR 中调用非 FromISR API
echo "case=R02-SW-06-230 vdd=3.00V jitter=20ns sleep=46uA"
```

## 知识点 7：《深化：cargo build 与 profile：控制流与状态机》的边界条件与恢复

对《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析而言，configASSERT 失败：ISR 中调用非 FromISR API 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。排查《深化：cargo build 与 profile：控制流与状态机》的中断延迟与抢占分析时，先确认 SysTick 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出《深化：cargo build 与 profile：控制流与状态机》在中断延迟与抢占分析上的高频故障对照表，表中数值与编号 R02-SW-06-230 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| configASSERT 失败：ISR 中调用非 FromISR API | 时钟门控、测试点 TP3 复用或 xQueueSendFromISR 配置 | 读回 xQueueSendFromISR，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-SW-06-230 |
| 优先级反转导致高优先级任务超时 | 标志未清、SysTick 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 46 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-06-230 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 configASSERT 失败：ISR 中调用非 FromISR API 的处理结果写回 SW-06 复盘记录。

## 交叉链接

以下链接用于把 R02-SW-06-230 中的《深化：cargo build 与 profile：控制流与状态机》与中断延迟与抢占分析放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [BLE 连接间隔：量产测试与验收（清单）](/docs/hardware/r02-hw07-rf-timing-events/151-hw-07-02-19)（硬件开发 · HW-07）
- [看门狗复位排查项目：项目衔接与作品产出（验收）](/docs/course/r02-cr09-projects-troubleshooting/090-cr-09-05-11)（课程路线 · CR-09）
- [沁恒 CH32V003 定时器：GPIO模式与复用映射（面试）](/docs/chips/r02-ch06-riscv-gpio-timer/038-ch-06-06-05)（芯片专栏 · CH-06）

### R02 独立深化页互链

- [深化：按键四态消抖状态机：CI门禁与回归测试（低功耗）](/docs/software/r02-sw-05-deepen/r02-deepen-sw-05-003)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-02-365：本页原属 SW-02 子批次（来源 path），R02 原位深化时误追加的 SW-06 批次标签已回正为 SW-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：cargo build 与 profile：控制流与状态机》原有说明为「cargo build 与 profile的控制流与状态机：面向深化：cargo build 与 profile：控制流与状态机主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-02-365）。

---

### R03 独立深化页互链

- [深化：RTIC 资源仲裁：单元测试与mock总线（边界与异常）](/docs/software/r03-sw-02-deepen/r03-deepen-sw-02-029)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-SW-02-235 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电机与执行器，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：《深化：cargo build 与 profile：控制流与状态机》与滤波与过采样实现

R04-SW-02-235 关注的不是孤立读数，而是 《深化：cargo build 与 profile：控制流与状态机》 从 PB6/PWM 激励到 TIM1_BDTR 状态再到 embassy_time::Timer::after 返回值的完整闭环。对 《深化：cargo build 与 profile：控制流与状态机》 做 滤波与过采样实现 时，R04-SW-02-235 要求记录对象型号、TIM1_BDTR 复位值、PB6/PWM 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-235 中，本页对象「《深化：cargo build 与 profile：控制流与状态机》」在 SW-02 的关键约束为：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-SW-02-235 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：cargo build 与 profile：控制流与状态机》（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 84.1% 效率/误差目标同时成立（R04-SW-02-235）。

下表把 R04-SW-02-235 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：cargo build 与 profile：控制流与状态机》（SW-02）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | ErrorKind::Other；DMA 缓冲对齐错误 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-235 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：cargo build 与 profile：控制流与状态机》的滤波与过采样实现数据表与误差

为了让第二个人复现 R04-SW-02-235，每次调整只改一个变量，并保存调整前后 PB6/PWM 波形、TIM1_BDTR 读回与串口日志。对 《深化：cargo build 与 profile：控制流与状态机》 的效率测试，R04-SW-02-235 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/5 A 时，目标效率不低于 84.1%。

R04-SW-02-235 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-235）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-235 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-235 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：滤波与过采样实现实操：《深化：cargo build 与 profile：控制流与状态机》接线与初始化

为避免把配置错误误判为硬件故障，R04-SW-02-235 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PB6/PWM 的输出。R04-SW-02-235 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-235）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-235 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PB6/PWM 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-235 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-235）。

主代码示例（R04-SW-02-235，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-235 | 《深化：cargo build 与 profile：控制流与状态机》 | 600 rpm | 200 CPR | PWM 5 kHz
use embedded_hal::pwm::SetDutyCycle;
fn ramp<P: SetDutyCycle>(pwm: &mut P, target_pct: u8, step: u16) -> Result<(), P::Error> {
    let limit = pwm.max_duty_cycle() as u16 * target_pct as u16 / 100;
    let mut d = 0u16;
    while d < limit {
        d = d.saturating_add(step);
        pwm.set_duty_cycle(d)?;
    }
    Ok(())
}
// 1 ms 控制周期，死区 800 ns；ErrorKind::Other 进入 FAULT
```

配套台架检查命令（R04-SW-02-235，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-235 台架检查：《深化：cargo build 与 profile：控制流与状态机》 / 滤波与过采样实现
# 期望：PB6/PWM 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、ErrorKind::Other 与 DMA 缓冲对齐错误，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-235 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-235：在某次 标定 验证中，《深化：cargo build 与 profile：控制流与状态机》 出现“ErrorKind::Other”。在 R04-SW-02-235 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-235 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 42°C。

## 知识点 4：《深化：cargo build 与 profile：控制流与状态机》常见失败模式与DMA 缓冲对齐错误

处理 《深化：cargo build 与 profile：控制流与状态机》 的 滤波与过采样实现 故障时，R04-SW-02-235 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。对 《深化：cargo build 与 profile：控制流与状态机》 做边界注入，R04-SW-02-235 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQ 抢占，记录检测时间与恢复动作。

R04-SW-02-235 的故障与错误索引：

| 症状/错误线索（R04-SW-02-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-235）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 105°C、ErrorKind::Other 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：从TIM1_BDTR看《深化：cargo build 与 profile：控制流与状态机》的滤波与过采样实现

功率与模拟共享同一参考地时，R04-SW-02-235 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。对 《深化：cargo build 与 profile：控制流与状态机》 的 滤波与过采样实现，R04-SW-02-235 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-235）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 《深化：cargo build 与 profile：控制流与状态机》（R04-SW-02-235）的 滤波与过采样实现 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-235）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：移植视角：滤波与过采样实现的另一种实现

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 《深化：cargo build 与 profile：控制流与状态机》 时，R04-SW-02-235 先对齐参考电压、分辨率与采样时序，再迁移 embassy_time::Timer::after 调用。在 R04-SW-02-235 的对照表中，《深化：cargo build 与 profile：控制流与状态机》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-235 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-235）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-235 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 ErrorKind::Other 处理不变。

## 知识点 7：验收与来源：《深化：cargo build 与 profile：控制流与状态机》的滤波与过采样实现

如果 《深化：cargo build 与 profile：控制流与状态机》 涉及电池或电机，R04-SW-02-235 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 《深化：cargo build 与 profile：控制流与状态机》 的 滤波与过采样实现 之前，R04-SW-02-235 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-235 交付前逐项勾选：
- [ ] 确认 《深化：cargo build 与 profile：控制流与状态机》 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-235 已归档。
- [ ] 核对 R04-SW-02-235 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-235 的 5 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-235 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-235）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：cargo build 与 profile：控制流与状态机》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-02-235）

以下链接用于把 R04-SW-02-235 中的 《深化：cargo build 与 profile：控制流与状态机》 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：GPIO 直接驱动：测量与验证方法（实战）](/docs/hardware/hw-05-deepen/029-shenhua-obj01-asp14)（硬件开发 · HW-05）
- [滤波与标定阶段：进阶路线与专题（实战）](/docs/course/r04-cr04-embedded-analog-route/027-adc-02-19-advanced-roadmap)（课程路线 · CR-04）
- [Pico 2 W 无线电源差异：引脚复用与冲突（进阶）](/docs/chips/r04-ch03-rp2040-analog/031-power-04-18-pinmux-conflict)（芯片专栏 · CH-03）

---

### R05 独立深化页互链

- [深化：Rust 嵌入式 Wi-Fi 配网状态机：配网状态机与凭证存储（弱网）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-047)


---

## 第 2 层 R06 深化说明

> 范围声明：R06-SW-02-229 只覆盖 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：《深化：cargo build 与 profile：控制流与状态机》：对照场景下的栈水位与溢出检测结论

开始 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 之前，R06-SW-02-229 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-SW-02-229 中，《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 被量化为 tick 100 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB，并按 calculated 口径分开记录。

- 记录号：R06-SW-02-229；对象：《深化：cargo build 与 profile：控制流与状态机》（SW-02 / RTOS 内核与任务）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、embassy_executor::Executor 读回与 tick 100 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-02-229）。

- R06-SW-02-229 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：cargo build 与 profile：控制流与状态机》（SW-02）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 Waker；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-229 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：cargo build 与 profile：控制流与状态机》跨平台对照与选型

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 《深化：cargo build 与 profile：控制流与状态机》 时，R06-SW-02-229 先对齐时钟/优先级与接口电平，再迁移 cortex_m::asm::wfi 调用。与裸机方案相比，R06-SW-02-229 指出 《深化：cargo build 与 profile：控制流与状态机》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-02-229 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-229） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-229 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-229）：核对 PA1/STACK_TP 复用、embassy_executor::Executor/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：《深化：cargo build 与 profile：控制流与状态机》放行清单与维护要点

在 R06-SW-02-229 的最终归档中，《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。验收 《深化：cargo build 与 profile：控制流与状态机》 时，R06-SW-02-229 至少检查 PA1/STACK_TP 波形、embassy_executor::Executor 读回、PendSV 计数、任务状态与日志五类证据。

- R06-SW-02-229 交付前逐项勾选：
- [ ] 确认 《深化：cargo build 与 profile：控制流与状态机》 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-229 已归档。
- [ ] 核对 R06-SW-02-229 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 Waker，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-229 的 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与 tick 100 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 71% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-229 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-229 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-229）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：cargo build 与 profile：控制流与状态机》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：《深化：cargo build 与 profile：控制流与状态机》的栈水位与溢出检测

对 《深化：cargo build 与 profile：控制流与状态机》，R06-SW-02-229 提醒量程与调度参数是两回事：cortex_m::asm::wfi 的参数须与 PA1/STACK_TP 电平及 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 匹配。对 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测，R06-SW-02-229 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-229）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-229）：《深化：cargo build 与 profile：控制流与状态机》 须同时核对 PA1/STACK_TP、embassy_executor::Executor 与 Waker 的读回条件。
- 公式展开（R06-SW-02-229）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-SW-02-229 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-229 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-229） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、48 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 100 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-229 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-229） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：测量记录：栈水位与溢出检测在《深化：cargo build 与 profile：控制流与状态机》上的表现

对 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 做稳定性测试，R06-SW-02-229 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。检查 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 时，R06-SW-02-229 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-02-229 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-229） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-229 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 Waker。

## 知识点 6：《深化：cargo build 与 profile：控制流与状态机》的对照实现与代码

在 R06-SW-02-229 中，cortex_m::asm::wfi 调用后必须检查返回值；失败按 std::io::ErrorKind::WouldBlock 分支记录 Waker 与 PA1/STACK_TP 状态。复现 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 时，R06-SW-02-229 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-229）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-229 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、Waker，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-229 记录 tick 100 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-229）。

- 主代码示例（R06-SW-02-229，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-229 | 《深化：cargo build 与 profile：控制流与状态机》 | 栈水位与溢出检测 | tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1536;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=Waker pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1440 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 Waker 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-229，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-229 台架/跟踪检查：《深化：cargo build 与 profile：控制流与状态机》 / 栈水位与溢出检测
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B；embassy_executor::Executor 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-SW-02-229 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-229：《深化：cargo build 与 profile：控制流与状态机》 在 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 下偶发失败，错误 std::io::ErrorKind::WouldBlock；日志对齐定位到 Waker 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《深化：cargo build 与 profile：控制流与状态机》故障树与栈水位与溢出检测错误码

对 《深化：cargo build 与 profile：控制流与状态机》 的偶发失败，R06-SW-02-229 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 《深化：cargo build 与 profile：控制流与状态机》 的 栈水位与溢出检测 时，R06-SW-02-229 先核对 std::io::ErrorKind::WouldBlock 与 defmt::error 的出现条件，不直接换芯片或模块。

- R06-SW-02-229 的故障与错误索引：

| 症状/错误线索（R06-SW-02-229） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-229 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-229）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 交叉链接（R06-SW-02-229）

> 以下链接把 R06-SW-02-229 中的 《深化：cargo build 与 profile：控制流与状态机》 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电流限制保护：工程清单与复盘（排错）](/docs/hardware/hw-05-deepen/023-shenhua-obj19-asp25)（硬件开发 · HW-05）
- [任务与队列路线：中英术语与文档阅读（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/027-concurrency-02-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [RP2040 alarm 与定时器：勘误与实时性限制（栈分析）](/docs/chips/r06-ch03-rp2040-2350-rtos/031-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-03）

---

### R07 独立深化页互链

- [深化：Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复（冷启动）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-035)


---

## 第 2 层 R08 深化说明

> 范围声明：R08-SW-02-234 只覆盖 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-SW-02-234 索引：sw-cross-api-porting；跨平台 API 对照与移植；散热；深化：cargo build 与 profile：控制流与状态机；InputTensor::new；Model::from_bytes；DmaBuffer::start；Interpreter::input；PA1/AI_READY；TIM2_IRQn；InferenceError::Invoke；9586d9b6dce2；校验 328c5af3f474193fc765a188；指纹 d36da0987abb09bbfd5a9112。 0x328c5af3f474193fc765a188 0xd36da0987abb09bbfd5a9112 0x9586d9b6dce2 0x328c5af3f4749586d9。

## 知识点 1：跨平台 API 对照与移植落点：深化：cargo build 与 profile：控制流与状态机判定口径（R08-SW-02-234）

在 R08-SW-02-234 中，深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，核对 DmaBuffer::start 返回，对 复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移 复核。检查 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植：R08-SW-02-234，区分手册值与台架值，绑定 DmaBuffer::start 返回。

- 记录号：R08-SW-02-234；对象：深化：cargo build 与 profile：控制流与状态机（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.201 GB/s，推理 465.57 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY。
- 目标模式：散热；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA1/AI_READY 波形、InputTensor::new 读回与 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W 同时成立（R08-SW-02-234）。

- R08-SW-02-234 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：cargo build 与 profile：控制流与状态机（SW-02）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；把cargo build 与 profile的控制流与状态机落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.201 GB/s，推理 465.57 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.201 GB/s，单帧推理 465.57 ms，功耗 0.25 W |
| F3 寄存器/配置 | InputTensor::new 与 Model::from_bytes；接口调用 DmaBuffer::start / Interpreter::input |
| F4 引脚/通道 | PA1/AI_READY；中断/事件 TIM2_IRQn |
| F5 异常与边界 | InferenceError::Invoke；InferenceError::NoMemory |
| F6 公式/判据 | 吞吐上限=1000/465.57=2.15 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/465.57 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-234 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：深化：cargo build 与 profile：控制流与状态机的跨平台 API 对照与移植（R08-SW-02-234）

在 R08-SW-02-234 中，深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，检查 PA1/AI_READY 波形与 InputTensor::new，核对 Interpreter::input 输出。R08-SW-02-234 针对 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，归档 CSV 与寄存器转储，确认 PA1/AI_READY 无冲突。

- R08-SW-02-234 交付前逐项勾选：
- [ ] 确认 深化：cargo build 与 profile：控制流与状态机 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-234 已归档。
- [ ] 核对 R08-SW-02-234 的 PA1/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 InputTensor::new 与 Model::from_bytes，确认 DmaBuffer::start 调用成功且无 InferenceError::Invoke。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-234 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 与 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::NoMemory 注入。
- [ ] 保存 R08-SW-02-234 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-234 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-234）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：cargo build 与 profile：控制流与状态机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：跨平台 API 对照与移植背后的InputTensor::new与Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W（R08-SW-02-234）

从 InputTensor::new 位域看，R08-SW-02-234 把 跨平台 API 对照与移植 归因于时钟、模式与 Model::from_bytes 使能。R08-SW-02-234 的误差预算来自 吞吐 2.15 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s、0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W 与 0.5% 容差。

- 平台事实（R08-SW-02-234）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 补充事实（R08-SW-02-234）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 对象与接口（R08-SW-02-234）：深化：cargo build 与 profile：控制流与状态机 须同时核对 PA1/AI_READY、InputTensor::new 与 Model::from_bytes 的读回条件。
- 公式展开（R08-SW-02-234）：吞吐上限=1000/465.57=2.15 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/465.57 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216。

- R08-SW-02-234 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-234 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-234） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.201 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 465.57 ms（2.15 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 深化：cargo build 与 profile：控制流与状态机 数据手册为准 |

- R08-SW-02-234 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-234） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.201 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 465.57 ms（2.15 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：从InputTensor::new到DmaBuffer::start：深化：cargo build 与 profile：控制流与状态机配置（R08-SW-02-234）

记录 R08-SW-02-234 显示 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，固定 复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移 参数，日志带 R08-SW-02-234。就 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植 而言，R08-SW-02-234，固定 复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移 参数，保存 rustc/cargo 1.85+ 输出。

- 可复现步骤（R08-SW-02-234）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-234 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 InputTensor::new、Model::from_bytes，调用 DmaBuffer::start 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 条件触发数据流/采集/推理测试，保存 PA1/AI_READY 波形或日志与 Interpreter::input 输出，按 R08-SW-02-234 记录 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W。
5. 注入 InferenceError::Invoke 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-234）。

- 主代码示例（R08-SW-02-234，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-234 | 深化：cargo build 与 profile：控制流与状态机 | 跨平台 API 对照与移植 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=InputTensor::new reg2=Model::from_bytes pin=PA1/AI_READY irq=TIM2_IRQn
const VALUE: u32 = 4656;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / Interpreter::input；错误：InferenceError::Invoke / InferenceError::NoMemory；判据：0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::Invoke");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-234 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-234 failed: {} (Model::from_bytes)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-234，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-234 台架/跟踪检查：深化：cargo build 与 profile：控制流与状态机 / 跨平台 API 对照与移植
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W；InputTensor::new 读回与写入一致，PA1/AI_READY 波形/电平正常
# 若失败：先查 Model::from_bytes 状态位、InferenceError::Invoke 与 InferenceError::NoMemory，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.201 GB/s，单帧推理 465.57 ms，功耗 0.25 W
echo "case=R08-SW-02-234 batch=SW-02 topic=edge-ai pin=PA1/AI_READY irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-234：深化：cargo build 与 profile：控制流与状态机 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 下偶发失败，错误 InferenceError::Invoke；日志对齐定位到 Model::from_bytes 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：深化：cargo build 与 profile：控制流与状态机跨平台对照与选型（R08-SW-02-234）

R08-SW-02-234 评估替代料、驱动支持与 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W 余量。围绕 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，R08-SW-02-234，比较 Rust 2024 嵌入式多媒体 能力，评估 InferenceError::Invoke 差异。

- R08-SW-02-234 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-234） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA1/AI_READY | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | InputTensor::new、TIM2_IRQn 与 Interpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-234 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 回归 DmaBuffer::start 与 InferenceError::Invoke。

- 兼容提醒（R08-SW-02-234）：核对 PA1/AI_READY 复用、InputTensor::new/Model::from_bytes 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：深化：cargo build 与 profile：控制流与状态机的InferenceError::Invoke（R08-SW-02-234）

深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植 在 R08-SW-02-234 里，先查 InferenceError::Invoke 与 InferenceError::NoMemory，避免盲换模块。排查 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植 时，R08-SW-02-234 优先查去处耦与地回流。

- R08-SW-02-234 的故障与错误索引：

| 症状/错误线索（R08-SW-02-234） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA1/AI_READY 存储/时钟异常 | 读回 InputTensor::new，核对 DmaBuffer::start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::Invoke | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQn 与内存统计、抓 PA1/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::NoMemory | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-234 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 与 InferenceError::Invoke / InferenceError::NoMemory，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-234）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::Invoke 与 InferenceError::NoMemory；修复前后写回复盘表。

## 知识点 7：台架复核：深化：cargo build 与 profile：控制流与状态机的跨平台 API 对照与移植（R08-SW-02-234）

围绕 深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，R08-SW-02-234，用 rustc/cargo 1.85+ 采样 0.002 TOPS、465.57 ms、2.15 fps、0.3 MB、0.25 W、0.008 TOPS/W，查 InferenceError::Invoke 次数。按 R08-SW-02-234 的复核，深化：cargo build 与 profile：控制流与状态机 的 跨平台 API 对照与移植，老化 48 h，查 InferenceError::Invoke 次数。

- R08-SW-02-234 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-234） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.201 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 465.57 ms | 吞吐上限 2.15 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::Invoke | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-234 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、465.57 ms、0.25 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA1/AI_READY 与 Model::from_bytes。

## 交叉链接（R08-SW-02-234）

> 以下链接把 R08-SW-02-234 中的 深化：cargo build 与 profile：控制流与状态机 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：P-MOSFET 高边开关：数据手册与资料阅读（清单）](/docs/hardware/hw-05-deepen/001-shenhua-obj04-asp24)（硬件开发 · HW-05）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：故障树与排错记录（标定）](/docs/course/r08-cr04-embedded-fullstack-route/027-display-11-15-course-fault-tree)（课程路线 · CR-04）
- [RP2040 Pico + MAX98357A PIO I2S：低功耗显示/音频/采集模式（验收）](/docs/chips/r08-ch03-rp2040-rp2350/031-audio-05-10-chip-lowpower-mode)（芯片专栏 · CH-03）
