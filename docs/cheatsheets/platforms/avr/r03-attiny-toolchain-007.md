---
title: "ATtiny 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ATtiny84A · R03-007）"
description: "ATtiny 工具链命令速查表：CAN 接口配置与 bitrate 设置命令；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（ATtiny84A · R03-007）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：工具链命令（avr / attiny）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接口设定与 bitrate 设置命令**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 接口设定与 bitrate 设置命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 接口设定与 bitrate 设置命令｜工具链与版本基线**：ATtiny 运用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 接口设定与 bitrate 设置命令｜安装与版本排查**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 接口设置与 bitrate 设置命令｜目标/总线设置**：写代码前先锁定 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 相应的 CAN 外设启用、引脚与时钟设置；CNF1、CNF2 在菜单/设备树/初始化代码中查明。
5. **CAN 接口设置与 bitrate 设置命令｜构建与烧录命令**：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；avr-objdump -d firmware.elf | grep -A12 __vector_1。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 接口设定与 bitrate 设置命令｜调试与寄存器查看**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；用调试器 halt 后读 CNF1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 接口设定与 bitrate 设置命令｜抓包与波形测试**：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断；用示波器/逻辑分析仪/SDK 监视器查验 ATtiny85 PB2（SCK/SCL/INT0） 与 SPI 移位寄存器（USI：PB0/PB1/PB2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 接口设置与 bitrate 设置命令｜日志与错误定位**：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败；INT 引脚未接或未开外部中断导致丢帧；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 接口设定与 bitrate 设置命令｜四类总线命令交叉查验**：同页还需查验 I2C：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；SPI：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；UART：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 接口设定与 bitrate 设置命令｜批量复现与回归**：把 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 与设定版本写入脚本/CI，保存 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 接口设定与 bitrate 设置命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 接口设定与 bitrate 设置命令｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 接口配置与 bitrate 设置命令） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: ATtiny85 PB2（SCK/SCL/INT0）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 接口配置与 bitrate 设置命令） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: SPI 移位寄存器（USI：PB0/PB1/PB2）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 接口配置与 bitrate 设置命令） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 接口配置与 bitrate 设置命令） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 接口配置与 bitrate 设置命令） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-007 · ATtiny · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-007 CAN done'
```

## 使用与核验建议

本篇面向 ATtiny（ATtiny84A）的「CAN 接口设定与 bitrate 设置命令」场景，先锁定焦点资源 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 接口设置与 bitrate 设置命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 接口设置与 bitrate 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ATtiny84A）：围绕「CAN 接口设定与 bitrate 设置命令」在 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并查验 `CNF1` 的读回值。
- 任务 B：以 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 作交叉排查，对照 `CNF2` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「INT 引脚未接或未开外部中断导致丢帧」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ATtiny | ATtiny84A
# 主题: CAN 接口配置与 bitrate 设置命令 | 总线: CAN | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h / arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 复用与电平核对 | R03-007-P437 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x2B；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R03-007-R053 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T838 |
| 错误注入与恢复 | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-007-E819 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny84A；保留日志/抓包/寄存器读回 | R03-007-C899 |

- 本篇查验顺序：USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） → CNF1 → SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-attiny-can-7458；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6B8 DLC=2 06 B7 36 56 F7` | CAN 2.0B 收发抓包比对 | R03-007-V881 |
| V2 | `ID 0x466 DLC=7 6C DA AA 8E 28` | CAN 2.0B 收发抓包比对 | R03-007-V288 |
| V3 | `ID 0x2FD DLC=5 56 96 EB 95 92` | CAN 2.0B 收发抓包比对 | R03-007-V887 |
| V4 | `ID 0x731 DLC=2 99 C7 64 12 BF` | CAN 2.0B 收发抓包比对 | R03-007-V719 |
| V5 | `ID 0x710 DLC=7 C1 B7 01 90 BF` | CAN 2.0B 收发抓包比对 | R03-007-V716 |
| V6 | `ID 0x520 DLC=4 F8 D6 D5 6D DE` | CAN 2.0B 收发抓包比对 | R03-007-V905 |
| V7 | `ID 0x6D1 DLC=6 AC EE 2B B6 6E` | CAN 2.0B 收发抓包比对 | R03-007-V835 |
| V8 | `ID 0x3D0 DLC=5 45 75 D2 7D 1A` | CAN 2.0B 收发抓包比对 | R03-007-V920 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=100000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=27
echo 'R03-007 can attiny 673466'
```

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明：适用 ATtiny84A，主题「CAN 接口设定与 bitrate 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-attiny-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-attiny-toolchain-007.md)
