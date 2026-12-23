---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器（ATtiny1614 (tinyAVR 1-series)）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器；适用 ATtiny1614 (tinyAVR 1-series) 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1614 (tinyAVR 1-series) / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器（ATtiny1614 (tinyAVR 1-series)）

> **适用型号/版本**：ATtiny（代表型号：ATtiny1614 (tinyAVR 1-series)）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1614 (tinyAVR 1-series)（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误码与诊断**：源（ATmega328P）ATmega328P 示例：avrdude: stk500_recv: programmer is not responding；目标（其他 AVR）其他 AVR 示例：avrdude: stk500_recv: programmer is not responding；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
2. **引脚复用表与原理图核对** — ATmega328P 侧：ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；其他 AVR 侧：其他 AVR 引脚示例：PA0–PA7、PB0–PB7、PC0–PC7；从 ATmega328P 迁到其他 AVR 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
3. **GPIO 上电默认态与输出驱动**：源（ATmega328P）ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册；目标（其他 AVR）其他 AVR 上电默认：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
4. **存储与配置迁移** — ATmega328P 侧：ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM；其他 AVR 侧：其他 AVR：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；从 ATmega328P 迁到其他 AVR 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
5. **引脚/排针映射**：源（ATmega328P）源 ATmega328P 代表引脚：D0 (PD0)、D1 (PD1)、D2 (PD2)；目标（其他 AVR）目标其他 AVR 代表引脚：PA0–PA7、PB0–PB7、PC0–PC7；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 复核。
6. **串口日志与可观测性** — ATmega328P 侧：ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；其他 AVR 侧：其他 AVR：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0；从 ATmega328P 迁到其他 AVR 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
7. **安全/量产配置与回归归档**：源（ATmega328P）ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；目标（其他 AVR）其他 AVR：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
8. **中断与定时器** — ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；其他 AVR 侧：其他 AVR：AVR 8-bit RISC 8–24 MHz 的中断/定时器体系；从 ATmega328P 迁到其他 AVR 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
9. **中断优先级与实时性**：源（ATmega328P）ATmega328P 中断/RTOS：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；目标（其他 AVR）其他 AVR 中断/RTOS：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
10. **UART/I2C/SPI 外设参数** — ATmega328P 侧：ATmega328P 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；其他 AVR 侧：其他 AVR 外设示例：GPIO 端口（DDRx / PORTx / PINx（x=B/C/D 等））；Timer0 / Timer1 / Timer2（TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B）；从 ATmega328P 迁到其他 AVR 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
11. **ADC/PWM/定时器精度**：源（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；目标（其他 AVR）其他 AVR：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
12. **GPIO 与外设 API** — ATmega328P 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；其他 AVR 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 ATmega328P 迁到其他 AVR 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。

## 对照表

| 迁移项 | 源平台：ATmega328P | 目标平台：其他 AVR | 迁移动作/验收 |
| --- | --- | --- | --- |
| 错误码与诊断 | ATmega328P 示例：avrdude: stk500_recv: programmer is not responding | 其他 AVR 示例：avrdude: stk500_recv: programmer is not responding | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 引脚复用表与原理图核对 | ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2) | 其他 AVR 引脚示例：PA0–PA7、PB0–PB7、PC0–PC7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| GPIO 上电默认态与输出驱动 | ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册 | 其他 AVR 上电默认：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 存储与配置迁移 | ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM | 其他 AVR：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 引脚/排针映射 | 源 ATmega328P 代表引脚：D0 (PD0)、D1 (PD1)、D2 (PD2) | 目标其他 AVR 代表引脚：PA0–PA7、PB0–PB7、PC0–PC7 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 复核 |
| 串口日志与可观测性 | ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 | 其他 AVR：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：其他 AVR
# 主题：从 ATmega328P 迁到 其他 AVR：中断与定时器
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

本表用于 ATtiny 的「从 ATmega328P 迁到其他 AVR：中断与定时器」核对：先确认供电/共地与 ATtiny1614 (tinyAVR 1-series) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**错误码与诊断**：源（ATmega328P）ATmega328P 示例：avrdude: stk500_recv: programmer is not responding；目标（其他 AVR）其他 AVR 示例：avrdude: stk500_recv: programmer is not respond。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATmega328P 迁到其他 AVR）

- 从 ATmega328P 迁到其他 AVR 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATmega328P 迁到其他 AVR 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATmega328P 迁到其他 AVR 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATmega328P 迁到其他 AVR 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATmega328P 迁到其他 AVR 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-attiny-porting-003](./r01-attiny-porting-003.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/](./r01-attiny-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：ADC/PWM 模](./r01-attiny-porting-005.md)
