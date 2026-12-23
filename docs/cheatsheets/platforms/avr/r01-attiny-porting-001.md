---
title: "ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映射（ATtiny85）"
description: "ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映射；适用 ATtiny85 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映射（ATtiny85）

> **适用型号/版本**：ATtiny（代表型号：ATtiny85）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny85（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **启动配置与下载**：源（ATtiny）ATtiny 启动/调试：RESET、ISP: MOSI/MISO/SCK；目标（ATmega328P）ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
2. **存储与配置迁移** — ATtiny 侧：ATtiny：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；ATmega328P 侧：ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM；从 ATtiny 迁到 ATmega328P 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
3. **中断与定时器**：源（ATtiny）ATtiny：AVR 8-bit RISC 1–20 MHz 的中断/定时器体系；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **ADC/PWM/定时器精度** — ATtiny 侧：ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；从 ATtiny 迁到 ATmega328P 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
5. **工具链构建**：源（ATtiny）ATtiny：`arduino-cli compile --fqbn arduino:avr:uno .`；目标（ATmega328P）ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
6. **GPIO 与外设 API** — ATtiny 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ATmega328P 侧：Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 ATtiny 迁到 ATmega328P 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
7. **回归验证与验收**：源（ATtiny）源平台基线：ATtiny；目标（ATmega328P）目标平台：ATmega328P；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
8. **时钟与主频** — ATtiny 侧：ATtiny：AVR 8-bit RISC 1–20 MHz；ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；从 ATtiny 迁到 ATmega328P 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
9. **烧录与调试**：源（ATtiny）ATtiny：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；目标（ATmega328P）ATmega328P：`arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
10. **低功耗与唤醒** — ATtiny 侧：ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V），按 SDK 低功耗模式配置；ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍，按 SDK 低功耗模式配置；从 ATtiny 迁到 ATmega328P 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
11. **串口与总线引脚**：源（ATtiny）ATtiny：I2C PB0 (SDA/MOSI)/PB2 (SCL/SCK)，SPI PB0/PB2，UART PB2（软件串口）/PB1（软件串口）；目标（ATmega328P）ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D13 (PB5)，UART D1 (PD1/TXD)/D0 (PD0/RXD)；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
12. **引脚/排针映射** — ATtiny 侧：源 ATtiny 代表引脚：PB0 (ATtiny85)、PB1 (ATtiny85)、PB2 (ATtiny85)；ATmega328P 侧：目标 ATmega328P 代表引脚：D0 (PD0)、D1 (PD1)、D2 (PD2)；从 ATtiny 迁到 ATmega328P 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 复核。

## 对照表

| 迁移项 | 源平台：ATtiny | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| 启动配置与下载 | ATtiny 启动/调试：RESET、ISP: MOSI/MISO/SCK | ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 存储与配置迁移 | ATtiny：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM | ATmega328P：32 KB Flash，2 KB SRAM，1 KB EEPROM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 中断与定时器 | ATtiny：AVR 8-bit RISC 1–20 MHz 的中断/定时器体系 | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| ADC/PWM/定时器精度 | ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V） | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| 工具链构建 | ATtiny：'arduino-cli compile --fqbn arduino:avr:uno .' | ATmega328P：'arduino-cli compile --fqbn arduino:avr:uno .' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| GPIO 与外设 API | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 ATtiny 迁到 ATmega328P：GPIO 与引脚映射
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

排查 ATtiny 的「从 ATtiny 迁到 ATmega328P：GPIO 与引脚映射」问题时，先对照本表确认 ATtiny85 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**启动配置与下载**：源（ATtiny）ATtiny 启动/调试：RESET、ISP: MOSI/MISO/SCK；目标（ATmega328P）ATmega328P 启动/调试：RESET、ISP: MOSI/MISO/SCK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与。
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
- [相关速查表：移植/验证 / r01-attiny-porting-002](./r01-attiny-porting-002.md)

---

**上一篇**：[ATtiny 引脚映射速查表：ADC/模拟输入（ATtiny）（ATtiny85](./r01-attiny-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATmega328P：时钟与延时](./r01-attiny-porting-002.md)
