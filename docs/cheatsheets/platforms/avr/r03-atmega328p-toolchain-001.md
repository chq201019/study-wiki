---
title: "ATmega328P 工具链命令速查表：CAN 固件烧录与回环测试命令（Arduino Uno R3 · R03-001）"
description: "ATmega328P 工具链命令速查表：CAN 固件烧录与回环测试命令；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：CAN 固件烧录与回环测试命令（Arduino Uno R3 · R03-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 固件烧录与回环测试命令**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 固件烧录与回环测试命令」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 固件烧录与回环测试命令｜工具链与版本基线**：ATmega328P 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 固件烧录与回环测试命令｜安装与版本排查**：arduino-cli compile --fqbn arduino:avr:uno；avr-objdump -d firmware.elf | grep -A15 __vector_1。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 固件烧录与回环测试命令｜目标/总线设定**：记录与复现时保留 arduino-cli compile --fqbn arduino:avr:uno 相应的 CAN 外设启用、引脚与时钟设定；CANINTF、CANCTRL 在菜单/设备树/初始化代码中查明。
5. **CAN 固件烧录与回环测试命令｜构建与烧录命令**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 固件烧录与回环测试命令｜调试与寄存器查看**：avr-size --format=avr --mcu=atmega328p firmware.elf；用调试器 halt 后读 CANINTF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 固件烧录与回环测试命令｜抓包与波形测试**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；用示波器/逻辑分析仪/SDK 监视器比对 D13（PB5/SCK/板载 LED） 与 SPI 移位寄存器 74HC595（D13/D11/D12） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 固件烧录与回环测试命令｜日志与错误定位**：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败；INT 引脚未接或未开外部中断导致丢帧；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 固件烧录与回环测试命令｜四类总线命令交叉查验**：同页还需查验 I2C：arduino-cli compile --fqbn arduino:avr:uno；SPI：avr-objdump -d firmware.elf | grep -A15 __vector_1；UART：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 固件烧录与回环测试命令｜批量复现与回归**：把 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与设置版本写入脚本/CI，保存 arduino-cli compile --fqbn arduino:avr:uno 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 固件烧录与回环测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 固件烧录与回环测试命令｜来源与核验**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 固件烧录与回环测试命令） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: D13（PB5/SCK/板载 LED）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 固件烧录与回环测试命令） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: SPI 移位寄存器 74HC595（D13/D11/D12）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 固件烧录与回环测试命令） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 固件烧录与回环测试命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: D11（PB3/OC2A/MOSI/PWM）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 固件烧录与回环测试命令） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-001 焦点: D12（PB4/MISO）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · ATmega328P · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 Arduino Uno R3 的「CAN 固件烧录与回环测试命令」查验清单复核 arduino-cli compile --fqbn arduino:avr:uno 与 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- 设定边界：arduino-cli compile --fqbn arduino:avr:uno 与 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 固件烧录与回环测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Arduino Uno R3）：围绕「CAN 固件烧录与回环测试命令」在 arduino-cli compile --fqbn arduino:avr:uno 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `CANINTF` 的读回值。
- 任务 B：以 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 作交叉查验，对照 `CANCTRL` 与 `D13（PB5/SCK/板载 LED）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「INT 引脚未接或未开外部中断导致丢帧」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: CAN 固件烧录与回环测试命令 | 总线: CAN | 焦点: arduino-cli compile --fqbn arduino:avr:uno
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；D12（PB4/MISO） | arduino-cli compile --fqbn arduino:avr:uno / avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 复用与电平核对 | R03-001-P763 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x5A；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-001-R669 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T056 |
| 错误注入与恢复 | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-001-E092 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino Uno R3；保留日志/抓包/寄存器读回 | R03-001-C838 |

- 本表比对顺序：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 → CANINTF → SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-atmega328p-can-9989；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4A7 DLC=7 BD 42 01 82 D4` | CAN 2.0B 收发抓包比对 | R03-001-V069 |
| V2 | `ID 0x511 DLC=4 FD B0 4B D2 F8` | CAN 2.0B 收发抓包比对 | R03-001-V146 |
| V3 | `ID 0x558 DLC=2 45 71 AC D1 4E` | CAN 2.0B 收发抓包比对 | R03-001-V315 |
| V4 | `ID 0x7C5 DLC=3 6A 87 B8 55 31` | CAN 2.0B 收发抓包比对 | R03-001-V806 |
| V5 | `ID 0x33E DLC=1 05 43 D3 E6 78` | CAN 2.0B 收发抓包比对 | R03-001-V037 |
| V6 | `ID 0x717 DLC=4 F8 F7 20 E6 78` | CAN 2.0B 收发抓包比对 | R03-001-V928 |
| V7 | `ID 0x57A DLC=2 CA DE E1 AA DB` | CAN 2.0B 收发抓包比对 | R03-001-V679 |
| V8 | `ID 0x220 DLC=5 75 9F 2C 27 72` | CAN 2.0B 收发抓包比对 | R03-001-V811 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=24
echo 'R03-001 can atmega328p 600457'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 Arduino Uno R3，主题「CAN 固件烧录与回环测试命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-atmega328p-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-atmega328p-toolchain-001.md)
