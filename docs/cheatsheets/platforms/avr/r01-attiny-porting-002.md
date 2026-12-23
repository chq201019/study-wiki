---
title: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（ATtiny84）"
description: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与逻辑电平**：源（ATmega32U4）ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
2. **时钟与主频** — ATmega32U4 侧：ATmega32U4：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed；ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；从 ATmega32U4 迁到 ATmega328P 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
3. **串口日志与可观测性**：源（ATmega32U4）ATmega32U4：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0；目标（ATmega328P）ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
4. **回归验证与验收** — ATmega32U4 侧：源平台基线：ATmega32U4；ATmega328P 侧：目标平台：ATmega328P；从 ATmega32U4 迁到 ATmega328P 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
5. **存储与配置迁移**：源（ATmega32U4）ATmega32U4：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；目标（ATmega328P）ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
6. **DMA、缓存与内存** — ATmega32U4 侧：ATmega32U4 内存/存储：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；ATmega328P 侧：ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM；从 ATmega32U4 迁到 ATmega328P 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
7. **ADC/PWM/定时器精度**：源（ATmega32U4）ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
8. **烧录与调试** — ATmega32U4 侧：ATmega32U4：`arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno .`；ATmega328P 侧：ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；从 ATmega32U4 迁到 ATmega328P 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
9. **引脚复用表与原理图核对**：源（ATmega32U4）ATmega32U4 引脚示例：D0 (PD2)、D1 (PD3)、D2 (PD1)；目标（ATmega328P）ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
10. **DMA 通道与缓存一致性** — ATmega32U4 侧：ATmega32U4 存储/DMA：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；ATmega328P 侧：ATmega328P 存储/DMA：32 KB Flash，2 KB SRAM，1 KB EEPROM；从 ATmega32U4 迁到 ATmega328P 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
11. **引脚/排针映射**：源（ATmega32U4）源 ATmega32U4 代表引脚：D0 (PD2)、D1 (PD3)、D2 (PD1)；目标（ATmega328P）目标 ATmega328P 代表引脚：D0 (PD0)、D1 (PD1)、D2 (PD2)；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 复核。
12. **外设寄存器模型** — ATmega32U4 侧：源外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；ATmega328P 侧：目标外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；从 ATmega32U4 迁到 ATmega328P 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。

## 对照表

| 迁移项 | 源平台：ATmega32U4 | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| 电气与逻辑电平 | ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑 | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 时钟与主频 | ATmega32U4：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 串口日志与可观测性 | ATmega32U4：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 | ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 回归验证与验收 | 源平台基线：ATmega32U4 | 目标平台：ATmega328P | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 存储与配置迁移 | ATmega32U4：32 KB Flash，2.5 KB SRAM，1 KB EEPROM | ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| DMA、缓存与内存 | ATmega32U4 内存/存储：32 KB Flash，2.5 KB SRAM，1 KB EEPROM | ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 ATmega32U4 迁到 ATmega328P：时钟与延时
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

阅读顺序建议：先看 12 个核心要点建立 ATtiny「从 ATmega32U4 迁到 ATmega328P：时钟与延时」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATtiny84 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**电气与逻辑电平**：源（ATmega32U4）ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；迁移动作/验收：列出 3.。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATmega32U4 迁到 ATmega328P）

- 从 ATmega32U4 迁到 ATmega328P 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-attiny-porting-004](./r01-attiny-porting-004.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映](./r01-attiny-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/](./r01-attiny-porting-003.md)
