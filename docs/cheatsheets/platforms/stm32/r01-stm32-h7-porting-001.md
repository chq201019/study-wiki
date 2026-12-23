---
title: "STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7：GPIO 与引脚映射（STM32H743ZIT6）"
description: "STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7：GPIO 与引脚映射；适用 STM32H743ZIT6 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32H7 移植/验证速查表：从 STM32F4 迁到 STM32H7：GPIO 与引脚映射（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表型号：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **安全/量产配置与回归归档**：源（STM32F4）STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（STM32H7）STM32H7：STM32CubeH7 v1.12.1 / HAL v1.12.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
2. **RTC/低功耗时钟** — STM32F4 侧：STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；STM32H7 侧：STM32H7：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）；从 STM32F4 迁到 STM32H7 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
3. **DMA 通道与缓存一致性**：源（STM32F4）STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（STM32H7）STM32H7 存储/DMA：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
4. **DMA、缓存与内存** — STM32F4 侧：STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32H7 侧：STM32H7 内存/存储：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；从 STM32F4 迁到 STM32H7 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
5. **低功耗与唤醒**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍，按 SDK 低功耗模式配置；目标（STM32H7）STM32H7：1.62–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
6. **GPIO 上电默认态与输出驱动** — STM32F4 侧：STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册；STM32H7 侧：STM32H7 上电默认：1.62–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；从 STM32F4 迁到 STM32H7 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
7. **GPIO 与外设 API**：源（STM32F4）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；目标（STM32H7）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码。
8. **工具链构建** — STM32F4 侧：STM32F4：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；STM32H7 侧：STM32H7：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；从 STM32F4 迁到 STM32H7 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
9. **ADC/PWM/定时器精度**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；目标（STM32H7）STM32H7：1.62–3.6V；GPIO 多数 5V 容忍（FT）；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **烧录与调试** — STM32F4 侧：STM32F4：`STM32CubeMX -q project.ioc`；STM32H7 侧：STM32H7：`STM32CubeMX -q project.ioc`；从 STM32F4 迁到 STM32H7 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
11. **引脚/排针映射**：源（STM32F4）源 STM32F4 代表引脚：PA0、PA1、PA2；目标（STM32H7）目标 STM32H7 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9 复核。
12. **中断优先级与实时性** — STM32F4 侧：STM32F4 中断/RTOS：STM32CubeF4 v1.28.0 / HAL v1.28.x；STM32H7 侧：STM32H7 中断/RTOS：STM32CubeH7 v1.12.1 / HAL v1.12.x；从 STM32F4 迁到 STM32H7 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。

## 对照表

| 迁移项 | 源平台：STM32F4 | 目标平台：STM32H7 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 安全/量产配置与回归归档 | STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x | STM32H7：STM32CubeH7 v1.12.1 / HAL v1.12.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| RTC/低功耗时钟 | STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） | STM32H7：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache） | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| DMA 通道与缓存一致性 | STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32H7 存储/DMA：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域） | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| DMA、缓存与内存 | STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32H7 内存/存储：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域） | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 低功耗与唤醒 | STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍，按 SDK 低功耗模式配置 | STM32H7：1.62–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| GPIO 上电默认态与输出驱动 | STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册 | STM32H7 上电默认：1.62–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32H7
# 主题：从 STM32F4 迁到 STM32H7：GPIO 与引脚映射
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

把本表当作 STM32H7 的「从 STM32F4 迁到 STM32H7：GPIO 与引脚映射」检查单：硬件上先查 STM32H743ZIT6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**安全/量产配置与回归归档**：源（STM32F4）STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（STM32H7）STM32H7：STM32CubeH7 v1.12.1 / HAL v1.12.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F4 迁到 STM32H7）

- 从 STM32F4 迁到 STM32H7 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F4 迁到 STM32H7 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F4 迁到 STM32H7 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F4 迁到 STM32H7 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F4 迁到 STM32H7 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions
- ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-h7-porting-005](./r01-stm32-h7-porting-005.md)

---

**上一篇**：[STM32H7 引脚映射速查表：PA14（STM32H723ZGT6）](./r01-stm32-h7-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-h7-porting-002.md)
