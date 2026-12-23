---
title: "跨平台移植指南+验证清单移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 跨平台移植指南+验证清单移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：移植/验证（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM/定时器精度**：源（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；目标（RP2040）RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
2. **串口与总线引脚** — ESP32-S3 侧：ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；RP2040 侧：RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX）；从 ESP32-S3 迁到 RP2040 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
3. **DMA、缓存与内存**：源（ESP32-S3）ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；目标（RP2040）RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
4. **电气与逻辑电平** — ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；从 ESP32-S3 迁到 RP2040 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
5. **外设寄存器模型**：源（ESP32-S3）源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（RP2040）目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
6. **安全/量产配置与回归归档** — ESP32-S3 侧：ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；RP2040 侧：RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；从 ESP32-S3 迁到 RP2040 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
7. **UART/I2C/SPI 外设参数**：源（ESP32-S3）ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（RP2040）RP2040 外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
8. **量产与恢复路径** — ESP32-S3 侧：源平台：ESP32-S3；RP2040 侧：目标平台：RP2040；从 ESP32-S3 迁到 RP2040 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
9. **错误码与诊断**：源（ESP32-S3）ESP32-S3 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；目标（RP2040）RP2040 示例：UF2 file not recognized / 拖入后无反应；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
10. **中断优先级与实时性** — ESP32-S3 侧：ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x；RP2040 侧：RP2040 中断/RTOS：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；从 ESP32-S3 迁到 RP2040 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
11. **串口日志与可观测性**：源（ESP32-S3）ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；目标（RP2040）RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
12. **时钟与主频** — ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz；从 ESP32-S3 迁到 RP2040 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。

## 对照表

| 迁移项 | 源平台：ESP32-S3 | 目标平台：RP2040 | 迁移动作/验收 |
| --- | --- | --- | --- |
| ADC/PWM/定时器精度 | ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| 串口与总线引脚 | ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18 | RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| DMA、缓存与内存 | ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 电气与逻辑电平 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 外设寄存器模型 | 源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | 目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 安全/量产配置与回归归档 | ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RP2040
# 主题：从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设
# 工具链检查（pico-sdk v2.1.x / GCC 13.x）
arm-none-eabi-gcc --version && cmake --version && ninja --version
# 获取 SDK/子模块（pico-sdk v2.1.x）
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# CMake 配置（pico-sdk v2.1.x / CMake 3.25+）
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 构建（pico-sdk v2.1.x）
cmake --build build -j
```

## 使用与核验建议

本表用于跨平台移植指南+验证清单的「从 ESP32-S3 迁到 RP2040：UART/I2C/SPI 外设」核对：先确认供电/共地与 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**ADC/PWM/定时器精度**：源（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；目标（RP2040）RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；迁移动作/验收：核对 ADC 位。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-S3 迁到 RP2040）

- 从 ESP32-S3 迁到 RP2040 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-S3 迁到 RP2040 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-S3 迁到 RP2040 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-S3 迁到 RP2040 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-S3 迁到 RP2040 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-cross-porting-porting-005](./r01-cross-porting-porting-005.md)

---

**上一篇**：[跨平台移植指南+验证清单移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（](./r01-cross-porting-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时](./r01-cross-porting-porting-004.md)
