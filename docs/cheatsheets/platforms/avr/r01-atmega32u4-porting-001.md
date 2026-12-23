---
title: "ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：GPIO 与引脚映射（ATmega32U4 (Arduino Leonardo)）"
description: "ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：GPIO 与引脚映射；适用 ATmega32U4 (Arduino Leonardo) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4 (Arduino Leonardo) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：GPIO 与引脚映射（ATmega32U4 (Arduino Leonardo)）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4 (Arduino Leonardo)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4 (Arduino Leonardo)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（ATmega32U4）ATmega32U4 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；目标（ATmega328P）ATmega328P 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **引脚复用表与原理图核对** — ATmega32U4 侧：ATmega32U4 引脚示例：D0 (PD2)、D1 (PD3)、D2 (PD1)；ATmega328P 侧：ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；从 ATmega32U4 迁到 ATmega328P 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
3. **时钟与主频**：源（ATmega32U4）ATmega32U4：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
4. **GPIO 上电默认态与输出驱动** — ATmega32U4 侧：ATmega32U4 上电默认：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；输出能力见数据手册；ATmega328P 侧：ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册；从 ATmega32U4 迁到 ATmega328P 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
5. **烧录与调试**：源（ATmega32U4）ATmega32U4：`arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .`；目标（ATmega328P）ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **错误码与诊断** — ATmega32U4 侧：ATmega32U4 示例：avrdude: stk500_recv: programmer is not responding；ATmega328P 侧：ATmega328P 示例：avrdude: stk500_recv: programmer is not responding；从 ATmega32U4 迁到 ATmega328P 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
7. **GPIO 与外设 API**：源（ATmega32U4）Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；目标（ATmega328P）Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
8. **中断优先级与实时性** — ATmega32U4 侧：ATmega32U4 中断/RTOS：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0；ATmega328P 侧：ATmega328P 中断/RTOS：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；从 ATmega32U4 迁到 ATmega328P 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
9. **外设寄存器模型**：源（ATmega32U4）源外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；目标（ATmega328P）目标外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **低功耗与唤醒** — ATmega32U4 侧：ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑，按 SDK 低功耗模式配置；ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置；从 ATmega32U4 迁到 ATmega328P 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
11. **启动配置与下载**：源（ATmega32U4）ATmega32U4 启动/调试：RESET、USB 原生 / ICSP；目标（ATmega328P）ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
12. **工具链构建** — ATmega32U4 侧：ATmega32U4：`arduino-cli compile --fqbn arduino:avr:uno .`；ATmega328P 侧：ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；从 ATmega32U4 迁到 ATmega328P 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。

## 对照表

| 迁移项 | 源平台：ATmega32U4 | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | ATmega32U4 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B） | ATmega328P 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 引脚复用表与原理图核对 | ATmega32U4 引脚示例：D0 (PD2)、D1 (PD3)、D2 (PD1) | ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2) | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 时钟与主频 | ATmega32U4：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| GPIO 上电默认态与输出驱动 | ATmega32U4 上电默认：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；输出能力见数据手册 | ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 烧录与调试 | ATmega32U4：'arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .' | ATmega328P：'arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 错误码与诊断 | ATmega32U4 示例：avrdude: stk500_recv: programmer is not responding | ATmega328P 示例：avrdude: stk500_recv: programmer is not responding | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 ATmega32U4 迁到 ATmega328P：GPIO 与引脚映射
# Arduino CLI 编译（Arduino CLI 1.x / AVR Core 1.8.6）
arduino-cli compile --fqbn arduino:avr:uno .
# Arduino CLI 上传（Arduino CLI 1.x）
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
# 查看开发板/端口（Arduino CLI 1.x）
arduino-cli board list && arduino-cli board listall | grep -i avr
# PlatformIO 编译烧录（PlatformIO Core 6.x）
pio run -e uno -t upload && pio device monitor -b 115200
```

## 使用与核验建议

把本表当作 ATmega32U4 的「从 ATmega32U4 迁到 ATmega328P：GPIO 与引脚映射」检查单：硬件上先查 ATmega32U4 (Arduino Leonardo) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（ATmega32U4）ATmega32U4 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATmega32U4 迁到 ATmega328P）

- 从 ATmega32U4 迁到 ATmega328P 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-atmega32u4-porting-002](./r01-atmega32u4-porting-002.md)

---

**上一篇**：[ATmega32U4 引脚映射速查表：电气与驱动能力（ATmega32U4）（ATmega32U](./r01-atmega32u4-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时](./r01-atmega32u4-porting-002.md)
