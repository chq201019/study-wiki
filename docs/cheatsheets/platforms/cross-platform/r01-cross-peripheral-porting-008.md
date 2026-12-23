---
title: "跨平台外设/寄存器对照移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台外设/寄存器对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 / 官方 TRM / Reference Manual 2026-12 核验版"
sources:
  - "ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet"
  - "nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet"
  - "MSP430F5xx User's Guide SLAU208Q / RK3568 TRM"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 跨平台外设/寄存器对照移植/验证速查表：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：移植/验证（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗与唤醒**：源（STC8）STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻，按 SDK 低功耗模式配置；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
2. **时钟与主频** — STC8 侧：STC8：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB；ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；从 STC8 迁到 ATmega328P 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
3. **引脚/排针映射**：源（STC8）源 STC8 代表引脚：P0.0–P0.7、P1.0–P1.7、P2.0–P2.7；目标（ATmega328P）目标 ATmega328P 代表引脚：D0 (PD0)、D1 (PD1)、D2 (PD2)；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 复核。
4. **GPIO 与外设 API** — STC8 侧：Keil C51：Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0;；ATmega328P 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 STC8 迁到 ATmega328P 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
5. **RTC/低功耗时钟**：源（STC8）STC8：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
6. **GPIO 上电默认态与输出驱动** — STC8 侧：STC8 上电默认：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；输出能力见数据手册；ATmega328P 侧：ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册；从 STC8 迁到 ATmega328P 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
7. **存储与配置迁移**：源（STC8）STC8：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；目标（ATmega328P）ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
8. **工具链构建** — STC8 侧：STC8：`UV4 -b project.uvproj -o build_log.txt`；ATmega328P 侧：ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；从 STC8 迁到 ATmega328P 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
9. **串口日志与可观测性**：源（STC8）STC8：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0；目标（ATmega328P）ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
10. **外设寄存器模型** — STC8 侧：源外设示例：GPIO 端口 P0–P3（P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器））；定时器 0/1（TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制））；ATmega328P 侧：目标外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；从 STC8 迁到 ATmega328P 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
11. **DMA 通道与缓存一致性**：源（STC8）STC8 存储/DMA：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；目标（ATmega328P）ATmega328P 存储/DMA：32 KB Flash，2 KB SRAM，1 KB EEPROM；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
12. **启动配置与下载** — STC8 侧：STC8 启动/调试：P3.2/P3.3 ISP / USB UCAP、UART ISP / 硬件 USB；ATmega328P 侧：ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK；从 STC8 迁到 ATmega328P 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。

## 对照表

| 迁移项 | 源平台：STC8 | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| 低功耗与唤醒 | STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻，按 SDK 低功耗模式配置 | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 时钟与主频 | STC8：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 引脚/排针映射 | 源 STC8 代表引脚：P0.0–P0.7、P1.0–P1.7、P2.0–P2.7 | 目标 ATmega328P 代表引脚：D0 (PD0)、D1 (PD1)、D2 (PD2) | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 复核 |
| GPIO 与外设 API | Keil C51：Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0; | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码 |
| RTC/低功耗时钟 | STC8：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| GPIO 上电默认态与输出驱动 | STC8 上电默认：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；输出能力见数据手册 | ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护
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

阅读顺序建议：先看 12 个核心要点建立跨平台外设/寄存器对照「从 STC8 迁到 ATmega328P：存储/NVS 与掉电保护」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**低功耗与唤醒**：源（STC8）STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻，按 SDK 低功耗模式配置；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STC8 迁到 ATmega328P）

- 从 STC8 迁到 ATmega328P 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STC8 迁到 ATmega328P 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STC8 迁到 ATmega328P 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STC8 迁到 ATmega328P 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STC8 迁到 ATmega328P 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet
- MSP430F5xx User's Guide SLAU208Q / RK3568 TRM
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-cross-peripheral-porting-007](./r01-cross-peripheral-porting-007.md)

---

**上一篇**：[跨平台外设/寄存器对照移植/验证速查表：从 ATmega328P 迁到 STC8：低功耗与唤醒](./r01-cross-peripheral-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与](./r01-cross-peripheral-porting-009.md)
