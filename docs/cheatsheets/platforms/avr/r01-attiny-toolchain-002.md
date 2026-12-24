---
title: "ATtiny 工具链命令速查表：Arduino CLI 上传（ATtiny84）"
description: "ATtiny 工具链命令速查表：Arduino CLI 上传；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# ATtiny 工具链命令速查表：Arduino CLI 上传（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：工具链命令（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino CLI 上传**：命令 `arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .`；适用/版本：Arduino CLI 1.x；说明：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同。
2. **查看开发板/端口** — 执行 `arduino-cli board list && arduino-cli board listall | grep -i avr`（Arduino CLI 1.x）；操作要点：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动；执行前确认端口/目标/权限与环境变量。
3. **avr-gcc 直接编译**：`avr-gcc -mmcu=t85 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c`；版本边界：avr-gcc 7.3.0；备注：MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz）；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口/ISP 权限**：命令 `ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER`；适用/版本：Linux；说明：用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口。
5. **Arduino CLI 编译** — 执行 `arduino-cli compile --fqbn arduino:avr:uno .`（Arduino CLI 1.x / AVR Core 1.8.6）；操作要点：FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定；执行前确认端口/目标/权限与环境变量。
6. **安装 AVR 核心**：`arduino-cli core install arduino:avr && arduino-cli core list`；版本边界：Arduino CLI 1.x；备注：离线环境需预装核心；第三方板卡需额外 board URL；失败时先看首个 error/日志，不要反复盲目重试。
7. **反汇编/调试**：命令 `avr-objdump -d -S app.elf > app.lst`；适用/版本：avr-objdump 2.40；说明：查中断向量/优化/时序；simavr/avr-gdb 可仿真部分 AVR。
8. **UPDI 下载（megaAVR 0）** — 执行 `pymcuprog write -t uart -u /dev/ttyUSB0 -d atmega4809 -f app.hex --erase`（pymcuprog 3.x）；操作要点：megaAVR 0 系列（如 ATmega4809）用 UPDI，不兼容传统 ISP；接线/电阻/电平；执行前确认端口/目标/权限与环境变量。
9. **生成 HEX/size**：`avr-objcopy -O ihex -R .eeprom app.elf app.hex && avr-size --mcu=t85 --format=avr app.elf`；版本边界：avr-gcc 7.3.0 / avr-size 2.40；备注：Flash/SRAM 超限检查；EEPROM 单独生成；检查 .data/.bss；失败时先看首个 error/日志，不要反复盲目重试。
10. **PlatformIO 编译烧录**：命令 `pio run -e uno -t upload && pio device monitor -b 115200`；适用/版本：PlatformIO Core 6.x；说明：platformio.ini 配置 board/framework/upload_port；库依赖。
11. **串口监控** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9）；操作要点：波特率与代码 Serial.begin 匹配；Leonardo 重新枚举端口；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
12. **avrdude USBasp 烧录**：`avrdude -c usbasp -p t85 -U flash:w:app.hex:i`；版本边界：avrdude 8.0；备注：ISP 6 针线序；目标供电与电平；降速 -B 8/16；芯片签名校验；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Arduino CLI 上传 | arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno . | Arduino CLI 1.x | UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同 |
| 查看开发板/端口 | arduino-cli board list && arduino-cli board listall \| grep -i avr | Arduino CLI 1.x | 识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动 |
| avr-gcc 直接编译 | avr-gcc -mmcu=t85 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c | avr-gcc 7.3.0 | MCU/主频宏必须正确；注意不同板卡 F_CPU（3.3V 8MHz） |
| 串口/ISP 权限 | ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups \$USER | Linux | 用户加入 dialout 组并重新登录；CH340 驱动；避免 ModemManager 抢占串口 |
| Arduino CLI 编译 | arduino-cli compile --fqbn arduino:avr:uno . | Arduino CLI 1.x / AVR Core 1.8.6 | FQBN 按板卡（uno/mega/leonardo/nano）；库与核心版本锁定 |
| 安装 AVR 核心 | arduino-cli core install arduino:avr && arduino-cli core list | Arduino CLI 1.x | 离线环境需预装核心；第三方板卡需额外 board URL |

## 命令 / 代码片段

```bash
# ATtiny 常用命令片段（按本表顺序执行）
# Arduino CLI 上传 | Arduino CLI 1.x
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
# 查看开发板/端口 | Arduino CLI 1.x
arduino-cli board list && arduino-cli board listall | grep -i avr
# avr-gcc 直接编译 | avr-gcc 7.3.0
avr-gcc -mmcu=t85 -DF_CPU=16000000UL -Os -Wall -o app.elf app.c
# 串口/ISP 权限 | Linux
ls -l /dev/ttyUSB0 /dev/ttyACM0 && groups $USER
# Arduino CLI 编译 | Arduino CLI 1.x / AVR Core 1.8.6
arduino-cli compile --fqbn arduino:avr:uno .
```

## 使用与核验建议

用于 ATtiny 项目评审时，可按「Arduino CLI 上传」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATtiny84 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：UNO/Nano 为 USB 转串口，Leonardo/Micro 为原生 USB；端口名不同。
- 边界条件：识别 CH340/FT232/USB CDC；权限 dialout；Linux 驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「Arduino CLI 上传」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino CLI 上传」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-attiny-toolchain-007](./r01-attiny-toolchain-007.md)

---

**上一篇**：[ATtiny 工具链命令速查表：反汇编/调试（ATtiny85）](./r01-attiny-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 工具链命令速查表：avrdude 读取 Flash（ATtiny2313 · R0](./r01-attiny-toolchain-003.md)
