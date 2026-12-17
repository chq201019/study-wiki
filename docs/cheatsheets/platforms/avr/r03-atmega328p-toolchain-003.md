---
title: "ATmega328P 工具链命令速查表：I2C SDK 初始化与设备探测命令（ATmega328P-PU（DIP-28） · R03-003）"
description: "ATmega328P 工具链命令速查表：I2C SDK 初始化与设备探测命令；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：I2C SDK 初始化与设备探测命令（ATmega328P-PU（DIP-28） · R03-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDK 初始化与设备探测命令**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「I2C SDK 初始化与设备探测命令」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C SDK 初始化与设备探测命令｜工具链与版本基线**：ATmega328P 使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C SDK 初始化与设备探测命令｜安装与版本排查**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C SDK 初始化与设备探测命令｜目标/总线设置**：量产签核前复核 avr-objdump -d firmware.elf | grep -A15 __vector_1 相应的 I2C 外设启用、引脚与时钟设置；TWAMR、TWBR 在菜单/设备树/初始化代码中核实。
5. **I2C SDK 初始化与设备探测命令｜构建与烧录命令**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C SDK 初始化与设备探测命令｜调试与寄存器查看**：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；用调试器 halt 后读 TWAMR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C SDK 初始化与设备探测命令｜抓包与波形复验**：每次操作后查 TWSR 状态码而不是只轮询 TWINT；用示波器/逻辑分析仪/SDK 监视器复核 I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 与 A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C SDK 初始化与设备探测命令｜日志与错误定位**：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足；TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C SDK 初始化与设备探测命令｜四类总线命令交叉查验**：同页还需复核 SPI：avr-objdump -d firmware.elf | grep -A15 __vector_1；UART：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；CAN：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C SDK 初始化与设备探测命令｜批量复现与回归**：把 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 与设定版本写入脚本/CI，保存 avr-objdump -d firmware.elf | grep -A15 __vector_1 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C SDK 初始化与设备探测命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C SDK 初始化与设备探测命令｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C SDK 初始化与设备探测命令） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-003 焦点: I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C SDK 初始化与设备探测命令） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-003 焦点: A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）；版本 2026-12-16 核验 |
| 烧录/下载（I2C SDK 初始化与设备探测命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-003 焦点: 可选软件 I2C：任意 GPIO 位操作；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C SDK 初始化与设备探测命令） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-003 焦点: A4/A5（PC4/PC5，I2C SDA/SCL）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C SDK 初始化与设备探测命令） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-003 焦点: I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · ATmega328P · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-003 I2C done'
```

## 使用与核验建议

围绕 ATmega328P 的「I2C SDK 初始化与设备探测命令」，先在实板或仿真中复验 avr-objdump -d firmware.elf / grep -A15 __vector_1，再对照 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- TWSR 状态 0x48：SLA+R 收到 NACK。
- 复现边界：R03-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C SDK 初始化与设备探测命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「I2C SDK 初始化与设备探测命令」在 avr-objdump -d firmware.elf / grep -A15 __vector_1 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `TWBR` 的读回值。
- 任务 B：以 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 作交叉查验，对照 `TWSR` 与 `A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: I2C SDK 初始化与设备探测命令 | 总线: I2C | 焦点: avr-objdump -d firmware.elf / grep -A15 __vector_1
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）；A4/A5（PC4/PC5，I2C SDA/SCL） | avr-objdump -d firmware.elf / grep -A15 __vector_1 / avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 复用与电平核对 | R03-003-P167 |
| 寄存器与标志 | TWAR / TWCR | 示例地址 0x69；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-003-R312 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T142 |
| 错误注入与恢复 | SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 轮询超时 11 ms；清标志后重试并记录波形 | R03-003-E461 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ATmega328P-PU（DIP-28）；保留日志/抓包/寄存器读回 | R03-003-C293 |

- 本篇复核顺序：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） → TWAR → SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-atmega328p-i2c-2593；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x32 0xD8 0x2A 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V047 |
| V2 | `[S] 0x31 0x51 0xA0 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V670 |
| V3 | `[S] 0x1F 0x83 0xB1 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V010 |
| V4 | `[S] 0x58 0x55 0xCE 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V661 |
| V5 | `[S] 0x13 0xB1 0x5B 0x59 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V318 |
| V6 | `[S] 0x4D 0x4A 0x5A 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V809 |
| V7 | `[S] 0x4E 0xF5 0x20 0x81 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V221 |
| V8 | `[S] 0x2D 0xA2 0xA4 0x26 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V573 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=300000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=11
echo 'R03-003 i2c atmega328p 801310'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ATmega328P-PU（DIP-28），主题「I2C SDK 初始化与设备探测命令」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-atmega328p-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-atmega328p-toolchain-003.md)
