---
title: "ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：ADC/PWM 模拟外设（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：ADC/PWM 模拟外设；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU (Arduino UNO R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：ADC/PWM 模拟外设（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚复用表与原理图核对**：源（ATmega32U4）ATmega32U4 引脚示例：D0 (PD2)、D1 (PD3)、D2 (PD1)；目标（ATmega328P）ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
2. **启动配置与下载** — ATmega32U4 侧：ATmega32U4 启动/调试：RESET、USB 原生 / ICSP；ATmega328P 侧：ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK；从 ATmega32U4 迁到 ATmega328P 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
3. **ADC/PWM/定时器精度**：源（ATmega32U4）ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
4. **UART/I2C/SPI 外设参数** — ATmega32U4 侧：ATmega32U4 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；ATmega328P 侧：ATmega328P 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；从 ATmega32U4 迁到 ATmega328P 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
5. **电气与逻辑电平**：源（ATmega32U4）ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
6. **量产与恢复路径** — ATmega32U4 侧：源平台：ATmega32U4；ATmega328P 侧：目标平台：ATmega328P；从 ATmega32U4 迁到 ATmega328P 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
7. **中断与定时器**：源（ATmega32U4）ATmega32U4：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed 的中断/定时器体系；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
8. **GPIO 与外设 API** — ATmega32U4 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ATmega328P 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 ATmega32U4 迁到 ATmega328P 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
9. **串口日志与可观测性**：源（ATmega32U4）ATmega32U4：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0；目标（ATmega328P）ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
10. **GPIO 上电默认态与输出驱动** — ATmega32U4 侧：ATmega32U4 上电默认：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；输出能力见数据手册；ATmega328P 侧：ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册；从 ATmega32U4 迁到 ATmega328P 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
11. **RTC/低功耗时钟**：源（ATmega32U4）ATmega32U4：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
12. **存储与配置迁移** — ATmega32U4 侧：ATmega32U4：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；ATmega328P 侧：ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM；从 ATmega32U4 迁到 ATmega328P 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。

## 对照表

| 迁移项 | 源平台：ATmega32U4 | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚复用表与原理图核对 | ATmega32U4 引脚示例：D0 (PD2)、D1 (PD3)、D2 (PD1) | ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2) | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 启动配置与下载 | ATmega32U4 启动/调试：RESET、USB 原生 / ICSP | ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| ADC/PWM/定时器精度 | ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑 | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| UART/I2C/SPI 外设参数 | ATmega32U4 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B） | ATmega328P 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 电气与逻辑电平 | ATmega32U4：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑 | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 量产与恢复路径 | 源平台：ATmega32U4 | 目标平台：ATmega328P | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 ATmega32U4 迁到 ATmega328P：ADC/PWM 模拟外设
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

用于 ATmega328P 项目评审时，可按「从 ATmega32U4 迁到 ATmega328P：ADC/PWM 模拟外设」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P-PU (Arduino UNO R3) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：**引脚复用表与原理图核对**：源（ATmega32U4）ATmega32U4 引脚示例：D0 (PD2)、D1 (PD3)、D2 (PD1)；目标（ATmega328P）ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATmega32U4 迁到 ATmega328P）

- 从 ATmega32U4 迁到 ATmega328P 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATmega32U4 迁到 ATmega328P 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-atmega328p-porting-004](./r01-atmega328p-porting-004.md)

---

**上一篇**：[ATmega328P 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时](./r01-atmega328p-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 移植/验证速查表：从 ATmega328P 迁到 RP2040：DMA 与](./r01-atmega328p-porting-006.md)
