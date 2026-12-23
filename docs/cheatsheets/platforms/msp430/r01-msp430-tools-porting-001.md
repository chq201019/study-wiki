---
title: "MSP430 工具与低功耗移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430 工具与低功耗移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚/排针映射**：源（MSP430G2 LaunchPad）源 MSP430G2 LaunchPad 代表引脚：P1.0、P1.1、P1.2；目标（STM32L0）目标 STM32L0 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6 复核。
2. **安全/量产配置与回归归档** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；STM32L0 侧：STM32L0：STM32CubeL0 v1.13.0 / HAL v1.13.x；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
3. **DMA 通道与缓存一致性**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 存储/DMA：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；目标（STM32L0）STM32L0 存储/DMA：16–192 KB Flash，2–20 KB SRAM；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
4. **GPIO 与外设 API** — MSP430G2 LaunchPad 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；STM32L0 侧：STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码。
5. **GPIO 上电默认态与输出驱动**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 上电默认：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；输出能力见数据手册；目标（STM32L0）STM32L0 上电默认：1.65–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
6. **中断优先级与实时性** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；STM32L0 侧：STM32L0 中断/RTOS：STM32CubeL0 v1.13.0 / HAL v1.13.x；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
7. **ADC/PWM/定时器精度**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；目标（STM32L0）STM32L0：1.65–3.6V；GPIO 多数 5V 容忍（FT）；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
8. **烧录与调试** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：`msp430-elf-objcopy -O ihex main.elf main.hex`；STM32L0 侧：STM32L0：`STM32CubeMX -q project.ioc`；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
9. **错误码与诊断**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 示例：mspdebug: could not open device / no FET / Failed to connect to target；目标（STM32L0）STM32L0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
10. **DMA、缓存与内存** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；STM32L0 侧：STM32L0 内存/存储：16–192 KB Flash，2–20 KB SRAM；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
11. **存储与配置迁移**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；目标（STM32L0）STM32L0：16–192 KB Flash，2–20 KB SRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
12. **回归验证与验收** — MSP430G2 LaunchPad 侧：源平台基线：MSP430G2 LaunchPad；STM32L0 侧：目标平台：STM32L0；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。

## 对照表

| 迁移项 | 源平台：MSP430G2 LaunchPad | 目标平台：STM32L0 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚/排针映射 | 源 MSP430G2 LaunchPad 代表引脚：P1.0、P1.1、P1.2 | 目标 STM32L0 代表引脚：PA0、PA1、PA2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6 复核 |
| 安全/量产配置与回归归档 | MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 | STM32L0：STM32CubeL0 v1.13.0 / HAL v1.13.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| DMA 通道与缓存一致性 | MSP430G2 LaunchPad 存储/DMA：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452） | STM32L0 存储/DMA：16–192 KB Flash，2–20 KB SRAM | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| GPIO 与外设 API | Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH) | STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码 |
| GPIO 上电默认态与输出驱动 | MSP430G2 LaunchPad 上电默认：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；输出能力见数据手册 | STM32L0 上电默认：1.65–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 中断优先级与实时性 | MSP430G2 LaunchPad 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 | STM32L0 中断/RTOS：STM32CubeL0 v1.13.0 / HAL v1.13.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32L0
# 主题：从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射
# 工具链版本（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# STM32CubeMX 生成（STM32CubeMX v6.14.x）
STM32CubeMX -q project.ioc
# CubeIDE 无头构建（STM32CubeIDE v1.19.x）
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# CMake 配置构建（CMake 3.25+ / Ninja 1.11+）
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
```

## 使用与核验建议

把本表当作 MSP430 工具与低功耗的「从 MSP430G2 LaunchPad 迁到 STM32L0：GPIO 与引脚映射」检查单：硬件上先查 MSP430G2553 / F5529 / F6736 / FR5969 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**引脚/排针映射**：源（MSP430G2 LaunchPad）源 MSP430G2 LaunchPad 代表引脚：P1.0、P1.1、P1.2；目标（STM32L0）目标 STM32L0 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430G2 LaunchPad 迁到 STM32L0）

- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430-tools-porting-002](./r01-msp430-tools-porting-002.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：下载与调试接口（MSP430 工具与低功耗）（MSP](./r01-msp430-tools-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430F5529 迁到 MSP430FR](./r01-msp430-tools-porting-002.md)
