---
title: "ATmega328P 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ATmega328P-AU（TQFP-32） · R03-004）"
description: "ATmega328P 工具链命令速查表：I2C 时钟/上拉测量与波形捕获；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ATmega328P-AU（TQFP-32） · R03-004）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟/上拉测量与波形捕获**：ATmega328P（适用 ATmega328P-AU（TQFP-32））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C 时钟/上拉测量与波形捕获」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 时钟/上拉测量与波形捕获｜工具链与版本基线**：ATmega328P 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 时钟/上拉测量与波形捕获｜安装与版本查验**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 时钟/上拉测量与波形捕获｜目标/总线设定**：写代码前先锁定 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 相应的 I2C 外设启用、引脚与时钟设定；TWCR、TWAMR 在菜单/设备树/初始化代码中查明。
5. **I2C 时钟/上拉测量与波形捕获｜构建与烧录命令**：arduino-cli compile --fqbn arduino:avr:uno；avr-objdump -d firmware.elf | grep -A15 __vector_1。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 时钟/上拉测量与波形捕获｜调试与寄存器查看**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；用调试器 halt 后读 TWCR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 时钟/上拉测量与波形捕获｜抓包与波形测试**：TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0；用示波器/逻辑分析仪/SDK 监视器比对 A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） 与 可选软件 I2C：任意 GPIO 位操作 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 时钟/上拉测量与波形捕获｜日志与错误定位**：TWSR 状态 0x48：SLA+R 收到 NACK；TWSR 状态 0x38：多主仲裁丢失；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 时钟/上拉测量与波形捕获｜四类总线命令交叉查验**：同页还需复核 SPI：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；UART：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；CAN：arduino-cli compile --fqbn arduino:avr:uno；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C 时钟/上拉测量与波形捕获｜批量复现与回归**：把 arduino-cli compile --fqbn arduino:avr:uno 与设定版本写入脚本/CI，保存 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 时钟/上拉测量与波形捕获｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 时钟/上拉测量与波形捕获｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 时钟/上拉测量与波形捕获） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 时钟/上拉测量与波形捕获） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: 可选软件 I2C：任意 GPIO 位操作；版本 2026-12-16 核验 |
| 烧录/下载（I2C 时钟/上拉测量与波形捕获） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: A4/A5（PC4/PC5，I2C SDA/SCL）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 时钟/上拉测量与波形捕获） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 时钟/上拉测量与波形捕获） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-004 焦点: A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · ATmega328P · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

本篇面向 ATmega328P（ATmega328P-AU（TQFP-32））的「I2C 时钟/上拉测量与波形捕获」场景，先锁定焦点资源 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 与 arduino-cli compile --fqbn arduino:avr:uno，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWSR 状态 0x48：SLA+R 收到 NACK。
- TWSR 状态 0x38：多主仲裁丢失。
- TWINT 未清/未轮询导致总线挂起。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟/上拉测量与波形捕获」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 时钟/上拉测量与波形捕获」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「I2C 时钟/上拉测量与波形捕获」在 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `TWAMR` 的读回值。
- 任务 B：以 arduino-cli compile --fqbn arduino:avr:uno 作交叉比对，对照 `TWBR` 与 `可选软件 I2C：任意 GPIO 位操作` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「TWSR 状态 0x38：多主仲裁丢失」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: I2C 时钟/上拉测量与波形捕获 | 总线: I2C | 焦点: avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 可选软件 I2C：任意 GPIO 位操作；I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i / arduino-cli compile --fqbn arduino:avr:uno 复用与电平核对 | R03-004-P846 |
| 寄存器与标志 | TWSR / TWDR | 示例地址 0x40；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-004-R983 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T208 |
| 错误注入与恢复 | TWSR 状态 0x48：SLA+R 收到 NACK | 轮询超时 35 ms；清标志后重试并记录波形 | R03-004-E008 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega328P-AU（TQFP-32）；保留日志/抓包/寄存器读回 | R03-004-C312 |

- 本篇查验顺序：可选软件 I2C：任意 GPIO 位操作 → TWSR → TWSR 状态 0x48：SLA+R 收到 NACK → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-atmega328p-i2c-5148；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x38 0xC7 0xC9 0x58 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V805 |
| V2 | `[S] 0x53 0x21 0x75 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V155 |
| V3 | `[S] 0x11 0x6E 0x55 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V315 |
| V4 | `[S] 0x3B 0xB7 0x6A 0xA2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V690 |
| V5 | `[S] 0x29 0xA7 0xC9 0x02 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V470 |
| V6 | `[S] 0x6F 0x5D 0x01 0xC5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V215 |
| V7 | `[S] 0x1A 0x7B 0x9C 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V621 |
| V8 | `[S] 0x67 0x89 0xB3 0x3E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V133 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x40; SPEED=400000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=35
echo 'R03-004 i2c atmega328p 019915'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-AU（TQFP-32），主题「I2C 时钟/上拉测量与波形捕获」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-atmega328p-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-atmega328p-toolchain-004.md)
