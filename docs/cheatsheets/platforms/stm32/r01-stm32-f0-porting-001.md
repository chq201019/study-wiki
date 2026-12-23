---
title: "STM32F0 移植/验证速查表：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射（STM32F030F4P6）"
description: "STM32F0 移植/验证速查表：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030F4P6 / STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART"
  - "ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions"
  - "ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32F0 移植/验证速查表：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射（STM32F030F4P6）

> **适用型号/版本**：STM32F0（代表型号：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030F4P6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 上电默认态与输出驱动**：源（STM32F0）STM32F0 上电默认：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；目标（STM32G0）STM32G0 上电默认：1.7–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
2. **安全/量产配置与回归归档** — STM32F0 侧：STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；STM32G0 侧：STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；从 STM32F0 迁到 STM32G0 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
3. **中断与定时器**：源（STM32F0）STM32F0：Cortex-M0 48 MHz 的中断/定时器体系；目标（STM32G0）STM32G0：Cortex-M0+ 64 MHz 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **引脚复用表与原理图核对** — STM32F0 侧：STM32F0 引脚示例：PA0、PA1、PA2；STM32G0 侧：STM32G0 引脚示例：PA0、PA1、PA2；从 STM32F0 迁到 STM32G0 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
5. **RTC/低功耗时钟**：源（STM32F0）STM32F0：Cortex-M0 48 MHz；目标（STM32G0）STM32G0：Cortex-M0+ 64 MHz；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
6. **量产与恢复路径** — STM32F0 侧：源平台：STM32F0；STM32G0 侧：目标平台：STM32G0；从 STM32F0 迁到 STM32G0 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
7. **引脚/排针映射**：源（STM32F0）源 STM32F0 代表引脚：PA0、PA1、PA2；目标（STM32G0）目标 STM32G0 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6 复核。
8. **串口与总线引脚** — STM32F0 侧：STM32F0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；STM32G0 侧：STM32G0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；从 STM32F0 迁到 STM32G0 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
9. **外设寄存器模型**：源（STM32F0）源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（STM32G0）目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **回归验证与验收** — STM32F0 侧：源平台基线：STM32F0；STM32G0 侧：目标平台：STM32G0；从 STM32F0 迁到 STM32G0 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
11. **中断优先级与实时性**：源（STM32F0）STM32F0 中断/RTOS：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；目标（STM32G0）STM32G0 中断/RTOS：STM32CubeG0 v1.6.1 / HAL v1.6.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
12. **串口日志与可观测性** — STM32F0 侧：STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；STM32G0 侧：STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；从 STM32F0 迁到 STM32G0 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。

## 对照表

| 迁移项 | 源平台：STM32F0 | 目标平台：STM32G0 | 迁移动作/验收 |
| --- | --- | --- | --- |
| GPIO 上电默认态与输出驱动 | STM32F0 上电默认：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；输出能力见数据手册 | STM32G0 上电默认：1.7–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 安全/量产配置与回归归档 | STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x | STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 中断与定时器 | STM32F0：Cortex-M0 48 MHz 的中断/定时器体系 | STM32G0：Cortex-M0+ 64 MHz 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 引脚复用表与原理图核对 | STM32F0 引脚示例：PA0、PA1、PA2 | STM32G0 引脚示例：PA0、PA1、PA2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| RTC/低功耗时钟 | STM32F0：Cortex-M0 48 MHz | STM32G0：Cortex-M0+ 64 MHz | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| 量产与恢复路径 | 源平台：STM32F0 | 目标平台：STM32G0 | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32G0
# 主题：从 STM32F0 迁到 STM32G0：GPIO 与引脚映射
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

本表用于 STM32F0 的「从 STM32F0 迁到 STM32G0：GPIO 与引脚映射」核对：先确认供电/共地与 STM32F030F4P6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**GPIO 上电默认态与输出驱动**：源（STM32F0）STM32F0 上电默认：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；目标（STM32G0）STM32G0 上电默认：1.7–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；迁移动作。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F0 迁到 STM32G0）

- 从 STM32F0 迁到 STM32G0 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F0 迁到 STM32G0 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F0 迁到 STM32G0 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F0 迁到 STM32G0 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F0 迁到 STM32G0 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions
- ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-f0-porting-002](./r01-stm32-f0-porting-002.md)

---

**上一篇**：[STM32F0 引脚映射速查表：PC14 / PC15（STM32F030R8T6 ·](./r01-stm32-f0-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-f0-porting-002.md)
