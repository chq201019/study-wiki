---
title: "ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设（ATtiny2313）"
description: "ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设；适用 ATtiny2313 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny2313 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设（ATtiny2313）

> **适用型号/版本**：ATtiny（代表型号：ATtiny2313）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny2313（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录与调试**：源（ATtiny）ATtiny：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；目标（ATmega328P）ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
2. **GPIO 与外设 API** — ATtiny 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ATmega328P 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 ATtiny 迁到 ATmega328P 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
3. **低功耗与唤醒**：源（ATtiny）ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V），按 SDK 低功耗模式配置；目标（ATmega328P）ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
4. **安全/量产配置与回归归档** — ATtiny 侧：ATtiny：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x；ATmega328P 侧：ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；从 ATtiny 迁到 ATmega328P 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **中断优先级与实时性**：源（ATtiny）ATtiny 中断/RTOS：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x；目标（ATmega328P）ATmega328P 中断/RTOS：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
6. **工具链构建** — ATtiny 侧：ATtiny：`arduino-cli compile --fqbn arduino:avr:uno .`；ATmega328P 侧：ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；从 ATtiny 迁到 ATmega328P 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
7. **DMA、缓存与内存**：源（ATtiny）ATtiny 内存/存储：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；目标（ATmega328P）ATmega328P 内存/存储：32 KB Flash，2 KB SRAM，1 KB EEPROM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
8. **RTC/低功耗时钟** — ATtiny 侧：ATtiny：AVR 8-bit RISC 1–20 MHz；ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；从 ATtiny 迁到 ATmega328P 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
9. **时钟与主频**：源（ATtiny）ATtiny：AVR 8-bit RISC 1–20 MHz；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
10. **ADC/PWM/定时器精度** — ATtiny 侧：ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；从 ATtiny 迁到 ATmega328P 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
11. **串口与总线引脚**：源（ATtiny）ATtiny：I2C PB0 (SDA/MOSI)/PB2 (SCL/SCK)，SPI PB0/PB2，UART PB2（软件串口）/PB1（软件串口）；目标（ATmega328P）ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D13 (PB5)，UART D1 (PD1/TXD)/D0 (PD0/RXD)；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
12. **回归验证与验收** — ATtiny 侧：源平台基线：ATtiny；ATmega328P 侧：目标平台：ATmega328P；从 ATtiny 迁到 ATmega328P 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。

## 对照表

| 迁移项 | 源平台：ATtiny | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| 烧录与调试 | ATtiny：'arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .' | ATmega328P：'arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| GPIO 与外设 API | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码 |
| 低功耗与唤醒 | ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V），按 SDK 低功耗模式配置 | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 安全/量产配置与回归归档 | ATtiny：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x | ATmega328P：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 中断优先级与实时性 | ATtiny 中断/RTOS：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x | ATmega328P 中断/RTOS：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 工具链构建 | ATtiny：'arduino-cli compile --fqbn arduino:avr:uno .' | ATmega328P：'arduino-cli compile --fqbn arduino:avr:uno .' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设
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

把本表与相邻的引脚映射/外设/错误码表配合使用：ATtiny 的「从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设」往往牵涉时钟、复用与电平三处约束，ATtiny2313 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：**烧录与调试**：源（ATtiny）ATtiny：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；目标（ATmega328P）ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn ardu。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATtiny 迁到 ATmega328P）

- 从 ATtiny 迁到 ATmega328P 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATtiny 迁到 ATmega328P 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATtiny 迁到 ATmega328P 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATtiny 迁到 ATmega328P 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATtiny 迁到 ATmega328P 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-attiny-porting-001](./r01-attiny-porting-001.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时](./r01-attiny-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中断与定时器（AT](./r01-attiny-porting-004.md)
